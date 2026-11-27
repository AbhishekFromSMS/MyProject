# Session 05 proposed schedule

## Reading one task

Look up its row in TASKS.json, then its parent. The lane supplies proposed developer and maximum write subtree. Read the named ticket objective, description and acceptance lines at the pinned revision plus its PRD feature. Apply DECISIONS.md supersessions, Frontend design/interaction sections, Technical Architecture §5 and Security §§2–6 as applicable. Preserve source priorities including TBD barcode and unspecified 027 priority. There is no original ticket 025. C/B/I rows deliver the artifact or proof described in test. W/A rows deliver the parent's workflow and automated or observed checks on their platform. Browser-specific criteria are literal for Web; native equivalents use Compose, Room and Android lifecycle. A020 builds and exercises the installable candidate; I-apk owns final TKT-020 acceptance.

## Proposed execution batches

Each row is an earliest dependency wave, not a barrier. Pick one eligible task per developer, favoring the next offline or launch milestone. W/A means separate Web and Android tasks with the same suffix. C/B/I share the Codex writer. Apply each task's gate at its affected scope. Optional choices can be explicitly deferred by the owner. Review and pin only the contracts needed for the next tasks.

C-base precedes platform bootstrap. Schedule C-math next on Codex while Android bootstrap runs under separate release. Local 021 uses each client's storage, save and role checks plus approved C-wire. Live 021 follows local proof and B-live. I-sync verifies live parity. I-apk retains physical-device acceptance. I-launch requires search, reciprocal archive restore and all launch workflow evidence. Optional barcode retains its original priority.

Smallest offline demonstration on each platform: unlock as Staff, choose one seeded seller, enter one product/quantity/GST rate, save, kill/restart, reopen history and verify identical paise and one price event. Use 001–009, 024 and 011 as the implementation path; 010 is an original history dependency. Photo-free demonstration leaves full 007/009 acceptance open. Fake transport and synthetic data suffice locally. Physical APK parity and actual authenticated private-photo delivery are separate integration milestones.

Longest launch dependency chain (13 equal-weight tasks): C-base -> A001 -> A002 -> A003 -> A004 -> A006 -> A009 -> A015 -> A016 -> A020 -> A026 -> I-apk -> I-launch. Owner wait and writer queues are unestimated.

## Readiness, evidence and recovery

Dependencies describe implementation handoffs. Within a platform, an Integrated upstream artifact with passing scoped tests on the approved base is consumable. Keep parent acceptance open until all applicable criteria, original upstream parents and cross-platform checks have evidence. Resolve the 020/026 reciprocal wording with candidate then final parity. Similarly test 004's final PIN routing after 024, 012's detail destinations after 013/014, 018's slab picker after 008 and alias/classification transport after 017/021/027. Record outstanding cross-task checks against their original criteria.

Both developers read the same immutable contract and synthetic fixture revision from contracts/. Pin SHA in each checkpoint and run the platform fixture runner; Android requests changes through Codex. Compare outputs before promotion. Use CONTRACT_PLAN sections Data and identity, Arithmetic, Permissions, Synchronization, Offline backup and Shared synthetic fixtures according to the task. Draft examples require review. Keep real invoices out of developer trees. Any shared behavior change follows CONTROL change management.

| From | To | Required evidence |
|---|---|---|
| Pending or Blocked | Ready | Dependencies consumable, affected decisions resolved or explicitly deferred, scoped fixtures approved, proposed exclusive paths and clean base checked. Ready conveys eligibility only. |
| Pending or Ready | Blocked | Record failing gate, responsible decision maker and resumption condition. |
| Ready | Active | Explicit owner release, matching ownership entry, exact paths, branch/base, worktree and checkpoint per CONTROL. |
| Active | Review | Reviewed diff, clean submitted SHA, passing scoped tests, criterion evidence and trusted validator result. |
| Review | Active | Record requested fixes and confirm exclusive release before editing. |
| Review | Integrated | Codex validates and merges reviewed SHA in isolation; record combined tests and resulting SHA. |
| Integrated | Verified | Independently inspect or rerun criteria on tested integration revision, including outstanding parity/device evidence. |
| Active or Review | Suspended | Stop acknowledgement, preserved WIP and checkpoint; reserve scope under CONTROL. |
| Suspended | Ready or Blocked | Reconcile branch, staged/unstaged/untracked changes, custody and release before resumption. |
| Integrated or Verified | Blocked | Record regression and failing evidence; preserve last green, follow CONTROL before a new release. |

