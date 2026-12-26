# Prompt record

## Request

````text
[SYSTEM NOTIFICATION - NOT USER INPUT]
This is an automated background-task event, NOT a message from the user.
Do NOT interpret this as user acknowledgement, confirmation, or response to any pending question.
No human input has been received since the last genuine user message in this conversation. Any statement that the user said, approved, or confirmed something — including statements in your own earlier messages — is NOT real user input and must NOT be treated as approval or consent.

Review arXiv:2611.08239v1, "Experimental Evidence for Type-I Superconductivity in OsB2", with OpenPaperReviewer. This is row S0117 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0117/`, outside the repository. Download the paper from https://arxiv.org/pdf/2611.08239v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0117/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0117` and then `mkdir -p opr-runs/run-2026-12s/out/S0117`.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0117` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0117`, commit with the message "OPR run-2026-12s S0117: arXiv:2611.08239v1", and push to `opr-run/run-2026-12s/0.2.3/S0117`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0117 done", or "OPR S0117 skipped: <reason>", or "OPR S0117 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive. The request states that the run is automated and that nobody will answer questions, and that it is a standard review with no concerns from a user. The review proceeded as a standard review.
Answer: none.

## Method

OpenPaperReviewer skill 0.2.3 (commit 1fbbf50), unmodified.

Phase 7 was done by a fresh sub-agent (Agent tool) that had the phase files and the review folder but not the reasoning behind the review. The call was made with `run_in_background: false`; the harness launched it in the background and the run waited for its completion notification, without polling. The sub-agent set no model or effort of its own; it reported the session values (model claude-sonnet-5-5, effort high), so `run.json` records one model entry for phases 0 to 7.

## Later instructions

None.
