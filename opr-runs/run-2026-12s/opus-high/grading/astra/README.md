# Blind grading by an outside model (Astra 6.3)

Every review of each of the 20 Fable 5.2-high papers, and of the 10 below-the-cut papers in `fable-high/marginal/`, graded blind by a model that wrote none of them. The other gradings in this run used Fable 5.2 or Opus 5.5 graders, and each of those shares a model with one of the arms.

## Arms per paper

| Arm | Papers |
|---|---|
| Sonnet 5.5 high, 0.2.3 | 20 |
| Fable 5.2 high, 0.2.3 | 20 |
| Opus 5.5 high, 0.2.3 | 20 (when collected) |
| Sonnet 5.5 medium, 0.2.3 | 5 (S0083, S0145, S0048, S0052, S0102) |
| Sonnet 5.6 medium, 0.2.3 | 20 (see `../../../sonnet56-medium/`) |
| Fable 5.2 medium, 0.2.3 | up to 5, the same rows, as collected |
| Opus 5.5 medium, 0.1.0 | 1 of the 20 (S0110); 3 of the 10 marginal (S0068, S0062, S0007) |

The 10 marginal papers (ranks 21–60 of the Sonnet 5.5 high ranking, drawn at random by the other study; see `fable-high/marginal/README.md`) are bundles 21–30. They have Fable 5.2 high and Sonnet 5.5 high reviews, and the old Opus 5.5 medium 0.1.0 review where one exists. They have no Opus 5.5 high review.

## Bundles

`scripts/build.py <bundle_dir> <key_dir> --pdf` writes one folder per paper, `NN_<arxiv_id>/`, with:
- `prompt.md`: `grader_brief.md` filled in for this paper;
- `bundle.json`: the reviews under shuffled letters, claim-level fields only (id, text, location, tier, headline, verdict, severity, summary);
- `check_grade.py`: the output checker;
- `paper.pdf`: downloaded from arXiv, not committed.

The label key goes to `<key_dir>/key.json`, outside the bundles. The bundles carry no model names, run records or links to this repository. The labels use a new seed (`astra-grade-01`), so they don't match the earlier gradings' labels.

The arm's name is taken from each review's own `run.json`: model family and effort, with the model generation added when it is not the one the earlier arms used (Sonnet 5.5, Opus 5.5, Fable 5.2), so Sonnet 5.6 medium is `sonnet56-medium`. The script refuses to build unless each of the 20 has the Opus 5.5 high, Fable 5.2 high and Sonnet 5.5 high reviews and each marginal paper has the Fable 5.2 high and Sonnet 5.5 high reviews. `key.json` records which set (`worst-20` or `marginal`) each paper is in. `--allow-missing opus-high` gives a dry run.

## Running the grader

1. For each paper, start a new conversation with Astra 6.3.
2. Give it `prompt.md` as the message, with `paper.pdf`, `bundle.json` and `check_grade.py` attached.
3. Save its reply as `grade.json` in that paper's folder.
4. Run `python3 check_grade.py <folder>` and send any errors back to the same conversation until it prints OK.

Keep the grader off this repository and off the `reviews` branch: copies of every review are public. The brief tells it not to search for them.

## Scoring

The returned grades are scored with the same definitions as `../../../fable-high/grading/scripts/score.py` (raised, holds up, real, recall, covered), for each pair of arms on the papers where both exist.

## Bundles in use

The bundles on the `astra-grading` branch were rebuilt with the Sonnet 5.6 medium reviews and pushed at b062a17 (2026-12-22), then rebuilt again with the Opus 5.6 medium reviews and pushed at 5cf1f3f (2026-12-22), both before any grading had started. Bundles 1–20 now carry five to seven reviews, with labels reshuffled by each extra arm. Bundles 21–30 are byte-for-byte as first pushed at 3e9ef37. The label key was kept off the public repository until grading was done and is now in `key.json`.

**Grading finished 2026-12-22; results are in [RESULTS.md](RESULTS.md).**