In TASKS.json absent tracking fields inherit trackingDefaults. Override them on the task as evidence arrives. For Pending, unresolved requires are the immediate blockers; gate describes additional decisions/evidence. For the two Blocked roots the gate is explicit. Checkpoint links carry actual ownership/release and recovery details. MASTER and ownership.json retain authority. AI completion claims are reported only.

Future prompt for either writer: “Read START_HERE and TASKS.json row <ID> plus parent criteria. Verify my owner release, allowed paths, approved base and fixture SHA. Deliver the row's objective and run its test plus each applicable criterion. Return branch/base/head, changed paths, commands/results, tested revision, criterion-to-evidence links, open blockers and next command. Preserve WIP per CONTROL.” Substitute one eligible ID and actual release details at release time.

## PM snapshot and validation, 2026-11-27

Session 05 planning complete. Implementation 0/60 verified, 0 ready, 58 pending, 2 blocked roots, no releases. Proposed first developer is Codex on C-base after review; Android's first proposed task is A001. Next owner action is in NEXT_ACTION.md.

Verified from main: three registered worktrees and all four local branch tips at df602cf4d8ded88132c68c745a8595af354d6a35. All local history searched for existing registry/schedule; neither was present. Direct inspection of parked checkout contents was denied in this session. Recheck their dirty state before release. Trusted ownership validator and hook path present; synthetic validator suite passed 11/11. No application tests run.

Parsed 26 detailed ticket headings, 75 distinct acceptance source lines including pack and alias addenda. Validated every parent's source-line union, all 60 unique task IDs, dependency targets, acyclic topological order, custody paths and cross-writer disjointness. Status/evidence defaults and empty authoritative releases agree with parked planning state. These checks validate the schedule structure; product acceptance still needs implementation evidence.

## Session 07 review disposition

| Finding | Status and evidence | Responsible task and remaining gate |
|---|---|---|
| F-01 | Blocked. All four tips df602cf4d8ded88132c68c745a8595af354d6a35. No staged paths. Only control changes in main. Both parked status commands denied; git add denied creating .git/index.lock. | PM inspect, commit, fast-forward and verify clean checkouts. Paths in NEXT_ACTION. |
| F-02 | Reconciled in DECISIONS against Technical Architecture §5. | C-base mapping, W002/A002 parity. |
| F-03 | Open. PD-06 identifies XLSX Disc. vs PDF omission, rupee presentation and limited continuation evidence. | C-report and 015/016 reconcile rounding, discount placement, long continuations and totals before freeze. |
| F-04 | Partially resolved by PD-04/MATH-01. | C-math and 005/009 require owner review of discount ordering, mixed rounding, residual allocation and ties. |
| F-05 | Reconciled by SYNC-01. | C-wire/021 test retention of both versions and Owner selection. |
| F-06 | Corrected local/live and Web dependencies in TASKS. | Local fake transport, B-live provider proof and I-sync parity. |
| F-07 | USB target approved; environment unverified. | A001/A020 verify SDK, JDK/Gradle/AGP compatibility, wrapper, adb authorization and physical install. |
| F-08 | Open under SD-04. | C-archive and 017 measure peak memory with large media, verify atomic rollback and obtain encryption/recovery decision. |
| F-09 | Corrected platform gates in TASKS. | A016 prove native exporters; I-launch verify search and reciprocal restore. |
| F-10 | Reconciled by PD-07/TD-03. | C-base, 005/023 test display collision and historical links. |
| F-11 | Reconciled against Security lines 54/90/113. | C-base, 006/014/024 test commit-time role checks and historical snapshots. |

Session 07 working-copy schedule: 63 unique tasks, 26 original parents, 61 pending and 2 blocked. Python graphlib topological sort, dependency existence, exact per-parent criterion unions, lane custody and empty-release checks passed. Existing permitted transitions above retained. python .project-control/test_ownership.py passed 11/11 synthetic cases. No ticket checkout or application SHA validated.
