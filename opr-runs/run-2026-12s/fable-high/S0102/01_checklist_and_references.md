# Phase 1: Checklist and reference triage

## Part A: Checklist

### Techniques the paper uses

1. Zero-field and longitudinal-field muon spin relaxation at a pulsed source (ISIS EMU and HIFI), with multi-component relaxation fits. Ad hoc items written: P-17 to P-21.
2. Redfield analysis of the field dependence of a relaxation rate. Ad hoc items written: P-22, P-23.
3. Muon stopping-site prediction (MEOWN, an electrostatic-potential model with a neural-network seeding step) and dipolar-field calculation. Ad hoc items written: P-24 to P-27.
4. Solid-state synthesis of polycrystalline samples. No ad hoc items: the headline does not rest on a synthesis claim; sample characterization is covered by core items P-5 and P-12.

### Core-card items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (muon spectra, fit parameters) available, and does the paper say where? | C-AVAILABILITY 1 | whole paper; no data statement |
| P-2 | Is the analysis code available, or described well enough to repeat (fit windows, fixed parameters, the muon-site code and its inputs)? | C-AVAILABILITY 2 | pp. 3, 7, 9; Ref. [35] |
| P-3 | Does each reported quantity (A1, A2, λ1, λ2, σ, Hloc, τc, ν, dipolar fields, TN values) carry an uncertainty, with its origin? | C-UNCERTAINTY 1 | Figs. 3, 4, 6–8; Table I; p. 9 |
| P-4 | Are uncertainties propagated into derived quantities (A1/A2 ratio, Hloc, τc, ν, calculated fields)? | C-UNCERTAINTY 2 | Fig. 4; Table I; p. 9 |
| P-5 | Is the calibration described (α, background, full asymmetry), and does it enter the result as stated? | C-UNCERTAINTY 3 | p. 3; Abg values on pp. 3, 4, 5, 7 |
| P-6 | Is there a comparison in which the claimed effect should be absent, and is it absent there? (Here: the Gd compound as the "homogeneous" reference, measured the same way.) | C-CONTROLS 1 | pp. 4–5; Figs. 2–4 |
| P-7 | For each headline interpretation, is every ordinary alternative tested by a measurement and not only argued against? | C-CONTROLS 3 | pp. 3–9 |
| P-8 | Is each processing step between raw counts and plotted parameters described well enough to repeat (grouping, α, background, fit function, fit range, fixed parameters)? | C-PROCESSING 1 | pp. 3–5, 7 |
| P-9 | Are the unprocessed data (asymmetry spectra) shown or available alongside the fitted parameters? | C-PROCESSING 2 | Figs. 2, 5, 8a |
| P-10 | Do the features the claims rest on survive reasonable changes of the fit model (number and form of components, background)? | C-PROCESSING 3 | pp. 3–5, 8 |
| P-11 | For the tier-3 or broad claims, is the evidence strong enough to exclude ordinary explanations? | C-EVIDENCE 1 | pp. 10–11 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | whole paper |
| P-13 | Does each conclusion in the abstract and final section correspond to a specific result in the body, stated no more strongly? | C-EVIDENCE 3 | Abstract; pp. 11 |
| P-14 | Does any quoted or plotted value lie beyond a limit set by established theory or far from values the paper's own equations give? | C-EVIDENCE 4 | Table I vs Eq. (4) and Fig. 7; σ vs calculated fields |
| P-15 | Are the same samples, values and units given everywhere (TN1, TN, Abg, figure numbering, which component is fast or slow)? | C-CONSISTENCY 1, 3 | Abstract; pp. 3–8 |
| P-16 | Can the derived numbers be recomputed from the values given (ν = 1/τc; λ(0) from Hloc and τc; A1/A2 from A1 and A2; "2/3 drop")? | C-CONSISTENCY 2 | Table I; Figs. 3, 4, 7 |

Core items also kept, answered in Phase 5: number of independent samples and what counts as one (C-STATISTICS 1, as P-28); analysis choices disclosed (C-STATISTICS 3, as P-29); scatter in keeping with the measurement (C-STATISTICS 4, as P-30); separate measurements show separate data (C-CONSISTENCY 4, as P-31).

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-28 | How many independent samples lie behind each result, and is the number stated? | C-STATISTICS 1 | p. 2 |
| P-29 | Are the analysis choices that affect the result disclosed (which temperatures and fields are shown, fit function choice, which component was Redfield-fitted)? | C-STATISTICS 3 | pp. 3–7 |
| P-30 | Is the scatter of the fitted parameters what the quoted error bars allow? | C-STATISTICS 4 | Figs. 3, 4, 6–8 |
| P-31 | Where panels are presented as separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 2, 5, 8a |

