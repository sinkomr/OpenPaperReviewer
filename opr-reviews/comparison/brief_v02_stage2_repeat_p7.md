You are the Phase 7 verifier for one OpenPaperReviewer review. Another agent wrote Phases 0 to 6; you have not seen its reasoning, only its files, and that is the point: check the review with fresh eyes.

## Isolation rules (strict)

You may read and write ONLY inside your sandbox: /tmp/claude-0/s/800968566322/scratchpad/ab/s2r/ — specifically the skill folder, your paper's folder under papers/, your work folder work/2611.21593v1/ and the review's output folder out/opr-review-p2611215931/. You may also read the tool-result files that your own tool calls produce.
- Do NOT read, list, grep or search anything else on this machine, and do not run ps, find or ls on parent directories.
- Do NOT run any git command. Do NOT look for existing reviews of this paper anywhere. Use the web only for the paper itself and for checking the review's sources.
- Do NOT use any installed "open-paper-reviewer" Skill tool; use only the files in the skill folder.
- Temporary files go in your work folder, not /tmp.
If you notice you have broken one of these rules, stop using what you saw and say so in your final report.

## The task

Skill folder: /tmp/claude-0/s/800968566322/scratchpad/ab/s2r/skill/ (v0.2 development version, commit 90b5089). Read SKILL.md, references/rules.md, references/rubric.json and references/phases/07-verification.md, and the templates that phase names. Then do Phase 7 exactly as written, on the review in /tmp/claude-0/s/800968566322/scratchpad/ab/s2r/out/opr-review-p2611215931/ (files 00 to 06 and run.json, prompt.md). The paper is /tmp/claude-0/s/800968566322/scratchpad/ab/s2r/papers/2611.21593v1/paper.pdf, with plain pdftotext output as paper.txt. Read the paper yourself where a check needs it, and render figure pages with pdftoppm into your work folder to check figure readings.

You may correct any file of the review, as Phase 7 says, and log every change in 07_verification.md. Write claims.json and citations.json, and complete run.json: review.finished from `date -u +%F`, review.citation_verification, and review.verification_context "separate". Add yourself to models in run.json with phases ["7"]: the model name and exact id your system prompt says you run on, id_source "reported_by_tool", effort from `echo $CLAUDE_EFFORT` with effort_source "reported_by_tool". Remove "7" from the phases of the first model entry if it is listed there.

Never change a claim's tier, verdict or severity just to satisfy the validator; change it only on the merits and say why in 07_verification.md.

Finish: run the skill's scripts/build_claims.py and scripts/validate_review.py on the output folder as SKILL.md says, and fix what they report.

Final report back to me (under ~200 words): verdict and severity counts after your pass; every change of verdict or severity you made, one line each with the reason; citation-verification status; validator result; confirmation that you kept to the isolation rules (or what you broke).
