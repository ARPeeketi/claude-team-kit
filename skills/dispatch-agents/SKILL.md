---
name: dispatch-agents
description: Use before you hand any work to another agent - deciding whether to delegate at all, writing the brief, running agents in parallel, or checking what an agent returned.
argument-hint: "[decide | brief | return]"
allowed-tools: Read, Grep, Bash
---

# Dispatching agents

You do the thinking. You read the code, settle every design question, and hand down a finished design. A
worker carries it out faithfully. A worker is never given a design question, never given room to invent, and
never trusted to redesign. A short, vague brief gets shallow work back.

## Two kinds of agent

Know which one you are starting. The rules are different.

**Agent names.** The Agent tool knows this plugin's agents by their full names: `team-kit:gate-lead`,
`team-kit:engineer`, `team-kit:locator`, `team-kit:implementer`, `team-kit:reviewer`. The short names used in
this text and in the other skills mean those.

| | Gate agents | Workers |
|---|---|---|
| Who | `gate-lead` and `engineer` | `locator`, `implementer`, `reviewer`, or a general-purpose agent |
| Started by | the phase-lead or the solo session only | any role or session |
| Lifetime | a whole gate; they wait between steps and are resumed, never restarted while alive | one task, then they stop |
| Model | the top model with the large window | `locator` on the small model, `implementer` and `reviewer` on the mid model |
| Can start agents | within the cap in their brief: `locator`s, a worker that runs prepared test changes, and (the engineer only) an `implementer` for an edit written out word for word | no |
| What you send | the doorbell string, the path of the gate brief, and `WRITE_TO: <its seat file>`. Nothing else. | the full 11-field brief below |

The rest of this skill is about workers. For gate agents it governs only the shape of the start message. A
gate agent is not stopped after a task and does not get the worker lines.

## 1. Decide: do it yourself, or delegate?

Decide by how much judgment the work needs, not by how many lines it is.

**Do it yourself when:**
- the change is already written out word for word, even if it is long;
- it is about ten lines or fewer, in at most two files;
- it is a config, doc or comment edit, a rename, or moving code;
- it is a test run, a diff review, a mutation check, drafting a new file, or interactive debugging;
- an agent has failed and needs unsticking. Never send a second agent into the same failure;
- it is a read under about 500 lines, or any read you need to understand yourself.

**Delegate when:**
- the edit is mechanical but touches many places or files;
- it is a new function or file with its tests, and you have fully designed it first;
- a large, unfamiliar part of the code needs reading. Send a read-only `locator` and get back findings with
  file pointers. This saves the most context.

Reviewers follow the same threshold. Do not start one for a diff you can read in seconds. A reviewer is worth
it on a large or multi-file change, or when a fresh pair of eyes is the point. The gate-lead's audit is never
delegated.

## 2. Size the task

- One function or one file, with its tests, per agent. Never a subsystem.
- List every sub-item. A thin brief with several items in one line loses some of them.
- Be fully prescriptive: exact signatures, return shapes, how names resolve, where the code goes. If you
  cannot write the target state precisely, the design is not finished. Stop and finish it.
- Never put an open design question in a brief.
- If the work is a procedure that a skill already owns (a deploy, a copy-sync, a regeneration), use that
  skill. Look in the project's skills first.
- If a decision rests on a fact about the code that nobody has established yet, the brief says: "no build, no
  deletion, no wiring. Report and hold."
- Agents tend to run out of turns at about thirty. Write several narrow briefs, not one wide one.
- The gate-lead's ten questions apply to a brief wherever its task type calls for them. They live in the
  `gate-contract` skill, under "THE TEN QUESTIONS". Point to them; do not copy them.

**Work in someone else's codebase** (a pull request upstream): read that project's own docs first. Confirm the
change is needed in what they actually ship. Match the shape of their mechanisms, using your own
implementation only as a source of content. Write tests that check behaviour, and no more of them than a
contributor there would.

## 3. The worker brief

Every worker gets all eleven fields.

