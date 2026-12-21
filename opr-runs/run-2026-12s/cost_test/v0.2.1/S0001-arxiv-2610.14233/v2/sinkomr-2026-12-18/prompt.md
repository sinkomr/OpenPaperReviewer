# Prompt record

## Request

The message that started the review, verbatim:

````
Review arXiv:2610.14233v2, "Emergence of quantum transport in SnTe films upon structural refinement", with OpenPaperReviewer. This is row S0001 of batch run run-2026-12s. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.1 at commit e9a5cda, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0001/`, outside the repository. Download the paper from https://arxiv.org/pdf/2610.14233v2 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out/S0001/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out/S0001` and then `mkdir -p opr-runs/run-2026-12s/out/S0001`.

## Scope check (this batch only)

This batch reviews experimental condensed-matter papers. After reading the paper, and before Phase 1: if it reports no new measurements of its own (it is theory, simulation, a method without data, or a review), write `SKIP.txt` in the output folder with the reason in one or two sentences, then go straight to "Finish" and report it as skipped.

## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order. Use sub-agents where SKILL.md says they help, and do Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`.
- In `run.json`: method version "0.2.1", commit "e9a5cda", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out/S0001` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out/S0001`, commit with the message "OPR run-2026-12s S0001: arXiv:2610.14233v2", and push to `opr-run/run-2026-12s/S0001`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrnx7mH19ui48QZ6XH`: "OPR S0001 done", or "OPR S0001 skipped: <reason>", or "OPR S0001 failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
````

## Intake

Question asked: not asked: the run was not interactive (the request says the run is automated and that no questions are to be asked). The review is a standard review with no user concerns.
Answer: none.

## Method

OpenPaperReviewer skill 0.2.1 (commit e9a5cda), unmodified. Sub-agents were used for Phase 4 (four agents reading the reading-list references) and for Phase 7 (one agent in a fresh context that had not seen the reasoning behind the review). The sub-agents ran on the tool's default sub-agent settings; their model and effort were not reported to this session, so they are not listed separately in run.json.

## Later instructions

None.
