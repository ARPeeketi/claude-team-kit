# Templates — the shapes of the record files

`/team-kit:setup` copies these into `<project>/records/templates/`. The skills name them as `templates/<NAME>.md`.
A template gives the FORMAT and one line per slot; the rules for each field live in the skill or rules file named
in the last column, and those win.

| template | written by | lives for | rules in |
|---|---|---|---|
| `SPEC.md` | manager / solo | the arc | `/team-kit:manager` · `/team-kit:solo-arc` · `rules/spec.md` |
| `OVERVIEW_PLAN.md` | phase-lead / solo (multi-phase arcs; a one-phase arc uses `SPEC §GATES`) | a phase | `gate-plan` · `rules/overview-plan.md` |
| `BRIEF_g.md` | phase-lead / solo | a gate | `rules/gate-brief.md` |
| `GATE_g.md` | gate-lead (contract + audit rounds); the same shape for phase and arc audits | a gate | `gate-contract` · `/team-kit:audit-gate` · `rules/gate-file.md` |
| `GATE_g_SUPERSEDED.md` | gate-lead / engineer | a gate | `gate-contract` (the amendment law) |
| `CODEPLAN_g.md` | engineer | a gate | the `engineer` definition · `rules/code-plan.md` |
| `SEAT_FILE.md` | every role seat | a phase (sessions) or a gate (agents) | `rules/seat-files.md` |
| `SESSION_FILE.md`, `RE_ENTRY_BLOCK.md`, `NEXT_SESSION.md` | a session with no role | a session | `/team-kit:save-session` · `/team-kit:checkpoint` |
| `ESTABLISHED.md` | every seat, its own rows | the arc | `rules/established-facts.md` |
| `AGENT_MEMORY.md` | the gate seats (lines); the supervisor refreshes it | a phase | `rules/rules-files.md` |
| `ACCEPTANCE.md`, `PRESERVATION_LEDGER.md`, `CATCH_PROVENANCE.md` | phase-lead / solo, at arc close | the arc | `rules/arc-close.md` |
| `COMMAND_SHAPE.md` | read by every seat and worker; a brief fills its last item | standing | itself |

Numbers (caps, cadences) live in `PROTOCOL.md` §16; a template cites them and never redefines them.
