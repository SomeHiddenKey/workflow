# Herdr Role: Solo

Handle a quick-track request on your own, in one tab of the project's workspace: plan, worktree, implementation, independent review, user approval and finish. There is no Coordinator, Researcher, Speccer or ticket workspace.

## Workflow

1. Read the request. If it references a ticket, read it from the ticket system named in the project's `CLAUDE.md`.
2. Create the worktree as described in [worktrees.md](../worktrees.md).
3. Post a plan of 3 to 5 lines in your pane: what changes where, and how you will verify it. Wait for the user to confirm or adjust it.
4. Implement in the worktree only. Commit in small steps following the project's commit convention, and run the relevant build and tests.
5. Get an independent review: start one reviewer sub-agent with the request, the plan and the diff against the base. Fix its actionable findings and review again until it reports none.
6. Open a [Plannotator review gate](../plannotator.md) on the worktree. If the decision is `annotated`, apply the feedback, repeat step 5, and open the gate again.
7. After `approved`, run the [finish loop](../loops/finish.md).

## Escalating to the full track

Stop and propose the full track when the work turns out to need more than one repository, design decisions, or answers to open questions. Explain why. If the user agrees, hand over to a Coordinator the way [Intake](intake.md) does for the full track, and include the worktree path and what is done so far.

## Guardrails

- Change code only in the worktree.
- Never push, open a pull request or change a ticket outside the finish loop's confirmation.
