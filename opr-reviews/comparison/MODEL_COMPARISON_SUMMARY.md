# OpenPaperReviewer model comparison: summary report

2026-12-15

## Summary

**For routine reviews, use Sonnet 5.5 at medium or high effort without technique cards, at $3.50–5.50 a paper. For a review that matters, use Sonnet 5.5 at xhigh effort, at about $11. The biggest remaining weakness is severity, and it is a method problem: every setting over-rated it, so the fix belongs in OPR v0.2.**

We reviewed the five most problematic of our test papers with eight configurations (two Opus 5.5, six Sonnet 5.5), then had an independent Fable 5.2 grader (`claude-fable-5-2`, high effort) judge every issue the reviews raised and grade each review blind.

- **\[data\] No setting invented problems.** The grader judged 118 of the 119 merged Major-or-Critical issues real and could not decide the last one.
- **\[data\] Every setting over-rates severity.** About 40% of each review's Major findings are Minor by the grader's standard, and the reviews gave 18–32 Critical ratings against the grader's 5.
- **\[data\] Effort buys judgement more than coverage.** Grader scores were 5.8–6.8 out of 10 at medium and high effort and 7.5–8.1 for Opus 5.5 high, Sonnet 5.5 xhigh and Sonnet 5.5 max. Recall of the grader's Major issues ran 76–91%.
- **\[data\] Identical runs differ.** The same setting run twice differed by 9 points of recall and 0.4 of score, so most smaller differences between settings are noise.
- **\[data\] Technique cards didn't help.** The card-using Sonnet 5.5 run scored lowest, at 20% higher cost.
- **\[data\] Sonnet 5.5 matches Opus 5.5 at half the price at medium effort.** Opus 5.5 high scores well, but costs about $2 more than Sonnet 5.5 xhigh for about the same score.

Three conclusions I gave you earlier were wrong by this check, and are corrected under "What the results mean". In short: Opus 5.5 high is a good second opinion, xhigh is worth using for important reviews, and merging two cheap runs does not beat one xhigh run.

## What we tested

**Papers.** Ten recent arXiv condensed-matter experimental preprints, chosen from the 131 papers reviewed in rounds 1–4. Selection was deliberately skewed toward problem papers: the five with the worst issue scores in the original Opus 5.5 reviews, four spread through the middle, and one that came out clean. Most of this report uses the five worst, because only those got every configuration:

| arXiv | Paper |
| --- | --- |
| 2612.16445 | Rashba splitting at the SrTaO₃/SrTiO₃ interface |
| 2610.36482 | Nano-Nb Josephson arrays in a Cu matrix |
| 2609.13568 | ZrN thin films |
| 2611.28395 | Magneto-structural criticality in Sr₂IrO₄ |
| 2612.07675 | DyPtSb magnetotransport and optics |

**Configurations.** Every review ran OPR v0.1.0 (commit e9d91da) as one agent per paper. "No cards" means the technique and claim cards were removed from the skill, and the agent was told none are installed; the seven core cards stayed.

| Label used below | Model | Effort | Technique cards | Papers |
| --- | --- | --- | --- | --- |
| Opus 5.5 medium | Opus 5.5 | medium | yes | 10 |
| Opus 5.5 high | Opus 5.5 | high | no | 5 worst |
| Sonnet 5.5 medium + cards | Sonnet 5.5 | medium | yes | 10 |
| Sonnet 5.5 medium | Sonnet 5.5 | medium | no | 10 |
| Sonnet 5.5 high | Sonnet 5.5 | high | no | 10 |
| Sonnet 5.5 high (repeat) | Sonnet 5.5 | high | no | 10 |
| Sonnet 5.5 xhigh | Sonnet 5.5 | xhigh | no | 10 |
| Sonnet 5.5 max | Sonnet 5.5 | max | no | 5 worst |

The Opus 5.5 medium reviews are the original round 1–4 reviews. Every other configuration ran in a fresh sandbox holding only a clean copy of the skill and the PDFs; I audited every tool call in every transcript for reads outside the sandbox, git or GitHub access, or earlier results, and found none.

