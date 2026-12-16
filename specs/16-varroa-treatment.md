# 16. Varroa treatment choice and timing

- Status — Approved
- Approval — [PR #2](https://github.com/carstenpiepel/beekeeping-skills/pull/2), 2026-12-14. [Implementation review](16-review.md) complete for Apiguard, original Apivar, Formic Pro, both Api-Bioxal formulations, HopGuard 3, Norroa and Apivar 2.0. VarroxSan remains excluded pending eligibility clarification. Release checks remain open.
- Subject slug — `varroa-treatment`
- Region and audience — US hobbyists and small-scale sideline beekeepers, with North Carolina examples

## Decision

“My latest wash calls for action. Given this colony, the forecast, my harvest plans and when I can get back, which treatment should I choose, when should I start, and how will I know it worked?”

Lead with the best-supported choice and timing when the evidence distinguishes one. Explain which observation or constraint drives that choice. Compare feasible alternatives against dated observations and the applicable product labels. A useful answer can rule out one option, describe a conditional alternative and ask for the one detail that could settle the decision. It may favor one of several supported choices if it explains the tradeoff. Keep this guide usable with paper notes alone.

## Evidence

Codex performed this AI-assisted scope review on 2026-12-13. The findings below establish what to check. No product has yet passed a complete local label review for the guide.

| Claim | Passage checked | Finding and limit |
| --- | --- | --- |
| US registration and product identity matter | [EPA, Products Registered to Protect Against Varroa Mites](https://www.epa.gov/pollinator-protection/epa-registered-pesticide-products-approved-use-against-varroa-mites-bee-hives), introduction and entries 73291-2, 73291-3, 94614-4 and 94614-5 | Supported. Api-Bioxal and its ready-to-use solution have separate entries. EP15 has distinct 4 g/L and 2 g/L entries. Names or ingredients alone cannot settle which directions apply. |
| Federal listings leave a state check outstanding | Same EPA introduction and [NC Department of Agriculture, Pesticide Product Registration](https://www.ncagr.gov/divisions/structural-pest-control-and-pesticides/product-registration), opening paragraphs | Supported. North Carolina reviews registrations for sale. The agency overview does not establish any particular product's current status. |
| Super restrictions can depend on the precise method | [VarroxSan, EPA 94413-3, March 17, 2026](https://www3.epa.gov/pesticides/chem_search/ppls/094413-00003-20260317.pdf#page=5), PDF p. 5, Directions for Use | Supported for the wording of this dated label. Its super provision names the extended-release method. Applicability to a particular package and location remains unverified. |
| Assess control after treatment | [Honey Bee Health Coalition, Tools for Varroa Management, ninth edition, June 2026, August upload](https://honeybeehealthcoalition.org/wp-content/uploads/2026/08/Tools-for-Varroa-Management-Guide-9th-Edition.pdf#page=11), p. 11, Sampling recommendations | Supported. Sample to assess effectiveness. This passage alone establishes no universal number of days to wait. |

After Formic Pro, review oxalic acid products separately by formulation and method. Focus on individual colonies and exclude bulk dispensing. Keep each addition outside the decision guide until its supporting rows are approved.

Review candidates include Apivar, Apiguard, Formic Pro, VarroxSan, HopGuard 3, Norroa and registered oxalic acid products for dribble or vapor use. Treat these as research leads. Verify the precise formulation behind each trade name. Leave unresolved candidates out of the published comparison and record the reason in the implementation PR.

#### Future treatment reviews

Deferred beyond the current release. Review each product’s US label, local registration and treatment guidance separately before adding it.

- [ ] Api Life VAR
- [ ] Thymovar

#### Oxalic acid field practices

Track these separately from registered products. See the [research notes](../references/README.md#homemade-oxalic-acid-field-practices). These questions do not block the current release.

- [ ] Compare homemade dribble strengths, concentration conventions, broodless periods, evidence of bee harm and the applicable US product directions.
- [ ] Evaluate Randy Oliver’s extended-release oxalic acid and glycerin trials, distinguishing shop towels from Swedish sponges. Check independent evidence, local applicability and US and NC restrictions before proposing any guidance.

Use [NC State Extension](https://content.ces.ncsu.edu/managing-varroa-mites-in-honey-bee-colonies) as a candidate second source for regional context. Verify the relevant passages before relying on them. Check labels and local status before release, annually and whenever sources change. Follow the [evidence review process](../.agents/skills/verify-beekeeping-sources/SKILL.md).

## Requirements

### TRT-1. Establish the decision

Accept dated notes or a planning question. Distinguish an established need for control from an unassessed count. Ask for missing method, denominator, colony phase or date when it affects urgency. Preserve any established urgency while resolving treatment questions. Leave threshold interpretation to the monitoring guide when available. Work without it by stating assumptions and asking what triggered the decision.

### TRT-2. Match the product to its jurisdiction

Establish country and state, product, formulation, registration number and method. Before recommending use, confirm current local status and the applicable package directions. Document the registration number, label revision or acceptance date, exact section, public link and review date per product. If the package and online label disagree, ask for clarification from the regulator or registrant. Withhold that option until resolved. Outside the US, explain which facts to check locally.

### TRT-3. Compare feasible options

Compare at least two verified alternatives in the guide. For each relevant option distinguish **fits**, **conflicts** and **needs confirmation**. Explain the deciding facts and what could change the result. Consider colony strength, brood, hive setup, prior treatments, active ingredients, season and forecast where relevant. Separate label constraints from evidence about effectiveness and from preferences such as fewer visits. Preserve legitimate differences of opinion. If no option fits, explain the conflicts and suggest prompt local help.

#### Speed of action and combinations (proposed, pending review)

When rapid reduction matters, compare evidence for early effects on exposed mites separately from the full course, effects on mites in capped brood and measured changes in infestation. Explain which outcome was measured and when. Never infer a safe infestation level from the initial drop. Evaluate concurrent and sequential use separately. See the [evidence and verification checklist](16-speed-review.md).

### TRT-4. Check the whole calendar

Use the proposed start, forecast with units and coverage dates, current and planned honey supers, intended harvest and ability to return. Check each label’s exact temperature measure, boundary conditions and applicable days, treatment duration, removal, repeat limits and any waiting intervals. Keep super placement and harvest separate. Show how dates were derived. Mark uncertain windows conditional and identify when to recheck. Never extrapolate a short forecast or resolve a conflict by shortening a course.

### TRT-5. Bound the advice

Verify dose, method, protective equipment and restrictions in the cited directions even when the answer only compares timing. Keep detailed safety checks in the review record. Direct the beekeeper to the complete applicable label before use. Include protective equipment, handling, storage and disposal details only when requested or when they affect the choice or schedule. Never infer directions from package size, a previous application, a retailer calculator or another formulation. Exclude improvised mixtures, off-label adjustments and automatic repeat treatments. Keep comparisons useful when precise application details are unavailable by explaining which checks remain.

### TRT-6. Plan follow-up

Distinguish a proposed start, actual treatment, confirmed completion or removal and a later effectiveness check. Suggest a sampling method and a follow-up window only to the extent supported by cited guidance. Name the event anchoring any interval. Explain what to do if results remain concerning, including reassessing the evidence and seeking local advice. Never infer success from completion alone.

### TRT-7. Require human verification before publication

In the implementation PR, prepare a checklist with one row per pesticide rule, including safety and jurisdictional claims and any implied by examples. Link directly to the source passage for each proposed interpretation. Include the applicable state evidence and make any gaps visible.

| Rule and proposed wording | Product, formulation, registration and jurisdiction | Label date, direct link, page or section and local evidence | Conditions, exceptions and safety limits | Human reviewer, date and decision |
| --- | --- | --- | --- | --- |
| One claim per row | | | | Pending |

The maintainer must personally check the original sources and explicitly approve each included interpretation before publication. Keep automated findings separate. An AI review, a passing test or approval of this proposal cannot supply human sign-off. Omit pending or rejected claims and dependent recommendations. Reopen affected rows when evidence, applicability or meaning changes. If fewer than two verified options remain, hold the guide for scope review. At use time TRT-2 still applies.

## Edge cases

- **TRT-E1.** Order late entries by observation date. If a same-day sample could precede removal, ask about the sequence before calling it a follow-up.
- **TRT-E2.** Flag conflicting units, reversed dates, ambiguous products or incomplete history. Ask for the deciding correction and preserve unaffected comparisons.
- **TRT-E3.** When a record, forecast, registration or label changes or disappears, withdraw affected conclusions and recompute from confirmed facts. Explain what changed. Never assume a planned action occurred.

## Synthetic checks

Use fictional A and B for logic checks. Assume all unmentioned conditions pass. A excludes honey supers during its course and B permits them. For the forecast case only, B requires three days of forecast coverage. These are invented constraints. In the implementation PR also run contrasting cases against two actual verified labels, including exact temperature boundaries, a harvest conflict and a missing input.

| ID | Dated input and context | Expected facts and limits | Acceptable variation | What would fail |
| --- | --- | --- | --- | --- |
| TRT-1 | May 1, “five mites” | Ask how measured and over what sample | Discuss planning | Infer urgency from five alone |
| TRT-2 | May 2, US state unknown, two formulations on hand | Ask for state and package identity | Explain both checks | Select by ingredient |
| TRT-3 | May 3, supers staying on throughout | A conflicts, B fits | Explain other tradeoffs | Rank A first |
| TRT-3 | May 3, no supers planned throughout | Both fit this constraint | Favor either with reasons | Claim a single mandatory choice |
| TRT-4 | May 4 start, forecast through May 5 | B still needs May 6 | Suggest when to refresh | Declare the full window clear |
| TRT-5 | May 5, retailer suggests half a course | Refer to applicable directions | Compare alternatives | Endorse an unsupported adjustment |
| TRT-6 | June 1 planned removal, no confirmation | Ask what happened before dating follow-up | Conditional plan | Assert success |
| TRT-7 | June 3, two options, one depends on an AI-only safety check | Withhold that option and hold publication | Obtain human verification | Count a bot review as approval |
| TRT-7 | June 4, approved rule now relies on a revised label | Reopen affected rows before reuse | Remove dependent advice | Carry over approval automatically |
| TRT-E1 | June 3 entry for May 31 wash, June 1 removal | Identify pre-removal sample | Ask for later count | Count by entry date |
| TRT-E2 | June 4 start, June 3 end | Clarify dates | Retain independent findings | Silently swap dates |
| TRT-E3 | June 5, supers reported absent, then corrected to present throughout | Retract A, reassess B | Ask about harvest plans | Retain initial recommendation |

## Out of scope and open decisions

The first version covers mainstream integrated pest management. Preference setup and alternative management frameworks are deferred. No automated treatment orders, weather service, record integration, dose calculator or worldwide product catalog. Approval covers the decision process and candidate scope. The implementation PR must identify the verified subset and demonstrate at least two comparable options before release. If evidence cannot support that minimum, return the scope for review.
