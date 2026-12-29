# 01 Checklist and reference triage

## Part A: Checklist

All seven core cards apply. Dropped core items: C-CONTROLS 2 is kept only as a disclosure question (blinding is not customary for depth profiles); C-EVIDENCE 1 has no tier-3 claim to apply to; C-AVAILABILITY 2 (code) is minimal here (no custom code reported).

Techniques: ToF-SIMS depth profiling, ARXPS, cross-sectional HR-TEM. Ad hoc items are written for all three.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data behind the main results available, and how? | C-AVAILABILITY | p. 8 |
| P-2 | Is the analysis described well enough to repeat? | C-AVAILABILITY | pp. 3–4 |
| P-3 | Same samples and values everywhere, and data for every listed sample? | C-CONSISTENCY | whole paper |
| P-4 | Can quoted numbers be recomputed from the figures? | C-CONSISTENCY | Figs. 2, 4, 5 |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY | Figs. 1–5 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY | Figs. 2, 4 |
| P-7 | Is there a control in which each effect should be absent? | C-CONTROLS | SIMS, TEM |
| P-8 | Were blinding or pre-set analysis rules used, or stated as not used? | C-CONTROLS | Fig. 5 |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS | SIMS |
| P-10 | Are all processing steps stated? | C-PROCESSING | SIMS, XPS |
| P-11 | Are unprocessed data shown for headline results? | C-PROCESSING | Figs. 2, 4 |
| P-12 | Do features survive other processing choices (for example another normalisation)? | C-PROCESSING | Figs. 2, 4, 5 |
| P-13 | Is evidence proportionate, with more than one independent line per headline claim? | C-EVIDENCE | abstract |
| P-14 | Are abstract and conclusion statements stated no more strongly than the results? | C-EVIDENCE | abstract, p. 7 |
| P-15 | Are any values beyond established limits? | C-EVIDENCE | all |
| P-16 | Is the number of independent samples and profiles stated? | C-STATISTICS | SIMS, XPS, TEM |
| P-17 | Are effects given as sizes with uncertainties? | C-STATISTICS | Fig. 5 |
| P-18 | Is the scatter consistent with the measurement? | C-STATISTICS | Fig. 2 |
| P-19 | Does each quantity carry an uncertainty? | C-UNCERTAINTY | Figs. 1, 3, 5 |
| P-20 | Is each instrument or axis calibration described? | C-UNCERTAINTY | sputter depth, TEM scale |
| P-21 | SIMS: are matrix (ionisation-yield) and sputter-transient effects addressed before intensities are read as concentrations? | ad hoc; benchmark Ekar et al. 2021 [C-009] | Figs. 2, 4, 5 |
| P-22 | SIMS: is the depth scale calibrated per material and compared with TEM? | ad hoc; unverified judgement | Fig. 2 |
| P-23 | SIMS: is hydrogen from vacuum, FIB, cap or wet processing separated from hydrogen of the oxide (reference sample, D-labelling, OH⁻ profile)? | ad hoc; unverified judgement | Figs. 2, 4 |
| P-24 | XPS: are fitted components, residuals and binding energies shown? | ad hoc; Greczynski and Hultman 2022, not opened [C-010] | Fig. 1 |
| P-25 | XPS: is the Ta oxidation-state model compared with published depth-resolved Ta oxide fits? | ad hoc; benchmark McLellan et al. [C-003] | p. 3 |
| P-26 | TEM: are thickness values measured at several places, with the interface criterion stated? | ad hoc; benchmark Frost et al. [C-011] | Fig. 3 |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on DOIs or arXiv identifiers that the review supplied (the paper prints only one identifier). "Matches" refers to first author, year and title. No notice was reported on any record.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [8] Crowley 2023 | support for "losses largely at Ta–air interface" and for non-uniform TLS | pp. 2, 5, 7 | matches | high |
| [21] Gordon 2014 | theoretical basis for hydroxyl as TLS | p. 5 | matches | high |
| [13] Dhas 2025 | behaviour "mirrored" in Nb; CMP slurry oxide | pp. 2, 5 | matches | medium |
| [24] McLellan 2023 | comparison for stratified oxide | p. 4 | matches | medium |
| [16] Fang 2023 | basis for nitrogen as diffusion barrier | p. 2 | matches | medium |
| [17] Bhatia 2023 | CMP process; indirect support for α-Ta | p. 2 | matches | medium |
| [19] Frost 2024 | XPS peak fitting | p. 3 | matches | medium |
| [18] Greczynski 2022 | cited for the three-week native oxide and for FWHM practice | pp. 2, 3 | matches | low |

Background, low priority: [1]–[7], [9]–[12], [14], [15], [20], [22], [23]. All records were found. For [1] and [10] the script flagged only the form of the first author's name (a collaboration name; a missing space in the record).

Incomplete citations: none found. No citation is given at p. 2 for "The use of ALD TaN as a seed layer enabled the formation of an α-phase Ta film"; [17] would support it.

Relevant work not cited: Lozano et al., arXiv:2503.12889 [C-007], reports ToF-SIMS detection of hydrogen in α-Ta films after HF treatment and its microwave effect; a reader would expect it in a paper on hydrogen species in α-Ta for superconducting circuits. Holder et al., arXiv:1303.6713 [C-008], is a calculation of an OH-rotor TLS on alumina, the mechanism the paper's wording describes.
