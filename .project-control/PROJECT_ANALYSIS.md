# Session 01 · Shop Purchase & Invoice Tracker
Verified means specified in the repository, not implemented or tested. Inputs are README (project title) and the five root specifications. The original documents retain all acceptance criteria, metrics, exclusions, mockups, permissions and revision details. This analysis proposes no scope removals.

## Verified scope and dependency map
## 2. Ticket Index & Dependency Overview

| Ticket ID | Feature Name | PRD Ref | Priority | Dependencies |
| :--- | :--- | :--- | :--- | :--- |
| **TKT-001** | Project Bootstrap, App Shell & Dual Navigation | F-01 | `Must-Have for Launch` | None |
| **TKT-002** | Offline-First IndexedDB Storage Engine (`Dexie.js`) | F-02 | `Must-Have for Launch` | TKT-001 |
| **TKT-003** | Seed Data Loader (12 Varanasi Sellers & 11 Units) | F-13 | `Must-Have for Launch` | TKT-002 |
| **TKT-004** | Settings Store, Feature Toggles & Live Status Hydration | F-01, F-16 | `Must-Have for Launch` | TKT-002, TKT-003 |
| **TKT-005** | Pure Domain Services: Paise-Safe GST Math, Unit Breakdown & `PRD-XXXX` IDs | F-05, F-06, F-07 | `Must-Have for Launch` | TKT-002 |
| **TKT-006** | Interactive Bill Header & Inline Quick Seller Modal | F-03, F-04 | `Must-Have for Launch` | TKT-003, TKT-004 |
| **TKT-007** | Bill Photo Capture, ~200KB Compression & `[ ] Photo Link` | F-10 | `Must-Have for Launch` | TKT-002, TKT-004 |
| **TKT-008** | Product Autocomplete, Inline `PRD-XXXX` Modal & `[??]` Qty Breakdown | F-03, F-04, F-05, F-06 | `Must-Have for Launch` | TKT-004, TKT-005 |
| **TKT-009** | Live Bill Summary, Save Bill & Automatic Product Price History Update | F-03, F-07, F-08 | `Must-Have for Launch` | TKT-005, TKT-006, TKT-007, TKT-008 |
| **TKT-010** | In-App Zoomable Image Lightbox Viewer | F-11 | `Must-Have for Launch` | TKT-007 |
| **TKT-011** | Bills History List, Month/Search Filters, Edit & Soft-Delete | F-12 | `Must-Have for Launch` | TKT-009, TKT-010 |
| **TKT-012** | Global Quick Omni-Search (`Ctrl + K` / `/`) | F-09 | `Must-Have for Launch` | TKT-003, TKT-004, TKT-009 |
| **TKT-013** | Products Master Catalog & Price History Detail View | F-13, F-20 | `Must-Have for Launch` | TKT-009, TKT-010 |
| **TKT-014** | Sellers Master Catalog & Linked Bills View | F-13 | `Must-Have for Launch` | TKT-003, TKT-009 |
| **TKT-015** | Exact GST Purchase Register Grouping & Preview Table | F-14 | `Must-Have for Launch` | TKT-005, TKT-009 |
| **TKT-016** | Exact GST Register Excel (`.xlsx`) & PDF (`.pdf`) Exporters | F-14 | `Must-Have for Launch` | TKT-015 |
| **TKT-017** | JSON Database Backup & Validated Restore | F-15 | `Must-Have for Launch` | TKT-002 |
| **TKT-018** | Interactive Settings Screen (All Category Toggles) | F-16 | `Should-Have` | TKT-004 |
| **TKT-019** | Custom Units Manager (Add & Safe-Delete Validation) | F-17 | `Should-Have` | TKT-003, TKT-018 |
| **TKT-020** | Native Android APK and Core Workflows | F-19 | `Must-Have for Launch` | TKT-007, TKT-016, TKT-024 |
| **TKT-021** | Android and Web Record and Photo Sync | F-18 | `Must-Have for Launch` | TKT-002, TKT-009, TKT-020 |
| **TKT-022** | Automated Unit & E2E Test Suite (Vitest + Playwright) | Quality | `Should-Have` | TKT-005, TKT-009, TKT-015 |
| **TKT-023** | Camera Barcode Scanner for Product Lookup | F-21 | `Nice-to-Have` *(TBD)* | TKT-008, TKT-020 |
| **TKT-024** | First-Run Owner PIN & Local Staff Role Restrictions | F-22 | `Must-Have for Launch` | TKT-004 |

