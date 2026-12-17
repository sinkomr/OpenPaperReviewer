# Prompt record

## Request

"Standard review of arXiv:2611.34812v1 (Localization of an individual charge fluctuator in a Si/SiGe spin qubit device), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

## Intake

Question asked: not asked: stated in the request (the request says to do a standard review and that nobody will answer questions).
Answer: not applicable. The request already stated a standard review, so the review mode is standard and the intake is `stated_in_request`.

## Method

OpenPaperReviewer skill 0.2.0-dev (repository commit 90b5089), read from `plugin/skills/open-paper-reviewer/` in the repository checkout and followed as written, unmodified. No installed Skill tool was used.

## Later instructions

None.

## Run conditions given with the request

The run was part of a controlled comparison test. The rules given were: use only the method files in the checkout; do not read `opr-reviews/`, `runs/` or `optional-cards/`, and do not search GitHub or the web for existing reviews of this paper; use the web only for the paper (arXiv page and ancillary files) and for the literature and reference records the method calls for; use sub-agents as SKILL.md describes, in the foreground, including a fresh sub-agent for Phase 7 that has not seen the reasoning behind the review; keep PDFs in a scratch folder outside the repository and never commit one; never change a claim's tier, verdict or severity just to satisfy the validator.
