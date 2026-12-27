---
name: setup
description: Set up a project folder for claude-team-kit — create the folder layout and the records folders, copy the plugin's templates, protocol and tools into them, and give the user the few commands that install the rules files, the settings file and the local records repository. Use once per project, before the first /team-kit:solo-arc, or when the user asks to set up, install into, or prepare a project for claude-team-kit. Also use to check an existing setup (it reports what is missing and changes nothing until told to).
---

# setup — prepare a project folder

A plugin can carry skills and agents, but not a project's rules files, record templates or settings. This skill
puts those in place. It never overwrites a file and never touches a code repository.

## Rules for this skill

- Show the plan, with every file named, and wait. Write nothing until the user says go.
- Never overwrite: list the destination folder first (`ls`), report each file already there as KEPT, and copy
  with `cp -n` so it is left alone.
- Copy files with `cp -n`, one plain command per Bash call. Do not read a file and write it out again.
- Never write inside a code repository, and never run `git` in one.
- **Do not write anything under `.claude/`** (rules files, settings). Claude Code protects that folder and asks
  the user about every file. Those copies are the USER'S: section 6 gives them the commands.
- **Do not run `git init`.** The sandbox blocks git's own files. That command is also the user's (section 6).
- If a command is refused, do not retry it another way. Say what was refused and give the user the command.

## 1. Find the two folders

- **The project folder** is the folder this session was started in. Ask the user to confirm it. It should be a
  plain folder that holds the code repositories, not a repository itself. If it is a git repository, say so and
  ask whether to continue: the records repository would then be nested inside it.
- **The plugin folder** is `${CLAUDE_PLUGIN_ROOT}`. If that did not turn into a path, it is two levels above
  this skill's base directory (shown when the skill loads; it ends in `skills/setup`). The files to copy are
  under `<plugin folder>/project/`.
- **If you cannot read the plugin folder** (a sandbox or a read block refuses it), stop and tell the user to run
  `/add-dir <plugin folder>`. You only read from it.

## 2. Report what exists

List, for each item below, PRESENT or MISSING. Change nothing yet.

```
<project>/
  repos/                         the code repositories, one folder each
  records/                       a local git repository for specs, plans, gate files and session files
    specs/PROTOCOL.md  specs/GLOSSARY.md
    templates/
    tools/
    planning/sessions/
    planning/SKILL_UPGRADE_QUEUE.md   what the work taught, waiting to become a rule
    planning/DEPLOY_STATE.md          what is installed where (stays empty if you never deploy)
    setup/                            drafts of the per-repository rules files
    TODO.md                           wants and deferred work
    plans/
    audits/
    canon/rules_history/
    agent_memory/gate-lead/MEMORY.md
    agent_memory/engineer/MEMORY.md
  evidence/                      run output that backs a claim, per arc
  tmp/
  worktrees/
  .claude/rules/                 the rules files, plus one <repo>.md per code repository
  .claude/settings.json          the settings starter
```

Ask where the code repositories are. If they are not under `repos/`, tell the user the skills name them as
`repos/<repo>`, and let the user move them; do not move a repository yourself.

Ask, per repository, for its test command. Do not guess it; "none yet" is a valid answer.

## 3. Show the plan and wait for go

List the plugin's files (`ls` of `project/rules`, `project/templates`, `project/tools`) and show:

- the folders you will create;
- every file you will copy into `records/`, by name, with its destination;
- the commands the USER will run afterwards (section 6).

Then stop and ask.

## 4. On go: create the folders and copy into `records/`

Create the folders by writing into them or with `mkdir -p` on the full list in one command. Then copy:

| from the plugin folder | to the project | command |
|---|---|---|
| `project/templates/*.md` | `records/templates/` | `cp -n <plugin>/project/templates/*.md <project>/records/templates/` |
| `project/tools/*` | `records/tools/` | `cp -n <plugin>/project/tools/* <project>/records/tools/` |
| `project/PROTOCOL.md` | `records/specs/PROTOCOL.md` | `cp -n` |
| `docs/GLOSSARY.md` | `records/specs/GLOSSARY.md` | `cp -n` |
| `project/starters/SKILL_UPGRADE_QUEUE.md` | `records/planning/SKILL_UPGRADE_QUEUE.md` | `cp -n` |
| `project/starters/TODO.md` | `records/TODO.md` | `cp -n` |
| `project/starters/DEPLOY_STATE.md` | `records/planning/DEPLOY_STATE.md` | `cp -n` |

Then write, with the Write tool:

- the two agent memory files, from the header of `records/templates/AGENT_MEMORY.md`;
- one draft rules file per code repository at `records/setup/<repo>.md` (section 5) — a draft, because the
  real place is under `.claude/`.

Check the result with one `ls` per folder and compare the counts with the plugin's.

## 5. The rules file for a code repository (the draft)

```markdown
---
paths:
  - "repos/<repo>/**"
  - "worktrees/*/<repo>/**"
---
# <repo> — rules for anyone touching it

## TEST TRUTH
- command: <the exact test command, with the interpreter's path and the folder it runs in — or "none yet">
- result: <passed / failed / skipped> at <repo>@<sha>, <date> — or "none yet"
- log: <path>

## TRAPS (one line each: NEVER / ALWAYS)

## CONTRACTS (index)
```

## 6. Hand the user their commands

Print ONE block for the user to paste into a normal terminal, with the real paths filled in, and say what each
line does:

