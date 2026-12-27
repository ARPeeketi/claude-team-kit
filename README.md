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

## Install

```
/plugin marketplace add ARPeeketi/claude-team-kit
/plugin install team-kit@claude-team-kit
```

It needs the `superpowers` plugin. If Claude Code does not add it by itself, install that one first.

## The guards: what Claude is not allowed to do

Claude Code already has a sandbox. This kit turns it on and adds its own guards on top.

| Guard | What it stops | When it works |
|---|---|---|
| **Git guard** | Git commands that throw away work you have not committed: `git restore`, `git reset --hard`, `git clean`, the forms of `git checkout` that overwrite files, deleting or force-moving a branch. Every kind of force push. | As soon as the plugin is installed. |
| **Ask first** | Every `git push` and `git merge`, written in any form. Deleting a stash. GitHub commands that change things. | As soon as the plugin is installed. |
| **Sandbox** | Commands that reach outside your project folder. | After setup, when you copy in the settings file. |
| **Rules for running unattended** | Deleting your records. Deleting anything outside the two scratch folders. Pushing or merging without your yes. Logging in to other machines. | After setup, in Claude Code's auto mode. |
| **Limits on the agents** | Only the builder may change your code. Helper agents cannot start more agents. | After setup. |

What it does not do: it is not a jail. The git guard reads the commands Claude types, including ones wrapped in
`bash -c`. It does not follow scripts. The sandbox is the hard wall; the guard catches the common mistake before
it happens. The guard also stops one thing that is not git: test output piped through `head`, `tail` or `grep`,
because that can silently kill the tests.

The guard is active in every project where the plugin is turned on. To switch it off somewhere, disable the
plugin in that project.

## Working without you

- Every agent saves where it is, in files. If a session ends, or Claude's memory of the conversation is cut
  short, it reads its files and carries on.
- It stops and asks you only at real decisions: is this the right scope, may I build, may I merge. One "yes"
  never covers two of them.
- While the agents work, your session checks on them at set times, so a lost message does not stall the work.

## The team: who does what

| Who | What it does |
|---|---|
| **The planner** (your own Claude session) | Agrees the plan with you. Splits the work into steps. Reads every result itself before moving on. |
| **The lead** (an agent, one per step) | Writes down what must be true when the step is done. Checks the builder's detailed plan before any code. Checks the finished code after. |
| **The builder** (an agent, one per step) | Writes the detailed plan and the code. Fixes what the lead finds. |

Each plan is checked by someone who did not write it, and so is the code.

## Three ways to use it

| How much | What you do | Extra cost |
|---|---|---|
| **Only the guards** | Install it. Nothing else. | none |
| **One skill at a time** | `/team-kit:audit` to have work checked hard. `/team-kit:check-claim` to check a number before you trust it. `/team-kit:dispatch-agents` to give helper agents clear, complete instructions. | the usual |
| **The whole team** | Run `/team-kit:setup` once. Then `/team-kit:solo-arc <what you want built>`. | high |

The whole team expects a project folder with your code repositories inside a folder called `repos`. Setup
explains this. The test tool it ships is for Python projects that use pytest.

## What happened on one small request

We asked for this on a small test project: *"add one small function with its first test, and write down the
command that runs the test."*

| What the team did | What that looked like |
|---|---|
| Asked before each big step | Three separate questions: is this the right scope, may I plan, may I build. |
| Used your own words | The requirement quoted the request: *"one test that fails if the function is wrong."* |
| Found a problem before any code | The lead saw that the planned test would also pass a broken function that always answers 5. It wrote that down. |
| Proved the test really works | The test failed when the function was missing, and failed again on four wrong versions of the function. |
| Did not trust "done" | After the build, the lead ran the failing test again by itself and read every result file. |
| Kept a record | The plan, what the lead said must be true, the check results, 7 result files, and 1 small change to the code. |
| What it cost | A lot. The two agents each filled about 150,000 and 170,000 tokens of context, for one line of code. |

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
| **What can go wrong** | Anything the agent is able to run | The guards in the table above |
| **How long it can run** | One sitting | Days or weeks. Each agent can pick up again from its saved files. |

## Who should use the whole team

It uses a lot of tokens. Use it when a mistake would cost you more than the tokens do.

- **Good fit:** you are on one of the large Claude plans, and you work on a real codebase for days or weeks.
- **Bad fit:** quick fixes, small scripts, try-outs, or a small plan.

If the whole team is too much, the guards and the single skills still work on their own.

## What is in this first version

**Included:** the team (17 skills and 5 agents), the file templates, a setup skill, the git guard, a context
meter, and a settings file for the sandbox and the unattended rules.

The **context meter** tells each agent how many tokens it has used so far. The team needs this: it plans each
step to fit in an agent's memory, and an agent that is nearly full has to stop and hand over cleanly. It depends
on a few details of how Claude Code works today, so if a reading does not arrive the agents carry on without it.

**Not included yet:** more guards from the author's own setup (a stricter file guard, and a checker for
instructions to helper agents). Where a skill says something will be stopped and it is not in the table above,
treat it as advice to the agent, not as protection.

**How it was tested:** installed as a plugin on a small test project, then run through setup, the guards, and one
full round of plan, build and check. The guard has its own test: `bash hooks/selftest.sh`.

## Read more

- **[The guide](docs/GUIDE.md)** explains the roles, the steps and setup.
- **[The index](docs/INDEX.md)** lists every skill, agent, rule, template and tool, and what each is for.
- [Word list](docs/GLOSSARY.md) for the terms the skills use.
- Found a place where it breaks? Please open an issue. That is the most useful thing you can do.

[MIT license](LICENSE).
