---
name: setup
description: Set up a project folder for claude-team-kit — create the folder layout, a local records repository, and copy the plugin's rules, templates, protocol and tools into it. Use once per project, before the first /team-kit:solo-arc, or when the user asks to set up, install into, or prepare a project for claude-team-kit. Also use to check an existing setup (it reports what is missing and changes nothing until told to).
---

# setup — prepare a project folder

A plugin can carry skills and agents, but not a project's rules files, record templates or settings. This skill
puts those in place. It never overwrites a file and never touches a code repository.

## Rules for this skill

- Show the plan first. Write nothing until the user says go.
- Never overwrite: a file that already exists is listed as KEPT and left alone.
- Never write inside a code repository, and never run `git` in one.
- Do not edit `.claude/settings.json`. Print the suggested settings and let the user paste them.
- Use the Write tool for new files. One plain command per Bash call.

## 1. Find the two folders

- **The project folder** is the folder this session was started in. Ask the user to confirm it. It should be a
  plain folder that holds the code repositories, not a repository itself. If it is a git repository, say so and
  ask whether to continue: the records repository would then be nested inside it.
- **The plugin folder** is `${CLAUDE_PLUGIN_ROOT}`. If that did not turn into a path, it is two levels above
  this skill's base directory (shown when the skill loads; it ends in `skills/setup`). The files to copy are
  under `<plugin folder>/project/`.

## 2. Report what exists

List, for each item below, PRESENT or MISSING. Change nothing yet.

```
<project>/
  repos/                         the code repositories, one folder each
  records/                       a local git repository for specs, plans, gate files and session files
    specs/PROTOCOL.md
    templates/
    tools/
    planning/sessions/
    plans/
    audits/
    canon/rules_history/
    agent_memory/gate-lead/MEMORY.md
    agent_memory/engineer/MEMORY.md
  evidence/                      run output that backs a claim, per arc
  tmp/
  worktrees/
  .claude/rules/                 the rules files, plus one <repo>.md per code repository
```

Ask where the code repositories are. If they are not under `repos/`, tell the user the skills name them as
`repos/<repo>`, and let the user move them; do not move a repository yourself.

## 3. Show the plan and wait for go

One line per action: each folder to create, each file to copy with its source and destination, and
`git init` for `records/` if it is not a repository yet. Then stop and ask.

## 4. On go: create and copy

| from the plugin folder | to the project |
|---|---|
| `project/rules/*.md` | `.claude/rules/` |
| `project/templates/*.md` | `records/templates/` |
| `project/PROTOCOL.md` | `records/specs/PROTOCOL.md` |
| `project/tools/*.py` | `records/tools/` |
| `docs/GLOSSARY.md` | `records/specs/GLOSSARY.md` |

Read each source file and write it to its destination with the Write tool. Then:

- Create the two agent memory files from `records/templates/AGENT_MEMORY.md` (the header only).
- `git -C <project>/records init` if needed. Records stay local: do not add a remote.
- Only if the user asks for it: copy `project/starters/params.md` to `.claude/rules/params.md` (a table for
  values the user has ruled).

## 5. One rules file per code repository

For each repository, write `.claude/rules/<repo>.md` with this shape and ask the user for the test command.
Do not guess it.

```markdown
---
paths:
  - "repos/<repo>/**"
  - "worktrees/*/<repo>/**"
---
# <repo> — rules for anyone touching it

## TEST TRUTH
- command: <the exact test command, with the interpreter's path and the folder it runs in>
- result: <passed / failed / skipped> at <repo>@<sha>, <date>
- log: <path>

## TRAPS (one line each: NEVER / ALWAYS)

## CONTRACTS (index)
```

Run the test command once only if the user asks; otherwise leave the result line for the first arc.

## 6. The safeguards (the settings file is the user's to install)

The plugin ships a settings starter at `<plugin folder>/project/starters/settings.json`. It turns on:

- the sandbox for every shell command, and a block on writes outside the project folder;
- deny rules for `git restore`, `git clean` and `gh repo delete`; ask rules for push, merge and other remote
  changes;
- the auto-mode rules: no deletion under `records/`, no recursive deletion outside `tmp/` and `worktrees/`, no
  push of the records repository, no push or merge without the user's approval, no connection to a remote server;
- `CLAUDE_CODE_MAX_SUBAGENT_SPAWN_DEPTH` = 2: the two gate agents raise workers, and workers raise nothing.

A session may be refused when it writes its own settings file, and it should not try. Show the user the file's
content and give them this command to run themselves (or, if `.claude/settings.json` already exists, list the
keys to merge by hand):

```
cp "<plugin folder>/project/starters/settings.json" "<project>/.claude/settings.json"
```

The git guard needs no step: it is a plugin hook and is active wherever the plugin is enabled. To check it, the
user can run `bash "<plugin folder>/hooks/selftest.sh"` from a normal terminal.

## 7. Say plainly what is not there

- This version ships ONE hook, the git guard. The skills also mention a file-system fence, a brief checker, a
  session registry and stop-state checks: those exist in the author's setup and are not in this version, so
  every such line is an instruction the roles follow, with nothing enforcing it. The sandbox and the auto-mode
  rules in the settings starter cover deletion and writes outside the project.
- The sizing numbers assume a 1M-token context window for the two gate agents.
- The agents are raised by their full names: `team-kit:gate-lead`, `team-kit:engineer`, `team-kit:locator`,
  `team-kit:implementer`, `team-kit:reviewer`. Check that the session's agent list shows all five; if it does
  not, the plugin is not enabled in this project.
- Section 18 of `PROTOCOL.md` lists assumptions about Claude Code's behaviour. Suggest the user try one small
  arc first.

## 8. Report

List what was created, what was copied, and what was kept. End with the next step:
`/team-kit:solo-arc <the first small change>`.
