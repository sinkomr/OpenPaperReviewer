Review arXiv:{arxiv_id}{version}, "{title}", with OpenPaperReviewer. This is row {run_id} of batch run {run}. The run is automated: nobody will answer questions, so do not ask any.

## Setup

- This checkout should be sparse and hold only the skill, at `{skill}/`. If it holds more, run `git sparse-checkout set {skill}` first. Read only files inside that folder and the folders you create below. Do not read other files of this repository, its git history or other branches, or this repository on GitHub, and do not look anywhere for earlier reviews of this paper. The review must be independent.
- Read `{skill}/SKILL.md` and follow it. The skill is OpenPaperReviewer {method_version} at commit {commit}, unmodified; do not change it.
- Work folder, for the paper and anything scratch: `$HOME/opr-work/{run_id}/`, outside the repository. Download the paper from https://arxiv.org/pdf/{arxiv_id}{version} into it, with `pdftotext` beside it, and fetch the arXiv abstract page for notices and ancillary files as Phase 0 says. To read values off a plot, crop the panel with `pdftoppm` at 300 dpi or more, into the work folder.
- Output folder: `opr-runs/{run}/out/{run_id}/` in the repository. Create it with `git sparse-checkout add opr-runs/{run}/out/{run_id}` and then `mkdir -p opr-runs/{run}/out/{run_id}`.
{scope}
## Review

- A standard review: there are no concerns from a user. Record in `prompt.md` that the intake question was not asked because the run is automated, and put this whole message in `prompt.md` as the request, verbatim.
- Run every phase in order, with sub-agents as SKILL.md says: Phase 7 in a fresh sub-agent that has not seen the reasoning behind the review, so that `review.verification_context` is `separate`. Start the Phase 7 sub-agent in the foreground (`run_in_background: false`), so that your call returns when it has finished; do not poll with `sleep`.
- In `run.json`: method version "{method_version}", commit "{commit}", entry "skill", modified false; reviewer "{reviewer}"; the model and effort you are running at (call `get_session` with no arguments if you need them) and the tool and its version.
- Finish with `python3 -I {skill}/scripts/validate_review.py opr-runs/{run}/out/{run_id}` and fix what it reports until it passes.

## Finish

- Commit only the output folder: no PDFs or work files, and no images except figures the method has you include. `git add --sparse opr-runs/{run}/out/{run_id}`, commit with the message "OPR {run} {run_id}: arXiv:{arxiv_id}{version}", and push to `{branch}`.
- Do not open a pull request, and post nothing anywhere else.
- Last, send one message with `send_message` to session `{parent}`: "OPR {run_id} done", or "OPR {run_id} skipped: <reason>", or "OPR {run_id} failed: <what went wrong>". If the review cannot be finished, push whatever is in the output folder first, with a file `FAILED.txt` that says why.
