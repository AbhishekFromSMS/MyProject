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
