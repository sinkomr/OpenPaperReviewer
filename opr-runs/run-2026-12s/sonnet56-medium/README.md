# Sonnet 5.6 medium-effort arm

The same 20 papers as `../fable-high/` and `../opus-high/`: the 20 with the highest Sonnet 5.5 high issue score (3 × Critical + Major ≥ 13). Each is reviewed once by Sonnet 5.6 at medium effort, with OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified. Sonnet 5.6 was released on 2026-12-21, and this arm was started the same day.

## Why

The other arms on these 20 papers are Sonnet 5.5 high, Fable 5.2 high and Opus 5.5 high, plus Sonnet 5.5 medium and Fable 5.2 medium on the first five. This arm adds a newer Sonnet at the cheaper effort, as a further point on the cost–quality curve. On the first five papers it also gives a direct Sonnet 5.5 medium vs Sonnet 5.6 medium comparison at equal effort.

## How it was run

- One cloud session per paper: model `claude-sonnet-5-6`, effort medium. Each session's checkout was sparse and held only the skill at 1fbbf50.
- The brief is `brief_template.md`, filled in per paper and recorded verbatim in each review's `prompt.md`. It differs from the Opus high brief only in the arm name and paths.
- Phase 7 ran in a separate sub-agent.
- Up to five sessions ran at a time, in rank order.
- Costs are each session's own `cost_usd`.

## Checks on each review

- The validator passes.
- The brief is verbatim in `prompt.md`.
- The branch is based on 1fbbf50 and changes only its own output folder.
- No PDFs or images.
- The served model is checked in the session record and events. Sonnet 5.6 can fall back to an earlier Sonnet when a safeguard flags a request, and any turn served by another model is noted in `tracker.tsv`.

## Files

- `tracker.tsv`: rank, row, arXiv id, session, status and cost per paper, beside the costs of the other arms on the same paper.
- `<rid>/`: the review folders, as each session pushed them.
- `brief_template.md`: the brief.
