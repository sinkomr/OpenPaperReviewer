# Below the cut: counts for the ten reviews

Date: 2026-12-21. All ten Fable 5.2 high-effort reviews finished and pass the OPR 0.2.3 validator. This file compares issue counts only. The outcomes fixed in `README.md` need a blind grading, which has not been run; nothing here says whether any of these papers is a missed-problem paper.

Each statement is tagged **[data]**, **[calculation]** or **[speculation]**.

## Counts [data]

Score is 3 × Critical + Major. The cut for the first 20 papers was a Sonnet 5.5 high score of 13.

| Rank | Row | arXiv | Sonnet 5.5 high Critical | Sonnet 5.5 high Major | Sonnet 5.5 high score | Fable 5.2 high Critical | Fable 5.2 high Major | Fable 5.2 high score | Difference | Fable 5.2 high cost |
|---|---|---|---|---|---|---|---|---|---|---|
| 23 | S0003 | 2609.06927v1 | 0 | 12 | 12 | 0 | 12 | 12 | 0 | $35.22 |
| 27 | S0077 | 2611.22781v1 | 1 | 8 | 11 | 1 | 5 | 8 | −3 | $29.05 |
| 29 | S0062 | 2610.17701v1 | 0 | 11 | 11 | 1 | 8 | 11 | 0 | $26.88 |
| 31 | S0007 | 2611.09510v1 | 0 | 11 | 11 | 2 | 17 | 23 | +12 | $31.95 |
| 37 | S0018 | 2611.11772v1 | 0 | 10 | 10 | 3 | 6 | 15 | +5 | $27.24 |
| 40 | S0061 | 2610.06732v1 | 1 | 6 | 9 | 2 | 5 | 11 | +2 | $24.49 |
| 42 | S0128 | 2609.26407v1 | 0 | 9 | 9 | 1 | 12 | 15 | +6 | $20.95 |
| 55 | S0068 | 2612.16357v1 | 0 | 8 | 8 | 0 | 14 | 14 | +6 | $31.65 |
| 58 | S0099 | 2610.12892v1 | 0 | 7 | 7 | 0 | 13 | 13 | +6 | $28.29 |
| 60 | S0131 | 2610.15753v1 | 0 | 7 | 7 | 1 | 6 | 9 | +2 | $21.31 |
| | Total | | 2 | 89 | 95 | 11 | 98 | 131 | +36 | $277.03 |

- **Scores.** The Fable 5.2 high score was higher on 7 papers, lower on 1 and equal on 2. Mean difference +3.6, standard deviation 4.3 **[calculation: sign test p = 0.07; paired t = 2.66 on 9 degrees of freedom, p about 0.03]**.
- **Critical findings.** Sonnet 5.5 high rated 2 claims Critical over the ten papers, in 2 papers. Fable 5.2 high rated 11 Critical, in 7 papers. In five papers (S0062, S0007, S0018, S0128, S0131) Fable 5.2 high gave at least one Critical where Sonnet 5.5 high gave none.
- **The cut.** Five papers (S0007, S0018, S0128, S0068, S0099) have a Fable 5.2 high score of 13 or more.
- **Supplements.** Both reviews had the supplement on the same six papers and neither had it on the other four, by their run records. The supplement difference that complicated the first 20 does not arise here.
- **Cost.** $277.03 for ten reviews, mean $27.70, at list price. The Sonnet 5.5 high reviews of the same papers cost a mean of $8.07.

## How to read this

1. **These counts are not the result [data].** On the first 20 papers the two blind graders confirmed 11 and 13 of the 24 Critical ratings Fable 5.2 high gave, about half. They also found that Sonnet 5.5 high had raised all but one of the truly Critical problems at Major or above. A Fable 5.2 high Critical that Sonnet 5.5 high rated Major is not a missed problem under the definition in `README.md`; a Fable 5.2 high Critical the grader does not confirm is not one either.
2. **The gap is larger here than in the first 20 [data].** There the mean score difference was +1.25 with a standard deviation of 4.7, and the scores were indistinguishable. Here it is +3.6.
3. **A likely reason [speculation].** The first 20 were chosen for the highest Sonnet 5.5 high scores, so their Sonnet 5.5 high scores were pushed up by chance as well as by the papers, and a second review tends to come out lower. That would hide a real difference between the models. This sample is random within its band, so less of that effect applies. It rests on the between-review spread (about 4 to 5 points) being comparable with the width of the band (7 to 12). If it is right, Fable 5.2 high scores papers a few points higher than Sonnet 5.5 high in general, and the "indistinguishable counts" finding in `../RESULTS.md` was partly a selection effect. Ten papers do not establish this.
4. **What would count against the screening scheme.** The grader confirming, in several of these ten, a Critical problem that Sonnet 5.5 high did not raise at Major or above. With 0 such papers in 10 the miss rate in this band is below 26% at 95% confidence; with k of 10 the exact interval is reported.

## Files

- `S0003/` … `S0131/`: the ten reviews. `tracker.tsv`: rows, sessions, counts and costs. `draw.json`: the frozen draw.
- The Sonnet 5.5 high reviews of the same papers are on the `reviews` branch.