---
### TKT-026: Android Overview and Visual Refresh
### Multi-Level Pack Pricing Acceptance Criteria for TKT-005 and TKT-008
### TKT-027: Companies and Categories
### Product Alias Acceptance Criteria for TKT-008, TKT-012 and TKT-013
### Product Aliases and Search
The later acceptance sections extend the index. Carry them with their parent tickets. Native Android, responsive web and authenticated record AND private photo sync are launch requirements. Android opens at Overview. Preserve the distinct web landing flow. Support GST, cash and Cash GST rules, exact manual Final Amount and Net Rate entry, editable aliases, optional classification and historical pack snapshots.

## Stack and trust boundaries [verified design]
React/Vite/Tailwind and Dexie on web. Kotlin/Compose, Room, private photo files and connectivity-triggered background work on Android. Local mutations must survive process death. Sync requires authenticated membership, shop-scoped records and private object retrieval, durable change cursor, retries, independent attachment acknowledgement and replacement/deletion versions. Local Login PIN opens Staff, a distinct Owner PIN elevates on submit. Screen-off drops Owner, removing Android from Recents ends login. Recheck permission at commit. CA consumes exports. Apply catalog permissions to companies/categories. Never put privileged keys in client config.

## Reconciliation and release risks [analysis]
- TAD mentions WebView/Canvas/JS exporters alongside native Compose. Browser APIs and TypeScript services cannot simply be imported in Kotlin. Specify native equivalents or an approved export route and test identical outputs offline.
- Earlier optional-cloud wording and toggles coexist with required launch sync. Separate offline operation from launch acceptance. Provider selection blocks integration, not local prototypes after contract approval.
- A local sequential product number can collide across offline devices. Use immutable internal identifiers and agree the visible numbering rule before schema freeze.
- Reports marked exact have disputed column order. Obtain owner-approved anonymized register and expected slab totals before implementing export. Define rounding and residual allocation for mixed rates and discounted inclusive amounts.
- Concurrent edit/delete, duplicate notifications, restore of queued data and stale photo replacement can resurrect or duplicate bills. Decide version/conflict policy and restore semantics; test offline creation on both devices, reconnect in reverse order, interrupt upload and replay.
- Hidden purchase costs can leak through Overview, search, exports, caches and sync. Agree role projections and offline revocation behavior before making UI fixtures. PIN recovery and encrypted backup need a recoverable owner process.
- Distinguish confirmed behavior inside TBD tables from actual choices. Native launch and dual PIN are specified. Keep existing ticket priorities and original acceptance tests unless owner approves a revision.