Dropped as plainly not applicable: C-CONTROLS 2 (randomization and blinding of allocation: no allocation of subjects or treatments in this design); C-STATISTICS 2 (significance thresholds: the paper uses no significance tests).

### User concerns

None. This is a standard review; the intake question could not be asked because the run is automated.

### Ad hoc items

| Item | Question | Source | Benchmark | Where it applies |
|---|---|---|---|---|
| P-17 | At a pulsed source the pulse width sets an upper limit on observable precession frequencies. Is the fraction of the signal that falls outside the time window (missing initial asymmetry) quantified and used in the interpretation? | ad hoc | C-001 (pulsed-source limit stated there) | pp. 3–5; Figs. 2, 3 |
| P-18 | In a polycrystalline magnet with static fields, one third of the polarization is longitudinal to the local field and relaxes only by dynamics. Does the interpretation of the low-temperature signal respect which part of the polarization it is? | ad hoc | C-001 (Kubo-Toyabe recovery to one third) | pp. 3–5 |
| P-19 | Is the choice of relaxation function justified by comparing alternatives, and is the same model applied to both compounds before a difference in line shape is interpreted? | ad hoc | unverified judgement (no benchmark source opened that states this requirement) | pp. 3–5 |
| P-20 | Longitudinal-field decoupling distinguishes static from dynamic relaxation only when the applied field is large compared with the internal field. Is that condition met? | ad hoc | C-001 (LF holds the polarization "in the limit of large BL") | pp. 5, 7; Figs. 5–8 |
| P-21 | Is a multi-site (crystallographic) origin of multiple components tested against a multi-phase (magnetic) origin by a quantity that differs between them? | ad hoc | unverified judgement | pp. 5, 9 |
| P-22 | Do the fitted Redfield parameters reproduce the data through the stated equation, with the stated gyromagnetic ratio? | ad hoc | C-003 (γµ = 2π × 135.5 MHz/T) | p. 7; Table I; Fig. 7 |
| P-23 | Is the Redfield form used inside its range of validity (fluctuation rate large compared with γµHloc), and are parameter uncertainties given when the roll-off is defined by one or two field points? | ad hoc | C-001 for the fast-fluctuation (motional narrowing) regime; the quantitative condition is unverified judgement | p. 7; Fig. 7 |
| P-24 | Does the muon-site calculation include the lattice distortion caused by the muon, or state that it does not? | ad hoc | C-002 | p. 9; Ref. [35] |
| P-25 | Has the site-prediction method been validated against established sites in comparable materials (oxides) independently of the present data? | ad hoc | C-002; C-005 | p. 9 |
| P-26 | Are the inputs to the dipolar-field calculation stated and sourced: crystal structure, magnetic structure, moment sizes and directions, all magnetically inequivalent positions of each site? | ad hoc | C-002 (dipolar field given the site and the magnetic structure) | p. 9 |
| P-27 | Is a calculated static dipolar field compared with a measured quantity of the same kind (a precession frequency or static width), within stated uncertainties on both sides? | ad hoc | unverified judgement | p. 9 |

## Part B: Reference triage

