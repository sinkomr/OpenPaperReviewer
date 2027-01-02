# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: four-terminal dc and differential magnetotransport of a gated mRG Hall bar, and low-frequency voltage-noise spectroscopy. Ad hoc items were written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | Data statement |
| P-2 | Do headline quantities carry uncertainties and calibration (density, D, moiré period)? | C-UNCERTAINTY | p. 3, Figs. 1-4 |
| P-3 | Is there a comparison where the effect should be absent? | C-CONTROLS | Fig. 3D, S8, S10 |
| P-4 | Is each ordinary alternative (heating, valley/orbital switching, contacts, phase coexistence) tested by measurement? | C-CONTROLS | pp. 5-7 |
| P-5 | Is processing (symmetrization, bias annealing, PSD, fits) described and robust? | C-PROCESSING | pp. 18-19 |
| P-6 | Is the evidence strong enough for the tier-3 claims, and by more than one independent route? | C-EVIDENCE | AHC, parent state |
| P-7 | Are conclusions no stronger than results? | C-EVIDENCE | Abstract, Discussion |
| P-8 | Do samples, values and text agree with figures? | C-CONSISTENCY | whole paper |
| P-9 | Number of devices, cooldowns and scans behind each result? | C-STATISTICS | p. 18 |
| P-10 | Is a Chern state's filling and C checked by its Středa slope n = CeB/h, needed to call it incommensurate? | ad hoc (transport); benchmark: Zheng et al. [30] apply it | Fig. 1 |
| P-11 | Is each claimed Chern number backed by quantized Rxy and small Rxx in a line cut or field loop? | ad hoc (transport); unverified judgement | Fig. 1H, S6 |
| P-12 | For sliding charge order: narrow-band (washboard) noise scaling with current, or a sharp depinning threshold? | ad hoc (noise); benchmark: Cooper et al. [18], Madathil et al. [39] | Figs. 2-3 |
| P-13 | Is Joule heating separated from field-driven depinning? | ad hoc (noise); unverified judgement | p. 5, Fig. 4 |
| P-14 | Can the noise arise without sliding (switching fluctuators, noise at a phase boundary)? | ad hoc (noise); benchmark: Liu et al. [36] | Figs. 2-4 |

No core card was dropped; the card items on animal-study style randomization and blinding do not apply to this design.

## Part B: Reference triage

Record checks by `verify_citations.py` on 43 entries with a DOI or arXiv identifier: all match. Notices: [43] and [45] carry publisher corrections; both are background citations and no claim leans on the corrected content (not examined). [8, 11, 13, 14, 24, 26, 29, 37] had no identifier supplied and were not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [18] Cooper 2003 | background (noise in reentrant states) | p. 2 | matches | high (bears on what noise can discriminate) |
| [21] Lu EQAH | comparison; incommensurate Chern states | pp. 2, 7 | matches | high |
| [30] Zheng | incommensurate Chern insulators; resistive feature | pp. 3, 4 | matches | high |
| [46] Waters | resistive feature near ν=-2.4 | p. 4 | matches | high |
| [36] Liu | sliding-CDW noise analogy | p. 6 | matches | high |
| [39] Madathil | sliding Wigner solid | p. 2 | matches | medium |
| [47] Sun | STM support for fluctuations | p. 6 | matches | high |
| [32], [33] | moiré role | p. 3 | matches | medium |
| [5] Dong | definition of AHC | p. 2 | matches | medium |

Background, low priority: [1-4, 6-17, 19, 20, 22-29, 31, 34, 35, 37, 38, 40-45, 48-51].

Incomplete citations: [17] lacks its journal reference.

Relevant work not cited: none named.
