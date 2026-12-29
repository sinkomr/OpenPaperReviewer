# Prompt record

## Request

```
Review arXiv:2611.32739v1, "Neutron Spectroscopy Transformed: Deuterated ZIF-8 and Machine-Learned Potentials Catch Nitrogen Threading Its Gates", with OpenPaperReviewer. This is row M0424 of batch run run-2026-12cm. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout should be sparse and hold only the skill, at `plugin/skills/open-paper-reviewer/`. If it holds more, run `git sparse-checkout set plugin/skills/open-paper-reviewer` first. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.6 at commit 3a4b78a9, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/M0424/`, outside the repository. Download the paper into it with `python3 -I plugin/skills/open-paper-reviewer/scripts/open_copies.py pdf 2611.32739v1 $HOME/opr-work/M0424/`, and run `pdftotext` on it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12cm/out/M0424/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12cm/out/M0424` and then `mkdir -p opr-runs/run-2026-12cm/out/M0424`.

## Scope check (this batch only)

This batch reviews experimental papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.6", commit "3a4b78a9", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12cm/out/M0424` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs or work files, and no images except figures the method has you include. `git add --sparse opr-runs/run-2026-12cm/out/M0424`, commit with the message "OPR run-2026-12cm M0424: arXiv:2611.32739v1", and push to `opr-run/run-2026-12cm/0.2.6/M0424`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXtaCDSuXYSAABwFFC6`: "OPR M0424 done", or "OPR M0424 skipped: <reason>", or "OPR M0424 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
```

## Intake

Question asked: not asked: the run was not interactive (automated batch run).
Answer: none. Standard review.

## Method

OpenPaperReviewer skill 0.2.6 (commit 3a4b78a9), unmodified.

## Later instructions

The run was paused after the evidence gathering of Phases 0 to 4, before any output file was written, and resumed on 2026-12-27 by this message from the parent session:

> Michael, who paused the batch, asked me at about 05:25 UTC today to resume it and finish the partly completed reviews. Please continue the review of row M0424 from where you stopped, as described in your first message. If any work or output files are gone, recreate what is missing. If a permission check refuses a step, don't work around it: stop and send me a message saying what was refused.

## Sub-agents

A web-fetch sub-agent was used once during the reference reading (it returned source text reports; its model and effort are not exposed by the tool, and it wrote no part of the review). Phase 7 ran in a separate sub-agent on the session model.
