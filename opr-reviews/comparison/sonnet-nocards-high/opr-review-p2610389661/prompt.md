# Prompt record

## Request

Standard review of arXiv:2610.38966v1 (Coexistence of superconductivity and magnetic order in BaFe$_2$S$_3$: evidence for orbital-selective delocalization), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

(The request as delivered to the agent gave the title truncated as "evidence for orbital-sele"; the full arXiv title is recorded in run.json.)

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review"; the run was automated and nobody could answer).
Answer: none needed; mode standard, no concerns.

## Method

Modified instructions. Base: OpenPaperReviewer skill v0.1.0 at commit e9d91da, used from a local copy with one deliberate change for an ablation test: all technique and claim checklist cards were removed. Only the 7 core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md) remain. The changed text is:

- `references/checklists/INDEX.md`, in full: "Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method. Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md."
- `references/phases/01-checklist-and-references.md`, Part A step 2, now reads: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card."

All other files of the method (SKILL.md, rules.md, rubric.json, the other phase files, the templates and the scripts) were used as supplied.

## Later instructions

None.
