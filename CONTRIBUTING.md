# Contributing

Use synthetic examples. Keep personal records, locations and private configuration out of issues and commits. Submit original work you can share under the [applicable license](LICENSE). Include attribution and identify modifications. Link to primary publications and write in your own words.

For new guides and changed decision rules, start with the [spec workflow](specs/README.md). Use the [source verification checklist](.agents/skills/verify-beekeeping-sources/SKILL.md) for factual reviews. Both are readable without installing any tools.

## Scope and shared references

The [current scope](README.md#beekeeping-approach) is conventional beekeeping and animal husbandry, including active Varroa management and feeding when needed. Explain which observations inform an intervention and what remains uncertain.

Design for hobbyists and sideline beekeepers managing individual colonies. Favor practical package sizes and account for the beekeeper’s ability to return. Exclude bulk dispensing and large-scale treatment workflows. For example, cover Apiguard ready-to-use trays and exclude bulk tubs from treatment choices. Mention an excluded formulation only when needed to prevent a mix-up.

Use Langstroth or equivalent hives as the reference setup. If frame depth, brood chambers, ventilation or another equipment detail affects the decision, verify that detail before applying the example. Avoid transferring frame counts or placement instructions across incompatible designs.

Separate general principles from North Carolina examples and NC State Extension recommendations. Ask for the beekeeper’s location when it affects advice. Use local observations, weather, nectar flows and applicable registrations. A North Carolina calendar or registration cannot establish conditions elsewhere.

For treatment selection, start with the best-supported choice and timing for the colony. Explain the deciding constraint, a viable alternative if one exists, and how to check the outcome. If options are equally suitable, explain the tradeoff. If a critical fact is missing, ask for it. If nothing fits, explain the conflict and preserve any urgency.

Keep verified protective equipment, handling, storage and disposal details in the review record. In routine answers, link to the full label and focus on the treatment decision, return visits and follow-up. Explain specific precautions when requested or when they affect feasibility, such as missing protective equipment or a planned visit during a restricted-entry interval.

Use [Honey bee development](references/honey-bee-development.md) to cross-check brood timelines in examples. Use the [research library](references/README.md) to find university resources and check the regional context. Verify biological claims against the cited publications. When a shared fact changes, review affected guides and examples together. Include the evidence each standalone guide needs in the guide itself.

## Review a change

1. Describe the decision, audience and region. Provide contrasting examples plus a case with missing data. Explain what would change the advice.
2. For each biological change, record who checked it, when, the exact edition, page or section, units, methods, thresholds and exceptions. Cite on the claim line. Preserve disagreement. Check product rules against current local registered labels. Review Varroa guidance yearly and when sources change. Packaging changes alone never advance the check date.
3. Keep the guide self-contained and the plugin free of hooks and scripts. Use one double-quoted string per field in the existing frontmatter layout. Update both manifests, guide versions, attribution links and changelog together.
4. From a clean checkout, install PyYAML in a virtual environment and run `python validate.py`, `claude plugin validate --strict .` and `claude plugin validate --strict plugins/beekeeping`. Follow the README with the absolute checkout path in place of the GitHub repository in each marketplace add command. Record client versions, discovery and invocation results. Compare a wash of 5 in 300 during growth and peak, a board with 180 over three days, and a count with no method or denominator.
5. The maintainer reviews content, provenance, examples, distribution files and test results before release. Publish a new vMAJOR.MINOR.PATCH tag and record its full commit in release notes. Never move a released tag.

## Corrections

For a potentially harmful error, flag the affected version and evidence immediately. Withdraw the guide from the current collection, post a warning in the README and release notes, and issue a reviewed correction under a new version. Tell users to update or remove affected copies. Installed or copied files cannot be recalled.
