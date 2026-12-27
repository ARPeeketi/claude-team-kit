---
paths:
  - "**/.dev/**"
---
# `.dev/` — a repo's design engine (ARCHITECTURE · INVARIANTS · SEAMS; one home: the PL's docs gate + the manager's / the solo's 4-part docs check)
- [dd-1] Every file carries `current as of <commit>` and that stamp is advanced IN THE SAME COMMIT as the change it describes; a stale stamp is a finding at the arc's DOCS-TRUE check. **A git-IGNORED `.dev/` cannot carry a commit stamp — its currency record is RULED per repo in that repo's rules file: either dated amendments citing ANCESTOR shas, or a `docs-gate: <date> @ <repo sha>` stamp line written at each docs gate; DOCS-TRUE checks whichever the rules file names**.
- [dd-2] `INVARIANTS.md` rows are NUMBERED and each names the anti-pattern attempted, the gate test, and dated amendments — a contract cites invariants by number (uncited = unread).
- [dd-3] `SEAMS.md` rows carry producer `file:line` · consumer `file:line` · what crosses · the pinning test **or `NONE`** — the `NONE` rows are the honest debt list, never omitted.
- [dd-4] PURPOSE rows (what a mechanism is FOR, when it binds, which population) are written from the spec's rows + rulings and verified by the MANAGER (purpose is not a code fact); a wrong purpose row is worse than a missing one.
- [dd-5] Written at the phase's docs gate from the gates' `docs-impact:` lines; a TRACKED `.dev/` is committed on the arc branch, a git-excluded one is written in the MAIN checkout only and its currency is recorded as ruled above.
- [dd-6] `.dev/rules/<topic>.md` = the REFERENCE tier of the session rules (never auto-loaded; sections `## §<name>`; cited by the ABSOLUTE main-checkout path — a worktree has no `.dev/`); its CORE + NARROW tiers live in `.claude/rules/`; its law: `.claude/rules/rules-files.md`.