## Decision register [source questions]
| **PD-01** | **Launch platforms** | Native Android APK, responsive web, and sync are required for launch. | Confirmed |
| **PD-02** | **Shop Profile Configurability** | Should shop name & city (default `"Shree Balaji Traders"`, `"Varanasi, UP"`) be editable in Settings or fixed per build? | Onboarding & white-labeling |
| **PD-03** | **Inter-State GST (`IGST`)** | Are all shop purchases intra-state (`CGST + SGST`), or do we need an `IGST` toggle for out-of-state UP purchases? | Tax engine & Reports schema |
| **PD-04** | **Invoice Discount Entry** | Manual line amounts support post-discount subtotals and GST-inclusive totals. Confirm whether a separate line discount field is also needed. | Invoice math accuracy |
| **PD-05** | **Non-GST Bills in Reports** | Should `Reports` strictly export GST bills only, or offer a toggle/tab for Cash/Non-GST expense summaries? | CA export workflow |
| **PD-06** | **Report Column Order** | Confirm exact CA register column sequence: `Sr. | Seller Name | GST Number | Date | Invoice No | CGST | SGST | Taxable | Disc. | Amount | Per %` vs placing `Taxable` before `CGST`/`SGST`. | Excel/PDF template |
| **PD-07** | **Offline `PRD-XXXX` Uniqueness** | If Phone A and Phone B create new products offline simultaneously, how should `PRD-XXXX` collisions be prevented (device prefix vs. server reassignment)? | Multi-device sync |
| **PD-08** | **Seed Data Lifecycle** | Should the 12 Varanasi Sellers act as sample demo data (with a `"Clear Sample Data"` button) or permanent starter data? | First-time UX |
| **PD-09** | **Staff Permissions** | Confirm whether Staff may see Last Khareed Rate. First-run Owner PIN setup and PIN-protected Owner switching are required. | Security & trust |
| **FD-01** | **Report Column Order** | Confirm exact CA register column order: `CGST \| SGST \| Taxable \| Disc. \| Amount \| Per %` vs placing `Taxable` before `CGST`/`SGST`. |
| **FD-02** | **Line Amount Entry** | Provide **Net Rate** and **Final Amount** entry modes on each bill line. In Final Amount mode, accept the post-discount line amount, with a **GST included** control for GST bills. Show the calculated pre-GST Net Rate and preserve the entered amount to the paisa. |
| **FD-03** | **Splash & Local PIN Flow** | Use a smooth splash exit fade of about 600 ms after local data is ready, with reduced-motion support. On first launch, show setup and confirmation for distinct masked 4-digit **Login PIN** and **Owner PIN** values. On regular launch, show **Login PIN** to open Staff mode. For Owner access, show a separate **Owner PIN** prompt and **Enter** button. Verify only on submission. On an incorrect PIN, show an inline error and keep Staff mode. |
| **FD-04** | **Deployment Preference** | Evaluate Appwrite and Cloudflare using the existing accounts and preferred free tiers. |
| **FD-05** | **Keyboard POS Navigation** | Enable rapid `Enter`-to-next-field / auto-add-row flow on desktop `NewBillView`? |
| **TD-01** | **Local databases** | Dexie for web and Room for native Android | Planned |
| **TD-02** | **Cloud provider** | Evaluate Appwrite and Cloudflare with existing accounts and free-tier preference | Pending verification |
| **TD-03** | **Offline `PRD-XXXX` Multi-Device** | Device-prefixed IDs vs server-assigned display IDs on sync | Undecided |
| **TD-04** | **State Layer** | React Context + Hooks vs `zustand` | Recommended: Context + Hooks (TBD) |
| **TD-05** | **Excel & PDF Libraries** | `exceljs` + `jspdf-autotable` vs `xlsx` + `pdfmake` | Recommended: `exceljs` + `jspdf-autotable` (TBD) |
| **TD-06** | **Attachment Sync Policy** | Auto-upload ~200KB photos over cellular & Wi-Fi, or Wi-Fi only? | Undecided |
| **SD-01** | **Owner PIN Recovery** | Define offline PIN recovery. First-run setup and Staff-to-Owner verification are required. |
| **SD-02** | **Staff Access & Hiding Purchase Rates** | When staff use the app, should they be allowed to see `Last Khareed Rate` (purchase cost), or only `MRP` and quantities? |
| **SD-03** | **Staff Editing Window** | Should staff be blocked from editing *all* saved bills, or allowed to fix a bill within e.g. 15 minutes of saving it? |
| **SD-04** | **Backup File Encryption** | Should exported JSON backups be plain readable files (easy to inspect/restore) or password-protected? |
| **SD-05** | **Single Shop vs. SaaS Launch** | Are you building this strictly for one shop first, or planning to onboard multiple independent shopkeepers onto one cloud database? |
## Parallel delivery proposal [owner approval pending]
| Work boundary | Single writer | Dependency and handoff |
|---|---|---|
| Shared schema, money/pack examples, roles, sync messages, seed fixtures and golden report | Codex as integrator | Owner resolves product decisions first. Version examples and tests for both languages. |
| Web client, Dexie, browser exports, web tests | Codex | Start after contract baseline. Integrate against local adapter then sync sandbox. |
| Android client, Gradle files, Room migrations, camera, lifecycle and Android tests | Antigravity | Start from same baseline using fixtures/fake transport. Swap in authenticated adapter once contract passes. |
| Cloud policies, migrations, storage rules, integration tests, root config and master status | Codex | Select provider and capacity before provisioning. Android proposes changes through ticket handoffs. |
Keep platform-specific lockfiles with their writer. Move reusable product behavior through shared examples rather than independently editing shared code. Split cross-platform tickets by platform and acceptance criterion. Prioritize one end-to-end offline bill before parallelizing the remaining catalog/report work.

