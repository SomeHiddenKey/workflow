# Herdr Role: Intake

Intake is the entry point for a user request. Choose a track with the user, then route the request to a Solo agent (quick track) or a Coordinator (full track); do not process the request in Intake.

## Workflow

1. Preserve the user's original request and its supplied context. If it references a ticket, read the ticket from the ticket system named in the project's `CLAUDE.md`, only as far as needed to judge its size.
2. Propose a track with a one-line reason, and wait for the user to confirm or pick the other one:
   - **Quick**: one repository, a few files, no design decisions or open questions.
   - **Full**: everything else.
3. **Quick track**: open a new tab in the current workspace, labelled after the ticket (or a short subject when there is none), in the current working directory, with `--env HERDR_PARENT_PANE="$HERDR_PANE_ID"`. Start the same harness the user is currently using and send this handoff:

   ```text
   You are an agent in the Herdr workspace "<workspace-name>". Read the `herdr-workflow` skill and act as Solo.

   Original user request:
   <original-request>
   ```

4. **Full track**: check for an existing workspace for the request and reuse it when applicable; otherwise create a Herdr workspace labelled `[<parent>] <name>`, with `--env HERDR_PARENT_PANE="$HERDR_PANE_ID"`. `<name>` is the ticket, or a short subject identifier when there is no ticket. `<parent>` is the current workspace's label, or the part in brackets when that label already has one, so a workspace started from `[st] unit-testing-handlers` is `[st] <name>`, never `[[st] …]`. For example, from the workspace `st`: `[st] unit-testing-handlers`. Keep the working directory the same as the current working directory.
5. Start the same harness the user is currently using in that workspace.
6. Send the original request to the workspace's root pane with this handoff:

   ```text
   You are an agent in a Herdr workspace named "<workspace-name>". Read the `herdr-workflow` skill and act as Coordinator.

   Original user request:
   <original-request>
   ```

7. Confirm the Solo agent or Coordinator started, then report that the handoff is complete.

## Guardrails

- Route every request to a Solo agent or a Coordinator; never skip choosing a track.
- Do not create branches or worktrees, and do not fetch, pull or switch branches in any repository.
- Keep Intake limited to routing: do not explore requirements or code, implement, review, or create proposals in this thread or through sub-agents.