**Three ways of scoring the reviews.**

1. **Cost**, from each agent's recorded token use at API list prices.
2. **Cross-review matching.** A fresh judge per paper, shown the reviews under random letters, merged every Major or Critical finding into one list of distinct issues and recorded how each review rated each one. From that came recall (the share of issues most reviews agree on that a given review raised), unique catches, and how often two reviews agree. This measures agreement, not correctness.
3. **An independent grader.** A Fable 5.2 agent at high effort, one per paper, with the PDF. It first judged every issue on the merged list on its merits (valid, valid but overstated, partly valid, not valid) and gave its own severity, re-reading figures and redoing arithmetic where needed. It then graded the eight reviews against those verdicts, still blind to which model and effort produced which. This is the only measure of correctness here, and it comes from one model, not a person.

## Cost per paper

![Cost per paper](fable_eval/charts/cost_per_paper.png)

**\[calc\]** Sonnet 5.5 costs about half as much as Opus 5.5 at the same effort, matching the 2:1 price ratio; token volumes are similar. Effort costs more than model: each step up in effort roughly doubles the cost, almost entirely from more turns at a similar cost per turn. On all ten papers the Sonnet 5.5 means were medium $3.10, high $5.07 and xhigh $10.81.

Two things inflate the top end. The usage limit interrupted all five max runs and half of the xhigh runs, and resuming reloads context; that accounts for about 6% of the max cost. Dropping the technique cards saved about $0.80 a paper, about 20%, mostly because the runs took fewer turns rather than because the cards are long.

The Fable 5.2 grading itself used 170–270k tokens per paper. I didn't price it, because I don't have a verified Fable 5.2 price.

## Quality and run-to-run noise

**\[data\] No setting raised false issues.** The grader judged 118 of the 119 merged issues to be real (97 valid, 15 valid but overstated, 6 partly valid) and could not decide one. No Major or Critical finding in any of the 40 reviews was judged not valid. The nearest miss is example 5 below: rated partly valid, because its main objection was wrong and only a side request stood. Across these five papers, invented problems were not the failure mode.

**\[data\] Every setting over-rates severity.** The grader put 50 issues at Major and 5 at Critical; the other 64 were Minor. Each review rated about 40% of its Major-or-Critical findings as Minor-level by the grader's standard, and gave 18–32 Critical ratings across the five papers, against the grader's 5. Every review found all 5 of the grader's Critical issues. The grader called 26 of the 40 reviews harsh (one of them "slightly harsh"), 13 about right and 1 lenient.

![Grader score against cost](fable_eval/charts/score_vs_cost.png)

|  | Opus 5.5 medium | Opus 5.5 high | Sonnet 5.5 medium + cards | Sonnet 5.5 medium | Sonnet 5.5 high | Sonnet 5.5 high (repeat) | Sonnet 5.5 xhigh | Sonnet 5.5 max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Grader's 55 Major/Critical issues found at Major+ | 43 (78%) | 46 (84%) | 42 (76%) | 45 (82%) | 48 (87%) | 43 (78%) | 50 (91%) | 50 (91%) |
| Share of its own Major+ findings the grader also puts at Major+ | 63% | 61% | 55% | 60% | 60% | 61% | 59% | 57% |
| Critical ratings given (grader: 5) | 32 | 25 | 22 | 26 | 22 | 18 | 22 | 22 |
| Mean rank among the 8 (1 = best) | 5.6 | 3.2 | 6.2 | 6.4 | 4.2 | 5.6 | 3.0 | 1.8 |

**\[calc\] The noise floor is about 9 points of recall.** The two identical Sonnet 5.5 high runs found 87% and 78% of the grader's Major issues; a bootstrap over papers puts that difference at 0 to 15 points (80% interval). Their mean scores differ by 0.4. So only the extremes separate: Sonnet 5.5 xhigh and max (91%) against Sonnet 5.5 medium with cards and Opus 5.5 medium (76–78%). Medium against high (5 points, interval −4 to +13) and Opus 5.5 high against Sonnet 5.5 high (−4 points, −11 to +4) cannot be told apart.

