# Prompt record

## Request

Standard review of arXiv:2612.07675v1 (Anisotropic magnetotransport and optical response of the multiband low-carrier antiferromagnet ), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

## Intake

Question asked: not asked: stated in the request
Answer: none. The request itself says to do a standard review and not to wait for answers, so the review mode is standard and no concerns were supplied.

## Method

Modified instructions: the full changed text follows.

The method is the OpenPaperReviewer skill, version 0.1.0, commit e9d91da, entry `skill`, with ONE deliberate change made by the person running the test: this is an ablation test in which all technique and claim checklist cards were removed. Only the seven core cards remain (availability, uncertainty, controls, processing, evidence, consistency, statistics). Everything else in the skill folder (SKILL.md, references/rules.md, references/rubric.json, the phase files 00 to 07 except as stated below, the templates, the scripts) is as in v0.1.0.

The changed text is the following two items; nothing else was altered.

1. `references/checklists/INDEX.md`, as it stands in this copy, in full:

```
# Index of checklist cards

Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.

Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.
```

2. `references/phases/01-checklist-and-references.md`, Part A, step 2, as it stands in this copy, in full:

```
2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.
```

The technique and claim card files themselves were deleted from the folder, so their text cannot be reproduced here. Consequence for this review: the checklist in `01_checklist_and_references.md` has no technique cards; for techniques that matter to the headline claims it uses `ad hoc` items, each naming a benchmark source that is verified in Phase 7.

Test conditions given by the person running the test (they do not change the scope or direction of the review): all reading and writing confined to a sandbox folder (the skill folder, this paper's folder, a work folder and this output folder); no use of any installed copy of the skill; no search for other reviews of the paper; web access only for the paper itself and for the literature and reference records the method calls for; the run is automated, so questions that the method would put to the user are recorded in the final report instead. The values recorded in `run.json` (tool, model identifier, reasoning effort, reviewer, human check, conflicts of interest) were supplied or read from the tool as described in `07_verification.md`.

## Later instructions

One message arrived during the run, after a usage limit had stopped it (Phases 0 to 2 had been written and the references read; no Phase 3 scrutiny file existed yet). It is recorded verbatim. It did not change the scope or direction of the review, and the interruption is noted in `07_verification.md`.

"The usage limit has reset: continue your review from where you stopped. Re-read your own output and work folders to see what is done, keep to the same brief and isolation rules, and note the interruption in 07_verification.md. Finish with the validator and the same final report."
