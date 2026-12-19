# Prompt record

## Request

"Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review", and that the run is automated and must not wait for answers).
Answer: none (standard review).

## Method

Modified instructions: OpenPaperReviewer skill 0.1.0 (commit e9d91da), entered as a skill, with one deliberate change for an ablation test: all technique and claim checklist cards were removed, so only the seven core cards remain. Everything else in the method is unmodified. The changed text, in full:

`references/checklists/INDEX.md`:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, step 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

Note: technique cards were removed for an ablation test.

## Later instructions

- From the coordinator, after the run had stopped at the usage limit (after Phase 2): "The usage limit has reset: continue your review from where you stopped. Re-read your brief and your saved files first, keep to the same isolation rules, and note the interruption in 07_verification.md." This did not change the scope of the review; the interruption is logged in 07_verification.md.

The run brief also set isolation rules (read and write only inside the assigned sandbox, no git, no searching for existing reviews, no installed review skill), the run.json values, and the instruction to run the validator at the end; these did not change the scope of the review.