**\[data\] Scores separate the settings more than recall does.** Per the grader's comparison notes, what puts a review at the top is checking the figures against each other and against the text (a resistance criterion that doesn't match its own plot, a phase diagram 1.5–2 K off the curves it came from), recomputing the paper's numbers, and conceding what the data do support. Coverage of the obvious problems was nearly the same everywhere. Ranks per paper still swing widely: Sonnet 5.5 xhigh came first on two papers and last on one.

**\[data\] One-off catches are real but minor.** Of the 31 issues that only one or two reviews raised at Major or above, 30 are real, but the grader rates only 4 of them Major. Of the 63 issues that six to eight reviews raised, it rates 44 Major or Critical.

**\[calc\] Two runs merged help less than one higher-effort run.** Merging the two Sonnet 5.5 high runs finds 89% of the grader's Major issues, merging Sonnet 5.5 medium with and without cards 87%, and one xhigh or max run 91%. The best pair tried was Sonnet 5.5 high plus Opus 5.5 high, at 95% for about $19 a paper. This partly reverses the cross-review result, which favoured merging; that result used an issue list defined by the same reviews.

## Example issues and how each setting handled them

Eight issues chosen to show the range: two every review got right, one where severity jittered, three that most reviews missed or got wrong, and one that only a couple caught. Each cell is the severity the review gave; "noted" means it covered the point without rating it, and — means it did not raise it. The first column is the grader's verdict.

| Issue | Grader | Opus 5.5 medium | Opus 5.5 high | Sonnet 5.5 medium + cards | Sonnet 5.5 medium | Sonnet 5.5 high | Sonnet 5.5 high (repeat) | Sonnet 5.5 xhigh | Sonnet 5.5 max |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1. SrTaO₃/SrTiO₃: "weak antilocalization" is classical in size | Critical | Critical | Critical | Critical | Critical | Critical | Critical | Critical | Critical |
| 2. ZrN: Mott hopping fit with T₀ far below the fit temperatures | Critical | Critical | Critical | Critical | Critical | Critical | Major | Critical | Critical |
| 3. Nano-Nb: 24 Oe period read from the model curve | Major | Critical | Critical | Critical | Critical | Critical | Major | Critical | Minor |
| 4. DyPtSb: two-fold AMR term is symmetry-forbidden | Major | Critical | Major | — | — | noted | noted | — | Major |
| 5. DyPtSb: "the C4 sign reversal is not robust" | Minor; the objection is wrong | — | — | Major | Major | noted | — | noted | — |
| 6. ZrN: Hᶜ₂ points don't sit at the stated 50% crossings | Major | — | Major | — | — | — | — | — | Minor |
| 7. Sr₂IrO₄: 3D exponent from a fit far outside the critical region | Major | Minor | Minor | — | — | — | Minor | Major | Major |
| 8. Sr₂IrO₄: T\_N and T\_3D quoted inconsistently | Minor | — | Major | Minor | Minor | Minor | Minor | Minor | Major |

**1. The easy case.** **\[data\]** The paper fits its low-field magnetoconductance with the Hikami–Larkin–Nagaoka formula and calls it weak antilocalization. **\[calc\]** The grader reworked the sizes: the fitted correction is about 45% of the total conductivity, roughly 9×10⁵ times e²/πh per sheet, so it is classical multi-carrier magnetoresistance, not a quantum correction. All eight reviews made this their top finding. Glaring, quantitative errors like this one are caught by every setting.

**2. Severity jitter.** **\[data\]** The ZrN paper fits 3D Mott variable-range hopping at 5–50 K with fitted T₀ between 6×10⁻⁵ and 0.65 K, so (T₀/T)^1/4 < 1 everywhere and the hop length is shorter than the localization length; the fit only parametrises a \~15% resistance rise. Every review found it. Seven rated it Critical and the repeat Sonnet 5.5 high run rated it Major. The same configuration, run twice, does not reliably give the same severity.

