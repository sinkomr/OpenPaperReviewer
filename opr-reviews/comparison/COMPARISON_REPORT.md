# Comparison report: Opus 5.5 vs Sonnet 5.5, without technique cards, and across effort levels

Ten papers from the batch were reviewed again by Sonnet 5.5 twice: once with the full OpenPaperReviewer v0.1.0 method (commit e9d91da), and once with every technique and claim card removed. A blinded judge then matched every Major and Critical finding across the three reviews of each paper. All three are AI reviews; none of the findings has been checked by a person.

Labels: **[data]** counted from the review files or transcripts; **[calc]** computed from those counts; **[est]** an estimate with stated assumptions; **[spec]** interpretation.

## 0. Update: Sonnet 5.5 effort sweep without technique cards

After sections 1–10 were written, the same 10 papers were reviewed again by Sonnet 5.5 without technique cards at **high** and **xhigh** effort, and the five worst papers also at **max**. The earlier no-cards run was at medium effort, so this gives a ladder medium → high → xhigh → max with the method held fixed. Each level ran in its own sandbox under the same isolation rules; every audit flag was checked and none showed access to earlier results (details in section 0.6). Each paper was then matched again by a fresh blinded judge across **all** its reviews: five per paper, or six where a max run exists (`judge2/`). The issue lists here therefore differ from those of sections 5–6, which matched only three reviews; the Opus 5.5 and medium figures change slightly as a result.

**Column key.** Every review below ran OpenPaperReviewer v0.1.0 (commit e9d91da); `run.json` records model and effort for each.

| Column | Model | Technique cards | Effort | Papers |
|---|---|---|---|---|
| Opus 5.5 | Opus 5.5 | yes (full method) | medium | 10 |
| Sonnet 5.5 +cards, medium | Sonnet 5.5 | yes (full method) | medium | 10 |
| Sonnet 5.5 no cards, medium | Sonnet 5.5 | no | medium | 10 |
| Sonnet 5.5 no cards, high | Sonnet 5.5 | no | high | 10 |
| Sonnet 5.5 no cards, xhigh | Sonnet 5.5 | no | xhigh | 10 |
| Sonnet 5.5 no cards, max | Sonnet 5.5 | no | max | 5 worst |
| Opus 5.5 high (section 0.7) | Opus 5.5 | no | high | 5 worst |
| Sonnet 5.5 high, repeat (section 0.8) | Sonnet 5.5 | no | high | 10 |

Opus 5.5 against Sonnet 5.5 +cards compares the models with method and effort fixed; Sonnet 5.5 +cards against Sonnet 5.5 no cards (both medium) is the card ablation; the no-cards columns from medium to max are the effort sweep.

### 0.1 Answer first

- **[data] Going above medium buys little.** Recall of the issues most reviews agree on is 90% at medium, 96% at high, 95% at xhigh and 96% at max. The gain from medium to high is real but small; nothing above high adds to it.
- **[calc] Cost rises far faster.** Per paper: medium $3.10, high $5.07, xhigh $10.81, max $27.54 (five worst papers). Per agreed issue found: $0.27, $0.41, $0.88 and $2.00.
- **Correction (section 0.8):** a repeat run showed that the advantage of high over medium in the next bullet is within run-to-run noise, and that the count of issues missed entirely is not reproducible.
- **[data] High effort is the most reliable single setting tried.** It has the best recall (96% on all 10 papers, 97% on the five worst), misses the fewest issues entirely (9 of 195) and raises nothing on its own, at 1.6× the medium cost.
- **[data] Max finds the most unique issues, and makes at least one clear error.** Max raised 9 issues no other review raised on the five worst papers, against 0–5 for the others. Several are concrete and checkable (section 0.4). But max was also the only run to accept the 24 Oe period on the nano-Nb paper, which the paper text shows is read off the model curve.
- **[data] Opus 5.5 does not catch up at high effort** (section 0.7). On the five worst papers Opus 5.5 high recalls 83% of the agreed issues, the same as Opus 5.5 medium, against 95% for Sonnet 5.5 high, at $13.54 per paper against $5.36.
- **[data] Run-to-run noise is about as large as the card effect.** Any two Sonnet 5.5 configurations agree on whether a given issue is raised at Major or Critical in 72–85% of cases. Sonnet 5.5 with cards and without, both at medium, agree in 75%; medium and high without cards agree in 79%. So the earlier ablation difference (section 1) is within the spread between configurations and cannot be separated from noise without repeat runs.

### 0.2 Cost

**[calc]** From the per-message token counts, at the prices in section 4.

| | Opus 5.5 | Sonnet 5.5 +cards, medium | Sonnet 5.5 no cards, medium | Sonnet 5.5 no cards, high | Sonnet 5.5 no cards, xhigh | Sonnet 5.5 no cards, max |
|---|---|---|---|---|---|---|
| Mean per paper, all 10 | $7.87 | $3.90 | $3.10 | $5.07 | $10.81 | — |
| Mean per paper, 5 worst | $8.67 | $4.09 | $3.52 | $5.36 | $11.45 | $27.54 |
| Mean turns, 5 worst | — | 79 | 64 | 110 | 224 | 506 |

The extra cost comes almost entirely from more turns at a similar cost per turn. The usage limit interrupted 5 of the 10 xhigh runs and all 5 max runs, and resuming reloads context. **[data]** For xhigh the interrupted runs averaged $11.13 against $10.49 for the uninterrupted ones, so interruption explains only about 6% of the cost. Max is therefore genuinely about 8× medium, not an artefact of the interruptions.

### 0.3 Thoroughness

