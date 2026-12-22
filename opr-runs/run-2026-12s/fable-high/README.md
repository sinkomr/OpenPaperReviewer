# Fable 5.2 high effort on the worst-scoring papers (OPR 0.2.3)

A second-model data point: the papers whose posted reviews scored worst are reviewed again, blind, by Claude Fable 5.2 at high effort. Nothing else changes.

## Selection

- **Population.** The 131 reviews posted on the `reviews` branch (commit 65eeefa). All are Sonnet 5.5 high-effort reviews from this run, on OPR 0.2.3. From row S0151 on, the run uses Sonnet 5.6 at medium effort (`../manifest.tsv`, column `model`); none of those reviews is in this ranking, and a later ranking should not pool the two settings.
- **Score.** 3 × Critical + Major, counted from each posted review's `claims.json`. This is the score the medium-effort comparison used (`../medium-effort/COMPARISON.md`).
- **Order.** Highest score first, ties broken by more Critical ratings and then by arXiv id. `ranking.tsv` lists all 131.
- **Rows.** Ranks 1–20 (score 13 or more) are the target. Ranks 21–39 (score 10–12) are queued behind them and run only if the usage allowance holds.
- **Extension halted.** The weekly usage allowance reached its warning level on 2026-12-21 with 12 reviews collected and 8 of the first 20 still running. Ranks 21 and 22 had just been started; both were stopped within a minute, before any review existed, to keep the allowance for the first 20. Ranks 21–39 stay queued.

## Protocol

- OPR 0.2.3 at commit 1fbbf50, unmodified. The skill folder at 1fbbf50 is byte-identical to the 0.2.3 release on `main` (9c4ba93).
- One cloud session per paper: model `claude-fable-5-2`, effort `high`, a sparse checkout holding only the skill, Phase 7 in a separate sub-agent.
- Blind: each session is given only the brief in `brief_template.md`, which is the Fable 5.2 medium-effort brief with the arm's name changed. It is told not to look for earlier reviews, and the checkout holds none.
- `arm.py` builds the ranking and briefs, and `collect` validates each review with the pinned validator and checks `run.json` (method, commit, model, effort, separate verification) before copying it to `<row>/`.
- `tracker.tsv` holds each row's session, cost (`usage.cost_usd` of the session) and issue counts beside the Sonnet 5.5 high-effort figures. In its column names, `sonnet_high` is `claude-sonnet-5-5` at high effort and `fable_high` is `claude-fable-5-2` at high effort; the unlabelled count columns are the Fable 5.2 high review's.

## Caveat on the selection

These papers were chosen because the Sonnet 5.5 high-effort review scored them worst. A rerun by any reviewer, including a repeat at the same setting, would be expected to score some of them lower (regression to the mean). A lower Fable 5.2 high score here is therefore not by itself evidence that Fable 5.2 high is more lenient.
