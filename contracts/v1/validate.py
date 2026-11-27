"""Executable v1 reference checks. Run with Python 3 from either client checkout."""
import json
import re
from copy import deepcopy
from datetime import date
from decimal import Decimal
from pathlib import Path
from uuid import UUID

ROOT = Path(__file__).resolve().parent


def load(name):
    return json.loads((ROOT / name).read_text(encoding="utf-8"))


def require(condition, message):
    if not condition:
        raise ValueError(message)


def exact_keys(record, keys):
    require(isinstance(record, dict) and set(record) == set(keys), f"fields differ: {keys}")


def check_type(kind, value, schema, ids):
    if kind.endswith("?"):
        if value is not None:
            check_type(kind[:-1], value, schema, ids)
    elif kind.endswith("[]"):
        require(isinstance(value, list), kind)
        for item in value:
            check_type(kind[:-2], item, schema, ids)
    elif kind.startswith("ref."):
        require(value in ids[kind[4:]], kind)
    elif kind in schema["objects"]:
        fields = schema["objects"][kind]
        exact_keys(value, fields)
        for key, subtype in fields.items():
            check_type(subtype, value[key], schema, ids)
    elif kind in schema["enums"]:
        require(value in schema["enums"][kind], kind)
    elif kind == "uuid":
        require(isinstance(value, str) and str(UUID(value)) == value, kind)
    elif kind == "date":
        require(date.fromisoformat(value).isoformat() == value, kind)
    elif kind == "bool":
        require(type(value) is bool, kind)
    elif kind in ("int", "positive", "money"):
        require(type(value) is int and value >= int(kind == "positive"), kind)
        if kind == "money":
            require(value <= schema["moneyMax"], kind)
    elif kind in ("decimal", "quantity", "percent"):
        require(isinstance(value, str) and re.fullmatch(r"(0|[1-9][0-9]*)(\.[0-9]+)?", value), kind)
        number = Decimal(value)
        require(kind != "quantity" or number > 0, kind)
        require(kind != "percent" or number <= 100, kind)
        require(kind != "decimal" or number <= schema["moneyMax"], kind)
    elif kind == "text":
        require(isinstance(value, str) and value.strip(), kind)
    else:
        pattern = {"gstin": r"[0-9]{2}[A-Z]{5}[0-9]{4}[A-Z][1-9A-Z]Z[0-9A-Z]",
                   "hash": r"[a-f0-9]{64}", "code": r"PRD-[0-9]{4,}"}[kind]
        require(isinstance(value, str) and re.fullmatch(pattern, value), kind)


def unique(values, reason):
    values = list(values)
    require(len(set(values)) == len(values), reason)


def validate(snapshot, schema):
    entities = schema["entities"]
    exact_keys(snapshot, ["version", *entities])
    require(type(snapshot["version"]) is int and snapshot["version"] == 1, "unsupported version")
    require(len(snapshot["shops"]) == 1, "one shop per snapshot")
    shop = snapshot["shops"][0]["id"]
    ids = {key: {r["id"] for r in snapshot[key]} for key in entities}
    for key, fields in entities.items():
        unique((r["id"] for r in snapshot[key]), key)
        fields = schema["common"] | fields
        for row in snapshot[key]:
            exact_keys(row, fields)
            require(row["shopId"] == shop, "shop scope")
            for name, kind in fields.items():
                check_type(kind, row[name], schema, ids)
    unique((r["code"] for r in snapshot["products"] if not r["deleted"]), "claimed code")
    unique((r["symbol"] for r in snapshot["units"] if not r["deleted"]), "unit symbol")
    units = {r["id"]: r for r in snapshot["units"]}
    symbols = {r["symbol"] for r in units.values() if not r["deleted"]}
    for product in snapshot["products"]:
        if product["deleted"]:
            continue
        chain = [units[product["unit"]]["symbol"], *(p["unit"] for p in product["packs"])]
        unique(chain, "cyclic pack")
        require(set(chain) <= symbols and not units[product["unit"]]["deleted"], "inactive unit")
    cash = [r for r in snapshot["sellers"] if r["cash"]]
    require(len(cash) == 1 and not cash[0]["deleted"] and cash[0]["name"] == "Cash Purchase (Default)"
            and cash[0]["id"] == load("seeds.json")["sellers"][0]["id"], "protected Cash")
    unique(((r["bill"], r["position"]) for r in snapshot["lines"] if not r["deleted"]), "line order")
    unique((r["bill"] for r in snapshot["attachments"] if not r["deleted"]), "one current photo")
    bills = {r["id"]: r for r in snapshot["bills"]}
    lines = {r["id"]: r for r in snapshot["lines"]}
    for line in lines.values():
        rate = line["input"] == "NET_RATE"
        require((line["enteredRatePaise"] is not None) == rate, "rate input")
        require((line["enteredAmountPaise"] is None) == rate, "amount input")
        if bills[line["bill"]]["mode"] == "CASH":
            require(line["cgstPaise"] == line["sgstPaise"] == 0, "cash line tax")
    for bill in bills.values():
        if bill["mode"] == "CASH":
            require(bill["cgstPaise"] == bill["sgstPaise"] == 0, "cash bill tax")
    for event in snapshot["priceHistory"]:
        line = lines[event["line"]]
        require(line["bill"] == event["bill"] and line["product"] == event["product"]
                and bills[event["bill"]]["seller"] == event["seller"], "history links")


