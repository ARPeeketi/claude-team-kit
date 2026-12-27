# claude-team-kit

![License: MIT](https://img.shields.io/badge/license-MIT-blue)
![Claude Code plugin](https://img.shields.io/badge/Claude%20Code-plugin-8A63D2)

**Leave Claude Code working for hours, and come back to work you can trust.**

There are two reasons people do not leave a coding agent alone. It might break something you cannot get back.
And it might tell you the job is finished when it is not.

This plugin deals with both. Guards stop the commands that destroy work, so you do not have to watch every
step. And the job is shared between three roles, so the one who writes the code is never the one who decides it
is good.

![A real session on a small test project, replayed and shortened](docs/demo.gif)

The recording uses the names from the skills: `solo` is the planner, `gate-lead` is the lead, and `engineer` is
the builder.

## Is it for you?

The guards cost nothing. They suit anyone who runs Claude Code on a repository they care about.

The whole team uses a lot of tokens. On the test below, the two agents filled about 150,000 and 170,000 tokens
of context to write one line of code. Use the team when a wrong result would cost you more than the tokens.

- **Good fit:** you are on one of the large Claude plans, and you work on a real codebase for days or weeks.
- **Bad fit:** quick fixes, small scripts, try-outs, or a small plan.

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

What you need:

- Claude Code 2.1.314 or later. Older versions ignore the setting that stops writes outside the project.
- `python3` on your PATH. The three hooks are Python scripts. Tested on macOS; Linux should work; Windows is
  not tested.
- The `superpowers` plugin. It is declared as a dependency. If Claude Code does not add it by itself, run
  `/plugin install superpowers@claude-plugins-official` first.
- For the whole team only: the strongest model with the 1 million token context window for the two agents. With
  a smaller window the team still runs, but you have to lower the size limits in `PROTOCOL.md`, section 16, and
  plan smaller steps.
- For the test tool only: a Python project that uses pytest, with a `.venv` in the project folder.

### Check that the guard is on

In any git repository, ask Claude to run `git clean -n`. This is a dry run that deletes nothing, so it is safe
to try. The command does not run, and Claude is told why:

```
BLOCKED by git_guard: `git clean` deletes untracked files, which git cannot bring back.
```

## Three ways to use it

| How much | What you do | Extra cost |
|---|---|---|
| **Only the guards** | Install it. Nothing else. | none |
| **One skill at a time** | `/team-kit:audit` to have work checked hard. `/team-kit:check-claim` to check a number before you trust it. `/team-kit:dispatch-agents` to give helper agents clear, complete instructions. | the usual |
| **The whole team** | Run `/team-kit:setup` once. Then `/team-kit:solo-arc <what you want built>`. | high |

The whole team expects a project folder with your code repositories inside a folder called `repos`. Setup shows
you what it will create and waits for your go. It never replaces a file that is already there.

## The guards: what Claude is not allowed to do

Claude Code already has a sandbox. This kit turns it on and adds its own guards on top.

| Guard | What it stops | Enforced by | Active |
|---|---|---|---|
| **Git guard** | Git commands that throw away work you have not committed: `git restore`, `git reset --hard`, `git clean`, the forms of `git checkout` that overwrite files, `git branch -D` and `git branch -f`. Every kind of force push. `gh repo delete`. | A hook that reads each command before it runs. | As soon as the plugin is installed. |
| **Ask first** | Every `git push` and `git merge`. Deleting a stash. On GitHub: merging a pull request, deleting a release, archiving or renaming a repository, and any `gh api` call that writes. | The same hook. | As soon as the plugin is installed. |
| **File guard** | `rm -rf` and `find … -delete` anywhere except the throwaway places: `tmp/` and `worktrees/` in your project, the system temp folders, and cache folders such as `__pycache__` and `node_modules`. Any delete under `records/`. | A second hook that reads each command before it runs. | As soon as the plugin is installed. |
| **Sandbox** | Commands that write outside your project folder. A failed command being tried again outside the sandbox. | Claude Code's sandbox, turned on by the settings file. | After setup, when you copy in the settings file. |
| **Nothing outside the project** | Claude's file tools reading or writing outside your project folder. | Two Claude Code settings, in the same file. | After setup. |
| **Rules for running unattended** | Deleting your records. Deleting anything outside the throwaway places. Pushing or merging without your yes. Logging in to other machines. | Claude Code's auto mode. It reads these rules only from your own user settings, so setup gives you a small script that adds them there. | After that one step, in auto mode, in all your projects. |
| **Limits on the agents** | Helper agents cannot start more agents. | The tools each agent is given, and a setting that limits how deep agents may start agents. | After setup. |

One more limit is a rule and not a block: only the builder changes your code, apart from a helper that the
builder hands one exact edit. The lead keeps its tools for writing files, because it writes the contract and the
check results. Wherever a skill says something will be stopped and it is not in this table, treat it as advice
to the agent, not as protection.

**What the git guard does not do.** It is not a jail. It reads the commands Claude types: plain ones, ones
joined with `&&`, `;`, `|` or `&`, ones inside parentheses, `$( )` or an `if` or a loop, and ones behind
`bash -c`, `exec`, `timeout` and similar. It does not follow scripts, aliases or `eval`, so a git command
written inside a script file is not seen. Other `gh` commands, such as opening a pull request or an issue, run
without a question. The sandbox is the hard wall. The guard catches the common mistake before it happens.

The guard also stops one thing that is not git: test output piped through `head`, `tail` or `grep`, because the
pipe closing early can kill the tests without a message.

**What the file guard does not do.** Claude can still delete single files by name, because it has to be able
to remove what it made. The guard stops the command that wipes a whole folder. It does not see a delete done
by a script or a program, and it does not stop a file being overwritten. If one of your folders is safe to
wipe, such as a build folder, you can add it to the guard's list; the guide says how.

Both guards are active in every project where the plugin is turned on. To switch them off somewhere, disable
the plugin in that project.

## The team: who does what

| Who | What it does |
|---|---|
| **The planner** (your own Claude session) | Agrees the plan with you. Splits the work into steps. Reads every result itself before moving on. |
| **The lead** (an agent, one per step) | Writes down what must be true when the step is done. Checks the builder's detailed plan before any code. Checks the finished code after. |
| **The builder** (an agent, one per step) | Writes the detailed plan and the code. Fixes what the lead finds. |

Each plan is checked by someone who did not write it, and so is the code.

## Working without you

- Every agent saves where it is, in files. If a session ends, or Claude's memory of the conversation is cut
  short, it reads its files and carries on.
- It stops and asks you only at real decisions: is this the right scope, may I build, may I merge. One "yes"
  never covers two of them.
- While the agents work, your session checks on them at set times, so a lost message does not stall the work.

## What happened on one small request

The request, on a small test project: *"add one small function with its first test, and write down the command
that runs the test."*

| What the team did | What that looked like |
|---|---|
| Asked before each big step | Three separate questions: is this the right scope, may I plan, may I build. |
| Kept the request's own words | The requirement quoted the request: *"one test that fails if the function is wrong."* |
| Found a problem before any code | The lead saw that the planned test would also pass a broken function that always returns 5. It wrote that down. |
| Proved the test really works | The test failed when the function was missing, and failed again on four wrong versions of the function. |
| Did not trust "done" | After the build, the lead did not accept "1 passed". It ran the test again itself and read every result file. |
| Kept a record | The plan, what the lead said must be true, the check results, 7 result files, and 1 small change to the code. |
| What it cost | A lot. The two agents filled about 150,000 and 170,000 tokens of context, for one line of code. |

For one line of code, that cost makes no sense, and the team said so itself. For a week of work, where a wrong
result that looks fine can cost you days, it is worth it.

## How it is different

A usual setup has one agent that plans, builds and then reports that it is done. Here:

| | One agent doing everything | claude-team-kit |
|---|---|---|
| **Who checks the work** | The same agent that did it | A different agent. The lead checks the builder, and the planner checks them both. |
| **What counts as proof** | "The tests pass" | A test must be shown to fail on wrong code. Every "I checked this" says how. |
| **Who decides what to build** | The agent fills in the gaps | You do. Your words are saved exactly as you said them. |
| **What is left afterwards** | The code | The code, plus the plan, what had to be true, and the check results |

## What is in version 0.1

**Included:** the team (17 skills and 5 agents), the file templates, a setup skill, the git guard, the file
guard, a context meter, a settings file for the sandbox, and a script that adds the unattended rules to your
user settings.

The **context meter** tells each agent how many tokens it has used so far. The team needs this: it plans each
step to fit in an agent's memory, and an agent that is nearly full has to stop and hand over cleanly. It depends
on a few details of how Claude Code works today, so if a reading does not arrive the agents carry on without it.

**Not included yet:** more checks from the author's own setup (one that stops a file being overwritten
blindly, and a checker for instructions to helper agents).

**How it was tested:** installed as a plugin on a small test project, then run through setup, the git guard,
and one full step of plan, build and check. The merge at the end was not run in that test. The file guard and
the stricter settings were added after that test and have not yet been through a full run. Each guard has
its own test on throwaway folders: 72 cases for the git guard and 57 for the file guard. From a clone of this
repository, run `bash hooks/selftest.sh` and `python3 hooks/selftest_file_guard.py`.

## Read more

- **[The guide](docs/GUIDE.md)** explains the roles, the steps and setup.
- **[The index](docs/INDEX.md)** lists every skill, agent, rule, template and tool, and what each is for.
- [Word list](docs/GLOSSARY.md) for the terms the skills use.
- Found a place where it breaks? Please open an issue. That is the most useful thing you can do.

[MIT license](LICENSE).
