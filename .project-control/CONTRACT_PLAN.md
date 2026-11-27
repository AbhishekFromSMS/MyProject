# Shared contract proposal
Authority: DECISIONS.md; wire shapes and examples below are draft engineering choices. Version the schema and fixtures together.
## Data and identity
Shop → authenticated memberships, devices, settings, sellers, products, units, companies, categories and bills. Each mutable row carries shopId, immutable UUID, revision and tombstone. Seller → Bill → ordered BillLines and Attachments. Bill stores seller snapshot, seller invoice number as entered, business date, GST/cash mode, discountPaise and totals. Product stores PRD display code, canonical name, aliases[], optional classification links, slab, MRP and ordered unit conversions. Line stores productId, historical label, quantity/unit, rate or entered amount, inclusive flag, slab and pack snapshot. PriceHistory references bill/line/product. Update bill, derived history and outbox in one local transaction. Stage private photo files durably.
Use stable seed IDs. Claim shop/display number atomically on sync; cache claim result by mutation ID. First accepted keeps number; reassign next free code and notify once. Never identify or merge products by display code.
## Arithmetic
Integer paise for money, exact decimal quantities and intermediate rates; half-up at defined boundaries. Net Rate × quantity yields pre-tax base. Exclusive Final Amount gives base directly. Inclusive base = entered gross / (1 + slab/100); retain exact entered gross and derived rate separately. Group by full slab; round each component on the sum of unrounded bases × slab/200. Exclusive subtotal retains its taxable base. Inclusive subtotal retains gross and sets taxable to gross minus both allocated components. Proposed mixed rule: compute rounded exclusive subgroup tax first, allocate remaining slab components to inclusive lines by largest remainder, tie by saved line order. Test mixed boundary before freeze. Deduct bill discount once after slab totals; retain paise internally and round register Amount to rupees. Cash shows saved slab as incl. or N/A; assignment changes product default without altering cash amounts.
Pack levels use active units and positive counts per parent. Multiply counts cumulatively for quantities and divide parent cost by cumulative count for unit cost, rounding only for display. Recompute on edits. Preserve legacy single-step data and historical chains.
## Permissions
| Operation | Owner | Staff |
|---|---|---|
| New bill/photo, inline seller/product, purchase costs and MRP | Yes | Yes |
| View bills/photos/conflicts | Yes | Yes; history range pending |
| Edit saved bill | Yes | Within configured window |
| Delete bill, resolve conflict, change settings/window/slabs, manage units/devices, CA export, backup/restore | Yes | No |
Apply catalog permissions to classifications. Optional CA account follows original read-only matrix. Distinct masked Login and Owner PINs. Login opens Staff; elevate on explicit submit. Screen-off drops Owner; removal from Android Recents ends login. Recheck at commit. Server independently verifies membership and action.
## Synchronization
Push {schemaVersion, shopId, mutationId, entityId, baseRevision, operation, payload}. Server deduplicates, validates scope/role and compares revision atomically. Return accepted revision/cursor, conflict, denied or retryable. Treat bill and lines as one revision. Pull changes after opaque shop cursor; advance only after durable local apply. On stale cursor fetch snapshot and reconcile pending work.
Track attachmentId, revision, parent, hash and private bytes separately. Authenticate upload/download, verify hash, ACK current version independently of bill. Persist queued/retrying state after restart. Superseded upload cannot replace newer photo or undo deletion.
Stale competing edit/edit or edit/delete creates conflict with both candidates. Notify once; Owner selects with revision preconditions. Broadcast winner or tombstone, discard loser after accepted resolution. Exclude deleted bills from reports/history and recompute derived product prices. After safe acknowledgement collect unreferenced bytes; require full resync for devices older than retention.
## Offline backup
Versioned Owner-only JSON envelope with shop, stable IDs, relationships, historical packs, aliases, classification, revision/tombstones, pending mutations/conflicts and media bytes with hashes. Exclude credentials/PIN verifiers. Validate version, scope, references and hashes in staging; atomic replace only after successful validation. Reauthenticate, obtain fresh cursor and replay pending intent idempotently. Test both platform directions and legacy single-level conversion.
## Shared synthetic fixtures
| Input | Identical expected result |
|---|---|
| Two exclusive ₹0.06 lines at 18% | Taxable ₹0.12, components ₹0.01 each, gross ₹0.14. |
| Inclusive ₹1.00 at 18%, qty 3 | Entered gross ₹1.00; components ₹0.08 each; taxable ₹0.84. |
| ₹100 exclusive at each of 0/5/12/18%, ₹1.50 discount | Four slabs; CGST and SGST ₹17.50 each; payable ₹433.50; register Amount ₹434 once. |
| Cash ₹100, assign 18% | ₹100 unchanged; next GST line prefills 18%; cash excluded from GST register. |
| ₹1000/cs, 10 bdl/cs, 10 pcs/bdl | ₹100/bdl, ₹10/pcs. Later catalog edit leaves saved snapshot intact. |
| Two UUIDs claim PRD-0001, reverse reconnect and replay | First accepted keeps number; other gets next free number once. Both bill links survive. |
| Edit vs delete, Staff attempts resolution, Owner chooses delete | Staff denied; both retained until choice; stale replay cannot resurrect bill. |
| Interrupted photo replaced, old upload retries | New hash wins; unrelated member of another shop denied. |
| Archive with alias, pending bill, blank category | Reciprocal restore reproduces links and totals; corrupt hash leaves prior database intact. |
CA: compare canonical monthly invoice/slab rows, header/continuation blanks, invoice discount/Amount once and grand totals. Compare XLSX numeric cell values and order; compare PDF text, column placement, dimensions and pagination to format-specific samples in DECISIONS. Include >3 slabs, multiple invoices and multipage export offline. Sample PDF totals are reference observations only.
Provider evaluation: run same membership denial, private blob, transactional revision, cursor recovery, replay and revocation cases on Appwrite and Cloudflare at provider ticket. Estimate records/month, photo count × size × retention, egress and operations; compare dated free-tier limits, costs, operational work and migration path. Provider and capacity unverified.
