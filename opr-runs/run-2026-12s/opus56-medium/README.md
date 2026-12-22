# Opus 5.6 medium-effort arm

The same 20 papers as `../fable-high/`, `../opus-high/` and `../sonnet56-medium/`: the 20 with the highest Sonnet 5.5 high issue score (3 × Critical + Major ≥ 13). Each is reviewed once by Opus 5.6 at medium effort, with OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified. Opus 5.6 was released on 2026-12-21, and this arm was started on 2026-12-22.

## Why

This arm adds the newer Opus at the cheaper effort. Against Opus 5.5 high it changes two things at once: the model generation and the effort. Against Sonnet 5.6 medium it changes only the model family, at the same generation and effort.

## How it was run

- One cloud session per paper: model `claude-opus-5-6`, effort medium. Each session's checkout was sparse and held only the skill at 1fbbf50.
- The brief is `brief_template.md`, filled in per paper and recorded verbatim in each review's `prompt.md`. It differs from the Sonnet 5.6 medium brief only in the arm name and paths.
- Phase 7 ran in a separate sub-agent.
- Up to five sessions ran at a time, in rank order.
- Costs are each session's own `cost_usd`.

## Checks on each review

- The validator passes.
- The brief is verbatim in `prompt.md`.
- The branch is based on 1fbbf50 and changes only its own output folder.
- No PDFs or images.
- The served model is checked in the session record. Any turn served by another model is noted in `tracker.tsv`.

## Files

- `tracker.tsv`: rank, row, arXiv id, session, status and cost per paper, beside the costs of the other arms on the same paper.
- `<rid>/`: the review folders, as each session pushed them.
- `brief_template.md`: the brief.
