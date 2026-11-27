# Purchase tracker shared contract v1

Draft for Owner review. From repository root run `python contracts/v1/validate.py`. The manifest indexes the four JSON inputs and the expected outcome of each fixture. Each case applies its dotted replacements to a fresh copy of the complete synthetic snapshot. Numeric path components index arrays. Both clients should consume the same pinned revision.

## Representation and compatibility

schema.json is a field dictionary for a single-shop persistence snapshot. Every entity uses the common fields and its own listed fields. A question mark permits explicit null, square brackets denote an ordered array and ref.table points to an immutable UUID within this shop. All listed fields are required. UUIDs use lowercase canonical text. Revision starts at one and advances on mutation, including soft deletion. Preserve old rows referenced by saved bills. Verify the expected previous revision before a commit. Competing revisions keep both candidates for Owner selection.

Technical Architecture §5 maps sellers, units and products directly. purchase_bills maps to bills, bill_items to lines, product_price_history to priceHistory, bill_attachments to attachments, and app_settings to settings. Persist local sync_meta (including seed_initialized), pending changes, private bytes and PIN verifiers separately. Memberships and devices identify authenticated shop access. Time stamps, search indexes, last-price caches and slab summaries can be maintained by adapters. History uses the referenced bill's date and seller snapshot, the line's saved price inputs and tax amounts, and the event's MRP. Derive exact effective pre-tax rate as taxable paise divided by exact quantity without prematurely rounding.

C-base covers shared purchase data and identity. This projection is versioned independently of the future backup and transport formats. Reject unknown versions/fields before writing. Legacy single-level positive conversion_ratio and base_unit map to one pack entry; equal purchase/base units with ratio one map to an empty chain. Missing legacy classifications become null and missing aliases become an empty list. Migrate legacy bill snapshots from saved values. An ambiguous identity, missing historical conversion or unsupported version requires explicit migration before import. Never substitute today's catalog for historical data.

## Bills and identity

Keep quantities and entered rates in exact, non-exponent decimal strings; quantities and pack multipliers must be positive. Monetary totals are nonnegative integer paise up to 999999999999 (the NUMERIC(12,2) storage range). Do checked arithmetic before persistence on both platforms. Each line supplies exactly one input, NET_RATE in decimal paise per purchase unit or FINAL_AMOUNT in whole paise for the line after any line discount. Inclusive Final Amount preserves the entered gross; exclusive Final Amount sets the taxable base. Store bill-level discount once. Frozen line and seller snapshots survive changes to names, codes, units, packs or seller availability. Cash lines retain slab metadata and have zero tax. C-math owns mixed rounding and allocation.

Pack entries descend from the purchase unit. For each entry multiply the preceding quantity by count to get quantity in that unit. Capture symbols/counts in order on save. Persist the bill, ordered lines, derived price history and local outbox atomically. Stage attachment bytes in private storage and link at most one current attachment per bill. Metadata identifies bytes by hash, size, revision and parent. Recheck authenticated shop membership for remote retrieval. Upload/retry rules belong to C-wire.

Use the immutable product UUID for every relationship. Offline devices may both display PRD-0001. On reconciliation the first accepted claimant keeps it. Atomically assign the other UUID a free code, persist the claim by mutation ID and notify once. A retry reuses the saved result. Historical line code and product UUID survive the reassignment. SKU and barcode are separate optional values.

## Seeds, permissions and open gates

Install seeds.json transactionally once per shop and set seed_initialized in the same transaction. Seed UUIDs are scoped by shop. Protect the Cash default against rename, removal or replacement. Owner may edit or soft-delete ordinary sellers. Starter units are removable when unreferenced; block deletion while an active product uses them. Preserve snapshots independently. All sample identities are synthetic.

Apply permissions.json at commit using current session state. Deny unknown actions. Resolve Staff bill-edit authorization only with verified configured window and trusted time. History reads use the approved scope. Authenticate membership and enforce the action independently on the server. A local PIN authorizes device-local actions only. Setup requires distinct masked four-digit Login and Owner PINs, separately salted local verifiers, throttling and explicit Enter on elevation. Keep Owner state in memory. Screen-off drops Owner, Recents removal ends login. Recovery verification, Staff history range, default window and offline authorization remain gated. Keep queued work on cloud-session expiry.

Contract approval precedes integration. C-math, C-report, C-archive and C-wire retain their separate policy decisions.