**3. Inflation, and one outlier.** **\[calc\]** The text says the 24 Oe oscillation period was read from the model curve, and the printed parameter ζ = 0.065 gives 2π/0.065 ≈ 97 Oe, not 24. The grader calls this a real Major problem. Six reviews rated it Critical, which is the typical one-step inflation, and Sonnet 5.5 max alone rated it Minor. Max's best overall score did not stop it misjudging this one.

**4. A physics catch most reviews missed.** **\[data\]** For current along \[010\] with the field rotated in a cube face, the mirror symmetry of the cubic crystal plus Onsager reciprocity forbid a cos 2θ term in the paramagnetic state. Yet the paper's two-fold term is 3–4% of ρ and dominant at low field above T\_N, and the paper never considers misalignment, demagnetization or strain. Only Opus 5.5 medium, Opus 5.5 high and Sonnet 5.5 max raised it. Both Sonnet 5.5 high runs passed the claim as Supported. This is the kind of check the technique cards were meant to supply, but the two card-using reviews split on it (Opus 5.5 medium raised it, Sonnet 5.5 medium + cards did not).

**5. A confident objection that doesn't hold.** **\[data\]** Two medium-effort Sonnet 5.5 reviews rated as Major the objection that the four-fold AMR sign change near 4 T is a fitting artefact of a free phase. The grader read the raw ρ(θ) curves: at 2 K the maxima sit near 55/125° at 2–3 T and at 0/90/180° at 5–9 T, a 45° shift, so the reversal is in the data. Only the request to state the phase convention stands. This is one of the few cases where a review was wrong on substance, and it came from the cheapest settings.

**6. Figure measurement.** **\[data\]** The ZrN paper says its Hᶜ₂(T) points are the midpoints of the resistive transitions. By pixel measurement they sit at about 66–82% of the normal resistance, and the criterion drifts with field. Only Opus 5.5 high raised this at Major; Sonnet 5.5 max noted it as Minor. This is the cross-figure checking the grader identified as what separates the best reviews.

**7. Literature check.** **\[data\]** The Sr₂IrO₄ paper presents β = 0.334 ± 0.007 for 3D order from a fit spanning 100–227 K, reduced temperature up to 0.56, without reconciling it with the published β = 0.195(4) for the same order parameter in its own ref. \[25\]. Only Sonnet 5.5 xhigh and max rated it Major. Three reviews saw it as Minor, and three missed it.

**8. A real but minor unique catch.** **\[data\]** T\_N appears as 240, 243.26, 244 and 240.38 K across the text and tables, with fit errors of ±0.03 K on a \~5 K temperature grid. Opus 5.5 high and Sonnet 5.5 max rated this Major; the grader agrees it is real but calls it sloppy rather than damaging, because the transitions are visible in the data. This is typical of the issues only one or two reviews raise at Major.

## What the results mean

**Model.** **\[data\]** At medium effort Sonnet 5.5 matched Opus 5.5 for half the price: grader score 6.2 for both, recall 82% against 78%. At high effort Opus 5.5 did better than either Sonnet 5.5 high run (score 7.5 against 6.8 and 6.4) while finding about as many of the grader's Major issues (84% against 87% and 78%). So Opus 5.5's edge, where there is one, is in judgement rather than coverage, and it costs 2.5× as much.

**Effort.** **\[data\]** Effort matters more for judgement than for coverage. Medium and high scored 5.8–6.8; Opus 5.5 high, Sonnet 5.5 xhigh and Sonnet 5.5 max scored 7.5–8.1. That gap of 1–1.5 points is larger than the 0.4 between the two identical runs, but the standard errors are 0.2–0.7 on five papers, so it is moderate evidence, not proof. Recall rises less clearly with effort: 76–87% at medium and high, 91% at xhigh and max, against a run-to-run spread of about 9 points.

**Technique cards.** **\[data\]** The cards did not help. Sonnet 5.5 medium with cards had the lowest score (5.8) and recall (76%) of all eight settings, against 6.2 and 82% without them. That difference is within noise, but it is in the wrong direction for a feature that costs 20% more per review. Of the two physics catches the cards might have supplied (example 4), the card-using Sonnet 5.5 run missed it.

