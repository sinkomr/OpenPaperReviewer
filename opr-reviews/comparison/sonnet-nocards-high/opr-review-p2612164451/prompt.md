# Prompt record

## Request

Standard review of arXiv:2612.16445v1 (Rashba spin-orbit splitting at the SrTaO3/SrTiO3 interface), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request asks for a standard review and says the run is automated and no one will answer questions).
Answer: not applicable. Mode: standard. Intake: stated_in_request.

## Method

Modified instructions. The method is OpenPaperReviewer skill 0.1.0 at commit e9d91da, with one deliberate change for an ablation test: every technique card and every claim card was removed from `references/checklists/`. Only the seven core cards remain (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Nothing else in the skill (SKILL.md, rubric, rules, phase files, templates, scripts) was changed. The two places where the changed text appears are reproduced in full below.

`references/checklists/INDEX.md` (full text of this copy):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, step 2 (changed text):

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

For a technique that matters to the paper's headline and has no card, Phase 1 asks for up to five items from that field's standard practice, tagged `ad hoc`, each naming a benchmark source (this is the unchanged text of the rest of Part A).

## Later instructions

None.
