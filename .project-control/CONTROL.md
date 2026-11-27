# Task controls
## Checkpoint template
Use one .project-control/checkpoints/<task>.md per released task. Codex maintains control files; Android writer supplies checkpoint text and keeps a local WIP copy. Never rely solely on chat.
- Ticket/subtask, timestamp, writer and status; allowed paths, worktree, branch, base SHA, current HEAD SHA.
- Changed commits and staged, unstaged, untracked files; durable WIP location/revision and any excluded private files.
- Contract and fixture versions/SHAs (unknown or draft if applicable); dependency and acceptance IDs.
- Completed criteria with evidence; incomplete criteria; actual test commands, results and tested revision/dirty state (or not run).
- Issues, blockers, assumptions; exact next command/action and expected observation.
- On transfer: stopped writer evidence, owner authorization, receiving writer, effective time and acknowledged paths.

## Preserve and resume
Inspect git worktree list, git branch --show-current, git rev-parse HEAD, git status --short --untracked-files=all, git diff and git diff --cached scoped to the assignment. Compare base..HEAD, checkpoint and integration branch for existing work and criteria already satisfied. Untracked files require separate inspection. Stop on unexpected ownership or diverging evidence.
Before pausing, retain worktree and branch. Prefer a local WIP commit on the assigned branch after reviewing exact paths and index for unrelated or sensitive files. If committing is unsuitable, keep the original tree and a private local backup of staged/unstaged binary diffs and untracked task files; record location and verify readability. Keep credentials and private invoices out of Git and shared handovers. Never clean/reset a dirty tree to resume.
After an abrupt stop preserve the observed state first. Reconstruct missing checkpoint details from Git and files, mark unknowns, rerun relevant checks, then resume only missing criteria. Do not claim a pass from a WIP commit.

## Exclusive transfer
PM requests suspension and obtains stop acknowledgement or owner verification that the old process/session and outstanding writes have stopped. If uncertain, hold the task read-only. Preserve WIP as above. Compare actual branch, diffs, fixtures, checkpoint and overlapping path assignments (including parent directories). Owner explicitly authorizes temporary role/path exception and return conditions. Codex updates MASTER and checkpoint as control custodian before recipient writes; if Codex is unavailable the owner acts as sole control custodian after suspending Codex. Record the custodian as well. Recipient acknowledges and verifies the same tree/revision before writing. On return repeat the entire transfer in reverse. A recovered agent reads MASTER before any write.

## Change request template
Use .project-control/changes/<CR-ID>.md when a real request exists.
- ID/date, requester, requirement and reason, add/remove/modify; original ticket, criterion and decision/source.
- Affected features, exact paths, platforms; schema/API/contract, security/permissions, offline records/photos and compatibility impact.
- Dependencies, risks, proposed agents and exclusive scopes, required owner decisions; status and dated approval evidence.
- Old and proposed acceptance criteria; regression fixtures/tests per platform and integration.
- Migration order, backup and restore verification, rollback trigger and data recovery; record justified N/A where appropriate.
- Contract/fixture versions, integration order, flag default/removal if needed, last-green SHA and evidence.

PM logs request as proposed, obtains impact analysis from relevant roles and owner approval for additions, removals, changed acceptance, permissions, data handling or ownership. Hold affected work pending approval; unrelated released paths can continue. Append dated supersession links in DECISIONS.md and trace old/new criteria through ticket and CR. Retain historical wording. Codex publishes approved shared baseline first. Version schema and fixtures together: major for incompatible changes, minor for backward-compatible additions, patch for compatible corrections; verify old clients/archives. Use a default-off flag for independently staged behavior when needed, with activation and removal criteria. Integrate compatible migrations/readers before writers, then Web and Android slices, parity and integration checks. Record last-green SHA, contract/fixtures and passing commands only after checks succeed. On regression suspend promotion, reproduce against failing and green revisions in isolation, disable the flag or revert scoped commits; restore backed-up data only with owner authorization and validated compatibility. Without green evidence record unknown and establish a tested baseline.

## Copyable session prompts
- Start developer: Read START_HERE and my released assignment. Verify scope, base, contracts and criteria. Work only on assigned paths, record observed tests and checkpoint.
- Resume interruption: Read MASTER and task checkpoint. Preserve dirty files, compare commits and both diffs, verify ownership and continue from the first unmet criterion.
- Context reset: Checkpoint this task now with evidence and exact next action. In the fresh session read START_HERE and that checkpoint, verify HEAD and dirty state, then resume.
- Transfer: Suspend the old writer, verify WIP and request explicit ownership transfer under CONTROL. Wait for recorded exclusive paths before resuming. Apply the same steps on return.
- Submit change: Record my requested change using the CR template, trace prior criteria, assess both platforms and obtain required approvals before implementation.
- Recover PM: Use the universal prompt in PM_HANDOVER.md.
- Investigate regression: Check assignment, failing revision and verified last-green evidence. Reproduce using matching fixtures, isolate affected changes, record actual results and propose a data-safe rollback.

## Hypothetical walkthroughs (planning checks only)
| Scenario | Evidence and gate | Permitted next action |
|---|---|---|
| Codex stops mid offline bill save | Inspect bill ticket, branch, staged transaction edits and any untracked fixture. Restart/history criteria without test evidence stay open. | Preserve WIP, verify writer and rerun scoped checks before finishing missing behavior. |
| Antigravity takes over that Web slice | If Codex might resume, block writes. Owner verifies suspension, preserves tree, records temporary Web paths and checkpoint as custodian. | Antigravity verifies tree and accepts only listed paths. Android or shared changes need their own release. Reverse transfer before Codex returns. |
| Owner changes bill input on both clients | Draft CR against PD-04 and ticket criteria. Assess historical bills, shared math, forms and export regressions. | After explicit acceptance and migration approval, publish shared fixtures then release separate platform paths and verify parity. |
| PM loses conversation | Read START_HERE, MASTER, NEXT_ACTION and linked evidence. A reported save without a revision/test stays unverified. | Recover authoritative assignment or hold if unclear; give owner the recorded next prompt without issuing duplicate work. |

