# Prompt record

## Request

"Standard review of arXiv:2610.36482v2 (Nano-Nb Superconducting 3D Josephson Junctions Arrays in Cu-Normal Matrix: Superconducting Phase Coherence and Quantum Fluctuations Properties), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers."

## Intake

Question asked: not asked: stated in the request (the request says "do a standard review, do not wait for answers").
Answer: none needed; standard review.

## Method

Modified instructions: the full text follows.

OpenPaperReviewer skill 0.1.0 at commit e9d91da, entered through the skill (SKILL.md), with one deliberate change for an ablation test: all technique and claim checklist cards were removed, so only the seven core cards remain (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Two files were changed to say so; every other file of the method (SKILL.md, rules.md, rubric.json, the other phase files, the templates, the core cards and the scripts) is the unmodified 0.1.0 text. The two changed files, verbatim:

### references/checklists/INDEX.md (as changed)

```markdown
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

### references/phases/01-checklist-and-references.md (as changed)

```markdown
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
```

Run conditions given by the person running the test (not part of the method): isolation rules restricting reading to the sandbox, no git commands, no searching for existing reviews of the paper, web use only for the paper and the literature; run.json values for tool, reviewer, human check and conflicts supplied by them.

## Later instructions

None.
