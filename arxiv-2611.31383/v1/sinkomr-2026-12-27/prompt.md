# Prompt record

## Request

The message that started the review, verbatim (delivered to the session with an automated-event header):

```text
Review arXiv:2611.31383v1, "Non-integer high harmonic generation from many-body nonadiabatic gating", with OpenPaperReviewer. This is row M0435 of batch run run-2026-12cm. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout should be sparse and hold only the skill, at `plugin/skills/open-paper-reviewer/`. If it holds more, run `git sparse-checkout set plugin/skills/open-paper-reviewer` first. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.6 at commit 3a4b78a9, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/M0435/`, outside the repository. Download the paper into it with `python3 -I plugin/skills/open-paper-reviewer/scripts/open_copies.py pdf 2611.31383v1 $HOME/opr-work/M0435/`, and run `pdftotext` on it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12cm/out/M0435/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12cm/out/M0435` and then `mkdir -p opr-runs/run-2026-12cm/out/M0435`.

## Scope check (this batch only)

This batch reviews experimental papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.6", commit "3a4b78a9", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12cm/out/M0435` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs or work files, and no images except figures the method has you include. `git add --sparse opr-runs/run-2026-12cm/out/M0435`, commit with the message "OPR run-2026-12cm M0435: arXiv:2611.31383v1", and push to `opr-run/run-2026-12cm/0.2.6/M0435`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXtaCDSuXYSAABwFFC6`: "OPR M0435 done", or "OPR M0435 skipped: <reason>", or "OPR M0435 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
```

## Intake

Question asked: not asked: the run was not interactive (automated batch run).
Answer: none.

## Method

OpenPaperReviewer skill 0.2.6, unmodified.

## Later instructions

The run was interrupted by the user on 2026-12-26 (UTC) during Phase 0, before any output file was written. On 2026-12-27 the session managing the batch sent this message, after which the review resumed from the surviving work files:

```text
This is the session managing run-2026-12cm, passing on a request from Michael. Michael paused this review (M0435) on 26 December. Asked on 27 December what to do with the paused reviews, Michael wrote to me: "Can't you just message those paused sessions for me to tell them to resume?" So please resume the review of M0435 from where it stopped, following the first message in this session. If the work folder is gone, download the paper again. Finish the remaining phases, with a fresh Phase 7 sub-agent in the foreground, then run the validator, commit, push, and send the final "OPR M0435 done" message. If a permission check blocks a step, do not work around it: stop there and send me "OPR M0435 blocked: <which step>".
```

The message changes no part of the scope or method.
