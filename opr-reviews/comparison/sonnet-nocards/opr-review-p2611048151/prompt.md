# Prompt record

## Request

Standard review of arXiv:2611.04815v1 (Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi1.2 Pb0.8 Sr2 CaCu2 O8+δ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request
Answer: none needed. The request states "Standard review" and that the run is automated, so the review is standard with no user concerns.

## Method

Modified instructions. The OpenPaperReviewer skill v0.1.0 (commit e9d91da) was used from a copy with ONE deliberate change for an ablation test: all technique cards and claim checklist cards were removed from `references/checklists/`, leaving only the 7 core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics). `checklists/INDEX.md` and Phase 1 step 2 of that copy say so ("no technique or claim cards are installed"; the techniques used are treated as techniques with no card, and ad hoc items may be written for them). All other files (SKILL.md, rules, rubric, phase files, templates, scripts) are as in v0.1.0. The full text of the changed instructions is the skill copy at /tmp/claude-0/s/800968566322/scratchpad/ab/nocards/skill/ (the changed passages are `references/checklists/INDEX.md` and Phase 1 step 2, quoted here: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say 'no technique cards installed (ablation)'. List the techniques used in the paper, which all count as techniques with no card."). The whole method was run in a single agent (no sub-agents).

## Later instructions

None.
