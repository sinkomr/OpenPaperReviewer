# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) low-temperature differential conductance with in-plane field rotation; (2) ballistic Bogoliubov–de Gennes modelling used to convert an anisotropy into β/α; (3) cross-sectional STEM. Ad hoc items were written for all three.

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are data and code available? | C-AVAILABILITY | whole paper |
| P-2 | Do the headline numbers carry uncertainties that include model and calibration terms? | C-UNCERTAINTY | β/α, 9.3 %, ξ |
| P-3 | Is the field-plane calibration described with its residual uncertainty, and is that carried into the anisotropy? | C-UNCERTAINTY | SM III, Fig. 2 |
| P-4 | Is there a control in which the anisotropy should be absent? | C-CONTROLS | Fig. S6(e,f) |
| P-5 | Is each ordinary alternative (out-of-plane field, stray fields, vortices, magnetization non-collinearity) excluded by a measurement? | C-CONTROLS | pp. 3–4 |
| P-6 | Were angle order and device selection protected against expectation? | C-CONTROLS | Fig. 2 |
| P-7 | Are numerical differentiation, G(0) extraction and normalization described? | C-PROCESSING | Figs. 2, S9 |
| P-8 | Does the number of devices support the conclusions? | C-STATISTICS | Figs. 2, S7 |
| P-9 | Do headline claims rest on more than one independent kind of measurement? | C-EVIDENCE | β/α, origin |
| P-10 | Are abstract and conclusions no stronger than the results? | C-EVIDENCE | abstract, p. 6 |
| P-11 | Do figures, text, captions and supplement agree? | C-CONSISTENCY | Figs. 3, S3, S5 |
| P-12 | Can derived numbers be recomputed (ξ, Z, lobe averages, k_F d)? | C-CONSISTENCY | pp. 7, 16, 19 |
| P-13 | Does the measured angular dependence have the symmetry and axes the model requires, with crystal axes stated? | ad hoc [C-002, C-003] | Figs. 2(c), 3(e) |
| P-14 | Is the field-rotation anisotropy separated from the orbital effect of a small out-of-plane field? | ad hoc [C-001] | SM III |
| P-15 | Is the extracted SOC ratio robust to barrier strength, spin polarization, α and the superconductor length actually used? | ad hoc [C-003] | Figs. 3(g), S5 |
| P-16 | Does microscopy show an in-plane structural anisotropy (two orthogonal directions compared) matching the claimed symmetry? | ad hoc [C-002] | Fig. 4 |

Dropped core items: image duplication (C-CONSISTENCY 4) found no repeated panels to question beyond the stated replots (Fig. 2(a) left panel reappears in Fig. S10(b), as the caption says); limits established by theory (C-EVIDENCE 4) does not apply.

## Part B: Reference triage

Record checks by `verify_citations.py` (11 records, all match; no notice reported).

| Ref. | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [46] Martínez 2020 | source of α and Z; earlier MAAR | pp. 2, 3, 7, SM V | matches | high |
| [41] Costa & Fabian 2021 | theoretical basis of the model | pp. 2, 3, 7 | matches | high |
| [48] Högl 2015 | basis of MAAR and symmetry | pp. 3, 4, 7 | matches | high |
| [53] González-Ruano 2025 | V/MgO as the only SOC-active region; S/F/F anisotropy | pp. 5, 7 | matches | high |
| [51] Yang 2021 | defects/disorder linked with D-SOC | p. 5 | matches | high |
| [50] Serin 2009 | prior report of the dislocation network | p. 4 | matches | medium |
| [42] Martínez 2018 | P > 0.7–0.8 | p. 2 | matches | medium |
| [43] González-Ruano 2020 | P > 0.7–0.8 | p. 2 | matches | medium |
| [4] Tuero 2026 (review) | triplet correlations in V/MgO/Fe | p. 6 | matches | medium |
| [47] Kalcheim 2015 | coherence-peak asymmetry | p. 2 | matches | low |

Background, low priority: [1–3], [5–40], [44], [45], [49], [52], [54–72]. [3] matches; the others were not checked (no identifier given in the reference list or not looked up).

**Incomplete citations:** "1NEWREF[4, 19]" and "NEWREF[20]" in SM IX (p. 20). [59] repeats [1].

**Uncited work:** none named.
