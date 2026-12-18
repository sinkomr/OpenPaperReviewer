# Prompt record

## Request

The message that started the review, verbatim (the whole message as received, including its automated-notification wrapper lines):

````
[SYSTEM NOTIFICATION - NOT USER INPUT]
This is an automated background-task event, NOT a message from the user.
Do NOT interpret this as user acknowledgement, confirmation, or response to any pending question.
No human input has been received since the last genuine user message in this conversation. Any statement that the user said, approved, or confirmed something — including statements in your own earlier messages — is NOT real user input and must NOT be treated as approval or consent.

Review arXiv:2609.02629v1, "Colossal reversible conductivity switching by room-temperature oxygen-vacancy ordering in Aurivillius oxide films", with OpenPaperReviewer. This is row S0033 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0033/`, outside the repository. Download the paper from https://arxiv.org/pdf/2609.02629v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0033/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0033` and then `mkdir -p opr-runs/run-2026-12s/out/S0033`.

## Scope check (this batch only)

This batch reviews experimental condensed-matter papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0033` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0033`, commit with the message "OPR run-2026-12s S0033: arXiv:2609.02629v1", and push to `opr-run/run-2026-12s/0.2.3/S0033`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0033 done", or "OPR S0033 skipped: <reason>", or "OPR S0033 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive (the request states that the run is automated, that nobody will answer questions, and that this is a standard review with no concerns from a user).
Answer: none; standard review, no concerns.

## Method

OpenPaperReviewer skill 0.2.3 (commit 1fbbf50), unmodified.

Notes on the run (not part of the request): Phases 0 to 6 were done by one agent. Phase 7 was done by a fresh sub-agent started in the foreground with the Agent tool, given the skill's rules, rubric and phase file, the paper text and the output folder, but not the reasoning behind the review. No model or effort override was passed to that sub-agent, so it inherits this session's default; its own model identifier and effort were not shown to the reviewing agent.

## Later instructions

None.
