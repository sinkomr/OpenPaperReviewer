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

## Status

All 20 reviews are done (2026-12-22, last one finished 02:40 UTC). Every one passes the validator, has the brief in `prompt.md`, is based on 1fbbf50 and changes only its own output folder. Every session's last served model was `claude-opus-5-6`.

- **Cost:** $134.82 in total; mean $6.74 per paper (SD $1.29, range $5.34–$10.72).
- **Against the other arms on the same 20 papers (means):** Sonnet 5.6 medium $3.49, Sonnet 5.5 high $7.61, Opus 5.5 high $13.94, Fable 5.2 high $26.71. So Opus 5.6 medium costs 1.93×, 0.89×, 0.48× and 0.25× those arms.
- **Against Sonnet 5.5 medium on the first five papers:** $6.78 against $4.48, 1.51×.
- **Context:** sessions had a 400k-token window. S0048, S0078 and S0087 were compacted once; they were also three of the four most expensive. The other 17 used 252k–359k tokens.
- **Headings in `prompt.md`:** S0102 and S0048 wrote the brief's `##` headings as `###`, and said so in a note. The text is otherwise verbatim. The other 18 are verbatim.
- **Claims:** 779 in all (mean 39.0 per paper), with 48 Critical and 290 Major findings as the reviews rated them. For comparison, Sonnet 5.6 medium had 788 claims with 68 Critical and 265 Major, and Opus 5.5 high 990 claims with 34 Critical and 306 Major. Whether those findings hold up is for the blinded grading to decide.