```
mkdir -p "<project>/.claude/rules"
cp -n "<plugin>"/project/rules/*.md "<project>/.claude/rules/"
cp -n "<plugin>/project/starters/params.md" "<project>/.claude/rules/params.md"
cp -n "<project>"/records/setup/*.md "<project>/.claude/rules/"
cp -n "<plugin>/project/starters/settings.json" "<project>/.claude/settings.json"
git -C "<project>/records" init -b main
git -C "<project>/records" add -A
git -C "<project>/records" commit -m "records: setup"
```

1. and 2. the rules files: they load by themselves when a role opens a matching file.
3. the per-repository rules files drafted in section 5.
4. the settings file. It turns on the sandbox and forbids the retry of a command outside it, blocks the file
   tools from reading or writing outside the project, denies `git restore`, `git clean` and `gh repo delete`,
   asks before push and merge, and limits sub-agents to one level below the gate agents. If
   `.claude/settings.json` already exists, `cp -n` leaves it alone: show the starter's content and list the
   keys to merge by hand.
5. the last three lines: the records repository and its first commit, so the first arc starts from a clean
   tree. It stays local: no remote.

### 6b. The one step that is NOT per project: the rules for auto mode

Claude Code's auto mode does not read its rules from a project's settings file. It reads them from the user's
own `~/.claude/settings.json`. So the kit's rules for unattended work (no deletion under `records/`, no
recursive deletion outside the throwaway folders, no push of the records repository, no push or merge without
the user, no remote servers) can only be installed there, and they then apply to EVERY project that user opens.

Say this to the user in those words, and give them the two commands. Never run them yourself and never edit
`~/.claude/settings.json`:

```
python3 "<project>/records/tools/add_auto_rules.py"            # shows what would be added; writes nothing
python3 "<project>/records/tools/add_auto_rules.py" --apply    # makes a backup, then adds the lines
claude auto-mode config                                         # the six lines should be listed
```

The script only adds lines; it keeps what is there and adds nothing twice. `--remove --apply` takes them out
again. A user who never uses auto mode can skip this step.

### 6c. Things the settings file can make stricter than the user expects

- **Reading outside the project is blocked** for the file tools. If the user keeps reference material in
  another folder, they add it with `/add-dir <folder>` (it is then readable, and still not writable by shell
  commands outside the sandbox's rules).
- **A command that cannot run inside the sandbox now fails** instead of being retried outside it. The usual
  cases are `git init` and tools that need a system service. The user either runs that command themselves
  (`! <command>`) or lists the tool under `sandbox.excludedCommands` in the settings file.
- **Minimum Claude Code version:** 2.1.314 for the write block, 2.1.257 for the read block. On an older version
  these two keys are ignored without a message: check with `claude --version`.


Tell the user to restart the session afterwards, so the rules and settings load.

The git guard and the file guard need no step: they are plugin hooks and are active wherever the plugin is
enabled. To check them, the user can run `bash "<plugin>/hooks/selftest.sh"` and
`python3 "<plugin>/hooks/selftest_file_guard.py"` from a normal terminal.

If a folder in the project is safe to wipe (a build folder, say), it can be added to the file guard's list:
`"TEAM_KIT_RM_OK": "repos/app/build:scratch"` under `env` in `.claude/settings.json` (paths relative to the
project folder, separated by `:`). Offer this only when the user names such a folder.

## 7. Say plainly what is not there

- This version ships THREE hooks: the git guard, the file guard and the context meter. The file guard denies a
  recursive delete outside `tmp/`, `worktrees/`, the temp folders and cache folders, and any delete under
  `records/`. It does not see a delete done by a script or a program, and it does not stop a file being
  overwritten. A check on blind rewrites, a brief checker, a session registry and stop-state checks exist in
  the author's setup and are not in this version, so any rule about them is one the roles follow, with nothing
  enforcing it.
- The sizing numbers assume a 1M-token context window for the two gate agents.
- The agents are raised by their full names: `team-kit:gate-lead`, `team-kit:engineer`, `team-kit:locator`,
  `team-kit:implementer`, `team-kit:reviewer`. Check that the session's agent list shows all five; if it does
  not, the plugin is not enabled in this project.
- The context meter tells each agent its own token count. It relies on details of Claude Code that are not
  promised: if an agent reports "no measured reading", each gate simply starts fresh agents. Test: `python3 "<plugin>/hooks/selftest_meter.py"`.
- The two gate agents keep their lessons in `records/agent_memory/`. They read that file themselves at the start
  of a gate; Claude Code does not load it for them.
- After a plugin update, run `/team-kit:setup` again. It copies only what is missing; tell the user which of the
  project's rules files and templates DIFFER from the plugin's, so they can decide whether to take the new ones.
- Section 18 of `PROTOCOL.md` lists what the kit assumes about Claude Code. Four of them are quick to check,
  and worth checking before real work. Offer to run them on one small arc:
  1. the session's agent list shows the five `team-kit:` agents;
  2. a message sent to an agent's id wakes that agent after it has stopped;
  3. the git guard also fires inside an agent (ask one to run `git reset --hard` in a scratch repository);
  4. the session can set itself a wake-up while agents run.

## 8. Report

List what was created, what was copied, what was kept, and the commands still owed by the user. End with the
next step: `/team-kit:solo-arc <the first small change>`.
