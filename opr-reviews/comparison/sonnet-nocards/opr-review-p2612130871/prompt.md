# Prompt record

## Request

Standard review of arXiv:2612.13087v1 (Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn3Ga films), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request.
Answer: not applicable (the request states a standard review; nobody was available to answer questions).

## Method

Modified instructions: OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for an ablation test. All technique and claim checklist cards were removed from `references/checklists/`; only the 7 core cards remain (availability, uncertainty, controls, processing, evidence, consistency, statistics). The changed text is:

`references/checklists/INDEX.md` now reads in full: "Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method. Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md."

`references/phases/01-checklist-and-references.md`, Part A, step 2 now reads in full: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say 'no technique cards installed (ablation)'. List the techniques used in the paper, which all count as techniques with no card."

Everything else in the skill is as in commit e9d91da. The whole method was run in a single agent (no sub-agents).

## Later instructions

None.
