# claude-sonnet-5-6 at high effort on 10 of the shared 20 papers

Question: does less effort make claude-sonnet-5-6 rate problems as more severe?

Ten of the 20 papers in `../sonnet56-medium/`, drawn with `random.Random('sonnet56-high-2026-12-22').sample(sorted(ids), 10)`. The medium-effort reviews of these papers already exist and were not used to choose them. They hold 33 Critical and 135 Major findings.

OPR 0.2.3 at commit 1fbbf50, one cloud session per paper, Phase 7 in a separate sub-agent. The brief matches the `../opus55-high-sample10/` one except for the model and arm name. It does not say how the paper was chosen or that other reviews exist.

Fixed before the results: compare Critical counts paper by paper (high minus medium), then match each medium-effort Critical finding to the high-effort review and note its severity there. A clear drop at high effort supports the effort explanation for this model. No drop, or a rise, counts against it.

Limits: ten papers and one review per paper at each effort, so run-to-run noise is included. `../sonnet56-medium-repeat10/` measures that noise on other papers. These briefs name the model and effort in their first line; the `../sonnet56-medium/` ones name only the arm.
