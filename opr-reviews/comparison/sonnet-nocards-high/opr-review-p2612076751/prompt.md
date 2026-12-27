# Prompt record

## Request

Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says to do a standard review and that the run is automated).
Answer: none needed. Standard review; no concerns were given.

## Method

Modified instructions. OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for an ablation test: every technique and claim checklist card was removed, and only the 7 core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics) remain. All other files of the skill are as released. The full changed text is:

checklists/INDEX.md (whole file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Phase 1, Part A, step 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

Run conditions given with the request: the run is automated, so no question could be answered; where the method says to tell the user something mid-run, it goes in the final report. Sub-agents: none were used; the whole method ran in one agent.

## Later instructions

None.
