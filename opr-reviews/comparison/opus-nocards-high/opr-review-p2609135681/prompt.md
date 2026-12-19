# Prompt record

## Request

"Standard review of arXiv:2609.13568v1 (Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

(The request came inside a written brief from the agent running the comparison test. The brief also set isolation rules: the review could read and write only its own sandbox folders, and could use the web only for the paper and for literature and reference records. It also set the paper and output paths and the values for run.json.)

## Intake

Question asked: not asked: stated in the request (the request asks for a standard review and says the run is automated).
Answer: none (standard review).

## Method

Modified instructions: OpenPaperReviewer skill 0.1.0 at commit e9d91da, with one deliberate change made for an ablation test: all technique and claim checklist cards were removed, and only the 7 core cards remain. Every other file is unchanged from 0.1.0 at e9d91da. The full text of the two changed passages follows.

`references/checklists/INDEX.md`, full text as used:

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

`references/phases/01-checklist-and-references.md`, Part A step 2, as used:

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

## Later instructions

One message, received mid-run, from the coordinating agent after a usage-limit interruption (verbatim):

> The usage limit has reset: continue your review from where you stopped. Re-read your brief and your saved files first, keep to the same isolation rules, and note the interruption in 07_verification.md.

It changed no part of the method or the scope. The brief and the saved files were re-read (all intact), and the review resumed where it had stopped.
