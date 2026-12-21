# Prompt record

## Request

Standard review of arXiv:2612.16445v1 (Rashba spin-orbit splitting at the SrTaO3/SrTiO3 interface), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request.
Answer: not applicable. The request states "Standard review" and says the run is automated, so the review mode is standard and no concerns were given.

## Method

Modified instructions. This is the OpenPaperReviewer skill v0.1.0 (commit e9d91da) with one deliberate change made for an ablation test: all technique and claim checklist cards were removed, and only the seven core cards remain (availability, uncertainty, controls, processing, evidence, consistency, statistics). Two files were edited to say so. Every other file of the skill (SKILL.md, references/rules.md, references/rubric.json, the phase files other than the Phase 1 step quoted below, all templates, the seven core cards and both scripts) is as in v0.1.0 at commit e9d91da. The full changed text follows.

### references/checklists/INDEX.md (changed file, complete text)

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

### references/phases/01-checklist-and-references.md, Part A, item 2 (changed text)

```
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
```

Execution notes: the run used a single agent (no sub-agent tool was available), so every phase ran in one context. The run was given the isolation rules of the comparison test (read and write only inside the test sandbox; no search for other reviews of this paper).

## Later instructions

None.
