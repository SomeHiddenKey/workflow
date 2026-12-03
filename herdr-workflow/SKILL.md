---
name: herdr-workflow
description: Use when the user hands over a ticket or change request to implement inside Herdr (quick or full track), or when you have been assigned a Herdr workflow role (Intake, Coordinator, Solo, Researcher, Speccer, Scafolder, Implementor, Reviewer).
---

# Herdr Workflow

Use this skill for Herdr controls, role assignment, and the workspace lifecycle.

## Ground rules

- Every request runs on a track: **quick** (one Solo agent) or **full** (a Coordinator with specialist agents). Intake proposes the track and the user confirms it.
- Code changes happen only in worktrees under the project root, as described in [worktrees.md](references/worktrees.md). Never change, switch or update branches in the user's own checkouts.
- Branch names, commit messages, the ticket system and other project conventions come from the project's `CLAUDE.md` in the project root.
- Every user approval goes through a [Plannotator gate](references/plannotator.md). Only an `approved` decision counts.
- Never push, open a pull request or change a ticket without the user's explicit confirmation, which the [finish loop](references/loops/finish.md) asks for. Never change a ticket's state; report it instead.
- Never delete branches or force-push.

## Tracks

| Track | Use for | Flow |
| --- | --- | --- |
| Quick | One repository, a few files, no design decisions or open questions | Intake opens a tab in the current workspace with a [Solo](references/roles/solo.md) agent: short plan confirmed in the chat, worktree, implementation with build and tests, one independent reviewer sub-agent, Plannotator code review, [finish loop](references/loops/finish.md). Solo escalates to the full track when the work turns out bigger. |
| Full | Everything else | Intake creates a ticket workspace with a Coordinator, who runs research, spec, scaffolding, implementation and review loops with specialist agents, then the [finish loop](references/loops/finish.md). See the workflow example below. |

## Role references

Depending on the role you've been assigned, load the following references:
- **Intake**: [intake.md](references/roles/intake.md)
- **Solo**: [solo.md](references/roles/solo.md) & [worktrees.md](references/worktrees.md) & [user approvals through Plannotator](references/plannotator.md) & [finish loop](references/loops/finish.md)
- **Coordinator**: [coordinator.md](references/roles/coordinator.md) & [user approvals through Plannotator](references/plannotator.md) & [finish loop](references/loops/finish.md) & [research approval loop](references/loops/research-approval.md) & [spec self-review loop](references/loops/spec-self-review.md) & [spec user-approval loop](references/loops/spec-user-approval.md) & [implementation self-review loop](references/loops/implementation-self-review.md) & [implementation user-approval loop](references/loops/implementation-user-approval.md)
- **Researcher**: [researcher.md](references/roles/researcher.md) & [research approval loop](references/loops/research-approval.md) 
- **Speccer**: [speccer.md](references/roles/speccer.md) & [spec self-review loop](references/loops/spec-self-review.md) & [spec user-approval loop](references/loops/spec-user-approval.md)
- **Scafolder**: [scafolder.md](references/roles/scafolder.md) & [worktrees.md](references/worktrees.md)
- **Implementor**: [implementor.md](references/roles/implementor.md) & [implementation self-review loop](references/loops/implementation-self-review.md) & [implementation user-approval loop](references/loops/implementation-user-approval.md)
- **Reviewer**: [reviewer.md](references/roles/reviewer.md) & [spec self-review loop](references/loops/spec-self-review.md) & [implementation self-review loop](references/loops/implementation-self-review.md)

> If no role is assigned, use [Intake](references/roles/intake.md).

## Roles

The role indicates which responsibility you need to take as the agent.

