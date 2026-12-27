# <date>-<arc>-SPEC.md — the arc's design document AND its requirement ledger (ONE file per arc; owner: MANAGER or solo; the LEDGER folded in, closed phases archived; fields: `/team-kit:manager` §5 · §7.1 · `/team-kit:solo-arc` §4 steps 5–7 + `.claude/rules/spec.md`)
<!-- TOP BLOCK — rebuilt in place; every status field carries its SCOPE in its name -->
**ARC:** `<slug>` (canonical; fixed here) · **SPEC-STATUS:** DRAFT | FROZEN <date> on RULING <id> | CLOSED · **PHASE-STATUS:** p<N> BUILDING | p<N> CLOSED <date> · **tier:** FOUR-SEAT | SOLO (the three predicates: ≥ 3 phases · more than one repo's design · domain decisions needing a cold intent reader — any one ⇒ four seats) · **branch:** `<repo>@<arc-branch>` per repo
**PRE-FREEZE CHECKLIST (all ticked before SPEC-STATUS may read FROZEN):** [ ] intake run for every want in this phase · [ ] premise audit passed (`/team-kit:audit-intent` A; prep-sourced premises re-verified at source) · [ ] self-review (placeholders · consistency · scope · ambiguity) · [ ] `§PHASE<N>` written, ≤ one screen · [ ] context set named · [ ] `§PROOFS` written · [ ] every RULED clause quotes the client words that carry it (a clause with no quote is the seat's proposal — ASKED before the freeze) · [ ] the client's quotable go recorded as RULING `<id>`
**AMENDMENT LOG:** `#n · <date> · RULING/finding <id> · one line · → ⟦A-n⟧`
**POINTERS:** seat file `records/planning/sessions/SESSION_<date>_<manager|solo>-<arc>-p<N>.md` · overview `records/plans/OVERVIEW_<arc>-p<N>.md` (multi-phase arcs only; a one-phase arc lists its gates in `§GATES` below) · archive `<this file>_ARCHIVE.md` (closed `§PHASE<N>` sections + their SUPERSEDED entries, moved VERBATIM at phase close in the same commit; a one-line pointer stays here per closed phase)

## LEDGER (STATUS ONLY, keyed by row id; the STATUS line is a CACHE rebuilt from the rows, never typed; a ledger is a cache of the RECORD — an empty cell is a finding about the record until the code is opened)
**LEDGER-STATUS:** rows <n> · dispositioned <n> · built <n> · verdict <n> · accepted <n> · open ⛔ <ids> · as of `records@<sha>` <date>
| spec id | phase | disposition (PLANNED(g<N>) · INFEASIBLE · PRE-WORK · COSTS · DISRUPTS · ALREADY-MET@<sha> · RESOLVED-BY-RULING <id> · RE-PRICING per RULING <id> · DEFERRED-BY-BUILD-ORDER) | built (`<sha>` + task id; no commit ⇒ WHY in-cell) | verdict (`GATE_g<N>#R-m` / `AUDIT_p<N>_phase#…`) | accepted (walk block id) |
|---|---|---|---|---|---|
ACCEPTANCE DISCIPLINE per row, in order: (0) name the consumer of any per-tick computation · (1) is the property true? · (2) could it be true with the group's PURPOSE (§1c) defeated? · dispositions transcribed from the overview / §GATES AND cross-checked against the rows that produced them (a disagreement is a FINDING) · `accepted` is discharged only by a WALK block naming the id.

## §0 WHAT IT IS FOR
<the machine's purpose; a purpose per mechanism it touches; the client's arc-purpose VERBATIM>

## §1 THE INVARIANT
<ordered clauses; why the order binds>

## §1a THE DESIGN
<declarations every §2 row is a consequence of>

## §1b GOVERNING CONSTRAINT
<what may not change without the client's quotable approval; enforcement: rows marked NEEDS APPROVAL · parity = default acceptance evidence · unexplainable performance = a FINDING>

## §1c PURPOSE PER GROUP
<one sentence per §2 group — every row is accepted against THIS, not its wording>

## CONTEXT & INTENT (five classes; FACTS only; each line names the wrong move its absence would cause)
- WORLD-AS-IT-IS: …
- BIGGER PICTURE: …
- REJECTED-WITH-WHY: …
- OUT-OF-SCOPE-WITH-WHY: …
- MECHANISMS-IN-SCOPE: `<mechanism> at <file:line> · FOR: … · BINDS under: … · population: … · owner: … · pinned by: <test|NONE> · ORACLE: <what can say NO locally; the production line that proves it>`

## §2 REQUIREMENTS (grouped; phase-tagged)
| id | phase | property (client's language) | source anchor | EVIDENCE-or-INTENT: (a) production line/artifact · (b) `NEW — instrument at build: <…>` · (c) client VERBATIM | NEEDS APPROVAL? |
|---|---|---|---|---|---|

## §2b THE TARGET
<measured numbers; what stays unbounded if later phases do not land>

## §3 PHASES = BUILD ORDER
| phase | rows | ordering constraint + reason | close = checkpoint (shippable only if the client rules) |
|---|---|---|---|

## §4 NEXT-PHASE BASKET
<wants under discussion; never direction until the client's go AND the current phase's close>

## §PROOFS — THE PROOF OBLIGATIONS (written AT FREEZE; each proof names its instrument + owner)
| proof | instrument | owner |
|---|---|---|
| ⑴ every row holds | the walk (`/team-kit:manager` §7b · `/team-kit:solo-arc` §9a step 7, §9b step 4) against `§LEDGER` above, recorded in `§WALKS` | manager / solo (client may join) |
| ⑵ nothing pre-arc broke | `PRESERVATION_LEDGER.md` (blinded inventory at the merge-base · MISSING proven empty) | PL builds · manager walks row by row (solo: both, as separate acts) |
| ⑶ no errors introduced | per-commit greenness walk READ from the gates' recorded runs vs declared red windows · SOURCED baselines · the recorded run at the final head (cited, not repeated) | PL / solo |
| ⑷ no domain behaviour changed except approved | closed list + rulings · goldens proven frozen from git | PL / solo |
| ⑸ the arc made it BETTER | the necessity case (NO allowed; named traps; debit column) | PL writes · manager judges (solo: written, then judged from disk as a separate act) |
| exhibits | `CATCH_PROVENANCE.md` · `PRESERVATION_LEDGER.md` | PL / solo |

## §GATES (ONE-PHASE arcs only — the gate plan, the solo's or the PL's, lives here instead of an OVERVIEW file; shape = the per-gate PRE/POST block of `templates/OVERVIEW_PLAN.md`, one `⟦g<N>⟧` block per gate + the GATE SCHEDULE line; multi-phase arcs leave this section as a pointer to the overview)
**GATE SCHEDULE:** `g1 → g2 ‖ g3 → …` · **EXECUTING-GATE:** g<n>/<N> · **HEAD at plan:** `<repo>@<sha>` · **SURVEY READ:** <files · `.dev/` docs · ESTABLISHED rows opened for this plan>
### ⟦g<N>⟧ … (PRE-GATE · POST-GATE per the overview template)

## §PHASE<N> ORIENTATION (one section per phase; ≤ ONE SCREEN — B/D/F/H are pointers by law, rows carry the substance; Tier A for the PL and both seats; at phase close the section moves VERBATIM to the ARCHIVE sibling and a one-line `CLOSED → <verdict pointer>` stays here)
- **A BIG PICTURE:** <one sentence: why this phase exists>
- **B WHY (pointers):** <primary artifacts, never re-typed>
- **C THE PHASE DESIGN:** the client's ruled law VERBATIM · this phase's declarations · scaling envelope (numbers or "unbounded") · seams vs the committed tree at `<repo>@<sha>` · UNTOUCHED · NOT CHECKED · ordering suggestion to the PL
- **D NON-NEGOTIABLES (pointers):** rows · canon LOCKED ids · repo invariant numbers · pinned tests · verbatims
- **E LATITUDE:** <what MAY be tweaked, positively, with bounds; the sizing knob>
- **F REPOS TOUCHED → governing rules:** `<repo>`: `.dev/…` · `.claude/rules/<repo>.md` (auto-injected on touch) · GOTCHAS §… · PITFALLS · REJECTED · wiring-trace §… · canon skills to load
- **G QUALITY BAR:** <correct over quick · no shortcut designs · scaling within C · no speculative generality beyond C>
- **H PRIOR PHASES BUILT (pointers + verdict rows):** …
- **I NOT COVERED (non-empty):** …
- **CONTEXT SET:** Tier A (always) · Tier B (the gate's `READS:` + …) · Tier C (compaction only)
- **CLOSED:** → <verdict pointer> (never revoked, never collapsed)

## WALKS (append-only; the manager's/solo's row-by-row acceptance record; a block naming every id discharges the LEDGER's `accepted` column)
### ⟦WALK-n⟧ <date> · scope: phase p<N> | arc · walker: manager | solo | client · rows: <ids>
| id | evidence opened at source | verdict | note |
|---|---|---|---|
⟦/WALK-n⟧

## SUPERSEDED (append-only; old text VERBATIM; pointers both ways; entries belonging to a CLOSED phase move with that phase to the ARCHIVE sibling)
### ⟦A-n⟧ <date> · replaced by: <live anchor> · ruling/finding: <id>
<old text verbatim>
⟦/A-n⟧
