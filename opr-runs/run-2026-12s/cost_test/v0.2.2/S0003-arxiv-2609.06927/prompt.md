# Prompt record

## Request

The message that started the review, verbatim (an automated background-task message from the batch orchestrator):

````
Review arXiv:2609.06927v1, "Self-Trapping Enabled Highly Bright Momentum-Indirect Interlayer Excitons", with OpenPaperReviewer. This is row S0003 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.2 at commit a12d43e, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0003/`, outside the repository. Download the paper from https://arxiv.org/pdf/2609.06927v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0003/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0003` and then `mkdir -p opr-runs/run-2026-12s/out/S0003`.

## Scope check (this batch only)

This batch reviews experimental condensed-matter papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Wait for a sub-agent's result; do not poll its files with `sleep`.
- In `run.json`: method version "0.2.2", commit "a12d43e", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0003` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0003`, commit with the message "OPR run-2026-12s S0003: arXiv:2609.06927v1", and push to `opr-run/run-2026-12s/0.2.2/S0003`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0003 done", or "OPR S0003 skipped: <reason>", or "OPR S0003 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive (the request states that the run is automated and that nobody will answer questions). Treated as a standard review.
Answer: none.

## Method

OpenPaperReviewer skill 0.2.2 (commit a12d43e), unmodified.

Phases 0 to 6 were done in one agent. Phase 7 was done by a fresh sub-agent (general-purpose, started with the Agent tool without a model or effort override; the main agent waited for its result), which was given the skill folder, the paper text and the review folder and no other account of how the review was reasoned. The sub-agent's own model identifier and effort were not reported to the main agent, so they are not recorded in `run.json`.

## Later instructions

None.
