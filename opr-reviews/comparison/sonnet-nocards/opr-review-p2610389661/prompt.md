# Prompt record

## Request

Standard review of arXiv:2610.38966v1 (Coexistence of superconductivity and magnetic order in BaFe2S3: evidence for orbital-selective delocalization), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request.
Answer: not applicable (the request states "do a standard review").

## Method

Modified instructions. The OpenPaperReviewer skill 0.1.0 (commit e9d91da) was used with ONE deliberate change, made for an ablation test: all technique and claim checklist cards were removed; only the seven core cards remain. Every other file of the method is unchanged. The changed text is:

`references/checklists/INDEX.md`, in full:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, step 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

Operational notes for this run: no sub-agent tool was available, so the whole method ran in one agent (see 07_verification.md); the orchestrating session additionally gave the isolation rules and the run.json values used here.

## Later instructions

None.
