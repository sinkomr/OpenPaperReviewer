# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques with ad hoc items: scanning photocurrent microscopy under transverse bias; drift and diffusion of photoexcited electron-hole populations (pump-probe photovoltage); field-assisted (Poole-Frenkel) dissociation analysis. No user concerns (standard review).

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the data behind the main results available? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis described well enough to redo it? | C-AVAILABILITY 2 | Figs. 2c, 4c, 4f |
| P-3 | Does each headline quantity carry an uncertainty with its origin? | C-UNCERTAINTY 1 | 47x; D/mu |
| P-4 | Are uncertainties and model assumptions carried into derived values? | C-UNCERTAINTY 2 | D/mu; sT; beta |
| P-5 | Are field, fluence and spot-size calibrations described? | C-UNCERTAINTY 3 | pp. 6, 13-16 |
| P-6 | Is there a control in which the effect should be absent (a free-carrier reference sample or regime) measured the same way? | C-CONTROLS 1 | Figs. 1, 4 |
| P-7 | Was each ordinary alternative tested by a measurement? | C-CONTROLS 3 | headline claims |
| P-8 | Is each processing step (normalization, baseline, fit window) described? | C-PROCESSING 1 | Figs. 1e, 3, 4 |
| P-9 | Do results survive other fit windows and functional forms? | C-PROCESSING 3 | Figs. 2c, 3b, 4c |
| P-10 | Is evidence for tier-3 claims strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | correlated state; condensate |
| P-11 | Do independent measurements support each headline claim? | C-EVIDENCE 2 | SPCM vs TPV |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, p. 17-18 |
| P-13 | Does any value lie beyond established limits, and is it accounted for? | C-EVIDENCE 4 | beta; D; IQE |
| P-14 | Same samples and values everywhere? | C-CONSISTENCY 1 | D1, D2, five devices |
| P-15 | Do quoted numbers follow from the inputs? | C-CONSISTENCY 2 | 47x, 100%, 48, 27 mV/um |
| P-16 | Do figures show what the text says? | C-CONSISTENCY 3 | Figs. 1-4 |
| P-17 | Number of devices behind each result? | C-STATISTICS 1 | Figs. 1-4 |
| P-18 | Are analysis choices (which device, which threshold) disclosed? | C-STATISTICS 3 | p. 7 |
| P-19 | Is scatter consistent with error bars? | C-STATISTICS 4 | Figs. 3b, 4c |
| P-20 | Does the drift analysis account for ambipolar motion of an electron-hole population (dark densities n0, p0 and injected density known)? | ad hoc: Shen and Vignale [C-003]; Efros [C-004] | pp. 7, 14-17 |
| P-21 | Is the fitted Poole-Frenkel coefficient compared with its value for the material's permittivity, and does the barrier stay positive? | ad hoc: PF coefficient [C-005]; Bi2Se3 permittivity [C-006] | Fig. 2c, Eq. (4) |
| P-22 | Is the field inside the channel measured rather than assumed to be Vt/d (voltage probes or potential mapping)? | ad hoc: unverified judgement | p. 6 |
| P-23 | Are thermal contributions to the photosignal under bias bounded? | ad hoc: unverified judgement | p. 7 |

Dropped: C-CONTROLS 2 (randomization and blinding; device physics measurement), C-PROCESSING 2 folded into P-1, C-STATISTICS 2 (no significance tests), C-CONSISTENCY 4 (no panels presented as independent look duplicated; checked by eye).

## Part B: Reference triage

Record checks were made with the record-lookup script on DOIs supplied by the reviewer.

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [13] Hou et al. 2019 | main support for long-range exciton picture; source of Eb, aB, Ld | pp. 3, 6, 8, 9, 10 | matches | none reported by lookup | high |
| [14] Becerra Silva et al. 2025 | prior superdiffusion; basis of TPV method | pp. 3, 14, 17 | not checked (no DOI found; preprint arXiv:2502.03558 located) | none seen | high |
| [12] Gross et al. 2021 | nanosecond lifetimes | p. 3 | matches | none reported | medium |
| [15] Nandi 2012, [16] Finck 2011 | Hall response vanishing in counterflow | pp. 3-4 | matches | none reported | medium |
| [27] Frenkel 1938, [28] Liraz and Tessler 2022 | basis of Eq. (4) | p. 11 | [27] matches; [28] not checked (no DOI confirmed) | none reported | medium |
| [26] Hou et al. 2020 | Eth variation from doping and defects | p. 7 | not checked | none seen | low |

Background, low priority: [1]-[5], [7]-[11], [17]-[20], [30], [31] match their records and the lookup reported no notice; [6], [21]-[25], [29], [32], [33] not checked.

Incomplete or placeholder citations: none found in the text.

Relevant work not cited: treatments of ambipolar drift of photoexcited electron-hole populations, for example Shen and Vignale [C-003], which states that a neutral grating without background carriers has zero drift velocity. A reader would expect ambipolar transport to be addressed, because the paper's discriminator is the absence of drift.
