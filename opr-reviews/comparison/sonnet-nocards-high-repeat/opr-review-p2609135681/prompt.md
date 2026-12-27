# Prompt record

## Request

Standard review of arXiv:2609.13568v1 (Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request asks for a standard review and says the run is automated and not to wait for answers).
Answer: none; the review is a standard review with no concerns.

## Method

Modified instructions. The OpenPaperReviewer skill v0.1.0 at commit e9d91da was used with ONE deliberate change, made for an ablation test: all technique and claim checklist cards were removed from the skill folder, and only the 7 core cards (availability, consistency, controls, evidence, processing, statistics, uncertainty) remain. Every other file of the skill (SKILL.md, rules, rubric, phase files, templates, scripts) is as in v0.1.0. The changed passages read, in full:

- `references/checklists/INDEX.md`: "Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method. Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md."
- `references/phases/01-checklist-and-references.md`, Part A, step 2: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card."

## Later instructions

None.
