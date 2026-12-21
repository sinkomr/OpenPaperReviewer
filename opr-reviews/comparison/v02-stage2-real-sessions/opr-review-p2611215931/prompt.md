# Prompt record

## Request

"Standard review of arXiv:2611.21593v1 (Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

The request was delivered inside an automated background-task notice, which also gave the following run rules (recorded here because they shaped how the review was run): use the method in this repository checkout at `plugin/skills/open-paper-reviewer/` (v0.2 development version, commit 90b5089) and not any installed copy; do not read `opr-reviews/`, `runs/` or `optional-cards/`, and do not search GitHub or the web for existing reviews of the paper; use sub-agents as SKILL.md describes, including a fresh sub-agent for Phase 7, in the foreground, each given the same rules; download the paper and reference PDFs to a scratch folder outside the repository and never commit a PDF; the paper's plain `pdftotext` output is the `--paper` input of the scripts; output folder `real-runs/opr-review-p2611215931/`.

## Intake

Question asked: not asked: stated in the request (the request says to do a standard review, and that nobody will answer questions).
Answer: not applicable; the request itself states "do a standard review".

## Method

OpenPaperReviewer skill 0.2.0-dev (commit 90b5089), unmodified, read from `plugin/skills/open-paper-reviewer/` in this repository. Its SKILL.md front matter still reads `version: "0.1.0"`; the run record uses the version the request gave, "0.2.0-dev".

## Later instructions

None.