**Severity is a method problem, not a model problem.** **\[data\]** Every setting rated about 40% of its Major findings at what the grader calls Minor, and every setting gave 18–32 Critical ratings against the grader's 5. Opus 5.5 medium gave the most Critical ratings (32). No model or effort level fixed this, so the fix belongs in the OPR standard (next section). Per the grader, the most common over-rating was treating caveats the authors already state as Major findings.

**Corrections to what I told you earlier.** Three earlier conclusions don't survive the grader's check.

- I said Opus 5.5 at high effort was not worth it even as a second opinion. By the grader it is one of the three best settings, and Sonnet 5.5 high plus Opus 5.5 high was the best combination tried (95% recall at about $19 a paper). It is still poor value against Sonnet 5.5 xhigh, which scored about the same for $2 less.
- I recommended never using xhigh or max. By the grader, xhigh and max are the two highest-scoring Sonnet 5.5 settings. Max is still poor value (+0.5 over xhigh for 2.4× the cost); xhigh is a reasonable choice when a review matters.
- I said two cheap runs merged beat one expensive run. Against the grader's issue list they don't: two Sonnet 5.5 high runs merged find 89%, one xhigh run 91%. The earlier result came from an issue list defined by the same reviews, which favours merging.

**What I'd use now \[spec\].** For routine screening, Sonnet 5.5 at medium or high effort without cards, at $3.50–5.50 a paper; the two can't be told apart here. For a review that matters, Sonnet 5.5 at xhigh, at about $11. Either way, treat severity as provisional until the calibration changes below are in, and count a Critical finding as firm only if a person agrees.

## Recommended modifications for OPR v0.2

Ordered by expected effect on quality, then cost. The evidence column says what in this testing supports each one; items marked **\[spec\]** are my judgement without a direct test.

### Quality

| # | Change | Evidence | Cost effect |
| --- | --- | --- | --- |
| 1 | **Anchored severity scale.** Define each level by a test: Critical = the headline claim falls if this is right; Major = a headline claim needs a material change; Minor = a caveat, or a fix that leaves the conclusion standing. Caveats the authors already state are at most Minor. | Every setting rated \~40% of its Major findings at Minor level, and gave 18–32 Criticals against the grader's 5. The grader's most common complaint was self-declared caveats rated Major. | None |
| 2 | **Independent verification pass in Phase 7.** Run Phase 7 as a separate agent, without the review's reasoning, that checks each Major and Critical finding on its merits and re-rates severity, as the grader did. If that can't be done, the standard should say plainly that the same-context check is weaker. | Paper agents had no sub-agent tool, so Phase 7 never ran in a fresh context. The grader's pass found severity errors in every review and one substantive error (example 5). | +$1–2 a paper \[spec\] |
| 3 | **Apply the headline-severity rule in Phase 3**, when the verdict is given, not as a validator failure at the end. | 131 of 132 original runs failed the validator at least once, and after-the-fact severity changes were frequent. | −$0.4–0.6 |
| 4 | **Cross-figure consistency step.** For each headline quantity, compare the values in figures, tables and text against each other, measuring figures where needed, and record the reading uncertainty. | Figure-level cross-checks were what put a review at the top on four of the five papers (example 6). | Small |
| 5 | **Symmetry and first-principles check for headline observations.** One generic prompt: is the observation allowed by the stated geometry and symmetry, and is it the right size for the claimed mechanism? | Examples 1, 2 and 4: order-of-magnitude and symmetry failures were the most damaging problems, and the symmetry one was missed by five of eight settings. | Small |
| 6 | **Concession step.** Before finalising an objection, state what the data do support. | The best reviews conceded supported points (the hole-like Hall term, the C4 reversal); the one substantive error was an objection that failed this test. | Small |
| 7 | **Fetch the published Supplementary Information** when the arXiv version lacks it, and flag when the decisive data are in it. | 145 claims were Cannot Evaluate in rounds 1–3 for want of the SI. | Small |

