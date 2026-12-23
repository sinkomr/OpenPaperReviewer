# claude-opus-5-5 (high) on 10 of the worst 100 claude-sonnet-5-6 (medium) reviews

Question: claude-sonnet-5-6 (medium) reported a Critical finding in 166 of its 400 papers (42%), against 17 of 131 (13%) for claude-sonnet-5-5 (high) on other papers. Is that the papers or the reviewer?

## What the shared 20 papers already show

All arms below reviewed the same 20 papers with OPR 0.2.3.

| Reviewer | Claims | Critical | Major | Papers with a Critical |
|---|---|---|---|---|
| claude-sonnet-5-5, high | 848 | 24 | 251 | 12 |
| claude-opus-5-5, high | 990 | 34 | 306 | 13 |
| claude-opus-5-6, medium | 779 | 48 | 290 | 17 |
| claude-sonnet-5-6, medium | 788 | 68 | 265 | 17 |

Those 20 were chosen for scoring worst under claude-sonnet-5-5 (high), so that row is biased upwards. The other three rows are not biased by the selection in the same direct way.

## Effort or model?

In the table above effort and model generation move together: every 5.6 model ran at medium and every 5.5 model at high. Five papers (S0048, S0052, S0083, S0102, S0145) were reviewed by two models at both efforts:

| Model | Critical, medium | Critical, high | Critical + Major as share of claims, medium / high |
|---|---|---|---|
| claude-sonnet-5-5 | 5 | 13 | 44% / 41% |
| claude-fable-5-2 | 12 | 16 | 39% / 41% |

Less effort gave fewer Critical findings, not more, in both. The claude-sonnet-5-5 high count is biased upwards, because those papers were chosen for it; the claude-fable-5-2 pair is not. Five papers is a small sample.

At the same effort (medium) on those five papers the models differ widely: claude-sonnet-5-5 5, claude-fable-5-2 12, claude-opus-5-6 19, claude-sonnet-5-6 23. claude-sonnet-5-6 has since been run at high effort on 10 papers: Critical did not fall (33 at medium, 41 at high; see `../sonnet56-high/`). claude-opus-5-6 has not been run at high effort.

## Selection

`select_papers.py`, fixed seed. Worst = highest 3 x Critical + Major, ties by run_id. S0281, S0288, S0428 and S0440 (not experimental) and S0328 (supplement only) were left out before ranking. The 10 papers have 55 Critical and 110 Major findings from claude-sonnet-5-6 (medium).

## Protocol

As `../opus-high/`: one cloud session per paper, model `claude-opus-5-5`, effort `high`, OPR 0.2.3 at commit 1fbbf50, Phase 7 in a separate sub-agent, five sessions at a time. The brief does not say how the paper was chosen or that another review exists.

## Analysis, fixed before the results

1. Critical and Major counts per paper for both reviewers, and the Opus/Sonnet ratio of Critical counts, next to 34/68 = 0.50 on the shared 20 papers.
2. For each of the 55 Critical findings: did claude-opus-5-5 (high) raise the same problem, and at what severity? This separates "Sonnet found a problem Opus missed" from "both found it, Sonnet rated it higher".
3. Critical findings only claude-opus-5-5 (high) raised.

## Limit of this design

The papers were picked because claude-sonnet-5-6 (medium) scored them badly, so part of its count is luck that a second review would not repeat, whichever model does it. A lower Opus count alone is therefore not evidence that Sonnet is too harsh. The finding-by-finding match in step 2 is less exposed to this. A second claude-sonnet-5-6 (medium) review of the same 10 papers would measure it.
