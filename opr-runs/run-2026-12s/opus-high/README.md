# Opus 5.5 high effort on the 20 papers of the Fable high arm (OPR 0.2.3)

A third reviewer on the same 20 papers as `../fable-high/`: the 20 whose posted Sonnet 5.5 high-effort reviews scored worst (3 × Critical + Major). With Sonnet high, Fable high and Opus high reviews of each paper, a grader of a different model family can compare all three without sharing a model with any of them.

## Protocol

- OPR 0.2.3 at commit 1fbbf50, unmodified, as in the Fable high arm.
- One cloud session per paper: model `claude-opus-5-5`, effort `high`, a sparse checkout holding only the skill, Phase 7 in a separate sub-agent started in the foreground.
- Blind: each session gets only the brief in `brief_template.md`. That brief is the Fable high brief with the arm's name changed, and it tells the session not to look for earlier reviews. The checkout holds none.
- Sessions run five at a time, in rank order, so that if the weekly usage allowance runs out, the fewest reviews are lost part-way.
- `tracker.tsv` holds each row's session and cost (`usage.cost_usd` of the session), next to the Sonnet high and Fable high costs.

## Selection caveat

These papers were chosen because the Sonnet high review scored them worst. See `../fable-high/README.md`.
