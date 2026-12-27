# Sonnet 5.6 medium-effort arm

The same 20 papers as `../fable-high/` and `../opus-high/`: the 20 with the highest Sonnet 5.5 high issue score (3 × Critical + Major ≥ 13). Each is reviewed once by Sonnet 5.6 at medium effort, with OpenPaperReviewer 0.2.3 (commit 1fbbf50), unmodified. Sonnet 5.6 was released on 2026-12-21, and this arm was started the same day.

## Why

The other arms on these 20 papers are Sonnet 5.5 high, Fable 5.2 high and Opus 5.5 high, plus Sonnet 5.5 medium and Fable 5.2 medium on the first five. This arm adds a newer Sonnet at the cheaper effort, as a further point on the cost–quality curve. On the first five papers it also gives a direct Sonnet 5.5 medium vs Sonnet 5.6 medium comparison at equal effort.

## How it was run

- One cloud session per paper: model `claude-sonnet-5-6`, effort medium. Each session's checkout was sparse and held only the skill at 1fbbf50.
- The brief is `brief_template.md`, filled in per paper and recorded verbatim in each review's `prompt.md`. It differs from the Opus 5.5 high brief only in the arm name and paths.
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

## Status

All 20 reviews are done (2026-12-21 22:54 to 2026-12-22 00:28 UTC). Every one passes the validator, has the brief verbatim in `prompt.md`, is based on 1fbbf50 and changes only its own output folder. Every turn of every session was served by `claude-sonnet-5-6`; no fallback to another model was seen.

- **Cost:** $69.75 in total; mean $3.49 per paper (SD $0.58, range $2.32–$4.63).
- **Against the other arms on the same 20 papers (means):** Sonnet 5.5 high $7.61, Opus 5.5 high $13.94, Fable 5.2 high $26.71. So Sonnet 5.6 medium costs 0.46×, 0.25× and 0.13× those arms.
- **Against Sonnet 5.5 medium on the first five papers:** $3.62 against $4.48, 0.81×.
- **Time:** 11–42 minutes per paper, most 12–20.
- **Context:** sessions had a 400k-token window. S0087 was compacted once; the other 19 used 229k–331k tokens.
- **Done messages:** those from S0083, S0145 and S0052 failed to arrive and were collected from the session list instead.
- **Claims:** 788 in all (mean 39.4 per paper), with 68 Critical and 265 Major findings as the reviews rated them. Whether those findings hold up is for the blinded grading to decide.