Use separate Git worktrees and ticket branches from one recorded commit. Ensure source specs and approved baseline are present in both before starting. Each agent owns one ticket checkpoint with ID, base/head, allowed paths, changed files, tests/results, blockers and exact next command. Only integrator edits MASTER and NEXT_ACTION. At token limit save checkpoint and work-in-progress commit locally. Resume by checking branch, diff and checkpoint. For changes, owner approves impact on schema, roles, both clients and old data; integrator updates contract first. Merge one reviewed branch at a time after platform tests, shared fixtures and two-device replay pass. Record last green commit. Revert failed integrations and test migrations on copies before release.

## Prerequisites [proposed]
Before coding agree scope decisions affecting the first slice, ownership and interface baseline. Obtain approved seed values, sample invoices covering Cash GST and mixed slabs, golden XLSX/PDF, role examples and target Android/browser versions. Confirm Git access and separate checkout capability. Before connected work verify provider auth, tenant enforcement, private files, realtime/cursor recovery and free-tier capacity against estimated devices, invoices and photo volume. Later validate native build/signing access, physical camera/background behavior, backup recovery and report parity. Current session provided no runtime, quota or device-test evidence.

## Owner decisions after Session 01 (supersede earlier open questions)
- PD-03: CGST and SGST only.
- PD-06 / FD-01: owner will supply the CA register workbook and matching PDF. Derive columns, order, grouping and print layout from those samples when received.
- PD-09 / SD-02: Staff may view purchases and purchase rates.
- SD-03: Staff may edit saved bills within a configurable duration. Only Owner may change that setting. Default duration remains open.
- SD-01: requested recovery alternatives are email, backup code or security question with answer. Enrollment, offline behavior and verification design remain pending.
- Normally one device is active. On conflicting versions, show a notification, retain both pending a choice, then keep the selected version and discard the other. Resolver permission remains open. Distinct products sharing a display number require a separate numbering rule.
CA samples verified in project root: allGST_modified.xlsx (Entry, SellerData) and July/August/September 2026 PDFs. PD-06/FD-01 resolved per format. Excel order: Sr., Seller Name, GST Number, Date, Invoice No, CGST, SGST, Taxable, Disc., Amount, Per %. All three PDFs omit Disc. and preserve remaining order. Each sample is one landscape US Letter page (792 x 612 pt). Actual monthly totals are retained only in the private source documents. Workbook examples use Per % per tax component, round each tax to two decimals and invoice Amount to whole rupees after discount. Preserve paise internally. Workbook formula looks ahead at most two continuation rows; test invoices with more slabs independently. PDF totals are sample outputs, not reconciled to workbook transactions.
C-base (TKT-002, TKT-003 lines 94-98): contracts/v1/schema.json; seed, role and identity acceptance in contracts/v1/README.md; fixtures.json exercised by contracts/v1/validate.py.
