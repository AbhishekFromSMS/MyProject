# Parallel delivery proposal
One writer per path. Codex: web/, backend/, contracts/, integration/, root config and .project-control/. Antigravity: android/ including Gradle, Room, camera and Android tests. Lockfiles stay with platform writer. ChatGPT coordinates owner decisions. Path names proposed.
Feature_Ticket_List.md and amendments remain binding for all acceptance criteria, priorities and dependencies. PROJECT_ANALYSIS indexes the originals. Platform splits enable independent execution; keep parent integration gates.
| Parents | Codex tasks | Antigravity tasks |
|---|---|---|
| 001–004,024 | Shared IDs/seeds/roles; Web shell, Dexie, settings and PIN | Native Overview/navigation, Room seeds, settings and PIN lifecycle |
| 005–009 | Publish math/pack fixtures; Web forms, photo, transactional save/history | Kotlin fixture runner, native forms, camera, transactional save/history |
| 010–014,026 | Web viewer, history, search and catalogs | Zoom, history, search, catalogs and Android Overview refresh |
| 015–016 | Canonical report cases, Web preview/export | Native offline preview/export against same cases |
| 017–019,027 | Archive contract, Web restore, settings, units, classifications | Room restore, native settings, units, classifications |
| 020–022 | Backend, Web adapter, Web tests, two-device replay | APK, fake then live transport, background retries, Android parity tests |
| 023 | Optional lookup contract and applicable Web criteria | Optional native scanner when prioritized |
Carry pack amendments on 005/008, aliases on 008/012/013 and classification through creation, backup and sync. Preserve distinct Web landing and Android Overview.
Smallest vertical slice: offline unlock → seeded seller → one product, quantity and GST rate → save → restart → reopen history. Verify same totals and one price event. Full ticket 009 still requires all upstream acceptance including photo.
Sequence: review shared baseline and fixtures → record common commit → work in separate ticket branches/worktrees simultaneously against local adapters → compare outputs → extend catalogs, reports and backup. Provider evaluation can overlap local clients. Provider decision and authentication proof gate live sync. Launch needs shared fixtures, original ticket acceptance and two-device tests including interrupted upload, conflicting delete and restore.
Future first prompts; inactive until owner release and approved base:
- Codex: “From the recorded common base implement the assigned Web offline bill slice in web/ using the approved contracts. Verify restart, paise totals and price history. Report branch/head, tests, open parent criteria and next command.”
- Antigravity: “From that common base implement the native offline bill slice in android/ using Compose, Room and fake transport. Run the same fixtures, verify restart and report branch/head, tests, open parent criteria and next command. Route shared changes to Codex.”
