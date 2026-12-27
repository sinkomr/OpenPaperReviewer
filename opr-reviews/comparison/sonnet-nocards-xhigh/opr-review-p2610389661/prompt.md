# Prompt record

## Request

Standard review of arXiv:2610.38966v1 (Coexistence of superconductivity and magnetic order in BaFe$_2$S$_3$: evidence for orbital-sele), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request.
Answer: not applicable. The request states "Standard review" and "This is an automated run: do a standard review, do not wait for answers", so the mode is standard and the intake is stated_in_request. No concerns were given.

## Method

Modified instructions. The method is the OpenPaperReviewer skill v0.1.0 at commit e9d91da, with ONE deliberate change made for an ablation test: all technique and claim checklist cards were removed, and only the seven core cards remain. Technique cards were removed for an ablation test. Every other file of the skill (SKILL.md, references/rules.md, references/rubric.json, the phase files, the templates and the scripts) is as in v0.1.0 at e9d91da. The two passages that were changed read, in full:

Phase 1 (references/phases/01-checklist-and-references.md), Part A, item 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

references/checklists/INDEX.md, in full:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

The run was done by a single agent for all phases (no sub-agents were used), following SKILL.md as written.

## Later instructions

One message arrived from the coordinator while the run was in Phase 0 (reading the method and the paper; no output file had been written yet). Verbatim:

> The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md. Finish with the validator and the same final report.
