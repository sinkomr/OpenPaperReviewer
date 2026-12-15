# Prompt record

## Request

Standard review of arXiv:2612.13087v1 (Octupole-driven anomalous Nernst terahertz emission from antiferromagnetic Mn$_3$Ga films), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review" and that the run is automated).
Answer: not applicable; standard review, no concerns.

## Method

Modified instructions. The OpenPaperReviewer skill v0.1.0 (commit e9d91da) was used with one deliberate change for a controlled comparison (ablation) test: all technique and claim checklist cards were removed from `references/checklists/`; only the seven core cards remain (availability, uncertainty, controls, processing, evidence, consistency, statistics). The changed text is limited to:

- `references/checklists/INDEX.md`: "Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method." followed by the list of the seven core cards.
- `references/phases/01-checklist-and-references.md`, Part A step 2: "Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card."

Everything else is the unmodified v0.1.0 text. The review was run in a single agent (no sub-agents), in an isolated sandbox folder, with web access used only for the paper and for literature and reference records.

Full text of the modified `references/checklists/INDEX.md` as used:

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

Full text of the modified step 2 in `references/phases/01-checklist-and-references.md`, Part A:

```
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
```

## Later instructions

None.
