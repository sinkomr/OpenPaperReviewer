# Prompt record

## Request

The message that started the review, verbatim. It was delivered to the session as an automated message from the session that created it.

~~~~
Review arXiv:2612.18907v1, "Soft point-contact spectroscopy of the superconducting gap in WBe$_2$", with OpenPaperReviewer. This is row C0052 of batch run run-2026-12sc. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout should be sparse and hold only the skill, at `plugin/skills/open-paper-reviewer/`. If it holds more, run `git sparse-checkout set plugin/skills/open-paper-reviewer` first. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.4 at commit 8d82e00e, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/C0052/`, outside the repository. Download the paper from https://arxiv.org/pdf/2612.18907v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12sc/out/C0052/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12sc/out/C0052` and then `mkdir -p opr-runs/run-2026-12sc/out/C0052`.

## Scope check (this batch only)

This batch reviews experimental papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.4", commit "8d82e00e", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12sc/out/C0052` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs or work files, and no images except figures the method has you include. `git add --sparse opr-runs/run-2026-12sc/out/C0052`, commit with the message "OPR run-2026-12sc C0052: arXiv:2612.18907v1", and push to `opr-run/run-2026-12sc/0.2.4/C0052`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXtaCDSuXYSAABwFFC6`: "OPR C0052 done", or "OPR C0052 skipped: <reason>", or "OPR C0052 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
~~~~

## Intake

Question asked: not asked: the run was not interactive (the request says the run is automated and no question may be asked).
Answer: none.

## Method

OpenPaperReviewer skill 0.2.4, unmodified (commit 8d82e00e).

## Later instructions

None that changed scope or direction.