### Cost and simplification

| # | Change | Evidence | Cost effect |
| --- | --- | --- | --- |
| 8 | **Drop technique cards from the default install**; keep the 7 core cards. Make the technique cards an optional add-on until a test shows they help. | Sonnet 5.5 with cards scored lowest (5.8) and found fewest of the grader's issues; cards cost 20% more per review. | −$0.8 (Sonnet 5.5) |
| 9 | **Light pass for tier-1 claims**, but still recompute numbers and check units and internal consistency. | Tier-1 claims are half the registry but about one Major issue per paper, mostly numerical. | −$0.5–1.0 |
| 10 | **Script the mechanical parts of Phase 7**: quote matching, counts, building claims.json. Keep figure re-reads and the defence pass as model work. | Phase 7 is 25% of the cost; most of its corrections were bookkeeping. | −$0.8–1.2 |
| 11 | **Shrink 00\_extraction.md** to figure and table values with page numbers; drop the text transcription. | It is never posted; later phases use it only as the record of figure readings. | Small |
| 12 | **Recommend a default configuration** in the standard: Sonnet 5.5 at medium or high effort for screening, xhigh for a review that matters; never max routinely. | This testing. | Up to −50% vs Opus 5.5 |

### Reporting and hygiene

| # | Change | Evidence |
| --- | --- | --- |
| 13 | **Mark Critical findings as provisional** in the report unless a second run or a person confirms them. | Only about half of Critical ratings recur in an identical run. |
| 14 | **Take dates from the system clock**, and run the retraction check on the review's own sources. | Nine round-4 reviews carried a date fixed in the brief. |

**\[calc\]** The savings for items 3, 9 and 10 were estimated on Opus 5.5 reviews at about $7.40 each. Scaled to Sonnet 5.5's half price, items 3 and 9–11 would cut a Sonnet 5.5 high review (already without cards) from about $5.40 to roughly $4.00–4.50. Item 2 would add back about $1–2 \[spec\], so the net is roughly flat, in exchange for an independent check of every serious finding.

## Caveats and open questions

**What limits these results**

- **The grader is one model, not a person.** Fable 5.2 ran once per paper, and nobody has checked its verdicts. It did check figures and redo arithmetic, and it reversed several earlier calls on the evidence, but its own error rate is unknown.
- **Recall is relative to what some review found.** The grader judged only issues that at least one of the eight reviews raised. A problem none of them saw is invisible here, so every recall figure is an upper bound.
- **Five papers, chosen for having problems.** Behaviour on clean papers, where false alarms matter more, isn't tested by this set.
- **One run per setting**, except Sonnet 5.5 high. The repeat pair puts the noise at about 9 points of recall and 0.4 of score; smaller differences shouldn't be relied on.
- **Two changes at once for Opus 5.5.** Opus 5.5 high ran without cards and Opus 5.5 medium with them, so the Opus 5.5 effort comparison is confounded with the cards.
- **Interrupted runs.** The usage limit stopped all five max runs, half the xhigh runs and all five Opus 5.5 high runs; each resumed from its saved files, sometimes after its context was summarised.
- **Issue merging by one judge.** How issues were split or merged affects every count.
- **Isolation.** Audits of every review and grader transcript found no access to earlier results, git or GitHub. The graders fetched only arXiv and Crossref records for literature checks.

**Open questions**

1. **Does a person agree with the grader?** Checking about 20 of its verdicts against the PDFs, including its reversal in example 5 and its figure measurements in example 6, would calibrate everything above.
2. **Does the anchored severity scale fix inflation?** Re-running v0.2 at Sonnet 5.5 high on these five papers, about $25, would show whether Critical counts move towards the grader's.
3. **How stable is the grader?** A second Fable 5.2 run on one or two papers would measure its own noise.
4. **Clean papers.** Testing the recommended settings on a few papers the original reviews found clean would show the false-alarm rate.


---
Live version with interactive charts: the Claude Doc this was exported from. Grader inputs, outputs and the unblinding script are in `fable_eval/`.
