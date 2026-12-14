# Spec 16 · Publication hold

[Read the candidate](candidates/varroa-treatment/SKILL.md) alongside the [approved requirements](16-varroa-treatment.md). The candidate is outside the released plugin. **Neither option has human approval.** Version 1.1.0 is proposed.

## Maintainer checklist

Codex checked the cited passages on 2026-12-14. This is an AI-assisted review. The maintainer should open each link, compare the exact claim and exceptions with the original, then replace Pending with their name, date and decision. A single signed review can identify multiple rows by ID. Reopen affected rows if the evidence or interpretation changes.

- **G** covers US Apiguard 25% thymol gel, 50 g aluminum trays, EPA 79671-1, September 17, 2024 notification, NC product 20060244.
- **A** covers US Apivar 3.33% amitraz strips, EPA 87243-1, July 15, 2021 acceptance, NC product 20130801. Exclude other registrations.
- **Both** use the state checks below. Open [NPIRS State Public Products][S], explicitly select North Carolina and search each EPA number separately. The search results are form submissions with no stable result link. Both showed regular registrations expiring in 2026. This is dated reference evidence only. Recheck the current package and [NC registration unit][N] before publication and use. The EPA product index matched both identities. The label history service timed out, so verify whether newer directions supersede either cited file.

| ID | Proposed interpretation and limits | Original passage | Human decision |
| --- | --- | --- | --- |
| US1 | Both federal identities match. Check state status independently. | [EPA product list][E], introduction and entries | Pending |
| G1 | NC product 20060244, expiry year 2026. No renewal inferred. | [NC search][S], 79671-1 and [state overview][N] | Pending |
| A1 | NC product 20130801, expiry year 2026. No renewal inferred. | [NC search][S], 87243-1 and [state overview][N] | Pending |
| G2 | Daily maximum below 60°F or above 105°F excluded. Very low activity also excludes use. At equality check separate seasonal advice. | [General information][G4] | Pending |
| G3 | Late summer after harvest with declining brood favored. Severe spring case needs above 60°F. Verify weak-colony combination advice. | [Application procedures and best results][G4] | Pending |
| G4 | Remove surplus supers before use. No treatment during honey flow. | [Restrictions][G4] | Pending |
| G5 | Standard single 50 g tray centered gel up above brood frames, bees need access and at least ¼ inch above. Empty spacer differs from surplus honey super. | [Tray directions][G5] and [access][G4] | Pending |
| G6 | Replace at two weeks, leave until empty and remove when installing supers. Do not transfer bulk duration. | [Tray directions][G5] | Pending |
| G7 | Above 77°F only, separate half-tray option, one half per application, remove residual gel first, repeats only for persistent infestation at 1–2 week intervals up to four applications. No automatic reduction. | [Tray directions][G5] | Pending |
| G8 | After treatment and product removal, immediate super placement permitted. Harvest requires sufficient surplus. | [Withdrawal period][G5] | Pending |
| G9 | NC State describes 60–100°F, at least ½ inch clearance and recommends waiting ten days for supers. Keep this separate from label requirements. | [NC State, Apiguard][C] | Pending |
| G10 | Verify protective eyewear, chemical-resistant gloves, long sleeves and pants, shoes and socks, protected handlers only during application. | [Precautions and PPE][G3] | Pending |
| G11 | Restricted entry for 48 hours. | [Restrictions][G4] | Pending |
| A2 | NC State recommends against Apivar because of resistance. Calendar fit alone cannot justify recommending it. | [NC State, Apivar][C] | Pending |
| A3 | Spring and fall threshold-based use, once per season, at most twice annually. No numeric temperature limit in these directions. | [Timing][A4], [restrictions][A5] | Pending |
| A4 | Follow the frames-of-bees table, one strip per five frames of bees with a two-strip maximum per brood chamber. Check chamber layout before interpreting totals. | [Directions][A4], [restrictions][A5] | Pending |
| A5 | Immediate installation upon opening, strips in brood or cluster, at least two frames apart with both sides accessible. No reuse. | [Directions][A4] | Pending |
| A6 | Remove at 42 days. If bees moved away, reposition for 14 more days. Absolute maximum 56 days. | [Directions][A4] | Pending |
| A7 | No honey supers during treatment. Remove strips two weeks before flow and wait 14 days after removal for supers. | [Timing][A4], [withholding][A5] | Pending |
| A8 | Check coveralls over short sleeves and short pants, socks, footwear and chemical-resistant gloves. Avoid vapor and skin or eye exposure. | [Hazards][A4] | Pending |
| A9 | Check past active ingredients and discuss rotation and local advice. | [Resistance management][A5], [EPA introduction][E] | Pending |
| R1 | Resistance varies across US apiaries. No current national failure rate inferred. | [Rinkevich 2020][R], abstract and results | Pending |
| R2 | Apistan (tau-fluvalinate) resistance is widespread. Susceptible populations can respond. NC State recommends rotation. Exclusion here is editorial. | [HBHC p. 22][HR], [NC State, Apistan][C] | Pending |
| R3 | NC State advises against CheckMite+ (coumaphos) because of wax residues. Resistance also documented. Excluded from options. | [NC State, Checkmite+][C], [HBHC p. 23][HR] | Pending |
| M1 | Use method, denominator and phase to interpret the count. Check effectiveness after completion. A board with more than a few mites warrants an alcohol wash. No universal delay inferred. | [HBHC ninth edition, June 2026, August upload, pp. 10–12][H] | Pending |
| X1 | September 1 with supers staying through September 10 conflicts with both starts. | G4 and A7, [gel][G4], [strips][A5] | Pending |
| X2 | September 1 standard tray replacement September 15. Short forecast leaves later use unresolved. | G2 and G6, [temperature][G4], [schedule][G5] | Pending |
| X3 | September 1 plus 42 or conditionally 56 days gives October 13 or 27. Adding 14 days gives October 27 or November 10 for supers. | A6 and A7, [timing][A4], [withholding][A5] | Pending |

