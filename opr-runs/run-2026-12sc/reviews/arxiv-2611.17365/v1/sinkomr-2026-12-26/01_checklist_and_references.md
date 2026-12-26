# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: TES electrothermal characterization; pulsed-photon calibration of an athermal phonon calorimeter; optimal filtering; phonon transmission at solid-helium interfaces. Ad hoc items are written for the photon calibration and the interface physics.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data, or a place to get them, stated? | C-AVAILABILITY | whole paper |
| P-2 | Is the analysis described well enough to redo? | C-AVAILABILITY | III, App. C |
| P-3 | Does each headline number carry an uncertainty with systematics? | C-UNCERTAINTY | Fig. 4, Table I |
| P-4 | Are calibration assumptions carried into derived values? | C-UNCERTAINTY | III B, App. C |
| P-5 | Is there a comparison in which the effect should be absent? | C-CONTROLS | dry vs wet |
| P-6 | Is every ordinary alternative for the loss tested by measurement? | C-CONTROLS | IV B |
| P-7 | Are processing steps (filtering, deconvolution, fits, cuts) described? | C-PROCESSING | III B, Fig. 5 |
| P-8 | Do conclusions match results in scope and strength? | C-EVIDENCE | abstract, IV C, V |
| P-9 | Does more than one independent method support the headline? | C-EVIDENCE | III B, App. C |
| P-10 | Do values and samples agree across the paper? | C-CONSISTENCY | all |
| P-11 | Can derived numbers be recomputed? | C-CONSISTENCY | Fig. 4, 8, Table I |
| P-12 | Do figures show what the text says? | C-CONSISTENCY | Fig. 3-8 |
| P-13 | Are the number of devices, fills and traces stated? | C-STATISTICS | II, III |
| P-14 | Is the scatter in keeping with the quoted errors? | C-STATISTICS | Table I, Fig. 6 |
| P-15 | Is the photon flux at the chip verified in each fill state? | ad hoc (benchmark: C-004) | III B |
| P-16 | Is Poisson (mean-variance) calibration checked for position dependence and noise consistency? | ad hoc (benchmark: C-004) | App. C |
| P-17 | Are prior measurements of phonon transmission into He, including surface-condition effects, addressed? | ad hoc (benchmark: C-016) | I, IV B |

Core-card items dropped: randomization and blinding (single-device cryogenic measurement); duplicate-image check beyond P-12.

## Part B: Reference triage

Record checks by `verify_citations.py` on the DOIs and arXiv identifiers linked in the PDF (44 of 50 references): 41 match; the three reported mismatches ([22] author initials, [38] and [39] collaboration authorship) are formatting differences. No notice was reported for any record. [17], [19], [20], [26], [31], [34] have no identifier and were not checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [4] HeRALD 2024 | earlier use of the concept; only other TESSERACT He-cell data | I | matches | high |
| [7] Armatol 2026 | comparison for dry ECE; resolution figure | I, III B | matches | high |
| [31] Osterman thesis | sole support that He does not perturb quasiparticle diffusion | IV B | not checked | high |
| [32] Tanatarov 2010 | the 1 % transmission input and the 1.49 meV limit | IV B | matches | high |
| [33] Martinez 2019 | 40 % Si/Al transmission input | IV B | matches | medium |
| [36] Kim 2015 | population above 1.49 meV | IV B | matches | high |
| [45] Matava & Williams 2026 | basis of the δ analysis | App. C | matches | high |
| [8] Bui 2025 | resolution figure | I | matches | medium |
| [15] Swartz & Pohl 1989 | anomalous transmission background | I | matches | medium |
| [21], [22] Wyatt et al. | prior anomalous transmission | I, IV B | [21] matches, [22] matches apart from initials | medium |
| [35] Msall & Wolfe 1997 | ballistic limit of 5 meV | IV B | matches | medium |
| [41] Li 2025 | superfluid-cooled qubits | IV C | matches | medium |
| [34] Moore thesis | 70 % pair-breaking input | IV B | not checked | medium |

Background, low priority: [1], [2], [3], [5], [6], [9]-[14], [16]-[20], [23]-[30], [37]-[40], [42]-[44], [46]-[50] (no record problems beyond those above).

Incomplete or placeholder citations: none found.

Relevant work not cited:
- Swanenburg and Wolter, Phys. Rev. Lett. 33, 882 (1974) [C-001]: heat-pulse transmission of high-frequency phonons from Si into superfluid He.
- Taborek and Goodstein, Phys. Rev. B 22, 1550 (1980) [C-002]: heat-pulse reflection showing the diffusely scattered phonons enter helium.
