# Prompt record

## Request

Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet DyPtSb), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "standard review" and that the run is automated).
Answer: standard review, no concerns given.

## Method

Modified instructions. OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for an ablation test: every technique and claim checklist card was removed from `references/checklists/`; only the seven core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics) remain. `references/checklists/INDEX.md` and step 2 of `references/phases/01-checklist-and-references.md` were edited to say that no technique or claim cards are installed. All other skill files (SKILL.md, rules.md, rubric.json, the other phase files, templates and scripts) are the unmodified v0.1.0 text. The full changed text is the skill folder itself; the whole of the change is the removal of the cards and the two sentences just described.

Run conditions: single agent for all phases (no sub-agents were available in this run), so Phase 7 was not done in a fresh context.

Changed text, verbatim:

`references/checklists/INDEX.md` (whole file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A step 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

## Later instructions

None.
