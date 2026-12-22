# OPR v0.2 Stage 1: baseline run

Sonnet 5.5 at high effort, on the five worst papers of the comparison set, using the method at commit 4498b87. That commit holds the Stage 1 changes: core cards only, dates taken from the clock, the `build_claims.py` bookkeeping script, the headline-severity rule applied in Phase 3, and a shorter `00_extraction.md`. The runs used the same sandbox and the same isolation rules as the earlier comparison arms (`brief_v02_stage1.md`). The reviews are in `v02-stage1-sonnet-high/`.

The comparison is against the two earlier Sonnet 5.5 high-effort runs without cards on the same papers (`sonnet-nocards-high/` and `sonnet-nocards-high-repeat/`). Those runs used v0.1.0 with its technique cards removed, which makes them the closest earlier setting. No person has checked any of these findings. Every review is an AI-assisted draft.

## Result in short

- **[data] Cost did not fall.** v0.2 cost $5.94 per paper on average, against $5.36 and $5.47 for the earlier runs. Paired by paper, the difference from the mean of the earlier two runs is +$0.53 ± $0.39 (standard error, n = 5). Two identical earlier runs differed by about $0.90 per paper, so this is within noise. There is still no saving.
- **[data] The headline rule now holds while the review is written.** The validator never failed on the headline-severity rule in v0.2 (0 times, against 5 in the first earlier run). Validator failures overall fell from 30 and 26 to 17.
- **[data] Recall did not change measurably.** v0.2 found 50 of the grader's 55 Major and Critical issues outright (91%), and 53 counting partial catches. The earlier run found 51 (93%), and 55 counting partial catches. The two reviews differed on 8 issues, 4 in each direction.
- **[data] Fewer Critical ratings:** 16 across the five papers, against 22 and 18 in the earlier runs and 5 from the grader. Two identical earlier runs differ by 4, so this difference is not yet established.
- **[data] The extraction file got longer, not shorter.** It averaged 18.5 kB, against 14.0 and 14.6 kB earlier. The new figure-values section was filled thoroughly and outweighed the sections that were dropped.

## Cost per paper

Prices are API list prices, computed from each agent's token counts by `cost.py`.

| Paper | v0.2 Stage 1 | Earlier high, run 1 | Earlier high, run 2 |
|---|---|---|---|
| 2612.16445 SrTaO₃/SrTiO₃ | $5.13 | $5.41 | $4.61 |
| 2610.36482 nano-Nb in Cu | $7.69 | $6.68 | $5.21 |
| 2609.13568 ZrN | $4.85 | $4.01 | $4.15 |
| 2611.28395 Sr₂IrO₄ | $5.36 | $5.47 | $6.41 |
| 2612.07675 DyPtSb | $6.67 | $5.24 | $6.97 |
| **Mean** | **$5.94** | **$5.36** | **$5.47** |

[spec] There are two likely reasons the expected saving did not appear. The agents ran `build_claims.py` about ten times per review (51 runs over 5 reviews), where the method expects about one run per Phase 3 group and one in Phase 7. And the extraction grew instead of shrinking. Neither has been tested on its own.

## Bookkeeping and validator

| | v0.2 Stage 1 | Earlier high, run 1 | Earlier high, run 2 |
|---|---|---|---|
| Validator runs that failed | 17 | 30 | 26 |
| Validator runs that passed | 10 | 11 | 9 |
| Papers whose first validator run passed | 1 of 5 | 0 of 5 | 0 of 5 |
| Failures from the headline-severity rule | 0 | 5 | not counted |
| `build_claims.py` runs (runs reporting problems) | 51 (12) | 3 (0)* | 1 (0)* |
| Claim quotes matched exactly in the paper text | 249 of 252 | | |

\* The earlier method had no such script. These are runs of a helper of the same name that two earlier agents wrote for themselves in their work folders to build `claims.json`, which is the job the script now does.

Some failed validator runs in every arm were checks run before the review was finished, and fail only because a later phase's file did not exist yet.

The baseline exposed one bug in `build_claims.py`. A Basis line such as `paper: Fig. 2; Sec. IV` became a bare `Sec. IV` entry in `claims.json`, which the validator rejects. That accounts for most of the v0.2 validator failures in the table. It is fixed in commit 3f77e34, with tests.

## Recall of the grader's issues

The grader (Fable 5.2 at high effort, `fable_eval/`) confirmed 55 Major or Critical issues across these five papers. For each paper, one Sonnet 5.5 judge was given that list and two unlabelled reviews: the v0.2 review and the first earlier high-effort review, in random order (`v02_recall/key.json`). The judge decided for each issue whether each review raised it (`v02_recall/brief.md`). Using the same judge for both reviews keeps the comparison fair even though this judge's bar differs from the grader's.

| | v0.2 Stage 1 | Earlier high, run 1 |
|---|---|---|
| Raised | 50 | 51 |
| Raised in part | 3 | 4 |
| Not raised | 2 | 0 |
| Severity given to raised issues: Critical / Major / Minor / none | 16 / 30 / 6 / 1 | 20 / 29 / 5 / 1 |

The issues where the two reviews differed:

| Paper | Issue | v0.2 | Earlier run 1 |
|---|---|---|---|
| SrTaO₃ | X10: no splitting is measured directly | in part | yes |
| SrTaO₃ | X14: equal sheet density at two thicknesses | in part | yes |
| SrTaO₃ | X18: fit output with no uncertainty, Hall angle not reproduced | yes | in part |
| ZrN | X18: unlabelled panels, mismatch with Table I | yes | in part |
| ZrN | X19: Hc2 points not at the stated 50% crossings | no | in part |
| Sr₂IrO₄ | X5: exponent error too small, conflicts with published values | yes | in part |
| Sr₂IrO₄ | X9: refinement quality and disagreement with neutron values | in part | yes |
| DyPtSb | X19: two-fold AMR term is forbidden by symmetry | no | yes |

I checked both of v0.2's misses against its scrutiny files, and neither issue is there. Both were also weak in the earlier review: the Hc2 crossing point is only a partial catch, and the symmetry point is raised under a claim it rated Supported.

**[data] The judges were lenient.** They took about 30 seconds and 6–7 tool calls each. One said it did not search one review's scrutiny blocks. The grader's own matching gave the first earlier run 87% recall of these issues, where this judge gives it 93%. The comparison between the two reviews is fair, because one judge saw both, but the absolute figures here should not be put next to the grader's.

## Isolation

The transcript audit found no reads outside the sandbox, no git and no searches for existing reviews. Three agents reported seeing other runs' folder names: one by listing its parent folder, and two by process listings that showed other runs' command lines, one including part of another run's script. Each named a different paper's folder, and none of the findings in these reviews could have come from them. Process listings are something the sandbox cannot block, so later runs should either run one at a time or accept this exposure.

## What this means for Stage 2

1. Stage 1 made the review more consistent: no headline-rule failures, fewer validator failures, and almost every quote checked mechanically. It did not save money, and quality is unchanged within the noise this test can see.
2. **[spec]** To get the saving, two small changes are worth trying:
   - say how often to run `build_claims.py` (after each group and once in Phase 7, not after every edit);
   - cap the figure-values section, for example only values that a claim or open question uses.
3. The Stage 2 quality changes (severity scale, Phase 3 checks, supplementary fetch, independent verification) can go ahead on top of this baseline. As planned, they need a few fresh papers as well, because the Stage 2 changes were written after seeing these five papers' grades.
