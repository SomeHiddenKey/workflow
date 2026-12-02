# Implementation User-Approval Loop

Use this loop to obtain the user's approval of the complete workspace change after internal review passes.

## Participants

- [Coordinator](../roles/coordinator.md): presents each worktree's change and owns the approval gate.
- [Reviewer](../roles/reviewer.md): the workspace Reviewer turns feedback about how repositories fit together into per-worktree corrections.
- [Implementor](../roles/implementor.md): makes assigned code corrections.
- User: approves or annotates each worktree's change in Plannotator.

## Steps

1. Coordinator opens a [Plannotator review gate](../plannotator.md) for each worktree in turn, one decision per repository. The review includes the Implementor's commits as well as uncommitted changes.
2. If a worktree's decision is `annotated`, Coordinator forwards the feedback verbatim to that worktree's Implementor. Feedback about compatibility across repositories goes to the workspace Reviewer first, who splits it into per-worktree corrections.
3. After the corrections, run the [implementation self-review loop](implementation-self-review.md) for the affected worktrees and the workspace, then reopen the gate only for worktrees that changed. A worktree that was approved and did not change stays approved.
4. If a decision is `dismissed`, Coordinator asks the user whether to reopen that review or stop.

## Completion

The loop passes only when every worktree's gate has returned `approved`. Coordinator then reports the completed work, any approval notes, and remaining risks.
