# User Approvals Through Plannotator

Every user-approval step in this workflow (research, specification, implementation) is shown to the user in Plannotator: a browser review UI that returns an explicit decision plus the user's line-level annotations. Only the Coordinator opens these sessions.

## Opening a gate

- If you have a `plannotator` tool, call it with `"gate": true` instead of the CLI commands below.
- A session blocks until the user decides, which can take an hour or more. In Claude Code, run the command with `run_in_background` and a `timeout` of `7200000`, then wait for it to finish. Never kill a session to move on. If one stops on a time limit, run the same command again; the user's draft annotations are restored.
- Before opening it, tell the user in the Coordinator pane what is up for review. The browser tab opens on its own, and the session URL is also printed on stderr.
- Label every session with `--title "<workspace> · <stage>"`.

| Stage | Command |
| --- | --- |
| Research findings | `plannotator annotate <findings.md> --gate --json --title "<workspace> · research"` |
| Specification or plan | `plannotator annotate <file.md> [<file.md> ...] --gate --json --title "<workspace> · spec"` (several files form one review with one decision) |
| Implementation | Per worktree: `plannotator review <worktree-path> --gate --json --title "<workspace> · <repo>"` |

For implementation reviews, the default diff is everything the branch adds compared to the trunk, including uncommitted changes, so commits the Implementor already made are part of the review. Pass `--base <ref>` only when the worktree's branch started from something other than the trunk.

## Reading the result

Decide only on the JSON `decision` field, never on the wording of the text:

- `approved`: the step passes. Any notes in `feedback` (annotate) or `message` (review) are non-blocking guidance; pass them on to the responsible role.
- `annotated`: the user requests changes. Forward the `feedback` or `message` text verbatim to the responsible role; it references the exact lines and files.
- `dismissed`: the user closed the session without deciding. This is not an approval. Ask the user in the Coordinator pane whether to reopen it or stop.

## Questions for the user

Put decisions only the user can make into the artifact as `:::question` blocks before opening the gate. The answers come back at the top of the feedback.

## Fallback

If `plannotator` is not available or fails to start (an error instead of a decision record), say so in the Coordinator pane, present the artifact there, and wait for the user's explicit approval in the chat.
