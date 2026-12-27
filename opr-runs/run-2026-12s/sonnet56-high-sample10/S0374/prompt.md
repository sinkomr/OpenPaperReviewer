# Prompt record

## Request

The session's opening message, verbatim:

```
Review arXiv:2609.05129v1, "Anharmonic Lattice Dynamics and Anisotropic Electron-Phonon Coupling in Quasi-1-Dimensional Charge Density Wave Ta2NiSe7", with OpenPaperReviewer. This is row S0374 of batch run run-2026-12s, model claude-sonnet-5-6, effort high. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0374-sonnet56-high/`, outside the repository. Download the paper from https://arxiv.org/pdf/2609.05129v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out-sonnet56-high/S0374/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out-sonnet56-high/S0374` and then `mkdir -p opr-runs/run-2026-12s/out-sonnet56-high/S0374`.


## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out-sonnet56-high/S0374` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out-sonnet56-high/S0374`, commit with the message "OPR run-2026-12s S0374 sonnet56-high: arXiv:2609.05129v1", and push to `opr-run/run-2026-12s/0.2.3-sonnet56-high/S0374`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0374-sonnet56-high done", or "OPR S0374-sonnet56-high failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
```

The session environment also supplied its own system instructions (tool use, git branch, and general output-style preferences); they are not reproduced here.

## Intake

Question asked: not asked: the run was not interactive (the request says the run is automated and that no questions should be asked). A standard review was carried out.

Answer: none.

## Method

OpenPaperReviewer skill 0.2.3, unmodified.

## Later instructions

None.

## Sub-agents and environment notes

- One web-fetch sub-agent was used in Phase 4 to try to open seven publisher pages. All seven requests failed (HTTP 403 or DNS failure), so it contributed no source content to the review. The tool did not report its model; it is not listed under `models`.
- Phase 7 was run in a separate sub-agent, as the request required.