Record checks were made with the method's lookup script on 21 references for which a DOI or arXiv identifier could be given (the paper prints none): 20 records match on first author, year and title; none carries a correction, retraction or expression-of-concern notice in the record found.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Basu et al., PRB 102, 020409 (2020) | Source of numbers (ordered moments, propagation vectors K1, K2); sole outside support for the two transitions and for phase coexistence; basis of the dipolar calculation | pp. 2, 3, 5, 8, 9 | matches (doi:10.1103/PhysRevB.102.020409; arXiv:2005.10861) | none | high |
| [35] Pandey et al., arXiv:2609.17063 (2026) | Basis of the muon-site and dipolar-field method | pp. 3, 9 | matches (arXiv:2609.17063) | none | high |
| [36] Slichter, Principles of Magnetic Resonance, 3rd ed. (1990) | Theoretical basis of Eq. (4) | p. 7 | matches (doi:10.1007/978-3-662-09441-9, looked up in Phase 7; the paper gives no identifier) | — | medium |
| [20] Kushwaha et al., PRB 109, 224418 (2024) | One of several supports for the Ho phase diagram; support for "unique in its family" | pp. 1, 2, 10 | matches (doi:10.1103/PhysRevB.109.224418) | none | medium |
| [21] Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) | Synthesis route; ordering temperature of the Gd compound | pp. 2, 5 | not checked (the DOI tried, 10.1039/b200550f, is this review's guess and was not found; no identifier is printed in the paper) | — | medium |
| [22] Kumar et al., ACS Appl. Energy Mater. (2026) | Support for "magnetocaloric responses of Ho, Tb, and the isotropic Gd are actually very similar" | pp. 1, 10 | matches (doi:10.1021/acsaem.6c00366; arXiv:2512.24758) | none | medium |
| [37] Jeevan et al., PRB 84, 184405 (2011); [38] Gill et al., PRB 106, 224410 (2022) | Support for treating anticorrelated amplitudes as redistribution of spectral weight | p. 8 | match | none | medium |
| [41] Zorko et al., Nat. Commun. 5, 3222 (2014) | Comparison for the significance claim | p. 11 | matches | none | medium |
| [42]–[46] | Support for the novelty statement "not reported in any d-f coupled magnetic systems" | p. 11 | [42], [43], [46] match; [44], [45] not checked (no identifier) | none found | medium |
| [28]–[30], [33] | Basis of the µSR method as described | pp. 2 | [28] matches; [29], [30] books, not checked; [33] not checked | none found | low |
| [31], [32], [34] | Instruments and analysis program | pp. 2, 3 | match | none | low |

Background, low priority: [1]–[17], [19], [23]–[27], [39], [40], [47], [48]. Of these, [16], [24], [25], [26], [27], [40] were looked up and match; the others have no identifier in the paper and were not checked. None was found to carry a notice. [47] and [48] are facility proposal records without venue or identifier. [6] and [22] are cited without volume or page ("Nature Communications (2026)", "ACS Applied Energy Materials (2026)").

### Incomplete or placeholder citations

- [36] is cited for "the Redfield theoretical model" as a whole book with no chapter or equation number.
- [47], [48]: beam-time proposals, title and year only.
- [6], [22]: no volume or article number.
- No citation in the text lacks an entry in the list.

### Relevant work the paper does not cite

- S. Chhillar, K. Mukherjee and C. S. Yadav, "Large magnetodielectric coupling in the vicinity of metamagnetic transition in 6H-perovskite Ba3GdRu2O9", arXiv:2110.01417, J. Phys.: Condens. Matter (doi:10.1088/1361-648X/ac4a57) [C-008]. A reader would expect it because it is a dedicated study of the magnetism of Ba3GdRu2O9, the compound presented here as the simple homogeneous reference; its abstract reports an ordering signature at about 14.8 K, three metamagnetic transitions at 1.8 K and "complex magnetic behavior".
- S. J. Blundell and T. Lancaster, "DFT+µ: Density functional theory for muon site determination", Appl. Phys. Rev. 10, 021316 (2023), arXiv:2307.10076 [C-002]. A reader would expect a muon-site calculation to be placed against the established first-principles approach and its known requirements.

## Sources opened in this phase

| Id | Source | Access | Used for |
|---|---|---|---|
| C-001 | S. J. Blundell, Spin-polarized muons in condensed matter physics, Contemporary Physics 40, 175 (1999); arXiv:cond-mat/0207699 | full text (arXiv) | P-17, P-18, P-20, P-23 |
| C-002 | S. J. Blundell and T. Lancaster, DFT+µ: Density functional theory for muon site determination, Applied Physics Reviews 10, 021316 (2023); arXiv:2307.10076 | full text (arXiv) | P-24, P-25, P-26 |
| C-003 | A. D. Hillier et al., Muon spin spectroscopy, Nature Reviews Methods Primers 2, 4 (2022); doi:10.1038/s43586-021-00089-0 | abstract page with glossary (publisher page; body not available) | P-22 |
| C-005 | A. Pandey et al., MEOWN, arXiv:2609.17063 (v1 of 15 Sep 2026 and v2 of 9 Dec 2026) | full text | P-25 |
| C-008 | S. Chhillar, K. Mukherjee, C. S. Yadav, arXiv:2110.01417 | abstract (and text search of the arXiv full text) | uncited relevant work |
