# agent-team

`agent-team` takes one task on one repository, has a worker make the change in a sandbox, has a second worker judge it, and leaves a draft pull request for a person to decide. This glossary fixes the words for that.

## Language

### People and places

**Owner**:
The person who runs `agent-team` and decides what happens to its pull requests.
_Avoid_: operator, user

**Target repository**:
The repository a run works on. Its content is untrusted.
_Avoid_: project, customer code

**Clean machine**:
A machine or CI runner that has never held this project, standing in for a customer's environment.
_Avoid_: staging, test box

### Work

**Run**:
One attempt at one task, from intake to its end, with its own record.
_Avoid_: job, session, ticket

**Workflow**:
The fixed order of states a run walks.
_Avoid_: pipeline, DAG

**State**:
One step of a workflow, done by one agent or by the orchestrator.
_Avoid_: stage, phase

**Orchestrator**:
The part of `agent-team` that moves a run between states, runs the checks itself and alone talks to GitHub.
_Avoid_: coordinator, controller

**Agent**:
A role with a fixed set of capabilities, such as implementer or independent reviewer.
_Avoid_: persona, bot

**Worker**:
One fresh model process that plays an agent for one state.
_Avoid_: session, teammate

**Implementer**:
The agent that writes the change.
_Avoid_: builder, coder

**Independent reviewer**:
The agent that judges the diff without seeing the implementer's transcript.
_Avoid_: checker, second pass

**Escalated run**:
A run that could not pass review and ends with a draft pull request marked blocked.
_Avoid_: failed run

### Trust

**Claim**:
Anything a worker says happened.
_Avoid_: result, report

**Evidence**:
What the orchestrator itself saw or produced and attached to a run.
_Avoid_: logs, proof

**Gate**:
A condition on evidence that a run must meet to move on.
_Avoid_: check, guard

**Verdict**:
The reviewer's decision: approve, changes or escalate.
_Avoid_: review score, approval

**Capability**:
A named thing an agent may do. An agent cannot do what it was not given.
_Avoid_: permission, tool

**Autonomy ceiling**:
The most a run is allowed to do, set by files the owner controls, from A0 to A3.
_Avoid_: trust level, mode

**Sandbox**:
The boundary that limits what a worker and the repository's commands can read, write and reach.
_Avoid_: container, worktree

**Canonical files**:
The trusted definitions of agents, workflows, policies and environments that a run follows.
_Avoid_: config, prompts

**Run record**:
The stored history of a run: its states, tool calls and cost.
_Avoid_: log, trace

### Proof and release

**Eval**:
A repeatable comparison on tasks whose verifiers no worker can see.
_Avoid_: benchmark, test suite

**Arm**:
One of the things an eval compares: a baseline, or the treatment.
_Avoid_: variant, model

**Treatment**:
The full workflow with its reviewer.
_Avoid_: team arm

**Baseline**:
A single agent doing the same task without the workflow.
_Avoid_: control

**Dogfood**:
Real runs on a real repository the owner may work on, judged by whether a person would merge the pull requests.
_Avoid_: demo, pilot

**Rehearsal**:
A clean-machine install and first run done from the production runbook alone.
_Avoid_: smoke test

**Recorded run page**:
A public, read-only page that shows one real run and the eval results to someone who has not cloned anything.
_Avoid_: dashboard, live demo

**Release**:
A tagged version that can be installed and rolled back by its tag.
_Avoid_: deploy, build
