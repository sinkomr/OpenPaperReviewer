# claude-sonnet-5-6 at high effort on the 10 papers from the worst 100

Question: on these papers claude-opus-5-5 (high) gave 31 Critical findings and the repeat claude-sonnet-5-6 (medium) review gave 44. Is that gap due to the model or to the effort level?

The same 10 papers as `../opus55-high-sample10/` and `../sonnet56-medium-repeat10/`. OPR 0.2.3 at commit 1fbbf50, one cloud session per paper, Phase 7 in a separate sub-agent. The brief is the `../sonnet56-high/` one. It does not say how the paper was chosen or that other reviews exist.

Fixed before the results:

1. Critical and Major counts per paper. Main comparison: claude-sonnet-5-6 (high) minus claude-opus-5-5 (high), the model at equal effort. Second: claude-sonnet-5-6 (high) minus the repeat claude-sonnet-5-6 (medium), the effort within one model. Paired two-sided sign-flip tests. The first medium review is not a baseline, because its scores were used to choose the papers.
2. Reading: a total near 44 or higher points to the model; a total near 31 points to effort.
3. For the 14 findings that both medium reviews rated Critical and claude-opus-5-5 (high) rated Major (`../opus55-high-sample10/critical_matches.tsv`), the severity in this arm.

Limits: ten papers, one review each. One claude-sonnet-5-6 (medium) review varies by about 2.3 Critical findings per paper, so only a large shift will show.