| Role | Reference | Responsibility | Communication flow |
| --- | --- | --- | --- |
| Intake | [intake.md](references/roles/intake.md) | Agrees on a track with the user and routes the request. | Intake -> Solo / Coordinator |
| Solo | [solo.md](references/roles/solo.md) | Handles a quick-track request end to end. | Solo -> User |
| Coordinator | [coordinator.md](references/roles/coordinator.md) | Owns the workspace lifecycle, handoffs, panes, and user approvals. | Coordinator -> Researcher / Speccer / Scafolder / Implementor / Reviewer |
| Researcher | [researcher.md](references/roles/researcher.md) | Identifies affected repositories, impact, risks, and solution options. | Researcher -> Coordinator |
| Speccer | [speccer.md](references/roles/speccer.md) | Produces requested specifications, plans, and execution breakdowns. | Speccer -> Coordinator |
| Scafolder | [scafolder.md](references/roles/scafolder.md) | Prepares the workspace and assigned worktrees. | Scafolder -> Coordinator |
| Implementor | [implementor.md](references/roles/implementor.md) | Implements assigned changes in a repository worktree. | Implementor -> Coordinator |
| Reviewer | [reviewer.md](references/roles/reviewer.md) | Reviews assigned artifacts or code and reports findings. | Reviewer -> Coordinator |

## Loops

Loops indicate how to handle certain steps within the lifecycle of implementing a feature.

| Name | Reference | Description | Load when... |
| --- | --- | --- | --- |
| Research approval loop | [research approval loop](references/loops/research-approval.md) | Researcher and Coordinator collaborate to identify affected repositories, impact, risks, and solution options | To be used when starting a new coordinator session |
| Spec self-review loop | [spec self-review loop](references/loops/spec-self-review.md) | Speccer and Coordinator collaborate to review the produced specifications, plans, and execution breakdowns. | To be used after research |
| Spec user-approval loop | [spec user-approval loop](references/loops/spec-user-approval.md) | Coordinator has the user approve or annotate the produced specifications, plans, and execution breakdowns in Plannotator. | To be used after spec self-review |
| Implementation self-review loop | [implementation self-review loop](references/loops/implementation-self-review.md) | Implementor and Coordinator collaborate to review the implemented changes. | To be used after implementation of spec |
| Implementation user-approval loop | [implementation user-approval loop](references/loops/implementation-user-approval.md) | Coordinator has the user approve or annotate each worktree's changes in Plannotator. | To be used after implementation self-review |
| Finish loop | [finish loop](references/loops/finish.md) | Coordinator or Solo asks the user to confirm, then pushes and opens pull requests, and reports the ticket step left for the user. | To be used after the final user approval, in both tracks |

## Workflow example (full track)

1. Intake agrees on the full track with the user and routes the request to a Coordinator in a new or applicable workspace.
2. Coordinator and Researcher complete the [research approval loop](references/loops/research-approval.md).
3. After approval, Speccer creates the requested artifacts; Coordinator runs the [spec self-review loop](references/loops/spec-self-review.md) and [spec user-approval loop](references/loops/spec-user-approval.md).
4. After spec approval, Scafolder prepares the workspace. When Scafolder is completed, coordinator closes Speccer agent and pane. 
5. Implementors work in assigned repo worktrees, with Reviewers scoped to each worktree and the full workspace. Coordinator runs the [implementation self-review loop](references/loops/implementation-self-review.md) and [implementation user-approval loop](references/loops/implementation-user-approval.md).
6. Coordinator runs the [finish loop](references/loops/finish.md) and reports the pull requests, remaining risks, and the ticket step left for the user.

The role profiles define responsibilities and handoffs. Each loop reference defines its participants, steps, return path, and completion condition.

## Controls

Use the `herdr-tui` skill for all Herdr control. It requires a Herdr TUI session: `test "${HERDR_ENV:-}" = 1`.

### Record who started an agent

Every workspace, tab or pane you create to host an agent records its parent: pass `--env HERDR_PARENT_PANE="$HERDR_PANE_ID"` to `herdr workspace create`, `herdr tab create` or `herdr pane split`. Use your own pane ID, not an agent name: names are cleared when an agent exits, pane IDs are never reused.

The `agent-tree` plugin in [plugin/agent-tree](plugin/agent-tree) reads this variable to show the agents as a tree of who started whom, grouped per tab. Open it with `herdr plugin action invoke open --plugin agent-tree`.

## Communication between agents

Don't rely on reading the terminal output for; Instead, use a shared space where your agents have access have to in order to communicate between them.
- If you are not a coordinator, your output is not supposed to be read by an user. Print the absolute file path instead for the following agent.