**[data] All 10 papers, five reviews each, 195 issues.**

| | Opus 5.5 | Sonnet 5.5 +cards, medium | Sonnet 5.5 no cards, medium | Sonnet 5.5 no cards, high | Sonnet 5.5 no cards, xhigh |
|---|---|---|---|---|---|
| Raised at Major or Critical | 118 (61%) | 141 (72%) | 132 (68%) | 138 (71%) | 134 (69%) |
| Raised only below Major | 51 | 35 | 41 | 48 | 48 |
| Not raised at all | 26 | 19 | 22 | 9 | 13 |
| Recall on the 130 issues most reviews raised | 81% | 89% | 90% | 96% | 95% |
| Issues only this review raised | 8 | 15 | 5 | 3 | 4 |
| Cost per agreed issue found | $0.75 | $0.34 | $0.27 | $0.41 | $0.88 |

**[data] Five worst papers, six reviews each, 117 issues.**

| | Opus 5.5 | Sonnet 5.5 +cards, medium | Sonnet 5.5 no cards, medium | Sonnet 5.5 no cards, high | Sonnet 5.5 no cards, xhigh | Sonnet 5.5 no cards, max |
|---|---|---|---|---|---|---|
| Raised at Major or Critical | 71 (61%) | 80 (68%) | 75 (64%) | 82 (70%) | 84 (72%) | 88 (75%) |
| Not raised at all | 17 | 15 | 19 | 8 | 7 | 11 |
| Recall on the 72 issues most reviews raised | 85% | 92% | 92% | 97% | 96% | 96% |
| Issues only this review raised | 3 | 5 | 2 | 0 | 3 | 9 |
| Cost per agreed issue found | $0.71 | $0.31 | $0.27 | $0.38 | $0.83 | $2.00 |

Issues raised at Major or Critical per paper (Opus 5.5 / Sonnet 5.5 +cards medium / Sonnet 5.5 no cards at medium, high, xhigh, max): 2609.13568 16/15/13/14/15/18 of 24; 2610.36482 13/20/16/19/21/15 of 26; 2611.28395 17/16/21/23/22/27 of 29; 2612.07675 12/14/13/13/13/15 of 20; 2612.16445 13/15/12/13/13/13 of 18. On the other five papers there was no max run. On the cleanest paper (2611.04815, 7 issues), every Sonnet 5.5 review raised at most 6, and high and xhigh raised 2 each, closest to Opus 5.5's 1.

**[data] Critical ratings, five worst papers.** 42 issues were rated Critical by at least one review, and all six agreed on Critical for 13 of them. Opus 5.5 gave 31 Critical ratings; every Sonnet 5.5 setting gave 20–24. High and max raised all 42 in some form (39 at Major or above, 3 lower); xhigh missed 1 entirely, the two medium runs 3 and 4, and Opus 1. Higher effort does not make Sonnet 5.5 harsher on severity; it makes it miss less.

### 0.4 What the extra effort found, and got wrong

Issues raised only by the max run, among others (all Major):
- 2609.13568: the repeat Hc2 measurements to 9.8 T are asserted ("gave similar results") but not shown; and the text's description of Fig. 6 is reversed relative to the plotted data (xhigh found this too). The judge could not check the second, as it needs the figure.
- 2611.28395: the transition temperatures are inconsistent across the paper (TN 240, 243 and 244 K; T3D 225 against 227 K quoted to ±0.03 K); and the Cipelletti–Bouchaud model is said to "mathematically force" γ = 1.5, which it does not.
- 2612.07675: "semiconductor-like" for a resistivity that rises by under 2× and only from 300 to 35 K.

Factual disagreements the judges settled from the paper text (35 recorded; most are severity only):
- **2610.36482, the 24 Oe period:** the text supports the five reviews that rated it Critical or Major. **Max alone rated it Minor**, the clearest error of any high-effort run.
- **2612.07675, the C4 sign change:** Eq. 2 has a free phase, so the "sign change" is convention-dependent. Both medium runs said so; Opus 5.5, high, xhigh and max accepted it.
- **2612.16445, the hole-like Hall channel:** both readings hold. Max, xhigh and Opus 5.5 note that the curve shape needs an opposite-sign carrier; the medium runs and high note that the sign is imposed as a fit input.
- **2610.38966, the "abrupt" moment collapse:** xhigh rated it Supported; the paper has no data point between 7.7 and 9.9 GPa, which supports the others' Major.

**[spec]** The pattern is that high effort catches what medium misses, while xhigh and max add details beyond that rather than more of the core issues, and are not more accurate on the facts that could be checked.

### 0.5 What this changes in the recommendations

| Recommendation | Verdict |
|---|---|
| Sonnet 5.5 as the default model | **Confirmed, at high effort** for reviews that matter: 96% recall at $5.07. Medium ($3.10, 90%) is a reasonable cheap setting. Xhigh and max are not worth their cost for routine use. |
| Hold off on new technique cards (5c) | **Confirmed.** The cards' effect is within the run-to-run spread. |
| Measure run-to-run noise | **Still the most valuable next test.** The 72–85% pairwise agreement is an upper bound on noise, mixed with the configuration differences. |
| Precision check by a person | **Unchanged, and now targeted:** the single-review issues listed in section 0.4 and the 35 recorded disagreements are where a person's judgement is most informative. |

### 0.6 Isolation and caveats

