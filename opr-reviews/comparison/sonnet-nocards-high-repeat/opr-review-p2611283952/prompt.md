# Prompt record

## Request

Standard review of arXiv:2611.28395v2 (Intertwined Magneto-Structural Criticality Driving Heterogeneous Collective-Pseudospin Dynamics), run as part of a controlled comparison test of the method. This is an automated run: do a standard review, do not wait for answers.

(The run was launched with a longer brief that set isolation rules for the comparison test: work only inside the sandbox folders named in the brief, run no git commands, look for no existing reviews of this paper, and use only the files in the skill folder. It also fixed the values for run.json. None of that changed the scope or direction of the review.)

## Intake

Question asked: not asked: stated in the request ("Standard review ... do not wait for answers"). Mode: standard. Intake value: stated_in_request. No concerns were given.
Answer: none (nobody could answer; the run was automated).

## Method

Modified instructions. OpenPaperReviewer skill 0.1.0 at commit e9d91da, entry "skill", with ONE deliberate change made for an ablation test: all technique cards and claim checklist cards were removed from references/checklists/, leaving only the seven core cards (core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md). Two instruction passages were changed to say so. The rest of the method is as in the unmodified skill.

Changed passage 1, references/checklists/INDEX.md (full text of the file as used):

> # Index of checklist cards
>
> Ablation configuration: only the core cards are installed. There are no technique or claim cards in this copy of the method.
>
> Core cards, always used: core/availability.md, core/uncertainty.md, core/controls.md, core/processing.md, core/evidence.md, core/consistency.md, core/statistics.md.

Changed passage 2, references/phases/01-checklist-and-references.md, Part A, item 2 (as used):

> 2. Technique and claim cards: none are installed in this configuration (an ablation of the technique cards). Select none, and say "no technique cards installed (ablation)". List the techniques used in the paper, which all count as techniques with no card.

All other files of the skill folder (SKILL.md, rules.md, rubric.json, the phase files, the templates and the two scripts) were used as supplied.

Run notes: no sub-agent tool was used; the whole method ran in a single agent (see 07_verification.md).

## Later instructions

None.
