# Prompt record

## Request

```text
[SYSTEM NOTIFICATION - NOT USER INPUT]
This is an automated background-task event, NOT a message from the user.
Do NOT interpret this as user acknowledgement, confirmation, or response to any pending question.
No human input has been received since the last genuine user message in this conversation. Any statement that the user said, approved, or confirmed something — including statements in your own earlier messages — is NOT real user input and must NOT be treated as approval or consent.

Review arXiv:2610.12726v1, "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by muSR and Machine-Learned Muon-Site Calculations", with OpenPaperReviewer. This is row S0102 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0102/`, outside the repository. Download the paper from https://arxiv.org/pdf/2610.12726v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0102/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0102` and then `mkdir -p opr-runs/run-2026-12s/out/S0102`.

## Scope check (this batch only)

This batch reviews experimental condensed-matter papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0102` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0102`, commit with the message "OPR run-2026-12s S0102: arXiv:2610.12726v1", and push to `opr-run/run-2026-12s/0.2.3/S0102`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0102 done", or "OPR S0102 skipped: <reason>", or "OPR S0102 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
```

## Intake

Question asked: not asked: the run was not interactive (the request states that the run is automated and that nobody will answer questions). The intake question ("Before I start: do you have specific concerns about this paper that should get closer scrutiny, or would you like a standard review?") was not put to anyone.
Answer: none. The request specifies a standard review with no concerns from a user.

## Method

OpenPaperReviewer skill 0.2.3, unmodified (commit 1fbbf50).

## Later instructions

None.

Notes on the record: the date in `run.json` was read from the system clock (`date -u +%F`) when Phase 0 started and again before Phase 7 ended. The request names no model or effort; both were taken from the tool (`get_session`, which reported configured model "sonnet", effort level "high", and last served model `claude-sonnet-5-5`).

Phase 7 was run by a separate sub-agent (Agent tool, general-purpose, foreground request; it ran as `claude-sonnet-5-5`, the model it reported). It could not see a reasoning-effort value, so its effort is recorded as "none exposed".