## Session 04 local workstation
The original checkout is the trusted PM/control and integration console. Open these exact folders:
- Control and integration (main, codex/integration): D:\Main Project\MyProject
- Codex (codex/workspace): C:\Users\Abhishek\.codex\worktrees\shop-codex\MyProject
- Antigravity (antigravity/android, parked): C:\Users\Abhishek\.codex\worktrees\shop-android\MyProject

ownership.json is the authoritative path map. Trailing slash means a subtree, otherwise an exact file. Unlisted root configs require an explicit Codex custody entry before use. Web/backend lockfiles belong in their respective subtrees. Android owns native Gradle, wrapper, dependency locks, Room, UI and tests under android/. Code owners request shared fixtures, contracts, security, CI or root changes from Codex. Specs retain owner approval gates. No current ticket releases.

After owner release, verify a clean parked tree and run git switch -c <agent>/<ticket> <approved-integration-SHA> there. Record one releases object with owner, branch, absolute worktree, full base SHA, status "active" and paths limited to the released ticket. Register it in the trusted primary checkout and MASTER/checkpoint before edits. New releases cannot overlap reserved or suspended paths. For a transfer follow Exclusive transfer above, mark suspended, split broad custody into disjoint entries if needed, reassign only the approved scopes, replace the old release and record its history in the checkpoint. Restore custody and releases on return. Never infer a release from a branch name.

Per checkout keep .env and .local/ private. Proposed Web/API localhost ports 5173/3001 for Codex, Android mock 3002 and emulator 10.0.2.2:3002. Use separate synthetic seed copies and disposable databases in .local/data; use a dedicated emulator/profile and Room sandbox for Android. Keep build/dist and node_modules local to each checkout. Set GRADLE_USER_HOME to the Android checkout's .local/gradle before Gradle use. Keep credentials in an OS vault or ignored local environment, never in fixtures/checkpoints. No ports, credentials, databases or toolchains provisioned.

From the primary checkout run python .project-control/check_ownership.py "<ticket-worktree>" before checkpoint and again immediately before integration. Require exit 0, a clean ticket checkout for submission, and a matching reviewed HEAD. Stage only explicit ticket files, inspect git diff --cached, then commit. The shared local pre-commit hook calls the primary copy for development checkouts. Primary main and integration are trusted manual custody paths. Local setup command: git config --local core.hooksPath "D:/Main Project/MyProject/.project-control/hooks". Reconfigure if primary moves. Local hooks, Python and policy are not OS permissions. A writer can bypass with --no-verify, another Git config, plumbing or edits to the trusted checkout. Ignored/untracked secrets, intermediate edits later undone, other repositories and external writes are outside the check. Inspect commit history and staged contents for secrets, forced additions and policy tampering.

Integrate from a clean original checkout on codex/integration. Check git log <ticket-base>..<ticket-head>, inspect git diff <ticket-base> <ticket-head>, rerun the trusted validator and require git merge-base --is-ancestor <ticket-base> HEAD. Verify pinned contract/fixture SHAs, acceptance and relevant tests. Merge only the exact reviewed SHA with git merge --no-ff --no-commit <ticket-head>. Review the combined index and rerun affected tests before committing. On conflict stop, preserve diagnostics and consult both custodians. Abort an uncommitted merge only from a verified previously clean tree after preserving any manual resolutions. Revalidate any revised ticket HEAD. Promote via reviewed fast-forward when main is an ancestor. Record tested integration SHA and commands in MASTER only after green. Follow regression/rollback and controlled failover above.

### Executed verification, Session 04
- git status --short --branch, git branch -avv, git worktree list, git log -5 --oneline, git ls-files and git config --show-origin --name-only --list: initial main and local origin/main at 72d5c8e; only README and .gitattributes tracked, no staged/tracked edits, one checkout. User identity configured, Windows ignorecase/autocrlf configured, only sample hooks present.
- git add -- .gitignore .project-control '*.md' then local commit d7fbd3f captured five root specs and ten original controls. git check-ignore -- 07-_JULY_2026_GST.pdf 08-_AUGUST_2026_GST.pdf 09-_SEPTEMBER_2026_GST.pdf allGST_modified.xlsx returned all four. Originals remain in primary only.
- Created two managed worktrees from d7fbd3f; git switch -c codex/workspace and git switch -c antigravity/android in the named worktrees succeeded. git branch codex/integration succeeded. The Session 04 controls commit is the intended common development base.
- python .project-control/test_ownership.py: 11/11 expected results. Allowed Android addition returned 0. Staged, unstaged, untracked, deleted, renamed-out and committed shared changes returned 1 naming the contracts path. Case-insensitive parent/child overlap, suspended, inactive and outside-custody assignments returned 1 with the expected policy reason.
- git hook run pre-commit in primary returned 0; same command in each parked agent worktree returned 1 naming the branch as unreleased. No application tests or agent activation.

## Private GitHub synchronization
After validated milestones, commit updated project memory and checkpoints. Verify authenticated private repository identity, fetch current refs, check ancestry and audit all outgoing commits, including deleted files and copied sensitive text. Push explicit reviewed main and codex/integration refs without force, tags or recovery refs. Developer branches require scope and privacy validation. Verify remote SHAs and remotely read the checkpoint and contract artifacts before reporting publication. Local ownership and release gates remain authoritative. Codex maintains controls; the Project Manager uses published evidence only.