- **Audit:** every audit flag was checked by hand. Most flagged calls used the method's name in a Crossref User-Agent or the review's own `run.json`, or read the agent's own transcript after its context was summarised. Others were one git command in the sandboxed skill folder (not a repository, so it failed), a mistyped `cd` into a folder that does not exist, and a grep of the paper's own text for "github". Three agents briefly wrote a temporary file to `/tmp`; one stopped medium-effort run, cancelled before it produced anything, downloaded an arXiv page into the repository folder, which was deleted. None of these exposed earlier results.
- **One run per configuration.** The differences of a few percentage points between settings are within plausible noise; only the large ones (cost, and medium against high on full misses) should be relied on.
- **The judge saw text only**, and cannot settle disputes that depend on reading a figure.
- **Max ran on the five worst papers only**, by your choice, so its numbers rest on five papers.
- **Interruptions:** all max runs and half the xhigh runs were stopped by the usage limit and resumed, and several had their context summarised mid-run. This may have cost them some coherence as well as tokens.
- **No person has checked any finding.**

### 0.7 Opus 5.5 at high effort, without cards (five worst papers)

The Opus 5.5 reviews in sections 1–6 ran at medium effort, so "Sonnet 5.5 high beats Opus 5.5" mixed effort with model. To separate them, Opus 5.5 reviewed the five worst papers at **high** effort without technique cards: the same method copy and the same brief (byte-identical apart from sandbox paths) as the Sonnet 5.5 high runs, each in its own fresh sandbox. All five hit the usage limit once and resumed from their saved files. A fresh blinded judge then matched all **seven** reviews of each paper (`judge3/`), which gives 120 issues; three more than the six-review matching, because the union of issues changed.

**[data] Five worst papers, seven reviews each, 120 issues.**

| | Opus 5.5 med +cards | Opus 5.5 high | Sonnet 5.5 med +cards | Sonnet 5.5 med | Sonnet 5.5 high | Sonnet 5.5 xhigh | Sonnet 5.5 max |
|---|---|---|---|---|---|---|---|
| [calc] Cost per paper | $8.67 | $13.54 | $4.09 | $3.52 | $5.36 | $11.45 | $27.54 |
| Raised at Major or Critical | 71 (59%) | 76 (63%) | 80 (67%) | 79 (66%) | 83 (69%) | 87 (72%) | 87 (72%) |
| Raised only below Major | 29 | 28 | 25 | 24 | 26 | 25 | 21 |
| Not raised at all | 20 | 16 | 15 | 17 | 11 | 8 | 12 |
| Recall on the 78 issues most reviews raised | 83% | 83% | 87% | 87% | **95%** | **95%** | 91% |
| Issues only this review raised | 1 | 2 | 4 | 3 | 0 | 2 | 5 |
| Critical ratings | 33 | 25 | 23 | 27 | 23 | 22 | 23 |
| [calc] Cost per agreed issue found | $0.67 | $1.04 | $0.30 | $0.26 | $0.36 | $0.77 | $1.94 |

Opus 5.5 high cost per paper: 2610.36482 $10.74, 2611.28395 $12.63, 2612.16445 $12.91, 2609.13568 $15.14, 2612.07675 $16.27 (Opus 5.5 prices, section 4).

**Findings**
- **[data] More effort did not raise Opus 5.5's recall.** Opus 5.5 high recalls 83% of the agreed issues, the same as Opus 5.5 medium with cards, and well below Sonnet 5.5 high's 95%, at 2.5× the cost. Effort explains the Sonnet 5.5 gains of section 0.1; it does not explain the gap between the models.
- **[data] The gap is concentrated in one paper.** Issues raised per paper (Opus 5.5 med / Opus 5.5 high / Sonnet 5.5 high): ZrN 15/15/14 of 24; nano-Nb 13/18/20 of 26; Sr₂IrO₄ 16/16/22 of 30; DyPtSb 12/12/13 of 19; SrTaO₃ 15/15/14 of 21. On four papers Opus 5.5 high is within two issues of Sonnet 5.5 high. On Sr₂IrO₄ both Opus 5.5 runs raise 16, as does Sonnet 5.5 medium with cards, against 22–26 for the four no-cards Sonnet 5.5 runs; so on that paper the gap is not purely a model difference.
- **[data] The two Opus 5.5 runs resemble each other more than either resembles Sonnet 5.5.** They agree on whether an issue is raised in 79% of issues, against 71% between Opus 5.5 high and Sonnet 5.5 high, and 83% between Sonnet 5.5 high and xhigh. [spec] Which issues get raised seems to be a property of the model more than of effort or cards.
- **[data] High effort made Opus 5.5 rate fewer issues Critical**, 25 against 33. That brings it close to the Sonnet 5.5 runs (22–27).
- **[data] What Opus 5.5 high missed that most others raised:** the robustness of the compressed exponents γ > 1 on Sr₂IrO₄ (raised by all six others), the interface attribution of the thickness anomaly on SrTaO₃ (4 of 6), and the C4 free-phase point on DyPtSb (2 of 6; the text supports it). It also rated the printed ζ = 0.065 inconsistency on nano-Nb only Minor; 4 of 6 others rated it Major. **[calc]** 2π/0.065 ≈ 97 Oe, while 2.7 × 1.5 / 15 Oe = 0.27 Oe⁻¹ gives the stated ≈ 24 Oe, so the printed ζ is indeed inconsistent.
- **[data] What only Opus 5.5 high raised (2):** the Hc2 points of Fig. 4b on ZrN sit 0.15–0.4 K above the stated 50% resistive criterion; and the fitted substrate density on SrTaO₃ has undefined units and depends on a fixed mobility. Neither has been checked by a person.
- **[data] The recall figures move with the issue union.** Adding one review changed Sonnet 5.5 max's recall from 96% to 91% and Sonnet 5.5 high's from 97% to 95%. Differences of about 5 points between settings are within this sensitivity.

