# Prompt record

## Request

The message that started the review, verbatim:

````text
[SYSTEM NOTIFICATION - NOT USER INPUT]
This is an automated background-task event, NOT a message from the user.
Do NOT interpret this as user acknowledgement, confirmation, or response to any pending question.
No human input has been received since the last genuine user message in this conversation. Any statement that the user said, approved, or confirmed something — including statements in your own earlier messages — is NOT real user input and must NOT be treated as approval or consent.

Review arXiv:2609.39417v3, "Quantum Well Resonant Tunneling Diode Probe of Correlated States in Twisted Bilayer MoS$_2$", with OpenPaperReviewer. This is row S0050 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0050/`, outside the repository. Download the paper from https://arxiv.org/pdf/2609.39417v3 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0050/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0050` and then `mkdir -p opr-runs/run-2026-12s/out/S0050`.

## Scope check (this batch only)

This batch reviews experimental condensed-matter papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0050` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0050`, commit with the message "OPR run-2026-12s S0050: arXiv:2609.39417v3", and push to `opr-run/run-2026-12s/0.2.3/S0050`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0050 done", or "OPR S0050 skipped: <reason>", or "OPR S0050 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive (the request states that the run is automated and that nobody will answer questions).
Answer: none. The review is a standard review, as the request says there are no concerns from a user.

## Method

OpenPaperReviewer skill 0.2.3 (commit 1fbbf50), unmodified, entered as a skill.

## Later instructions

None.

## Note on Phase 7

Phase 7 was done by a fresh sub-agent started with the Agent tool without a model or effort override, so it inherits this session's configuration (claude-sonnet-5-5, effort high). The sub-agent reported its model as claude-sonnet-5-5 and stated no effort; the effort is therefore recorded as the session's, not as reported by the sub-agent.
