# Prompt record

## Request

Standard review of arXiv:2612.16445v1 (Giant Rashba-type spin splitting and high-mobility transport at the SrTaO3 /SrTiO3 heterointerface), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says to do a standard review and that the run is automated, so no intake question was put and nobody was waited for).
Answer: none needed; mode is standard, intake stated_in_request, no concerns.

## Method

Modified instructions. The review used OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change made by the person running the comparison: all technique and claim checklist cards were removed (an ablation test), leaving only the seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics). The changed text is in the skill copy's `references/checklists/INDEX.md` (which says "Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.") and in Phase 1 step 2 of `references/phases/01-checklist-and-references.md` ("Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say 'no technique cards installed (ablation)'. List the techniques used in the paper, which all count as techniques with no card."). All other method files are as in v0.1.0.

Full text of the changed file `references/checklists/INDEX.md`:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Full text of the changed step in `references/phases/01-checklist-and-references.md` (Part A, step 2): "2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say \"no technique cards installed (ablation)\". List the techniques used in the paper, which all count as techniques with no card."

## Later instructions

None.
