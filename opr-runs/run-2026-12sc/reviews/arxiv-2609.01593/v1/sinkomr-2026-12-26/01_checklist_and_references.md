# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: Shubnikov–de Haas (SdH) oscillations in a shunted two-subband system (ad hoc items written), Lifshitz–Kosevich mass analysis (ad hoc), tilted-field spin zeros (ad hoc), thin-film proximity modelling (ad hoc). No core card was dropped; the blinding/randomization item of C-CONTROLS does not apply to this measurement and is kept only as a note.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data and code available, with identifiers? | C-AVAILABILITY | p. 8 |
| P-2 | Are numbers, sample lists and values consistent between text, figures and table? | C-CONSISTENCY | whole paper |
| P-3 | Can derived numbers be recomputed from the values given? | C-CONSISTENCY | Table I, p. 2–6 |
| P-4 | Does a control show the effect absent where it should be (uncapped wells; cap-only)? | C-CONTROLS | p. 2–3 |
| P-5 | Are ordinary alternatives tested by measurement? | C-CONTROLS | interface branch, lifetimes |
| P-6 | Is the number of independent samples and cooldowns stated? | C-STATISTICS | all samples |
| P-7 | Is the scatter in keeping with the measurement? | C-STATISTICS | Fig. 2, 3 |
| P-8 | Does each quantity carry an uncertainty, carried into derived values? | C-UNCERTAINTY | Table I |
| P-9 | Is every processing step described and robust? | C-PROCESSING | Methods |
| P-10 | Is the evidence proportionate to each claim, and each conclusion traceable to a result? | C-EVIDENCE | abstract, conclusion |
| P-11 | Is the disorder reference for differential lifetimes matched and its spread carried into the bound? | ad hoc (benchmark: Zimmerman et al., arXiv:2605.13722, which fits a disorder lifetime across a stack series) | Eq. (11) |
| P-12 | Does the Dingle/amplitude analysis of a shunted well validate its transfer function (current redistribution, τ_t/τ_q)? | ad hoc (benchmark: Zimmerman et al., arXiv:2605.13722) | Eq. (1), (3) |
| P-13 | Are LK masses consistent with InAs nonparabolicity and independent measurements? | ad hoc (benchmark: Yuan et al., arXiv:1911.02738) | Fig. 2d |
| P-14 | Is the first spin zero identified as the first, with all claimed samples measured? | ad hoc (unverified judgement: standard coincidence-method practice) | Fig. 3 |
| P-15 | Are the conditions of the wide-band self-energy met for nm-thick superconducting films? | ad hoc (benchmark: Reeg et al., arXiv:1801.06509) | Eq. (5)–(7) |

## Part B: Reference triage

Record check by `verify_citations.py` on DOIs supplied by the reviewer (the paper prints none): 44 of 46 matched on first author and year. Two mismatches were wrong DOIs guessed by the reviewer, not errors in the paper: [31] was then found as doi:10.1063/1.4941391 (title search; volume and article number agree); [36] was not found in a title search and is not checked. No notices were reported on the records looked up. [37], [39], [41] have no identifier and are not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [26] Zimmerman | prior method; lifetime shortening by Al; barrier dependence | p. 1, 6, 7, 8 | matches | high |
| [17] Reeg | theoretical basis of Eq. (5)–(7) | p. 1, 6, 9 | matches | high |
| [5] Shabani | "induced gap 0.5 Δ0, typical of Al on InAs" | p. 6 | matches | medium |
| [21] Aghaee | same statement | p. 6 | matches | medium |
| [27] Yuan | nonparabolic mass | p. 1, 4 | matches | medium |
| [46] Candido | ρ_xx form with a metallic channel | p. 1, 8 | matches | medium |
| [18, 19, 40] | self-energy and renormalization theory | p. 1, 4, 9 | matches | medium ([18] only opened) |
| [29] Michaelson | work-function values | p. 3 | matches | medium (no open copy) |
| [37], [38] | contraction and deformation-potential numbers | p. 3–4 | [38] matches, [37] not checked | medium |
| [22], [32] | tunnelling g-factor; InAs/Al band alignment | p. 2, 6 | matches | low |

Background, low priority (records matching unless said above): [1–4, 6–16, 20, 23–25, 28, 30, 31, 33–36, 39, 40, 42–45, 47–49].

Incomplete citations: [41] is a manuscript in preparation carrying a TEM statement. The "public repository" for the script has no citation.

Uncited relevant work: none that the reviewer can name from a source opened in this run.
