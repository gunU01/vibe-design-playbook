# Evaluate one-command design output

This is a test protocol, not a result. The runnable examples demonstrate decisions; since their answers are visible to the agent, they cannot measure whether the agent generalizes.

1. Freeze two or more unfamiliar target screens and tasks that are not examples from this repository. For each, freeze the same initial files, data, viewport, stack, accessible tools, model and effort. Include a product with strict information density and one with a public-facing first screen. Write task invariants and verify the original behavior independently.
2. In fresh sessions, use the same short command with the old and new playbook revisions. Only the playbook revision may differ. Allow the same time and tools; do not answer aesthetic questions or provide follow-up design hints. Record questions as friction and record builds or verification that could not run.
3. Show reviewers shuffled, unlabeled variants at matching viewport, task and state, without agent narration. Ask what the service does, what they would click next, and which specific word, control or visual detail they would change. Have reviewers attempt the task before asking which design they prefer.
4. Record separately: correct understanding and action choice; task completion and recoverability; unjustified elements or copy with examples; visual hierarchy and craft; scope or accessibility regressions. Do not collapse all of these into a star rating.
5. Treat broken core flows, invented facts or newly inaccessible primary controls as failures even if a variant is preferred. Publish the tested cases, tool limits, reviewer count and disagreements. A handful of examples is directional evidence, not a general guarantee.

A minimal row: case | session revision (hidden from reviewers) | state and viewport | next action named correctly | flow completion | objection with screenshot location | serious regression | follow-up questions. Keep private screenshots and user data out of public reports.
