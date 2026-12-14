# Proposing a guide

Use a spec for a new subject or a change to a decision rule. Editorial fixes, maintenance and packaging can go straight to a focused PR. For urgent withdrawals, follow [Corrections](../CONTRIBUTING.md#corrections) immediately.

Start with the [collection’s scope](../README.md#beekeeping-approach). For decisions that depend on brood age, check [development times](../references/honey-bee-development.md) and include an example where the observation date differs from the biological event.

1. Copy [TEMPLATE.md](TEMPLATE.md) to `NN-short-topic.md` with an unused number. Numbers are stable identifiers and gaps are fine. Open one proposal per PR. Write about the beekeeper’s decision, independent of any record system.
2. Give each requirement and edge case a stable ID. Aim for five to eight main requirements or split the decision. Describe observable outcomes and the evidence needed to justify them. Distinguish candidate sources from passages already checked.
3. Ask for review of scope, examples, limitations and evidence. The maintainer approves by explicitly accepting the proposal or merging its spec PR. Record the approval link in the implementation PR and update the spec status there. Spec approval alone never verifies a claim.
4. In a separate implementation PR, map each ID to a check. For deterministic behavior use repeatable tests where practical. For interpretation, record the synthetic input, expected facts, acceptable alternatives and observed result. Include a failure case that would expose overconfident advice. Say whether a reviewer read the guide or tested an actual assistant answer.
5. Attach the [evidence review](../.agents/skills/verify-beekeeping-sources/SKILL.md) and follow the [contribution checklist](../CONTRIBUTING.md). Keep unresolved rules out of the guide. If the evidence changes the approved decision, return that change for review.

Existing published guides can adopt this workflow when their decision rules next change.