**What this changes:** Sonnet 5.5 at high effort stays the recommended default. Opus 5.5 at high effort costs 2.5× as much with lower recall and few unique catches, so it is not worth it even as a second opinion on this evidence. **[spec]** The Opus 5.5 card ablation at high effort that you had on hold is now effectively done (this run is Opus 5.5 without cards). A run of Opus 5.5 high *with* cards would only show whether the cards help Opus 5.5 more than they help Sonnet 5.5; nothing so far suggests they would.

**Caveats:** five papers, one run each; the Opus 5.5 high runs differ from the original Opus 5.5 runs in both effort and cards; all five were interrupted by the usage limit. The judge for Sr₂IrO₄ wrote a helper script to the scratchpad root, outside its brief's allowed files; it read only its bundle and wrote only its match file.

### 0.8 Run-to-run jitter: a repeat of Sonnet 5.5 high on all ten papers

Every comparison above rests on one run per setting. To measure the noise, Sonnet 5.5 at high effort without cards was run a **second time** on all ten papers: same method copy and same brief (byte-identical apart from the sandbox path), fresh sandbox, no access to the first run. A fresh blinded judge then matched every review of each paper (`judge4/`): six per paper, eight on the five worst. That gives 198 issues on the ten papers. The repeat cost $4.91 per paper, against $5.07 for the first run.

**[data] How much two identical runs differ (all ten papers, 198 issues)**

| | First high run | Repeat | Agreement |
|---|---|---|---|
| Issues raised at Major or Critical | 135 | 122 | 113 raised by both, of 144 raised by either (78%) |
| Issues not raised at all | 13 | 23 | |
| Critical ratings | 30 | 26 | 18 rated Critical by both, of 38 rated Critical by either (47%) |
| Recall on the 119 issues most reviews raised | 96% | 94% | |
| When both raise an issue: same severity / same verdict | | | 82% / 77% (of 113) |

Agreement on whether each issue is raised at Major or above: **84%** (95% interval 81–88%, resampling papers). 11 issues were raised at Major or above by one run and not at all by the other.

**[data] Pairwise agreement of the other settings, against that noise floor (all ten papers)**

| Pair | Agreement [95% interval] |
|---|---|
| Sonnet 5.5 high vs its repeat (noise floor) | **84% [81–88]** |
| Sonnet 5.5 high vs Sonnet 5.5 xhigh | 84% [81–88] |
| Sonnet 5.5 high repeat vs Sonnet 5.5 xhigh | 82% [79–85] |
| Sonnet 5.5 medium vs Sonnet 5.5 high | 77% [74–81] |
| Sonnet 5.5 +cards vs Sonnet 5.5 no cards (both medium) | 74% [67–81] |
| Opus 5.5 medium vs the four Sonnet 5.5 no-cards runs | 73–79% |
| Opus 5.5 medium vs Sonnet 5.5 +cards | 68% [61–73] |

On the five worst papers (eight reviews, 119 issues) the repeat pair agrees 85% [81–89]; Opus 5.5 medium and Opus 5.5 high agree 81% [76–88], and Sonnet 5.5 +cards medium agrees with the repeat 86%.

**What this means for the earlier conclusions**
- **[data] Recall differences of 2–3 points are noise.** The two identical runs recall 96% and 94% (97% and 96% on the five worst). The gap between Sonnet 5.5 medium (92%) and Sonnet 5.5 high (94–96%) is about that size, so **the advantage of high over medium is not established.** Section 0.1 said high was clearly better; that was too strong.
- **[data] The count of issues missed entirely is very noisy.** It was 13 for the first high run and 23 for the repeat, the same as the medium runs (24–25). The earlier claim that high effort "misses the fewest issues" (sections 0.1 and 0.3) does not survive the repeat; I withdraw it.
- **[data] Xhigh is indistinguishable from high.** Their agreement (82–84%) equals the noise floor, at twice the cost.
- **[data] The model difference is real.** Opus 5.5 agrees with the Sonnet 5.5 runs at 68–79%, below the noise floor, and its recall (83–84%) is 6–13 points below every Sonnet 5.5 setting; the repeat moved recall by 2. This holds for Opus 5.5 at high effort too.
- **[data] The cards change which issues get raised, but not how many.** Sonnet 5.5 with and without cards agree 74% [67–81], at or just below the noise floor, with the same recall (92%). There is weak evidence the cards steer attention; there is none that they improve recall.
- **[data] Critical ratings are the least reproducible output.** Only half of the issues either identical run rated Critical were rated Critical by both. Differences in Critical counts between Sonnet 5.5 settings (26–31 on the ten papers) are within this noise. Opus 5.5 medium's 41 is well above it, but it reflects a stricter severity habit, not more issues found.
- **[data] Issues raised by one review alone are mostly noise.** With eight reviews of each of the five worst papers, the first high run and its repeat raised no issue alone; max raised 7, Sonnet 5.5 +cards 5. Whether those unique catches are real needs a person to check.

**[calc] Two cheap runs beat one expensive run.** Combining two runs (an issue counts if either raised it) recalls more than any single run:

| Combination | Cost per paper | Recall on the 119 agreed issues |
|---|---|---|
| Sonnet 5.5 high, single run | $4.91–5.07 | 94–96% |
| Sonnet 5.5 xhigh, single run | $10.81 | 95% |
| Sonnet 5.5 high + its repeat | ≈ $10.0 | 99% |
| Sonnet 5.5 medium + Sonnet 5.5 +cards medium | ≈ $7.0 | 98% |

