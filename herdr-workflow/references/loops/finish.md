# Finish Loop

Use this loop after the user's final code approval, in both tracks, to publish the work.

## Participants

- [Coordinator](../roles/coordinator.md) in the full track, or [Solo](../roles/solo.md) in the quick track: prepares and publishes.
- User: confirms or declines.

## Steps

1. For every approved worktree, prepare: the branch, its commits ahead of the base, the pull request's target branch (from the branch structure in the project's `CLAUDE.md`, otherwise the trunk), its title following the project's conventions, and a short description of what changed and why, with the ticket link when there is a ticket.
2. Show the user exactly which branches will be pushed and which pull requests will be opened, and ask for confirmation. Do nothing until the user explicitly confirms; apply any adjustments they ask for first.
3. After confirmation, push each branch with `git push -u origin <branch>`, never to `main` or `master` and never with force. Open each pull request with the hosting provider's skill (`azure-devops-workflows` for Azure DevOps). If no tool can open it, give the user the link to create it.
4. Report the pull request links. If the request came with a ticket, end with what remains for the user: "Still to do: move <ticket> in <ticket system>" plus the ticket link built from the project's `CLAUDE.md`. Without a ticket, leave this line out.

## Completion

The loop ends when the pull requests are open, or when the user declines; then report which branches exist locally and whether they were pushed. Never change the ticket's state; reporting it is enough.
