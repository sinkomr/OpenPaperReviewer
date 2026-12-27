# Prompt record

## Request

"Standard review of arXiv:2612.11477v1 (The heavy Fermi polaron II: injection and ejection spectroscopy), run as part of a batch of 10 condensed-matter experimental papers. This is an automated run: do a standard review, do not wait for answers."

The run was started by an orchestrating session acting for the user, which delegated the review to this agent with a brief: run the OpenPaperReviewer skill v0.1.0 (commit e9d91da) from the repository's skill folder, phases 0 to 7, write to `opr-reviews/opr-review-heavy-fermi-polaron-spectroscopy/`, do not wait for answers, use sub-agents modestly where the skill says they are worth it (or run in one agent if no sub-agent tool is available), and finish with `validate_review.py` (also with `--posting`). The delegating message also noted that this run is part of a larger batch of 30 papers and that nature.com full texts are reachable.

## Intake

Question asked: not asked: stated in the request (the request asks for a standard review and says the run is automated).
Answer: none (standard review).

## Method

OpenPaperReviewer skill 0.1.0, unmodified.

## Later instructions

None.