```
TASK: [one-line goal - ONE task]
FILE: [absolute path(s)]
LINES: [ranges - a hint only; see Anchors]
CURRENT STATE: [quote the code if under 20 lines, otherwise describe it precisely]
TARGET STATE: [exactly what must exist afterwards - signatures, shapes, placement]
WHY: [the reason - it prevents wrong-headed work]
VERIFY: [the exact command or check - its own task's test file and the failing-first check, nothing more]
CONSTRAINTS: [what not to touch; "navigate by symbol name and quoted text; stop on a mismatch"]
WRITE_TO: [absolute path - required; in an arc: records/audits/<arc>/agents/<role>-[g<N>-]<purpose>.md]
WRITE_STAGES: [the points at which it must write - see Persistence]
RETURN: [3 to 5 bullets and the WRITE_TO path; for a locator, the answer as file:line plus quoted text, 30 lines at most]
```

Two lines are mandatory in any brief that asks for an implementation. Nothing checks this for you in this
version, so check it yourself before you send:

- `STOP after this task; do NOT continue into the next task even if obvious.`
- `Do NOT spawn or delegate to other agents; do NOT use the Agent/Task tool; implement everything yourself.`

The brief overrides the plan. If the plan says "run the full suite" and the brief says otherwise, the agent
follows the brief.

## 4. Anchors

A brief goes stale in two ways: the plan changes, and line numbers move. Check every anchor against the
current code immediately before you send the brief. Quote the text. Tell the agent to find its place by symbol
name and quoted text, and to stop if they do not match.

## 5. Tests

- A worker runs the failing-first check and its own task's test file. Nothing else.
- A reviewer runs no tests.
- The engineer runs the failing-first check and the derived set of affected tests for each task, and the
  whole suite once per gate, at the last task. That run is recorded with its log and the commit of every repo
  it ran against, so nobody has to repeat it.

## 6. Persistence

An agent's context can end at any moment. The file is the only thing that survives.

- **Write first.** The agent creates its file at the start, with a header: task, date, IN PROGRESS. It writes
  before each new file, hypothesis or edit, not after. It finishes with COMPLETE and a summary.
- **A `locator` cannot write.** Its WRITE_TO names the file where *you* save its return, word for word, before
  you act on it. Say so in the brief so it does not report a failure. Every other worker writes its own file.
- **One path per agent.** Parallel agents never share a file. Name the path of every file in the brief, not
  only the symbol. Halfway through, check that the file has grown. If not, resume the agent and tell it to
  write.
- **Start agents from the project root.** Agents with project memory find their memory folder from the
  shell's working directory. Never start one from anywhere else.
- **Scratch files** go in `tmp/<agent>-<purpose>/` under the project (a gate agent:
  `tmp/<role>-<arc>-g<N>-<purpose>/`). Never the system `/tmp` for anything that must outlast the moment.
  Nothing under `records/` is ever deleted, so scratch never goes there.
- **Evidence** is copied into `evidence/<arc>/` file by file, by name. Never with a wildcard.
- **Worktrees** go only under `<project>/worktrees/`, created by absolute path. Make one folder that holds
  every repo the run needs, each under its usual folder name:
  - a throwaway set: `worktrees/<arc>-g<N>-<role>/<repo folder>`, each repo detached at the commit being
    checked, removed and pruned before the agent returns;
  - the arc's own set: `worktrees/<arc>/<repo folder>`, owned by the supervisor and removed after the merge.
  A test run uses its own checkout and the copies beside it. Any run you cite must quote the `LOCUS` line from
  its log.
- **Mutation checks** are done live only on a tree your own role commits to: show the changed line from disk,
  undo with the Edit tool, and confirm the file is byte-for-byte restored. On anyone else's tree, use a
  throwaway copy or a detached worktree.
- **Every command names its path**: `git -C <absolute path>`, absolute file arguments. Never rely on the
  shell's current directory. Compare paths with `realpath`.
- **Reuse scripts.** Search `records/tools/README.md` before writing a helper. An agent names any new script
  worth keeping in its return.

**The three worker types**
- `locator`: read-only. It finds things and quotes them. You do the judging. Return of 30 lines at most.
- `implementer`: for an edit you have written out word for word, with its placement and anchors. If the brief
  leaves it a choice, it returns NEEDS_CONTEXT; it does not decide.