The agreed-issue set is defined by majority across these same reviews, which favours combinations, so the gain is an upper estimate. A merged review also costs a person more time to read, and needs a merging step the method does not yet have.

**Updated recommendations**
| Recommendation | Verdict after the repeat |
|---|---|
| Sonnet 5.5 as the default model | **Confirmed.** The gap to Opus 5.5 is larger than run-to-run noise. |
| Effort level | **Medium or high; the data cannot separate them.** Medium is the cheaper default ($3.10–3.90). Do not use xhigh or max. |
| For a review that matters | **Run Sonnet 5.5 twice at medium (or high) and merge**, rather than one run at higher effort or with Opus 5.5. This needs a merge step in the method (new). |
| Severity, especially Critical | **Treat a single run's Critical ratings as provisional.** Report an issue as Critical only if it reproduces, or have a person confirm it. This argues for moving the headline-severity rule earlier and making it more mechanical (recommendation 3). |
| Technique cards | **Unchanged: hold.** |
| Next test | A second repeat, or a repeat at medium, would firm up the noise floor; it now rests on one pair. A person checking about 20 issues raised by only one or two reviews would tell whether unique catches are real. |

**Caveats:** the noise floor comes from a single repeated pair on ten papers; intervals resample papers, not runs, so they understate the uncertainty. The same blinded judge procedure matched every paper, and judge variation is not measured. All judges read text only. No person has checked any finding.

## 1. Answer first

