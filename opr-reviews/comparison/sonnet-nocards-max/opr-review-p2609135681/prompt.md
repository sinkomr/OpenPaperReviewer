# Prompt record

## Request

Standard review of arXiv:2609.13568v1 (Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request
Answer: not applicable (the request states "do a standard review"; no concerns were listed, so `review.concerns` is empty and the review is a standard review).

## Method

Modified instructions. The method is the OpenPaperReviewer skill 0.1.0 (commit e9d91da) with one deliberate change for a controlled ablation test: every technique and claim checklist card was removed, and only the seven core cards remain (`core/availability.md`, `core/uncertainty.md`, `core/controls.md`, `core/processing.md`, `core/evidence.md`, `core/consistency.md`, `core/statistics.md`). Two instruction files were edited to say so, and their full changed text follows. According to the run brief, nothing else was changed: every other file of the method (SKILL.md, rules.md, rubric.json, the phase files other than Phase 1, the templates, the core cards and the two scripts) is the 0.1.0 text as distributed.

Run-specific conditions that did not change the method's instructions: this was a single-agent run (no sub-agent tool was available, and the run was kept inside its own folders), so Phase 7 was not done in a fresh context; this is stated in `07_verification.md`.

### Changed file 1: references/checklists/INDEX.md (full text)

``````markdown
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
``````

### Changed file 2: references/phases/01-checklist-and-references.md (full text)

``````markdown
# Phase 1: Checklist and reference triage

Purpose: decide in advance what this review must look at and which references it must read, so that scrutiny is systematic and not driven by first impressions.

## Part A: Checklist

Build a numbered list, P-1, P-2, …, of things to check, from three sources.

1. Every core card. They apply to any empirical paper.
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
3. Every user concern from intake, as the question you restated it into, tagged `user`.

For a technique that matters to the paper's headline and has no card, write up to five items from that field's standard practice, tagged `ad hoc`. Each must name a benchmark source, which goes through verification in Phase 7 like any other citation. An item whose benchmark cannot be verified stays on the list, marked as unverified judgement.

Give each item: the question, its source (card id, `user` or `ad hoc`), and where in the paper it applies. Drop card items that plainly do not apply to this paper, and say which you dropped.

The items are questions for Phase 3 and Phase 5 to answer. A paper that does not address an item has not thereby failed; whether the gap matters is decided claim by claim.

## Part B: Reference triage

For every reference that a claim, a number, a method or the theoretical argument leans on, record:

- **Role.** What the paper uses it for: sole support for a claim; one of several supports; source of a number; basis of a method; theoretical basis; comparison or benchmark; background.
- **Where cited.**
- **Record check.** Whether the bibliographic record exists as cited: `matches`, `mismatch` (say which fields differ), `not found`, or `not checked` if you have no way to look it up.
- **Notices.** Any correction, expression of concern or retraction attached to the record you found.
- **Priority** for a deep-dive in Phase 4:
  - high: a headline or tier-3 claim leans on it as its sole or main support; or it supplies a key number or the theoretical basis of the argument; or it carries a retraction or expression of concern and any claim leans on it;
  - medium: it supports a tier-2 claim or justifies a method choice;
  - low: background.

Check the record and notices of every other reference as well, but list those references on one line as background, low priority, naming only any whose record does not match, cannot be found or carries a notice. A background reference with no DOI or arXiv identifier may be marked not checked.

Priority depends only on how much the paper's argument leans on the reference and on the state of its record. Who wrote it plays no part.

Then list:

- Incomplete or placeholder citations in the text, such as "[ref]" or a citation with no entry in the list.
- Relevant work the paper does not cite, only where you can name a specific source and say why a reader would expect it. Such a source goes through verification like any other.

Write both parts to `01_checklist_and_references.md`.
``````

## Later instructions

None that changed the scope or direction of the review. The run was started from an operational brief that fixed where files could be read and written, the run-record values to use (reviewer handle, tool, model, effort, human check, conflicts of interest) and where to deliver the final report.

One later message arrived in Phase 1, after a pause caused by a usage limit (about 12:13 UTC on 2026-12-15). It asked for a resume and a note of the interruption, and it changed nothing else; it is recorded here and in `07_verification.md`, verbatim:

> The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md. Finish with the validator and the same final report.
