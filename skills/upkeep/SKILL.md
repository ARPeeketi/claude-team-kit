---
name: upkeep
description: Turn what the work has taught into better rules for THIS project — process the improvement queue and the TODO, land the client's corrections in their best home, remove repeats and stale pointers. Use when the user opens an upkeep or queue-processing session, asks to review or slim the project's rules, after every few arcs, or when a queue entry reaches its third recurrence. Loading it authorizes nothing — every edit is shown first and needs the user's yes. Not for arc work (use /team-kit:solo-arc), and never a code repository.
---

# upkeep — the project's rules get better with use

Every session appends what it learned to `records/planning/SKILL_UPGRADE_QUEUE.md` and files wants in
`records/TODO.md` (`/team-kit:save-session` does the routing). Nothing in the queue is a rule yet. This skill is
the session where the client and you decide what becomes one.

**What you may edit:** the project's own layer — `.claude/rules/*.md`, the per-repository rules files, the record
templates under `records/templates/`, the agent memory files, a project skill under `.claude/skills/`.
**What you may not:** the plugin's own skills and agents (they are replaced on every update — a lesson that
belongs there is written up for the plugin's issue tracker instead), any code repository, hooks, settings.

## When

- the client opens an upkeep session; a good rhythm is monthly or every three arcs;
- a client correction names a gap in how the roles work;
- a queue entry reaches its THIRD recurrence: that one needs a mechanism, not another line of prose;
- after a file was split, renamed or retired: run the pointer sweep (step 7) at once.

## Read first

1. `records/planning/SKILL_UPGRADE_QUEUE.md`: OPEN, WATCH, and everything since the last PROCESSED block.
2. `records/TODO.md`: items that name a rule, a template or a skill.
3. The rules files in scope, each one WHOLE. A search only locates; open every hit.
4. `.claude/rules/rules-files.md`: where a rule may live (the three tiers), rule ids, the update protocol.

## Steps (in order; one file at a time)

1. **Record.** Open a session file (`records/templates/SESSION_FILE.md`). Every word of the client's is written
   down verbatim when it is said.
2. **Find.** For each queue entry and each file in scope, list findings with the path and line on both sides and
   "if skipped: what breaks, for whom":
   - two places that say different things;
   - an instruction the settings or the command rules forbid;
   - a stale fact or a pointer to something moved or retired;
   - the same rule repeated in files that load together;
   - a gap that a recurring correction shows.
3. **Choose the home.** One home per rule: the file that loads for the roles that need it, at the step they need
   it. Change an existing line before adding one. Add a line only when a role would otherwise repeat the mistake
   and no general rule already covers it.
4. **Show.** Give the client the exact OLD → NEW for every line, and wait for the yes. A queue entry is a
   proposal, never approved text.
5. **Edit.** Use the Edit tool, one file at a time. For a rules file: keep the rule ids (a changed rule keeps its
   id, a new rule takes the next number), and add one entry to its change log
   `records/canon/rules_history/<file>_changes.md` — date, session file and unit, OLD → NEW.
6. **Third recurrence.** Propose a mechanism: a test that pins it, a structure that makes the mistake impossible,
   or a hook. Write the proposal; building a hook or changing settings is the client's.
7. **Pointer sweep** after any move, split or retirement: search every reference to the old name across
   `.claude/` and `records/templates/`, and read each hit. A pointer must still resolve, and an instruction that
   searches or counts inside the old place must still find what it meant.
8. **Close.** Move each handled queue entry to PROCESSED with its outcome (approved and landed where · rejected
   and why · sent upstream). Mark TODO items DONE with the date. Commit the records by naming the files.

## For the plugin itself

When a lesson is about the kit and not about this project (a skill step that misleads, a template that is
ambiguous), write it as a short note the client can post as an issue on the kit's repository: what happened,
which file and line, what would have prevented it.

## Never

- an edit before the client's yes for that file;
- a whole-file rewrite;
- a rule moved before its destination exists;
- an edit in a code repository, a hook or a settings file;
- a queue entry deleted. It moves to PROCESSED.
