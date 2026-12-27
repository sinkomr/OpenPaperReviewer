# Prompt record

## Request

Standard review of arXiv:2611.28395v2 (Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics in Sr2IrO4), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request ("do a standard review").
Answer: not applicable (the request itself says standard review; nobody was available to answer questions).

## Method

Modified instructions. OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for an ablation test: all technique and claim checklist cards were removed from `references/checklists/`; only the 7 core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics) remain. `checklists/INDEX.md` and Phase 1 step 2 were edited to say so (Phase 1 step 2 reads: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say 'no technique cards installed (ablation)'. List the techniques used in the paper, which all count as techniques with no card."). All other skill text, phases, templates, rubric and scripts are unchanged from v0.1.0. The run was done by a single agent (no sub-agents).

Full text of the changed instructions:

`references/checklists/INDEX.md` (replaces the original index of technique and claim cards):

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

`references/phases/01-checklist-and-references.md`, Part A, item 2 (replaces the original item that selected cards from the index):

```
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
```

The technique and claim card files that were deleted are not reproduced here.

## Later instructions

None.