- `reviewer`: reads an implementer's output against the design. It never runs test suites, and it is never a
  substitute for the gate-lead's audit.

Prefer these three over a general-purpose agent.

## 7. Which model does what

| Work | Who |
|---|---|
| Finding, searching, reading | `locator`s |
| A mechanical edit in many places, written out word for word | an `implementer` |
| Every edit that needs judgment; all reasoning, design and review | the role itself |

- The only agents on the top model are the two gate agents, started by the phase-lead or the solo session.
- A gate agent is never run on the mid model.
- Do not use fast mode.
- For work across many agents at once, use the Workflow tool, and only when the client has asked for it. Save
  its output into `records/` from inside the script, and read the full result from disk. The chat
  notification is cut short.

## 8. What an agent starts with

An agent receives its definition, the project's CLAUDE.md files, a snapshot of git status, any skills its
definition preloads, and a list of its sibling agents. It does **not** receive this conversation.

- The built-in Explore and Plan agents skip CLAUDE.md and git status. Restate every critical constraint in
  their prompt.
- The agent definitions in this plugin carry the standing rules, so a brief to one of them needs only the
  task-specific fields.
- Path-scoped rules do load inside an agent when it reads a matching file.

**Resume or start fresh?** Resume an agent only when it really needs what it already knows. A gate agent is
always resumed and never started again while it is alive. A message addressed to an agent's id wakes a
finished agent in its own context. A name is not an address.

**Row first, then the message.** When you write a row to your file for another role, the row must be on disk
before you send the doorbell. Send the message in the next tool call, never the same one: calls made together
are not guaranteed to run in order. An acknowledgement is never sent as a message. A doorbell names the id of
the row it is about.

## 9. Parallel work and plans

- Send independent tasks in one message, each with its own WRITE_TO.
- Do not run a search yourself after delegating it.
- For two or more independent tasks, use `superpowers:dispatching-parallel-agents`.
- Carrying out a written plan inside the repos is the engineer's job, task by task. Use
  `superpowers:subagent-driven-development` only for work outside the repos. This skill governs each
  individual hand-off inside either.

## 10. When the agent returns

Judge the code against the design. Passing tests are not the measure.

1. Read the WRITE_TO file in full. The chat return is only a pointer. The exception is a `locator`: its return
   is the deliverable, and you save it to the WRITE_TO path first.
2. In an arc, a `locator`'s facts go into `records/audits/<arc>/ESTABLISHED.md` only after you have checked
   them yourself.
3. Check the actual code against the design you handed down: placement, existing registries and seams,
   signatures, and no redesign.
4. A deviation is either justified against the design or reverted.
5. An agent that moves on to a second task, or starts other agents, is stopped at once.
6. A failed agent is unstuck by you, directly. After more than two failed attempts, stop and ask the client.
7. Pass on research findings only after reading the file, and spot-check the pointers.

## 11. What is enforced, and what is up to you

| Enforced by structure | Yours to check before you send (no guard does it in this version) | Your judgment |
|---|---|---|
| worker definitions have no Agent tool, so they cannot start agents | WRITE_TO on every hand-off | do it yourself or delegate |
| a worker can never start a gate agent | the STOP and no-spawn lines on an implementation brief | task size |
| | the start is from the project root | whether the design is complete |
| | a gate agent gets only the doorbell, the brief path and WRITE_TO | whether the anchors are fresh |
| | the row is on disk before its message is sent | checking what comes back |

## Red flags

| Thought | Reality |
|---|---|
| "The agent can figure out the design." | Then the design is not finished. Finish it first. |
| "Tests pass, so it's done." | Read the code against the design. |
| "The summary says it worked." | The summary is a pointer. Read the file. |
| "I'll send another agent to fix the first one's failure." | Unstick it yourself. |
| "It's faster to give one agent the whole thing." | One task per agent. Big briefs lose items. |
| "Line 240 is where it goes." | Line numbers move. Give the symbol and the quoted text. |
