# SESSION_<date>_<seat>-<arc>-<unit>.md — the SEAT FILE: one file per seat per lifetime unit; control plane (HEAD · OUTBOX · CURSORS) + record plane (LOG) in ONE home (fields: `.claude/rules/seat-files.md` · grammar + ring matrix: protocol §5 · caps: protocol §16)
**seat:** manager | phase-lead | solo | gate-lead | engineer · **arc:** `<slug>` · **unit:** p<N> | g<N> · **owner:** `<roster name | agent id>` · **ids:** `p<N>.M-n` | `p<N>.T-n` | `p<N>.S-n` | `g<N>.L-n` | `g<N>.E-n` · **STATUS:** IN PROGRESS | SAVED <date> · **NEXT-ID:** <n> · **SWEPT-THROUGH:** ⟦id⟧
**READ-ME-FIRST:** HEAD and DISTILLATE are REBUILT in place (one copy each — a second NOW/STATE block is a defect) · OUTBOX and LOG are APPEND-ONLY · CURSORS replaced · a resume reads HEAD → DISTILLATE → every `⟦C-n⟧` → the LOG units HEAD names, through the INDEX; never the body wholesale.
Location: `records/planning/sessions/` (the registry auto-records `SESSION_*` there); the arc's other files sit in `records/audits/<arc>/` (`GATE_g<N>`, `BRIEF_g<N>`, `ESTABLISHED`) and `records/plans/` (`CODEPLAN_g<N>`, `OVERVIEW`).

## HEAD (ONE SCREEN, HARD CAP ~25 lines; REPLACED in place, never prepended or stacked)
<!-- rebuilt in place -->
- NOW: <one line> · NEXT: <the next PHYSICAL act, one line> · BLOCKED ON: <id | none> · as of <date time>
- STEP (solo): <START | INTENT | PLAN | GATE g<N> | PHASE CLOSE | ARC CLOSE | MINI CLOSE> <n>/<N> — the numbered step of `/team-kit:solo-arc` you are on, replaced at every step; a step that does not apply is written "n/a — <why>"
- LAST COMMIT: `<repo>@<sha>` (by command) · LAST-READ-HEAD | LAST-AUDITED-HEAD: `<repo>@<sha>`
- WATCHER (supervisors): armed(<s> s) | n/a · IN-FLIGHT SUB-AGENTS: none | `<WRITE_TO>` + expected return
- RE-READ / LIVENESS: <dated one-liners naming each target re-read after a resume or re-raise>
- RESUME (manager · PL · solo): STATE · READS for NEXT (DERIVED: enumerate the pending acts, list every artifact each opens — the union) · HEADs/DIRTY by command · SKILLS TO RE-INVOKE (role skill first) · WATCHPOINTS as pointers into the LOG
- CONTINUATION (gate-lead · engineer, written at gate end): what a FRESH or a CONTINUING successor opens first (`GATE_g<N>` HEAD · TAUGHT · open `FT-n`) · own context reading: <measured tokens> of <window> — or "no measured reading"
- SETTLED / DO-NOT-REOPEN: <one line each → ⟦C-n⟧ | ⟦R-n⟧>

## DISTILLATE (manager · PL · solo only; REBUILT in place; size liberal; the DISTILL PASS folds the LOG units since `SWEPT-THROUGH` — `/team-kit:save-session`; copied forward VERBATIM into the next unit's file)
<!-- line shape: <one conclusion> · <why, one clause> · → ⟦id⟧[, ⟦id⟧…] [· ⟂ replaced ⟦id⟧ <date>] -->
- MODEL: … · DECISIONS: … · NUMBERS (each with its read time): … · OPEN (each with a leaning): … · TRAPS: … · VOCABULARY: …

## CONTEXT (written once; amended in place with `⟂ amended <date>`)
<one paragraph: what this unit is for and why, the client's words by pointer>

## OUTBOX (append-only; newest row at the BOTTOM = the HEAD row; ids monotonic from NEXT-ID; a BACKFILL is appended at the bottom carrying its true id + `BACKFILLED <date>` — never inserted at id position; readers advance by max(id))
`<id> · <date> · → <seat> · <TYPE> · <one line> · <artifact#anchor> · @<repo> <sha>`
<!-- the whole row ≤ 300 chars (protocol §16); the substance lives in the artifact the pointer names; ONE exemption: a RULING row carries the client's VERBATIM words and may run over; TYPES = the closed set of protocol §5; the row is ON DISK before its ring, and the ring goes in the NEXT tool block; a row line BEGINS with its id (optionally back-ticked) — never a leading `- `: `records_linter` and the row-before-ring lookup match only that; ids ASCEND down the file (a lower id below a higher one without `BACKFILLED <date>` is a linter finding) -->

## CURSORS (one per live source; advance ONLY by reading cursor→head; set at the RAISE, never at the first drain)
| source file | last read id | at <date time> |
|---|---|---|

## INDEX (rebuilt at every LOG append): `⟦id⟧ · <date> · <title> · <status>` …

## LOG (append-only bounded units; a unit = fact · evidence · law — no rhetoric, no restatement of another unit (point to it), at most one ⭐; a correction is a new dated line pointing back)
### ⟦<kind>-<n>⟧ <title> — <date>
…
⟦/<kind>-<n>⟧
<!-- kinds: F findings · D decisions (with rejected alternatives) · R rulings (→ the OUTBOX RULING row) · C the client's words VERBATIM, never altered, each with its RULING id · g<N> gate block (PL/solo, one per gate: contract pointer · objections/amendments · divergence list · DONEs + commits · verdicts + findings · close-read note · cost) · X-T-k execution block (engineer: ✔hash · RED/GREEN/mutation evidence → ⟦T-n⟧ · suite · deviations) · T test run (what ran · locus · HEAD · result · evidence path · DEPTH: located | resolved | followed-to-producer | measured + the instrument) · Q open question (CLOSED in place with the closing id; leaning while open) · A superseded text VERBATIM (what replaced it · why) -->

## RECONCILE LAW (every sync rung)
known-wrong fixed in place with `⟂ corrected <date>` · superseded content marked as a REGION (`⟂ opener … ⟂ closer`) naming what survives · quotes never altered · OUTBOX rows never edited (a correction is a new row) · a changed count ⇒ sweep for the assertion everywhere it appears · evidence cited from a scratchpad/tmp is flagged for graduation to `records/`.
