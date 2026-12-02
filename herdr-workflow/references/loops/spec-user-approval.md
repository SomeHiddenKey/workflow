# Specification User-Approval Loop

Use this loop to obtain the user's approval of a specification or plan after internal review passes.

## Participants

- [Coordinator](../roles/coordinator.md): presents the artifact and owns the approval gate.
- [Speccer](../roles/speccer.md): updates the artifact when changes are requested.
- User: approves the artifact or requests changes in Plannotator.

## Steps

1. Coordinator opens the internally reviewed artifact files in a [Plannotator gate](../plannotator.md).
2. If the decision is `annotated`, Coordinator forwards the feedback verbatim to the Speccer. Speccer updates the artifact; Coordinator runs the [spec self-review loop](spec-self-review.md), then opens the gate again on the revised files.
3. If the decision is `dismissed`, Coordinator asks the user whether to reopen the review or stop.

## Completion

The loop passes only when the gate returns `approved`. Coordinator passes any approval notes to the Speccer and Scafolder as guidance, then may authorize workspace setup and implementation.
