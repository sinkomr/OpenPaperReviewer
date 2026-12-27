# Prompt record

## Request

Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "standard review" and "This is an automated run: do a standard review, do not wait for answers").
Answer: not applicable. The request itself states a standard review with no concerns, so the review mode is standard, intake is `stated_in_request`, and there are no concerns to restate.

## Method

Modified instructions. OpenPaperReviewer skill 0.1.0 (commit e9d91da) used from a local copy with ONE deliberate change, made for an ablation test: all technique and claim checklist cards were removed, and only the 7 core cards remain (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Everything else in the skill (SKILL.md, rules, rubric, phases 0 to 7, templates, scripts) was followed as shipped. The changed text is the following two passages.

`references/checklists/INDEX.md` in this copy reads in full:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, step 2 in this copy reads:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

(In the unmodified method, step 2 is the selection of technique and claim cards from the index; in this copy that step selects none, and every technique that matters to the headline is handled through the `ad hoc` route of Part A.)

Run conditions set by the person running the test: the review was run by a single agent (no sub-agents were available), isolated to its own sandbox folders, using only the files of the skill copy; web access limited to the paper's own pages and to the literature and reference records the method calls for.

## Later instructions

None.
