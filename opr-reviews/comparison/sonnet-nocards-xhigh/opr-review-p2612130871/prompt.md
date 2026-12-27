# Prompt record

## Request

Standard review of arXiv:2612.13087v1 (Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn$_3$Ga films), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review" and that the run is automated, so the intake question was not asked and no answers were awaited).
Answer: none; standard review, no concerns.

## Method

Modified instructions. The method is the OpenPaperReviewer skill v0.1.0 at commit e9d91da, with one deliberate change made before the run, for an ablation test: all technique and claim checklist cards were removed, and only the 7 core cards remain (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Two instruction files were changed to say so. Their changed text, as it stood in the copy used for this run, is given in full below; every other instruction file is unchanged from the method.

`references/checklists/INDEX.md` (whole file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, item 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

The run record also carries a note to the same effect in `run.json` (field "notes").

Run in a single agent (no sub-agents), as SKILL.md allows; see 07_verification.md.

## Later instructions

None.
