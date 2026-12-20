# Prompt record

## Request

The run was started by one automated message, reproduced verbatim below. It arrived inside an automated-event wrapper (a header stating that it was a background-task event and not typed by a person); the wrapper's header lines are not part of the request and are not reproduced.

Review arXiv:2609.12351v1, "Emergent magnetism, heavy electrons and pressure-induced reentrant superconductivity in the iron substituted 4d transition-metal sulfides", with OpenPaperReviewer. This is row S0087 of batch run run-2026-12s, Fable high-effort arm. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0087-fable-high/`, outside the repository. Download the paper from https://arxiv.org/pdf/2609.12351v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out-fable-high/S0087/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out-fable-high/S0087` and then `mkdir -p opr-runs/run-2026-12s/out-fable-high/S0087`.


## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out-fable-high/S0087` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out-fable-high/S0087`, commit with the message "OPR run-2026-12s S0087 fable-high: arXiv:2609.12351v1", and push to `opr-run/run-2026-12s/0.2.3-fable-high/S0087`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrGEQWnXRx1ejEhHj5`: "OPR S0087-fable-high done", or "OPR S0087-fable-high failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.

## Intake

Question asked: not asked: the run was not interactive. The request states that the run is automated and that no question may be asked, and it asks for a standard review.
Answer: none (no question was asked). The review is a standard review with no concerns.

## Method

OpenPaperReviewer skill 0.2.3, unmodified (commit 1fbbf50).

## Later instructions

None.
