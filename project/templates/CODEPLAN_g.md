# CODEPLAN_g<N>_<arc>-p<M>.md — the engineer's BINDING MECHANISM artifact (owner: ENGINEER; fields: the `engineer` agent definition §3/§4 + `.claude/rules/code-plan.md`; none for a ONE-SEAT gate — `engineer.md` §2)
<!-- HEAD — rebuilt in place -->
**contract:** `GATE_g<N>` v<k> · objection row `<OUTBOX row id>` (even when null) · GO `<the gate-lead's row id>` · tree: `<repo>@<sha>`
| T-k / FT-n | status: PLANNED · BUILT `✔<hash>` · FIX-PENDING | deviations (FINDING ids | none) |
|---|---|---|

## CODE-PLAN (per task, against the real tree at the pinned HEAD)
### T-k <name> · invariant numbers: `<repo> .dev/… #n`
- Files: <create / modify / test — exact paths> · Interfaces: CONSUMES <from earlier tasks> · PRODUCES <for later tasks — names, parameters, return types>
- rung (the smallest complete change, `engineer.md` §3): <1 need not exist · 2 the codebase has it · 3 stdlib/platform · 4 an installed dependency · 5 one line · 6 the minimum code> — <why>
- mechanism: interfaces chosen (where the contract left them to you) · schemas · call-site data flow · anchors by SYMBOL + quoted text
- RED (the contract's acceptance made runnable): `<command>` → expected failure: …
- touched-coverage set (DERIVED by command — the callers/tests of every touched file or symbol; the command + the list; this runs per task, the full suite once at the gate's final task): …
- mutants owed by risk (`gate-mutation`): none | <line · direction(s) · the discriminating fixture · the PREDICTED red set> · run by: me | a Sonnet worker
- scaling assumption (`§PHASE<N>` C) + cost model on any hot path: …
- ten questions where the type binds: …
- READS: `<source files you will touch>`

## EXECUTION BLOCKS (one per task, written at the task's end; the HEAD `✔hash` is ticked with the commit)
### ⟦X-T-k⟧ `✔<hash>` · RED evidence → seat file `⟦T-n⟧` · GREEN evidence → `⟦T-m⟧` · mutation proof → `⟦T-o⟧` · suite: <what ran, locus, result, BASE SHA> · deviations: none | FINDING <ids>
⟦/X-T-k⟧

## FIX-TASKS (rows created AT DISPATCH; transcribed verbatim from `GATE_g<N>` round R-m)
### FT-n · closes F-n · from `GATE_g<N>#R-m` · scope · tier · markers · status → (HEAD table)

## SUPERSEDED → the sidecar `CODEPLAN_g<N>_<arc>-p<M>_SUPERSEDED.md` (`templates/GATE_g_SUPERSEDED.md` shape); nothing else here
