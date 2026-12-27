# What is in this repository

Every file, and what it is for. New here? Read the [README](../README.md) first, then [the guide](GUIDE.md).

## Skills (`skills/`)

A skill is a set of instructions Claude loads when you type its name, or when the work calls for it.

### You start these yourself

| Skill | What it is for |
|---|---|
| `/team-kit:setup` | Prepare a project folder. Run once per project. |
| `/team-kit:solo-arc` | Do a piece of work with the whole team. This is the main one. |
| `/team-kit:audit` | Have code, a plan or a claim checked hard for what is wrong. |
| `/team-kit:check-claim` | Check one number or statement before you rely on it. |
| `/team-kit:dispatch-agents` | Hand a task to a helper agent with clear, complete instructions. |
| `/team-kit:checkpoint` | Save everything before Claude's memory is cut short, and pick up afterwards. |
| `/team-kit:save-session` | End a session properly: finish the notes and save them. |
| `/team-kit:upkeep` | Go through the list of lessons learned and turn the good ones into rules. |
| `/team-kit:arc-prep` | Gather the facts about a problem before planning the work. |

### For very large work (two sessions instead of one)

| Skill | What it is for |
|---|---|
| `/team-kit:manager` | The session that talks to you and owns the plan. |
| `/team-kit:phase-lead` | The session that splits the work into steps and watches the agents. |

### The team uses these by itself

| Skill | Who uses it | What it is for |
|---|---|---|
| `gate-plan` | the planner | How to split the work into steps. |
| `gate-contract` | the lead, the builder | How to write, and question, what must be true for a step. |
| `gate-mutation` | the lead, the builder | How to prove a test can really fail. |
| `audit-gate` | the lead | Checking one step: the builder's plan, then the finished code. |
| `audit-phase` | the planner | Checking a whole group of steps together. |
| `audit-intent` | the planner | Checking that the plan is what you asked for. |

## Agents (`agents/`)

An agent is a separate Claude that is started for one job.

| Agent | Plain name | What it does |
|---|---|---|
| `gate-lead` | the lead | Writes what must be true for a step. Checks the builder's plan and the finished code. |
| `engineer` | the builder | Writes the detailed plan and the code. The only one that changes your code. |
| `locator` | a helper | Finds things in the code and reports where they are. Changes nothing. |
| `implementer` | a helper | Makes one exact edit that someone else has fully written out. |
| `reviewer` | a helper | Compares a helper's edit with what was asked for. |

## The guards and the meter (`hooks/`)

| File | What it is for |
|---|---|
| `git_guard.py` | Runs before every command. Blocks git commands that throw work away. Asks before push and merge. |
| `file_guard.py` | Runs before every command. Blocks `rm -rf` and `find … -delete` outside the throwaway folders, and any delete under `records/`. |
| `hooks.json` | Tells Claude Code to run the two guards and the meter. |
| `selftest.sh` | A test of the git guard. Run it in a terminal to see that it works. |
| `selftest_file_guard.py` | A test of the file guard. It deletes nothing. |
| `context_meter.py` | Runs after every step an agent takes. Tells the agent how many tokens it has used so far. |
| `selftest_meter.py` | A test of the meter. |

## Files that setup copies into your project (`project/`)

### Rules (`project/rules/`) → `.claude/rules/`

Short rule files. Claude reads each one by itself when it opens a file of that kind.

| Rule file | It applies when Claude works on |
|---|---|
| `spec.md` | the written plan you approve |
| `overview-plan.md` | the list of steps for a large piece of work |
| `gate-brief.md` | the starting instructions for the two agents |
| `gate-file.md` | the lead's file: what must be true, and the check results |
| `code-plan.md` | the builder's detailed plan |
| `seat-files.md` | each role's own notes file |
| `established-facts.md` | the shared list of facts found along the way |
| `test-discipline.md` | any test file |
| `verification-depth.md` | any record: every "I checked this" must say how |
| `arc-close.md` | the final papers when a piece of work is finished |
| `improvement-queue.md` | the list of lessons, and the to-do list |
| `rules-files.md` | the rule files themselves: how to change them |
| `dev-docs.md` | design notes kept inside a code repository |
| `deploy-state.md` | the note of what is installed where |

### Templates (`project/templates/`) → `records/templates/`

Empty forms. Each role fills in a copy.

| Template | Filled in by | What it holds |
|---|---|---|
| `SPEC.md` | the planner | The plan you approve: what is wanted and how it will be proven. |
| `OVERVIEW_PLAN.md` | the planner | The steps of a large piece of work. |
| `BRIEF_g.md` | the planner | Starting instructions for the two agents, one per step. |
| `GATE_g.md` | the lead | What must be true for the step, then the check results. |
| `GATE_g_SUPERSEDED.md` | the lead, the builder | Old wording that was replaced, kept for the record. |
| `CODEPLAN_g.md` | the builder | The detailed plan for the code, and what was built. |
| `SEAT_FILE.md` | every role | The role's own notes: where it is, what it sent, what it learned. |
| `SESSION_FILE.md` | a normal session | Notes for a session that is not part of a team. |
| `RE_ENTRY_BLOCK.md`, `NEXT_SESSION.md` | a normal session | What to read first when picking the work up again. |
| `ESTABLISHED.md` | everyone | Facts found along the way, each with where it was seen. |
| `AGENT_MEMORY.md` | the lead, the builder | Mistakes the agents learned to catch. |
| `ACCEPTANCE.md` | the planner | The final proof that the work does what was asked. |
| `PRESERVATION_LEDGER.md` | the planner | Proof that nothing that worked before was broken. |
| `CATCH_PROVENANCE.md` | the planner | Who caught which problem, and at which check. |
| `COMMAND_SHAPE.md` | read by all | The command forms the agents are allowed to use. |
| `README.md` | read by all | A list of these templates. |

### Tools (`project/tools/`) → `records/tools/`

| Tool | What it is for |
|---|---|
| `run_tests.py` | Runs a test command and saves everything it prints, with where and on which version it ran. |
| `phase_a_sweep.py` | Checks a notes file for the usual slips before Claude's memory is cut short. |
| `add_auto_rules.py` | For you to run once: adds the rules for unattended mode to your own user settings, with a backup. |
| `README.md` | A list of the tools, so an agent looks here before writing a new script. |

### Starters (`project/starters/`)

| File | Goes to | What it is for |
|---|---|---|
| `settings.json` | `.claude/settings.json` (you copy it) | Turns on the sandbox and the safety rules. |
| `SKILL_UPGRADE_QUEUE.md` | `records/planning/` | The list of lessons learned, waiting to become rules. |
| `TODO.md` | `records/` | Things wanted later, and things put off. |
| `DEPLOY_STATE.md` | `records/planning/` | A note of what is installed where. Stays empty if you never deploy. |
| `params.md` | `.claude/rules/` (you copy it) | A table for values you have decided on. |

### The rulebook

| File | Goes to | What it is for |
|---|---|---|
| `project/PROTOCOL.md` | `records/specs/PROTOCOL.md` | The rules several skills share: the roles, how they pass work on, the size limits. |

## Other files

| File | What it is for |
|---|---|
| `docs/GUIDE.md` | How it works and how to use it. |
| `docs/GLOSSARY.md` | The words the skills use, each explained once. |
| `docs/demo.gif` | The short replay shown in the README. |
| `.claude-plugin/plugin.json`, `marketplace.json` | Tell Claude Code this is a plugin and how to install it. |
| `LICENSE` | MIT. |