- **[data] Sonnet 5.5 with the full method caught more, at half the cost.** Of 170 distinct Major or Critical issues across the 10 papers, Opus 5.5 raised 114 (67%), Sonnet 5.5 full 139 (82%) and Sonnet 5.5 without cards 132 (78%) at Major or Critical. 92 issues were raised by all three. Opus 5.5 raised only one issue that neither Sonnet 5.5 run mentioned at all. Mean cost per paper: Opus 5.5 $7.87, Sonnet 5.5 full $3.90, Sonnet 5.5 without cards $3.10.
- **[spec] "Caught more" is not yet "better".** Sonnet 5.5 rates more claims Major or Critical (148 against Opus 5.5's 117 over the same papers). A reviewer that inflates severity gains "raised" issues in this union-based count. Where the arms disagreed on a fact, the judge's check against the paper text favoured Sonnet 5.5's reading more often than Opus 5.5's (section 6), which points to real catches rather than inflation, but precision can only be settled by a person checking a sample of findings.
- **[data] Critical calls agree poorly.** 53 issues were rated Critical by at least one arm, and all three agreed on Critical for only 20 of them. Opus 5.5 rated 16 issues Critical that both Sonnet 5.5 runs held at Major or lower. Five issues were Critical in one or two arms and missing entirely from another.
- **[data] Removing the technique cards cost a little and saved 20%.** Sonnet 5.5 without cards raised 7 fewer issues (132 against 139): it lost 25 and gained 18. Most losses were downgrades to Minor rather than complete misses (20 of 25). 12 of the 25 trace to a technique-card item in the full run.
- **[spec] The card effect may be within run-to-run noise.** Losing 25 and gaining 18 is close to symmetric, which is what two runs of the same method might also look like. Without repeat runs of the same arm, the card effect cannot be separated from that noise.

## 2. Selection

Papers ranked by the Opus 5.5 review's score, 3 × Critical + 2 × Contradicted + Unsupported, with the five non-experimental papers excluded.

| Group | arXiv | Paper | Opus 5.5 rank | Opus 5.5 Crit / Major |
|---|---|---|---|---|
| 5 worst | 2612.16445 | Rashba splitting at the SrTaO₃/SrTiO₃ interface | 1 | 9 / 5 |
| | 2610.36482 | Nano-Nb Josephson arrays in a Cu matrix | 2 | 5 / 7 |
| | 2609.13568 | Disorder-driven transport in ZrN films | 3 | 5 / 10 |
| | 2611.28395 | Magneto-structural criticality (XPCS) | 4 | 6 / 13 |
| | 2612.07675 | Anisotropic magnetotransport and optics | 5 | 6 / 7 |
| In between | 2612.06949 | Light-induced Tc changes in YBCO films | 12 | 4 / 9 |
| | 2611.17882 | Moiré flat-band superconductor | 22 | 4 / 7 |
| | 2610.38966 | Superconductivity and magnetism under pressure | 40 | 2 / 8 |
| | 2612.13087 | Anomalous-Nernst THz emission from Mn₃Ga | 69 | 0 / 9 |
| Cleanest | 2611.04815 | Josephson STM of a cuprate | 131 of 131 | 0 / 1 |

The selection is weighted toward papers Opus 5.5 found badly flawed, as asked. Any conclusion about how the arms behave on clean papers rests on one or two papers.

## 3. Method and isolation

- **Sandboxes.** Each Sonnet 5.5 arm had its own folder holding a copy of the skill taken from commit e9d91da, fresh copies of the PDFs, and separate work and output folders. No earlier review, note or summary was in either sandbox.
- **Fresh agents.** Each paper agent was a new Sonnet 5.5 agent (model ID confirmed in every transcript), not a copy of the coordinating conversation, so it inherited none of the earlier results.
- **Briefs.** `brief_sonnet_full.md` and `brief_sonnet_nocards.md` forbid reading outside the sandbox, any git command, GitHub, and any search for existing reviews of the paper.
- **Audit.** The shell starts in the repository folder and could not be moved into the sandbox, so every tool call of every agent was scanned afterwards by `audit.py` for paths outside the sandbox, the other arm's folder, git, GitHub, and the names of the earlier result files. **[data] All 20 runs passed with 0 flagged calls.** Minor deviations that did not reach earlier results: one agent wrote and deleted a file in `/tmp`; one listed the parent `out/` and `work/` folders of its own arm (it saw only folder names); one tried to list them and was refused; one kept scripts in its arm's parent `work/` folder; one looked up the journal version's Crossref record without reading it; one recorded its effort level as "none exposed".
- **The ablation.** In the no-cards copy, every technique and claim card and the card authors' `README.md` were removed. `INDEX.md` and Phase 1 step 2 were changed to say that no technique cards are installed. The 7 core cards and the rest of the method were kept, including the rule that a headline technique without a card gets up to five ad hoc checklist items written by the model. So the ablation tests curated cards against the model's own checklist knowledge, not against no technique checks at all.
- **Blinded matching.** One judge agent per paper received the three reviews' claims, verdicts, severities and summaries under random labels X, Y and Z (`judge/keymap.json`, drawn with `SystemRandom`). It listed every distinct issue that any review rated Major or Critical. For each review it recorded whether the review raised the issue at Major or Critical, raised it only at Minor or no severity, or did not raise it. Where reviews disagreed on a fact, it checked the paper's text. Labels were removed only after all 10 matches were frozen (`judge/agg.json`).
- **The Opus 5.5 baseline** is the original batch review, not a sandboxed rerun. It ran under the batch brief, with access to the repository, and a few brief details changed between rounds. No sign of leakage into it is possible (it came first), but the conditions are not identical.

## 4. Cost

**[calc]** From the per-message token counts in each transcript, at API list prices (Opus 5.5 $4 / $20 / $0.20 per million input / output / cache-read tokens; Sonnet 5.5 $2 / $10 / $0.10; cache writes assumed at 1.25 × input).

| Paper | Opus 5.5 | Sonnet 5.5 full | Sonnet 5.5 no-cards |
|---|---|---|---|
| 2612.16445 | $8.79 | $3.64 | $3.44 |
| 2610.36482 | $8.47 | $4.17 | $3.22 |
| 2609.13568 | $6.17 | $2.68 | $3.47 |
| 2611.28395 | $9.84 | $4.76 | $3.33 |
| 2612.07675 | $10.08 | $5.19 | $4.12 |
| 2612.06949 | $6.13 | $2.67 | $2.06 |
| 2611.17882 | $7.42 | $4.02 | $2.27 |
| 2610.38966 | $7.55 | $4.20 | $3.49 |
| 2612.13087 | $8.07 | $4.25 | $3.24 |
| 2611.04815 | $6.16 | $3.42 | $2.37 |
| **Mean** | **$7.87** | **$3.90** | **$3.10** |

- Sonnet 5.5 costs about half of Opus 5.5, which matches the 2:1 price ratio; the token volume per review is similar.
- Removing the cards saved about $0.80 per paper (20%). The Sonnet 5.5 no-cards runs took about 57 turns on average against about 75 with cards. **[spec]** The saving is more than the cost of reading the cards; most of it seems to come from working through fewer checklist items.
- **Correction to `PROCESS_REVIEW.md`:** I estimated there that the cards cost 2–3% of a review, counting only the tokens spent reading them. That was wrong by an order of magnitude: the measured difference is about 20%.

## 5. What each arm found

### 5.1 Overall

| | Opus 5.5 | Sonnet 5.5 full | Sonnet 5.5 no-cards |
|---|---|---|---|
| Claims registered | 444 | 449 | 417 |
| Claims rated Major or Critical | 117 | 148 | 136 |
| Issues raised at Major or Critical (of 170) | 114 (67%) | 139 (82%) | 132 (78%) |
| Raised only at Minor or no severity | 41 | 24 | 29 |
| Not raised at all | 15 | 7 | 9 |
| Issues rated Critical | 40 | 31 | 30 |

Who raised each of the 170 issues at Major or Critical:

| Raised by | Issues |
|---|---|
| All three | 92 |
| Both Sonnet 5.5 runs only | 22 |
| Sonnet 5.5 full only | 21 |
| Sonnet 5.5 no-cards only | 13 |
| Opus 5.5 only | 13 |
| Opus 5.5 and Sonnet 5.5 no-cards | 5 |
| Opus 5.5 and Sonnet 5.5 full | 4 |

An issue raised by only one arm was usually still mentioned by the others at a lower severity. Counting only issues that the other two arms did not mention at all: Opus 1, Sonnet 5.5 full 1, Sonnet 5.5 no-cards 3.

Issue kinds: overclaim or interpretation 76, missing control or alternative 32, measurement practice 20, missing data or SI 13, statistics or replication 13, numerical inconsistency 12, citation or prior work 3, other 1. The judge's match confidence was high for 110, medium for 56 and low for 4.

### 5.2 Per paper

| Paper | Issues | Raised: Opus 5.5 / Sonnet 5.5 full / no-cards | Absent: Opus 5.5 / Sonnet 5.5 full / no-cards |
|---|---|---|---|
| 2612.16445 | 20 | 15 / 17 / 14 | 2 / 1 / 2 |
| 2610.36482 | 18 | 12 / 18 / 13 | 1 / 0 / 3 |
| 2609.13568 | 20 | 15 / 16 / 13 | 1 / 1 / 2 |
| 2611.28395 | 24 | 17 / 17 / 21 | 2 / 1 / 2 |
| 2612.07675 | 16 | 11 / 14 / 13 | 2 / 0 / 0 |
| 2612.06949 | 22 | 15 / 16 / 17 | 4 / 1 / 0 |
| 2611.17882 | 21 | 11 / 19 / 19 | 1 / 0 / 0 |
| 2610.38966 | 12 | 10 / 10 / 9 | 0 / 0 / 0 |
| 2612.13087 | 9 | 7 / 6 / 7 | 1 / 1 / 0 |
| 2611.04815 | 8 | 1 / 6 / 6 | 1 / 2 / 0 |

The cleanest paper by the Opus 5.5 review (2611.04815, one Major) got six Major findings from each Sonnet 5.5 run. Section 6 shows that at least two of those rest on what the paper text actually says. The paper-by-paper list of all 170 issues is in `ISSUE_TABLES.md`.

### 5.3 Critical findings

**[data]** 53 issues were rated Critical by at least one arm.

| Rated Critical by | Issues |
|---|---|
| All three | 20 |
| Opus 5.5 only | 16 |
| Sonnet 5.5 full only | 5 |
| Sonnet 5.5 no-cards only | 4 |
| Both Sonnet 5.5 runs only | 4 |
| Opus 5.5 and Sonnet 5.5 full | 2 |
| Opus 5.5 and Sonnet 5.5 no-cards | 2 |

- Every arm raised almost all of the 53 at Major or above: Opus 50, Sonnet 5.5 full 51, Sonnet 5.5 no-cards 49. The disagreement is mainly about Critical against Major, not about whether the problem exists.
- **[spec]** Opus 5.5 is the most willing to call something Critical: 16 issues are Critical only in Opus 5.5, where both Sonnet 5.5 runs said Major. Part of this is likely the after-the-fact severity changes driven by the validator's headline rule, which were common in the Opus 5.5 runs (section 7).
- Five Critical issues were missing entirely from one arm:
  - 2609.13568: the choice between Mott and Efros–Shklovskii hopping made by eye (Sonnet 5.5 full Critical, no-cards Major, absent from Opus 5.5, which rated that claim Supported).
  - 2610.36482: the 24 Oe oscillation period read off the model curve, and the quantum-interference attribution resting on two incompatible pictures (both Critical in Opus 5.5 and Sonnet 5.5 full, absent without cards; both trace to technique-card items).
  - 2610.36482: the title's promise of a study of quantum fluctuations with no fluctuation-sensitive measurement (Critical in both Sonnet 5.5 runs, absent from Opus 5.5).
  - 2611.28395: the octahedral distortions "structurally locked" to the canting (Sonnet 5.5 full Critical, Opus 5.5 Major, absent without cards).

## 6. Factual disagreements, checked against the paper text

The judge recorded 24 disagreements and checked each against `paper.txt`. Most (about 17) are severity disputes in which all arms read the paper the same way. The ones that turn on a fact:

| Paper | Disagreement | What the text supports |
|---|---|---|
| 2610.36482 | Period of sin(ζH) for the printed ζ ≈ 0.065 | 2π/ζ ≈ 97 Oe, as both Sonnet 5.5 runs say. Opus 5.5's 23 Oe can't be reproduced from the printed ζ. |
| 2612.07675 | Whether the C4 zero crossing is a sign change | Eq. 2 has a free phase φ4, so C4 → −C4 with φ4 → φ4 + π fits equally well. The Sonnet 5.5 runs' "not robust" reading holds; Opus 5.5 had accepted it. |
| 2612.16445 | Whether the hole-like sign of the extra Hall channel is measured | It is set as a fit input (Sec. III.B), as both Sonnet 5.5 runs say. Opus 5.5's physical argument against same-sign carriers may still be right but rests on the curve shape, which the text alone can't confirm. |
| 2612.16445 | Whether 100–300 K conduction is film-dominated | The thickness trend and the SI carrier densities are in tension with film-dominated conduction even at 300 K, as Opus 5.5 says. Sonnet 5.5 no-cards accepted it. |
| 2609.13568 | Whether Fig. 1 shows sheet resistance rising with nitrogen flow | Fig. 1 plots normalized R_T/R_90K, so it can't show an absolute increase, as Opus 5.5 says. Both Sonnet 5.5 runs accepted the claim. |
| 2609.13568 | What "over four orders of magnitude" refers to | T0, not R. Sonnet 5.5 full's reading was wrong on this point, though its other objections stand. |
| 2611.17882 | The ~6.8 kΩ plateau near h/4e² | The value is shown; the bosonic interpretation in the next clause is asserted without a test. The Sonnet 5.5 runs' Unsupported holds for the interpretation; Opus 5.5's Supported covered only the number. |
| 2611.04815 | Assigned Cu and O positions; d-wave pattern "reproduced" | The text gives no procedure for the assignment and no quantitative comparison or alternative pairing state, as the Sonnet 5.5 runs say. Opus 5.5 noted the same and rated it Supported. |

**[spec]** On the facts that could be settled from text, Sonnet 5.5's reading held in five cases and Opus 5.5's in two, with one case going against Sonnet 5.5 full alone. That is too few to rank the models, but it argues against the idea that the extra Sonnet 5.5 findings are mostly noise. Several other disputes turn on figure readings, which the judge couldn't check because it had text only.

## 7. Process observations from the new runs

- **Tier-1 claims.** **[data]** 25 of the 170 issues rest on a tier-1 claim (methods, plain observations) in at least one arm. Issues raised *only* through tier-1 claims: Opus 7, Sonnet 5.5 full 9, Sonnet 5.5 no-cards 2, none of them Critical. The issues tied to tier-1 claims are mostly numerical inconsistencies and measurement-practice problems: SEM grain statistics that don't add up, field values quoted to five figures, an uncalibrated micro-Hall sensor, a g2 baseline fixed at 1 when the data don't decay to it.
- **Phase 7.** **[data]** The Phase 7 logs list 64 corrections in the Sonnet 5.5 full runs and 50 in the no-cards runs (54 in the Opus 5.5 reviews of the same papers). Verdicts changed in 3 and 2 of them. The corrections are mainly re-read figure values, wrong constants, wrong recalled DOIs and count fixes.
- **Validator.** **[data]** 7 of 10 runs in each Sonnet 5.5 arm failed the validator at least once before passing, against 131 of 132 Opus 5.5 runs in the batch. The Phase 7 logs of 2 Sonnet 5.5 full and 3 no-cards runs mention a change prompted by the validator or the headline rule, fewer than in the Opus 5.5 runs.
- **`00_extraction.md`.** Later phase files refer to it about nine times across the 20 runs, mostly as the source of figure values read from rendered pages.
- **Technique cards.** 63 of Sonnet 5.5 full's 139 raised issues cite a technique-card item in their scrutiny (Opus 5.5: 74 of 114). That share overstates the cards' value: without cards, the same issue was usually found anyway through the core cards or the ad hoc items.

## 8. Caveats

1. **One run per arm.** Nothing here measures run-to-run variation, which may be as large as the differences reported. The ablation difference in particular (25 lost, 18 gained) is of the size noise could produce.
2. **"Raised" is not "correct".** The count rewards an arm for raising more issues, including ones a person would reject. Precision is unmeasured.
3. **The union of issues favours the arm that rates more things Major.** Sonnet 5.5 rates more claims Major or Critical than Opus 5.5, which inflates its "raised" share relative to its real recall.
4. **The judge had text only.** Disputes that depend on reading a figure were left unresolved.
5. **One judge run per paper**, by a single model. Matching was blinded, but a different judge could split or merge issues differently. 4 of the 170 matches are low confidence.
6. **The Opus 5.5 baseline** ran earlier, outside a sandbox, under a slightly different brief, and was not designed as a controlled arm.
7. **The selection** is weighted toward papers with many problems and doesn't represent the batch.
8. **No person has checked any finding.**

## 9. What this changes in the recommendations of `PROCESS_REVIEW.md`

| # | Recommendation | Verdict | Why |
|---|---|---|---|
| 1 | Light pass for tier-1 claims | **Change** | 7–9 Major issues per arm rest only on tier-1 claims, about 1 per paper, mostly numerical or measurement problems. The earlier "2% of serious findings" undercounted them. Keep the light pass, but it must still recompute numbers and check units and internal consistency, escalating on any failure. Expected saving falls to about $0.5–1.0 per Opus 5.5 review. |
| 2 | Script the mechanical parts of Phase 7 | **Stand by** | 3 and 2 verdict changes in 10 runs per Sonnet 5.5 arm. But many corrections are re-read figure values, which must stay model work; script quotes, counts, ID consistency and `claims.json`. |
| 3 | Headline-severity rule in Phase 3 | **Stand by** | Still cheap. The quality case is weaker than claimed: Sonnet 5.5 made fewer rule-driven changes, so the after-the-fact problem is partly an Opus 5.5 habit. It may also explain Opus 5.5's 16 Critical-only ratings. |
| 4 | Shrink `00_extraction.md` | **Stand by, modified** | Later phases use it as the record of figure readings. Keep the figure and table values with their page, cut the text transcription. |
| 5a | One compact card index | **Stand by** | Cheap, no quality risk. |
| 5b | Print the core-card items by script | **Stand by** | Same. |
| 5c | Write cards for techniques without one | **Change: hold** | Removing all technique cards lost 7 of 139 raised issues, mostly to Minor, and saved 20%. That is within plausible run-to-run noise. Measure the card effect with repeat runs before writing more cards. |
| new | Sonnet 5.5 as the default model | **Candidate** | Half the cost and at least comparable recall here. Decide after a person checks a sample of findings for precision. |

## 10. Files

- `sonnet-full/`, `sonnet-nocards/`: the 20 Sonnet 5.5 reviews.
- `ALL_REVIEWS_ISSUE_TABLES.md`: all 198 issues on the ten papers across every review, including the repeat run (section 0.8).
- `sonnet-nocards-high-repeat/`, `judge4/` (with `jitter.json`), `make_all_reviews_tables.py`: the repeat reviews, the all-review judge files and the jitter analysis, and the table generator.
- `SEVEN_WAY_ISSUE_TABLES.md`: all 120 issues on the five worst papers across seven reviews, including Opus 5.5 at high effort (section 0.7).
- `opus-nocards-high/`, `judge3/`, `make_seven_way_tables.py`: the Opus 5.5 high-effort reviews, the seven-review judge files, and the table generator.
- `EFFORT_ISSUE_TABLES.md`: all 195 issues from the effort-sweep matching, with every review of each paper.
- `sonnet-nocards-high/`, `sonnet-nocards-xhigh/`, `sonnet-nocards-max/`: the effort-sweep reviews.
- `judge2/`: the effort-sweep judge brief, match files, label key, unblinded `agg2.json` and `costs.json`.
- `cost.py`, `brief_sonnet_nocards_effort.md`: the cost calculation and the effort-sweep brief.
- `ISSUE_TABLES.md`: all 170 matched issues, paper by paper, generated by `make_issue_tables.py`.
- `judge/`: the judge brief, the 10 blinded match files, the label key, and the unblinded `agg.json`.
- `brief_sonnet_full.md`, `brief_sonnet_nocards.md`: the briefs given to the paper agents.
- `audit.py`: the isolation audit.
- `queue.tsv`: the 10 papers.
