# Prompt record

## Request

Standard review of arXiv:2611.04815v1 (Intra-unit-cell Josephson scanning tunneling spectroscopy of the cuprate Bi$_{1.2}$Pb$_{0.8}$Sr), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request
Answer: not applicable (the request states a standard review and that the run is automated; nobody answers questions).

## Method

Modified instructions: OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for an ablation test: all technique and claim checklist cards were removed, leaving only the 7 core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). `references/checklists/INDEX.md` and Phase 1 step 2 of `references/phases/01-checklist-and-references.md` state this. All other method files (SKILL.md, rules.md, rubric.json, the other phase files, the templates and the scripts) were used as supplied. The full changed text is the skill folder as supplied to the run, differing from the published v0.1.0 only in the removed cards and those two statements.

## Later instructions

None.

## Modified instructions, verbatim

The two changed passages of the skill folder as supplied to the run (all other method files were used unchanged).

### references/checklists/INDEX.md (whole file)

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

### references/phases/01-checklist-and-references.md, Part A steps 1 to 3

```
1. Every core card. They apply to any empirical paper.
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
3. Every user concern from intake, as the question you restated it into, tagged `user`.
```

The technique and claim card files under `references/checklists/` were also deleted from the skill folder.
