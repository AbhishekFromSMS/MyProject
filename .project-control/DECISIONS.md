# Decision ledger
Session 01 owner directions and verified evidence (also preserved in PROJECT_ANALYSIS):
- PD-01/03: responsive Web, native Android and authenticated record/private photo sync at launch. CGST and SGST only.
- PD-09/SD-02/03: Staff see purchases and purchase rates; saved bill edits allowed within an Owner-configurable window. Default pending.
- SD-01: requested recovery alternatives are email, backup code or security question and answer. Verification design pending.
- Normally one active device. Notify on conflicting versions and retain both until choice, then discard loser.
- PD-06/FD-01: supplied CA formats govern. allGST_modified.xlsx (Entry, SellerData): Sr., Seller Name, GST Number, Date, Invoice No, CGST, SGST, Taxable, Disc., Amount, Per %. July/August/September 2026 PDFs omit Disc. and preserve remaining order. Each sample is one landscape US Letter page (792 × 612 pt). Actual monthly totals are retained only in the private source documents. Per % is per component. Components rounded to two decimals; invoice Amount rounded to rupees after discount. Preserve paise internally. Workbook lookahead covers two continuation rows; test longer invoices independently. PDF totals have not been reconciled to workbook transactions.

Session 02 owner reply “All A approved” confirms exactly these six choices:
| ID | Approved choice |
|---|---|
| OWN-01 | Codex owns Web, backend, shared contracts, security and integration. Antigravity owns native Android. ChatGPT provides PM and owner guidance. |
| SD-05 | Single shop at launch; authenticated shop membership for every synced record and private photo. |
| PD-07/TD-03 | Permanent internal product ID; immediate offline PRD-XXXX. First synchronized claimant keeps number; renumber other product and notify. Bill links retain internal ID. |
| PD-04 | Net Rate or post-discount Final Amount; no separate line-discount field. Retain bill-level rupee discount. |
| MATH-01 | Group same-rate lines before rounding each component per slab. Preserve inclusive Final Amount; taxable absorbs residual paisa. |
| SYNC-01 | Staff may view conflicts; only Owner chooses surviving version. |

## Session 06 owner decisions recorded 2026-11-27

PD-02 Owner edits the shop profile in settings. PD-08 preload sellers; Owner can edit or soft-delete ordinary sellers while preserving historical references. TD-04 use Zustand on Web. ENV-01 test native Android on physical hardware via USB debugging. PLAN-01 approves scheduling and dependency corrections. GIT-01 approves safe local commits and worktree synchronization. Scope excludes unrelated policy changes and developer releases.

F-02 Technical Architecture §5 canonical entities supersede incompatible legacy ticket database sketches; versioned C-base mapping requires review. F-05 SYNC-01 supersedes timestamp-based silent conflict resolution (Technical Architecture line 191). F-10 PD-07/TD-03 separates immutable internal identity from reconciled PRD display code and optional SKU/barcode. F-11 Security lines 54, 90 and 113 permit active Owner/Staff inline Seller creation, reserve edits and soft-delete for Owner, and preserve bill snapshots.

PRIVACY-01: Owner authorized targeted removal of real financial figures from outgoing history with verified private recovery. GITHUB-01: approved reviewed sanitized milestones for the private AbhishekFromSMS/MyProject repository only.
