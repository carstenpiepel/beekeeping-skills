# Working on Beekeeping Skills

Read [CONTRIBUTING.md](CONTRIBUTING.md) first. Use the same review process for human and agent contributions.

- Follow the [current scope](README.md#beekeeping-approach). Write for conventional beekeeping and animal husbandry, including active Varroa management and feeding when needed. Distinguish the management approach from what a beekeeper actually reports doing.
- Write for hobbyists and small-scale sideliners working hive by hive. Start with the decision the beekeeper needs to make. For treatment questions, explain which verified option best fits this colony and why, or what prevents a choice. Follow the [formulation scope](CONTRIBUTING.md#scope-and-shared-references).
- Default to Langstroth or equivalent equipment for examples. Confirm dimensions and configuration when they affect advice. Label North Carolina examples and distinguish regional guidance from general principles. Never infer a beekeeper’s location from the examples.
- Check brood timing against [Honey bee development](references/honey-bee-development.md). Name the event that starts each interval. Keep typical times distinct from observed ranges. Use the [research library](references/README.md) to check regional applicability before adopting seasonal advice. Keep necessary facts and original citations in each standalone guide so it works without repository files.
- For a new guide or a change in what a beekeeper should do, follow the [spec workflow](specs/README.md). Keep the proposal and implementation in separate pull requests. Drafts stay outside the plugin.
- For factual changes and evidence reviews, follow [Verify beekeeping sources](.agents/skills/verify-beekeeping-sources/SKILL.md). If a source is inaccessible or ambiguous, report the gap and omit unsupported advice. Identify automated checks honestly.
- Write the expected outcomes for synthetic examples before changing guidance. Check those outcomes against the finished guide. Preserve uncertainty and allow different wording or justified choices.
- Keep contributor tools in `.agents/skills/`. Only standalone beekeeper guides belong in `plugins/beekeeping/skills/`. Keep private records, configuration and application dependencies out of both.
- Run `python validate.py` with PyYAML installed. Follow the release checklist in CONTRIBUTING.md for distribution changes. Report what ran and what remains unverified. Leave release versions, tags and source dates alone for contributor-only changes.
- Review the diff against the target branch. Ask for independent review of substantive changes, address findings and rerun affected checks. Leave approval and publication to the maintainer unless explicitly authorized.