## Evidence gaps and release steps

VarroxSan 94413-3 was excluded. The NC search showed a federal restriction flag that I could not reconcile with the [March 2026 label][V]. Seek regulator clarification before considering it. Formic Pro, HopGuard 3, Api Life Var, Thymovar, Norroa and oxalic acid dribble or vapor products lack a complete paired label and local review here. No conclusion about their suitability follows from omission.

Before promotion, confirm all included rows, remove rejected claims and their dependencies, and hold if fewer than two options remain. Recheck any revised labels and state records. Move the approved guide into the plugin, replace the review banner and branch credit with the approved release attribution, update both manifests, guide versions, attribution links, README and changelog together, and replace the pending-state validator and test with an approved-package check. Follow [release checks](../CONTRIBUTING.md). A merge of this review copy alone does not deliver a new skill. Run `python validate.py` and `python -B -m unittest discover -s tests` to check the release and candidate separately.

## Synthetic review

Codex compared the candidate text to the expected outcomes on 2026-12-14. These are document checks, not live assistant responses. A and B below are the fictional constraints from the spec.

| ID | Input | Expected | Observed in review |
| --- | --- | --- | --- |
| TRT-1 | Five mites | Ask for context | Evidence asks method, sample, phase and date |
| TRT-2 | Two formulations, missing state | Withhold choice | Evidence requires state and exact package |
| TRT-3 | Supers remain | A conflicts, B passes this constraint | Comparison separates individual constraints from overall suitability |
| TRT-3 | Supers absent throughout | Both pass this constraint | Other tradeoffs stay open |
| TRT-4 | May 4 start, forecast through May 5 | May 6 unknown for B | Guidance forbids extrapolation |
| TRT-5 | Retailer suggests half a course | Reject unsupported change | Limits preserve label-specific exceptions |
| TRT-6 | June 1 removal only planned | Ask for actual date | Follow-up separates plan and completion |
| TRT-7 | One AI-only check | Hold | Both options still pending outside plugin |
| TRT-7 | Revised label | Reopen rows | Checklist requires recheck |
| TRT-E1 | May 31 wash entered June 3, June 1 removal | Pre-removal | Evidence orders by observation and follow-up asks about ties |
| TRT-E2 | End June 3 before June 4 start | Clarify | Evidence calls out reversed dates |
| TRT-E3 | Supers corrected to present | Retract A | Evidence requires recalculation |

Additional label checks use the cited editions pending human review. For G, daily maxima of 59 and 106°F conflict. At 60 and 105°F the numeric exclusions alone do not apply. At 60°F the separate spring condition fails. Exactly 77°F fails the above-77°F condition. A has no corresponding numeric test. Check X1–X3 for harvest conflict, missing forecast and both possible removal dates. The comparison does not establish that either option fits a real hive.

[E]: https://www.epa.gov/pollinator-protection/epa-registered-pesticide-products-approved-use-against-varroa-mites-bee-hives
[N]: https://www.ncagr.gov/divisions/structural-pest-control-and-pesticides/product-registration
[S]: https://www.npirs.org/state/state_menu.aspx?state=NC
[G3]: https://www3.epa.gov/pesticides/chem_search/ppls/079671-00001-20240917.pdf#page=3
[G4]: https://www3.epa.gov/pesticides/chem_search/ppls/079671-00001-20240917.pdf#page=4
[G5]: https://www3.epa.gov/pesticides/chem_search/ppls/079671-00001-20240917.pdf#page=5
[A4]: https://www3.epa.gov/pesticides/chem_search/ppls/087243-00001-20210715.pdf#page=4
[A5]: https://www3.epa.gov/pesticides/chem_search/ppls/087243-00001-20210715.pdf#page=5
[H]: https://honeybeehealthcoalition.org/wp-content/uploads/2026/08/Tools-for-Varroa-Management-Guide-9th-Edition.pdf#page=10
[C]: https://content.ces.ncsu.edu/managing-varroa-mites-in-honey-bee-colonies
[V]: https://www3.epa.gov/pesticides/chem_search/ppls/094413-00003-20260317.pdf#page=5
[HR]: https://honeybeehealthcoalition.org/wp-content/uploads/2026/08/Tools-for-Varroa-Management-Guide-9th-Edition.pdf#page=22
[R]: https://doi.org/10.1371/journal.pone.0227264

## Client delivery check

On 2026-12-14 Codex CLI 0.177.4 and Claude Code 2.1.170 installed a temporary two-guide package in isolated profiles. Both qualified invocations delivered the complete candidate body through the final citation to a local receiver. It returned an intentional error before any model inference. This tests delivery only. An earlier, longer copy was truncated by Codex. Repeat the full-body comparison after edits. Keep the plugin schema URL at its supported version when changing the collection version.
