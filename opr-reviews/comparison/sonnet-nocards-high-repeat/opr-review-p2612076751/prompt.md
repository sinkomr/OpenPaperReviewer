# Prompt record

## Request

"Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

## Intake

Question asked: not asked: stated in the request (the request says to do a standard review, and the run is automated).
Answer: not applicable. Review mode: standard; no concerns were given.

## Method

Modified instructions. The method is the OpenPaperReviewer skill, version 0.1.0, commit e9d91da, with ONE deliberate change made for an ablation test: all technique and claim checklist cards were removed from `references/checklists/`, leaving only the 7 core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). The text of `references/checklists/INDEX.md` and of Phase 1 step 2 was changed to say that no technique or claim cards are installed ("Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say 'no technique cards installed (ablation)'. List the techniques used in the paper, which all count as techniques with no card."). Every other file of the skill (SKILL.md, rules.md, rubric.json, phases 0 to 7, templates, scripts) was used as supplied. The full modified text is the skill folder as supplied for this run; no other instruction was changed.

The two modified passages, verbatim as supplied in the skill folder:

`references/checklists/INDEX.md` (whole file):

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

`references/phases/01-checklist-and-references.md`, step 2:

```
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
```

## Later instructions

None.
