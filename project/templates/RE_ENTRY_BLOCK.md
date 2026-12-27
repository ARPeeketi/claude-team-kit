# TEMPLATE — RE-ENTRY block (NON-ROLE sessions ONLY; role seats incl. the solo use the seat file's HEAD RESUME line — `templates/SEAT_FILE.md`; procedure lives in /team-kit:checkpoint)
Written/refreshed by /team-kit:checkpoint Phase A at the TOP of the session file. Serves SAME-SESSION
re-entry after /compact; also the EMERGENCY handoff if a checkpointed session never returns.
The successor-session handoff (`NEXT_SESSION.md`) is END-only, never written at a checkpoint.
Volatile facts (HEADs, dirty files, which sessions are open) are RE-DERIVED at write time, never copied
from conversation memory. The resume contract reads THE BLOCK, then §0 + §7 and the session-file UNITS
the block points at via the INDEX (`file#⟦id⟧`) — never the body wholesale.

```markdown
## 0. RE-ENTRY (after /compact — read via /team-kit:checkpoint resume)
ARC/TASK: <what this session is doing and WHY, one paragraph>
STATE: <done / in-flight / untouched — with the next PHYSICAL action>
READ ORDER — TIERED (every line one explicit full path + one line on what it provides; no "etc.",
  no bare directories):
  Tier A (ALWAYS, in full): <the files that hold the goal, the rulings, the standing state>
  Tier B (DERIVED from the pending act — enumerate the pending tasks FIRST, list every artifact each
    touches or cites; the union is Tier B; read in full): <…>
  Tier C (compaction only): <…>
  DELIBERATELY NOT LISTED (with reason): <…>
  COMPLETENESS CHECK: <the arc/task folder diffed against A∪B∪C∪not-listed — every file lands somewhere>
SKILLS TO RE-INVOKE: <every skill whose body is load-bearing — re-INVOKED via the Skill tool at
  resume, never assumed from the summary>
HEADS: <git -C <repo> rev-parse --short HEAD, every touched repo, taken NOW>
DIRTY: <per repo: clean, or each uncommitted file — path · what · why · what remains>
DO NOT RE-OPEN: <settled decisions with pointers to their verbatim quotes>
OPEN: <questions with options + current leaning>
IN-FLIGHT AGENTS/TASKS: <WRITE_TO path + expected return, if any>
WATCHPOINTS: <traps that will bite a fresh context>
SWEPT-THROUGH: <marker — what the delta sweep appended, or "sweep run, nothing new">
```
