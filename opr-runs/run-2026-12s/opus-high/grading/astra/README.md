# Blind grading by an outside model (Astra 6.3)

Every review of each of the 20 Fable-high papers, graded blind by a model that wrote none of them. The other gradings in this run used Fable or Opus graders, and each of those shares a model with one of the arms.

## Arms per paper

| Arm | Papers |
|---|---|
| Sonnet 5.5 high, 0.2.3 | 20 |
| Fable 5.2 high, 0.2.3 | 20 |
| Opus 5.5 high, 0.2.3 | 20 (when collected) |
| Sonnet 5.5 medium, 0.2.3 | 5 (S0083, S0145, S0048, S0052, S0102) |
| Fable 5.2 medium, 0.2.3 | up to 5, the same rows, as collected |
| Opus 5.5 medium, 0.1.0 | 1 (S0110) |

## Bundles

`scripts/build.py <bundle_dir> <key_dir> --pdf` writes one folder per paper, `NN_<arxiv_id>/`, with:
- `prompt.md`: `grader_brief.md` filled in for this paper;
- `bundle.json`: the reviews under shuffled letters, claim-level fields only (id, text, location, tier, headline, verdict, severity, summary);
- `check_grade.py`: the output checker;
- `paper.pdf`: downloaded from arXiv, not committed.

The label key goes to `<key_dir>/key.json`, outside the bundles. The bundles carry no model names, run records or links to this repository. The labels use a new seed (`astra-grade-01`), so they don't match the earlier gradings' labels.

The arm's name is taken from each review's own `run.json`. The script refuses to build unless every paper has the Opus high, Fable high and Sonnet high reviews. `--allow-missing opus-high` gives a dry run.

## Running the grader

1. For each paper, start a new conversation with Astra 6.3.
2. Give it `prompt.md` as the message, with `paper.pdf`, `bundle.json` and `check_grade.py` attached.
3. Save its reply as `grade.json` in that paper's folder.
4. Run `python3 check_grade.py <folder>` and send any errors back to the same conversation until it prints OK.

Keep the grader off this repository and off the `reviews` branch: copies of every review are public. The brief tells it not to search for them.

## Scoring

The returned grades are scored with the same definitions as `../../../fable-high/grading/scripts/score.py` (raised, holds up, real, recall, covered), for each pair of arms on the papers where both exist.