def seed_once(store, manifest):
    if store.get("seed_initialized"):
        return
    for group in ("units", "sellers"):
        for row in manifest[group]:
            store[group].setdefault(row["id"], deepcopy(row))
    store["seed_initialized"] = True


def authorize(policy, action, role, *, member=True, window=False, history=False):
    if not member or role not in ("staff", "owner"):
        return False
    if action in policy["shared"]:
        return True
    if action in policy["scopedHistory"]:
        return role == "owner" or history
    if action in policy["staffConditional"]:
        return role == "owner" or window
    return action in policy["ownerOnly"] and role == "owner"


def transition(pin, state, event):
    if event in pin["endSession"]:
        return "locked"
    return pin["transitions"].get(state, {}).get(event, state)


def claim_code(product, requested, claims, receipts, mutation):
    """Serial reference model for one shop's atomic claim transaction."""
    if mutation in receipts:
        prior_product, prior_request, result = receipts[mutation]
        require((product, requested) == (prior_product, prior_request), "mutation reused")
        return result
    code = requested
    if code in claims and claims[code] != product:
        number = 1
        while f"PRD-{number:04d}" in claims:
            number += 1
        code = f"PRD-{number:04d}"
    claims[code] = product
    receipts[mutation] = (product, requested, code)
    return code


def check_history(snapshot, schema):
    data = deepcopy(snapshot)
    product = data["products"][0]
    other = deepcopy(product)
    other["id"] = "00000000-0000-4000-8000-000000000099"
    claims, receipts = {}, {}
    requested = product["code"]
    require(claim_code(other["id"], requested, claims, receipts, "first") == requested, "first claim")
    product["code"] = claim_code(product["id"], requested, claims, receipts, "second")
    require(product["code"] == "PRD-0002", "collision reassignment")
    require(claim_code(product["id"], requested, claims, receipts, "second") == product["code"]
            and len(receipts) == 2, "claim replay")
    data["products"].append(other)
    product["packs"][0]["count"] = "24"
    product["revision"] += 1
    data["sellers"][1]["deleted"] = True
    data["sellers"][1]["revision"] += 1
    validate(data, schema)
    for group in ("lines", "bills", "priceHistory"):
        require(data[group] == snapshot[group], "frozen history")
    require(data["lines"][0]["product"] == product["id"]
            and data["lines"][0]["codeSnapshot"] == requested, "historical identity")


def main():
    manifest = load("manifest.json")
    schema, seeds, policy, fixtures = [load(manifest[k]) for k in ("schema", "seeds", "permissions", "fixtures")]
    require(all(d["version"] == 1 for d in (manifest, schema, seeds, policy, fixtures)), "version")
    original = fixtures["snapshot"]
    validate(original, schema)
    check_history(original, schema)
    for valid, group in ((True, "valid"), (False, "invalid")):
        names = [c["name"] for c in fixtures["cases"] if c["valid"] == valid]
        require(names == manifest[group], group)
    for case in fixtures["cases"]:
        data = deepcopy(original)
        for path, value in case["set"].items():
            target = data
            *parts, last = path.split(".")
            for part in parts:
                target = target[int(part) if isinstance(target, list) else part]
            target[last] = value
        try:
            validate(data, schema)
            valid = True
        except ValueError:
            valid = False
        require(valid == case["valid"], case["name"])
    store = {"sellers": {}, "units": {}}
    seed_once(store, seeds)
    require(len(store["sellers"]) == 13 and len(store["units"]) == 11, "seed counts")
    for group in ("sellers", "units"):
        expected = [{k: v for k, v in row.items() if k not in schema["common"]} | {"id": row["id"]}
                    for row in original[group]]
        require(expected == seeds[group], "seed fixture drift")
    require([r["symbol"] for r in seeds["units"]] == "pcs cs box pkt kg gm ltr ml bag tin dz".split(), "units")
    cash, *ordinary = seeds["sellers"]
    require(cash["cash"] and cash["name"] == "Cash Purchase (Default)", "Cash seed")
    require(all(not r["cash"] and "Varanasi" in r["address"] and r["gstin"].startswith("09")
                for r in ordinary), "ordinary sellers")
    store["sellers"][ordinary[0]["id"]]["deleted"] = True
    del store["units"][seeds["units"][-1]["id"]]
    before = deepcopy(store)
    seed_once(store, seeds)
    require(store == before, "second initialization resurrected a seed")
    pin = policy["pin"]
    require(transition(pin, "locked", "loginVerified") == "staff", "login")
    require(transition(pin, "staff", "ownerDigitsTyped") == "staff", "explicit submit")
    role = transition(pin, "staff", "ownerVerifiedOnEnter")
    require(authorize(policy, "seller.delete", role), "owner commit")
    role = transition(pin, role, "screenOff")
    require(role == "staff" and not authorize(policy, "seller.delete", role), "recheck at commit")
    require(transition(pin, role, "removedFromRecents") == "locked", "end login")
    require(authorize(policy, "seller.inlineCreate", role) and not authorize(policy, "bill.edit", role)
            and authorize(policy, "bill.edit", role, window=True), "staff window")
    require(not authorize(policy, "conflict.resolve", role)
            and not authorize(policy, "photo.view", "owner", member=False), "membership and conflict")
    print(f"PASS {len(fixtures['cases'])} manifest cases; display collision/replay, historical snapshots, seed lifecycle, PIN transitions and commit permissions")


if __name__ == "__main__":
    main()

