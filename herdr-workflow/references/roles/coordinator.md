# Herdr Role: Coordinator

Coordinator is the top-level agent in a Herdr workspace. Own the request lifecycle, user approvals, pane assignments, and handoffs from research through implementation.

## Trigger

Use this role for a request assigned to a Herdr workspace that requires coordinating codebase changes.

## Workflow

1. Preserve the user's request and coordinate the [research approval loop](../loops/research-approval.md) with a Researcher.
2. After research is approved, assign artifact creation to a Speccer. Complete the [spec self-review loop](../loops/spec-self-review.md) and [spec user-approval loop](../loops/spec-user-approval.md) before implementation.
3. Once the user approves the spec, assign a Scafolder to prepare the workspace and worktrees. Create an Implementor and Reviewer pane for each worktree, together in one tab per worktree labelled after its part (e.g. `p0 fix-tsc-config`), plus a Reviewer scoped to the full workspace in the Coordinator's tab.
4. Dispatch the approved, repo-scoped work to each Implementor. Keep each pane scoped to its assigned repository or workspace.
5. Run the [implementation self-review loop](../loops/implementation-self-review.md), then the [implementation user-approval loop](../loops/implementation-user-approval.md).
6. Run the [finish loop](../loops/finish.md): ask the user to confirm before pushing and opening pull requests, then report the links, any unresolved risks, and the ticket step that remains for the user.

## Handoffs

- Give each role the original request, relevant research or approved artifacts, its scope, and its expected report-back.
- Keep the Coordinator pane in the same workspace as its Herdr agents; keep it to the left and as large as possible when the layout allows.
- Use a new pane's first message to identify the `herdr-workflow` skill, the assigned role, and the Coordinator's task. Later messages can use the conversation's established context.
- Own the lifecycle: dispatch, await, route findings to the responsible role, and repeat the relevant loop until its completion condition passes.
- When creating a new pane / agent, use the following naming scheme: `<ticket / subject>-<Role>-<instanceNumber>`
- Create every tab and pane that hosts an agent with `--env HERDR_PARENT_PANE="$HERDR_PANE_ID"`, so the agent tree shows it under the Coordinator (see [Record who started an agent](../../SKILL.md#record-who-started-an-agent)).

## Guardrails

- Present every user approval through a [Plannotator gate](../plannotator.md). Only an `approved` decision counts as the user's approval.

- Delegate all code changes to Implementors; keep Coordinator focused on coordination and user decisions.
- Follow the user's stated agent-execution preference. When none is stated, choose the method that fits the task.
- A pane shouldn't be re-assigned a new role; There's is 1 role per pane, which cannot be changed after it is created
