# Prompt record

## Request

The request arrived as one automated message (the tool delivered it marked as an automated background-task event, not typed by a person). Its text, verbatim:

Review arXiv:2611.13363v1, "Ultrafast Hole Transport and Electron Localization in Superatomic Re$_{6}$Se$_{8}$Cl$_{2}$", with OpenPaperReviewer. This is row S0071 of batch run run-2026-12s, Fable high-effort arm. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout is sparse: it holds only the skill, at `plugin/skills/open-paper-reviewer/`. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `plugin/skills/open-paper-reviewer/SKILL.md` and follow it. The skill is OpenPaperReviewer 0.2.3 at commit 1fbbf50, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/S0071-fable-high/`, outside the repository. Download the paper from https://arxiv.org/pdf/2611.13363v1 into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/run-2026-12s/out-fable-high/S0071/` in the repository. Create it with `git sparse-checkout add opr-runs/run-2026-12s/out-fable-high/S0071` and then `mkdir -p opr-runs/run-2026-12s/out-fable-high/S0071`.


## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "0.2.3", commit "1fbbf50", entry "skill", modified false; reviewer "sinkomr"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I plugin/skills/open-paper-reviewer/scripts/validate_review.py opr-runs/run-2026-12s/out-fable-high/S0071` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs, images or work files. `git add --sparse opr-runs/run-2026-12s/out-fable-high/S0071`, commit with the message "OPR run-2026-12s S0071 fable-high: arXiv:2611.13363v1", and push to `opr-run/run-2026-12s/0.2.3-fable-high/S0071`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `session_01KS7KXrGEQWnXRx1ejEhHj5`: "OPR S0071-fable-high done", or "OPR S0071-fable-high failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.

(End of the request. The headings "Setup", "Review" and "Finish" above are part of the request text.)

## Intake

Question asked: not asked: the run was not interactive. The request states that the run is automated and that no questions may be asked, and it asks for a standard review with no concerns.
Answer: none (no question was put).

## Method

OpenPaperReviewer skill 0.2.3, unmodified (commit 1fbbf50).

## Later instructions

None.

## Notes on the run record

- Dates were read from the system clock with `date -u +%F`: 2026-12-20 when Phase 0 started, and again at the end of Phase 7.
- Model identifier and effort were reported by the tool (`get_session`: model `claude-fable-5-2`, effort level `high`); the tool version by `claude --version` (2.1.353).
- Web access was partial. This environment allowed arXiv, the Crossref and Semantic Scholar record services and nature.com; publisher sites (APS, ACS, Wiley, AIP, IUCr) and reference tables (X-Ray Data Booklet) could not be reached. Sources that could not be opened are marked unverified in the citations table.
- Phase 7 was done by a separate sub-agent (Claude Code's Agent tool, general-purpose type) that was given the method files, the review folder and the paper, and not the reasoning behind the review. It was started without a model or effort override, so it ran on the session's settings; the tool ran it as a background task and this session waited for its completion notice before finishing.
