# Sonnet 5.5 medium vs Sonnet 5.5 high on OPR 0.2.3: the five worst papers

> A blind Fable 5.2 grading of these same reviews against the papers is in [`grading/REPORT.md`](grading/REPORT.md). It supersedes the hand matching below on which issues are real. High effort was better on 4 of 5 papers (1 tie); medium effort's losses are severity ratings, not missed problems.

Both arms used OPR 0.2.3 at commit 1fbbf50, unmodified, with one cloud session per paper and Phase 7 in a separate sub-agent. The high-effort reviews come from the main run, `opr-runs/run-2026-12s/reviews/`. The medium-effort reviews are in this folder. Each medium session saw only the skill folder and the paper, never the high-effort review.

## Cost [data]

| Row | Paper | High | Medium | Change |
|---|---|---|---|---|
| S0083 | 2609.10500v1, hot-carrier diffusion in TMDs | $6.84 | $3.38 | −51% |
| S0145 | 2609.31545v1, CoFeAl magnetoelastic films | $7.29 | $3.67 | −50% |
| S0048 | 2609.11203v2, CrPS4 spin-lattice coupling | $8.62 | $6.59 | −24% |
| S0052 | 2609.27101v1, magnon-pumped SAW transport | $8.14 | $3.80 | −53% |
| S0102 | 2610.12726v1, Ba3LnRu2O9 μSR | $7.90 | $4.97 | −37% |
| **Mean** | | **$7.76** | **$4.48** | **−42%** |

Costs are each session's `usage.cost_usd`. S0048, the costliest medium run, started its Phase 7 sub-agent in the background and polled it with `sleep`, against the brief.

## Issue counts [data]

| Row | High: Critical / Major | Medium: Critical / Major | Claims (medium) |
|---|---|---|---|
| S0083 | 4 / 13 | 3 / 12 | 25 |
| S0145 | 4 / 10 | 0 / 9 | 21 |
| S0048 | 1 / 16 | 2 / 10 | 34 |
| S0052 | 3 / 9 | 0 / 11 | 28 |
| S0102 | 1 / 15 | 0 / 14 | 30 |
| **Total** | **13 / 63 (76)** | **5 / 56 (61)** | |

## Issue matching [calc, my judgement, not blind]

I matched each Major or Critical issue in one arm to the issue in the other arm that makes the same objection to the same claim. Where one arm folded two of the other's issues into one, both count as matched.

| Row | High issues | Found by medium | High only | Medium only |
|---|---|---|---|---|
| S0083 | 17 | 13 | 4 | 3 |
| S0145 | 14 | 10 | 4 | 1 |
| S0048 | 17 | 11 | 6 | 2 |
| S0052 | 12 | 12 | 0 | 2 |
| S0102 | 16 | 14 | 2 | 3 |
| **Total** | **76** | **60 (79%)** | **16** | **11** |

The results:

1. **Medium matched every headline issue.** All 16 issues that only high effort raised are on non-headline claims. Each of the five papers' main conclusions was rated Partially Supported or Unsupported at both efforts.
2. **Critical ratings: none missed, most downgraded.** Medium found all 13 of high's Critical issues. It kept 4 at Critical and rated 9 as Major. Examples:
   - S0052: the 7th and 9th harmonics also satisfy the paper's own Kittel condition. Both efforts rate this Contradicted; high calls it Critical, medium calls it Major.
   - S0102: Table I's Hloc gives λ(0) ≈ 690 μs⁻¹ against the 0.6 μs⁻¹ plotted. Both efforts rate this Contradicted; high calls it Critical, medium calls it Major.
   - S0145: high rates "demonstrates compositional tuning" from a single composition as Unsupported and Critical. Medium rates it Partially Supported and Major.
3. **What only high effort found** (16 issues) was mostly detailed checking work:
   - S0048: Raman modes assigned to the wrong group. P–S modes depart at T* while Cr–S breathing modes don't, the opposite of what the paper says. High rated this Contradicted.
   - S0048: problems with the Huang–Rhys S extraction.
   - S0145: citations that don't support the "opposite to Heusler alloys" comparison.
   - S0145: the DFT+U robustness asserted without data.
   - S0083: the Klemens-channel argument.
   - S0102: a missing oscillation at a pulsed source that can't rule out a field above the cutoff.
4. **What only medium effort found** (11 issues) included some strong ones:
   - S0052: the paper's own electromagnetic FMR (Fig. 2a) is just as localized in field as the acoustic peak. This undercuts the "signature of resonant energy transfer" argument.
   - S0102: the computed Gd fields (3–5 kG) are about 10³ times the fitted Gaussian width (1–3 G), yet the paper says they "align perfectly".
   - S0048: the heterostructure's departure from anharmonicity comes from the fit baseline.

## How much to read into this [spec]

- **Selection bias.** These five papers were picked because the high-effort reviews scored worst on 3×Critical + Major. Any rerun, even a repeat at high effort, would probably score some of them lower. Part of the drop in Critical ratings is that effect, not the effort setting.
- **Repeat noise.** Earlier repeats at the same setting shifted results by a few issues per paper. Missing 3–4 non-headline issues per paper is about that size.
- **Validity not checked.** Matching shows overlap, not which issues are real. In the v0.1 vs v0.2.3 grading, Critical ratings were often over-rated. So 9 downgrades to Major may be the right call, or may be a loss. Only a blind grading against the papers can tell.
- **Sample size.** With five papers, this can only rule out a large drop in quality. It doesn't show that the two efforts are equal.

## Bottom line

Medium effort cost 42% less ($4.48 against $7.76). It raised the same objections to every headline claim and found every issue that high effort rated Critical, though it rated 9 of those 13 as Major. It also found 11 issues of its own, some of them strong. Its losses are in detailed checking on non-headline claims: about 3 issues per paper, 21% of high effort's issues.
