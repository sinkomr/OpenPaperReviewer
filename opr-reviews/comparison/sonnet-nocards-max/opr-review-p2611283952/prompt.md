# Prompt record

## Request

Standard review of arXiv:2611.28395v2 (Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review" and says the run is automated and must not wait for answers).
Answer: not applicable. Mode: standard. No concerns were given.

## Method

Modified instructions. OpenPaperReviewer skill v0.1.0 at commit e9d91da, with one deliberate change for an ablation test: every technique card and every claim card was removed from the checklist folder; only the seven core cards remain (availability, uncertainty, controls, processing, evidence, consistency, statistics). Nothing else in the method was changed (rules, rubric, phases, templates and scripts are as in the commit). The changed text, in full, is:

`references/checklists/INDEX.md` (whole file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A, item 2:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

The files of the removed cards are deleted, so their text is not reproduced here. The review was run in a single agent with no sub-agents.

## Later instructions

One message arrived during the run, between Phase 2 and Phase 3, after the run had been stopped by a usage limit and the limit had reset. It did not change the scope or direction of the review (same paper, same standard review, same brief and isolation rules); it asked for the interruption to be noted in `07_verification.md`, which was done. Verbatim:

> The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md. Finish with the validator and the same final report.

