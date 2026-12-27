# Prompt record

## Request

Standard review of arXiv:2612.16445v1 (Rashba spin-orbit splitting at the SrTaO3/SrTiO3 interface), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review" and that nobody will answer questions; the run was also not interactive).
Answer: not applicable. Mode: standard. No concerns were given, so `review.concerns` is empty.

## Method

Modified instructions. This is an ablation test: the run used the OpenPaperReviewer skill, version 0.1.0 at commit e9d91da, with one deliberate change. All technique cards and claim checklist cards were removed; only the 7 core cards remain (`core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`). Every phase (0 to 7) was run in order with the phase files and templates the skill names. The whole method was run in a single agent with no sub-agents (see `07_verification.md`).

The changed text, as it stands in the copy that was used, is the following two passages. Everything else is the standard v0.1.0 skill. The unchanged original wording of these passages was not available to this run, so only the changed copy is reproduced.

Phase 1, Part A, item 2 (`references/phases/01-checklist-and-references.md`):

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

`references/checklists/INDEX.md` (whole file):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Run conditions given with the request (not part of the method): the run was confined to its sandbox folders and used the web only for the paper itself and for the literature and reference records the method calls for; where the method says to tell the user something mid-run, that goes into the final report.

## Later instructions

None that changed the scope or direction of the review. One procedural message arrived after the run had been interrupted by a usage limit (verbatim): "The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md. Finish with the validator and the same final report." It asked only to resume and to log the interruption; the phase at which the review had stopped was read from the files on disk, and the interruption is noted in `07_verification.md`.
