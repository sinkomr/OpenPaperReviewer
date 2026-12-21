# Prompt record

## Request

The request arrived as a single automated message (the tool marked it as an automated event, not typed by a person in this session). Its text, verbatim:

````text
Review arXiv:2611.09510v1, "Superconducting Fluctuation Driven Quantum Transport in Bi2Sr2CaCu2O8+δ Thin Films", with OpenPaperReviewer. This is row S0007 of batch run run-2026-12s, Fable high-effort arm. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0007-fable-high/`, outside the repository. Download the paper from https://arxiv.org/pdf/2611.09510v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out-fable-high/S0007/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out-fable-high/S0007` and then `mkdir -p opr-runs/run-2026-12s/out-fable-high/S0007`.


## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out-fable-high/S0007` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out-fable-high/S0007`, commit with the message "OPR run-2026-12s S0007 fable-high: arXiv:2611.09510v1", and push to `opr-run/run-2026-12s/0.2.3-fable-high/S0007`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrGEQWnXRx1ejEhHj5`: "OPR S0007-fable-high done", or "OPR S0007-fable-high failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive. The request states that the run is automated and that nobody will answer questions, and it asks for a standard review with no concerns from a user.
Answer: none (no question was put).

## Method

OpenPaperReviewer skill 0.2.3, unmodified (commit 1fbbf50).

## Later instructions

None.

## Notes on the record

- Model and effort were read from the tool (`get_session`: model `claude-fable-5-2`, effort `high`); the tool version is the one the container reports (Claude Code 2.1.353).
- Dates were read from the system clock (`date -u +%F`).
- No conflict-of-interest statement and no human check were supplied with the request; `run.json` says so.
- Phase 7 was given to a fresh general-purpose sub-agent of the same tool session, started without a model or effort override and with only the method files, the paper and the output folder; it had not seen the reasoning behind phases 0–6. The call asked for a foreground run; the tool started the sub-agent asynchronously and the main agent waited for it to finish before doing anything further with the output folder. The sub-agent's model and effort are recorded as those of the session, which is what the tool applies when no override is given.
