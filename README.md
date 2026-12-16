# Beekeeping Skills

Ask about an observation from a notebook, spreadsheet or inspection record. Each guide explains the evidence, its limits and where to check the original advice. No account or connection to a record system is needed.

**Try it.** “On June 4 an alcohol wash found 5 mites in 300 bees. The colony was still growing. What would change if it had already peaked?”

[Varroa monitoring](plugins/beekeeping/skills/varroa-monitoring/SKILL.md) covers bee samples, sticky boards and decisions about checking again. It compares US guidance with North Carolina recommendations. Tell your assistant where you keep bees and ask it to show the sources. Check local applicability before acting.

[Varroa treatment](plugins/beekeeping/skills/varroa-treatment/SKILL.md) helps US beekeepers choose a treatment and start date for one colony. Include your state, brood, honey supers, forecast, previous treatments and when you can return.

**Before treating**, check the current package label and state registration. The [review record](specs/16-review.md) documents North Carolina checks from December 14–16, 2026. We could not confirm whether the reviewed Norroa and Apivar 2.0 labels were the latest editions. The guide withholds either option until the applicable directions are confirmed. VarroxSan is excluded pending clarification of conflicting registration information.

## Beekeeping approach

These skills are for hobbyists and sideline beekeepers who manage a small number of colonies individually. We focus on decisions you can make at a single hive with your own observations, equipment and time for return visits.

Our examples generally assume Langstroth hives or equivalent equipment. Many examples draw on North Carolina conditions and NC State Extension guidance. Tell the assistant where you keep bees and how your hive is set up so it can account for local seasons, regulations and equipment differences.

For now, these skills cover conventional beekeeping and animal husbandry. We assume the beekeeper actively monitors and manages Varroa and feeds colonies when needed. The current release covers Varroa monitoring and treatment selection. Feeding guidance is planned.

For a quick refresher, see [Honey bee development](references/honey-bee-development.md). It explains how to count from egg laying to adult emergence for workers, drones and queens. The [research library](references/README.md) also links to the University of Guelph and University of Florida beekeeping programs. These resources live in the repository, outside the installed plugin.

## Choose one installation

**Standalone.** Copy the entire `varroa-monitoring` or `varroa-treatment` folder from [skills](plugins/beekeeping/skills) into your client's skills directory. Keep `products.md` alongside the treatment guide. Keep the notices with the guide. Start a fresh chat and select the skill. Replace that folder to update it or remove it to uninstall.

**Codex.** Register the marketplace and install the plugin.

```sh
codex plugin marketplace add carstenpiepel/beekeeping-skills
codex plugin add beekeeping@beekeeping-skills
codex plugin list --json
```

In a new chat, start the question with `$beekeeping:varroa-monitoring` or `$beekeeping:varroa-treatment`. To update, run `codex plugin marketplace upgrade beekeeping-skills` and reinstall the plugin. To uninstall, use `codex plugin remove beekeeping@beekeeping-skills` then `codex plugin marketplace remove beekeeping-skills`.

**Claude Code.** Register the same collection.

```sh
claude plugin marketplace add carstenpiepel/beekeeping-skills
claude plugin install beekeeping@beekeeping-skills
claude plugin details beekeeping
```

Start a new session and enter `/beekeeping:varroa-monitoring` or `/beekeeping:varroa-treatment` followed by your question. Update with `claude plugin marketplace update beekeeping-skills` and `claude plugin update beekeeping@beekeeping-skills`. Uninstall with `claude plugin uninstall beekeeping@beekeeping-skills` and `claude plugin marketplace remove beekeeping-skills`.

## Check your version

The last command in each installation block reports the installed plugin version. A copied guide lists its version at the top of SKILL.md. Compare with the [changelog](CHANGELOG.md). The source check date describes the evidence review, independent of package updates.

See [contributing](CONTRIBUTING.md) for review and corrections. Original guides and examples use [CC BY-SA 4.0](LICENSES/CC-BY-SA-4.0.txt). Software uses [MIT](LICENSES/MIT.txt). See [license scope](LICENSE).
