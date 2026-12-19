# Checklist cards

A card is a short list of questions an experienced referee would ask. This README is the guide for card authors: the kinds of card, the format, the rules and the folders.

## Which cards the method uses

From version 0.2, the method uses only the seven core cards, which live in the skill at [`plugin/skills/open-paper-reviewer/references/checklists/core/`](../plugin/skills/open-paper-reviewer/references/checklists/core/). Phase 1 reads every one.

The technique and claim cards in this folder are **not part of the method**, and reviews do not read them. Version 0.1 loaded them in Phase 1. A comparison on ten papers, with the same model run with and without them, found no measurable benefit (the run without them scored and recalled at least as well, within run-to-run noise) at about 20% extra cost per review. The models already know these checks, and Phase 1 now writes up to five ad hoc items for each headline technique instead. The details are in [`opr-reviews/comparison/`](https://github.com/sinkomr/OpenPaperReviewer/tree/e296968b7c969b0da1e3dafba1783efd2e4cf755/opr-reviews/comparison) on the development branch.

The cards are kept, with their indexes, so that a later test can try them again, for example a narrow card for a technique that reviews keep getting wrong. A proposal to bring any of them back into the method should come with a comparison run showing that it helps.

## Three kinds of card

- **Core** cards (in the skill, under `checklists/core/`) apply to any empirical paper: evidence, controls, statistics, uncertainty, processing, consistency, availability. The phase instructions check citations.
- **Technique** cards apply to claims that rest on a measurement, synthesis or analysis technique, such as neutron scattering or Thomson scattering.
- **Claim** cards apply to a kind of claim, whatever technique supports it, such as a claim of superconductivity or of quantum advantage. They ask what evidence a careful demonstration of that kind of claim needs, and which ordinary explanations it must exclude.

## Format

```markdown
---
id: T-EXAMPLE
name: Name of the technique or kind of claim
type: technique
field: physics/condensed-matter
applies_when: the paper does X, measures Y, or bases a claim on Z
version: "0.1"
---

# Name of the technique or kind of claim

Abbreviations: XYZ, long form of XYZ.

## 1. Short label

**Question.** A question that can be answered from the paper.

**Why it matters.** What can go wrong, in general terms, in one to three sentences.

**Resolved by.** What a paper shows when this is handled well.

**Benchmark.** [1]

## Sources

| # | Reference | Identifier |
|---|---|---|
| 1 | First author et al., Title, Venue volume, first page (year) | doi:10.xxxx/xxxxx |
```

What the card's author found in each source is kept out of the card, so that reviews do not load it. It goes in `card-sources/` at the root of the repository, at the card's own path, for example `card-sources/physics/condensed-matter/example.md`:

```markdown
# Sources of T-EXAMPLE

| # | Identifier | Access | Where it supports the item |
|---|---|---|---|
| 1 | doi:10.xxxx/xxxxx | full text | Section and a one-line paraphrase of the supporting point |
```

- `type` is `core`, `technique` or `claim`. The `id` is upper case and starts with `C-` for a core card, `T-` for a technique card and `CL-` for a claim card.
- `field` is `any` for a core card. For any other card it is the folder the card is in, for example `physics/condensed-matter`.
- `name` is plain: no parentheses. Define an abbreviation at its first use in an item, or in one Abbreviations line under the title.
- `applies_when` is at most 45 words. It goes into the folder's `INDEX.md`.
- A reference names the first author followed by "et al." when there are three or more authors, and gives the first page only.
- `Access` is `full text` or `abstract`: the level the card's author actually reached when checking the source.

## Rules for cards

1. **Questions, not accusations.** Each item asks something a paper can answer well or badly. A paper that answers it well has earned the claim.
2. **General.** An item describes a recurring issue with the technique or the kind of claim. It does not describe, or point at, any particular paper, group or controversy.
3. **Every benchmark was opened.** A source is listed only if the card's author opened it and found the supporting point there. Its file in `card-sources/` says where. A technique or claim item with no source that could be opened is left out. A core-card item that is a matter of logic, not of field practice, may say "None needed" and give the reason.
4. **Benchmarks are sources a reader can find.** Prefer review articles, standards and recommendations from standards bodies, and well-known methods papers, open access where possible.
5. **Paraphrase.** Quote at most a phrase of under 15 words from any source.
6. **Short.** Two to four items for a core card; five to eight for a technique or claim card.
7. **No repeats of the core cards.** A technique or claim card asks what is specific to its technique or kind of claim. General questions about statistics, controls or data availability belong to the core cards.

`python3 scripts/check_card.py <card>` checks the format of a card and of its file in `card-sources/`. `python3 scripts/check_card_sources.py <card>` checks that each source's record exists and matches. Neither checks that a source supports its item: that needs someone to open it.

## Folders

Optional cards live in a folder for their field and, for large fields, a subfolder for the subfield. The index takes each folder's title from this table, so a new folder needs a row here.

| Folder | Title |
|---|---|
| `physics/` | Physics |
| `physics/amo/` | Atomic, molecular and optical physics |
| `physics/astrophysics/` | Astrophysics and cosmology |
| `physics/biological/` | Biological physics |
| `physics/condensed-matter/` | Condensed matter and materials |
| `physics/gravitation-precision/` | Gravitation and precision tests |
| `physics/methods/` | Methods used across experimental physics |
| `physics/nuclear/` | Nuclear physics |
| `physics/optics-photonics/` | Optics and photonics |
| `physics/particle/` | Particle physics |
| `physics/plasma/` | Plasma physics and fusion |
| `physics/quantum-information/` | Quantum information and quantum devices |
| `physics/soft-matter/` | Soft matter, fluids and nonlinear physics |

The `INDEX.md` files, the top-level one here and one per folder, are generated from the cards by `scripts/build_prompts.py`, as is the table of core cards the skill reads; do not edit them by hand.

## Adding a card

Put an optional card in the folder for its field and subfield here, or a core card in the skill's `checklists/core/`, with its file of source notes at the same path under `card-sources/`, run `python3 scripts/build_prompts.py` to update the indexes, and open a pull request. `CONTRIBUTING.md` in the repository describes the review a new card goes through.
