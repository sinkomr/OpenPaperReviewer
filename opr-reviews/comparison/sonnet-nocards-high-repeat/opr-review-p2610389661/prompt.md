# Prompt record

## Request

Standard review of arXiv:2610.38966v1 (Coexistence of superconductivity and magnetic order in BaFe$_2$S$_3$: evidence for orbital-sele), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request ("standard review"; the run was also stated to be automated).
Answer: not applicable. Mode: standard. No concerns were given.

## Method

Modified instructions. The OpenPaperReviewer skill v0.1.0 at commit e9d91da was used with ONE deliberate change, made for an ablation test: all technique and claim checklist cards were removed, leaving only the 7 core cards (availability, uncertainty, controls, processing, evidence, consistency, statistics). `references/checklists/INDEX.md` and Phase 1 step 2 of the skill copy state this ("no technique cards installed (ablation)"). The rest of the skill text (SKILL.md, rules.md, rubric.json, phase files, templates, scripts) was used unchanged. The full changed text is the skill folder given to the run; the differences are exactly the removed cards and the two sentences naming them.

## Later instructions

None.

## Modified text (full text of what differs from the unmodified skill v0.1.0)

The skill folder given to this run differs from the unmodified skill in the removal of all technique and claim checklist cards. Only the 7 core cards remain (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). The two texts that say so are:

`references/checklists/INDEX.md` (complete file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, item 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

All other files of the skill (SKILL.md, rules.md, rubric.json, the other phase files, templates and scripts) were used as supplied. No sub-agents were used.
