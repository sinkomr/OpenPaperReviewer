# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: (1) high-pressure resistance in a diamond anvil cell; (2) high-pressure powder X-ray diffraction with Rietveld refinement; (3) identification of the superconducting phase (sample identity and impurities). Ad hoc items were written for all three.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the results available? | C-AVAILABILITY 1 | Data statement |
| P-2 | Is the fitting and refinement described well enough to repeat? | C-AVAILABILITY 2 | §3.2, §3.3 |
| P-3 | Do samples, values and labels agree across text, figures and SI? | C-CONSISTENCY 1 | all |
| P-4 | Can derived numbers be recomputed? | C-CONSISTENCY 2 | activation energy, ξ, ΔTc, cell volumes |
| P-5 | Do the figures show what the text says? | C-CONSISTENCY 3 | Figs. 2, 4, 5, S1, S6 |
| P-6 | Do separate measurements show separate data? | C-CONSISTENCY 4 | Run1 and Run2 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | Te control |
| P-8 | Were steps taken against expectation bias? | C-CONTROLS 2 | XRD phase assignment |
| P-9 | Is each ordinary alternative tested by measurement? | C-CONTROLS 3 | Te and second phases |
| P-10 | Is evidence in proportion to each claim? | C-EVIDENCE 1 | no tier-3 claims; headline claims |
| P-11 | Do independent methods support each headline claim? | C-EVIDENCE 2 | superconductivity, structure |
| P-12 | Are conclusions no stronger than results? | C-EVIDENCE 3 | abstract, §4 |
| P-13 | Is any value beyond established limits? | C-EVIDENCE 4 | cell volumes, Pauli limit |
| P-14 | Is every processing step described? | C-PROCESSING 1 | normalisation, Tc and ΔTc criteria, fits |
| P-15 | Are unprocessed data shown? | C-PROCESSING 2 | XRD patterns, R(T) |
| P-16 | Do features survive other processing choices? | C-PROCESSING 3 | Hc2(0), Tc criterion |
| P-17 | Number of independent samples stated? | C-STATISTICS 1 | runs, crystals |
| P-18 | Are effects given with uncertainties? | C-STATISTICS 2 | Tc, Hc2, pressures |
| P-19 | Are analysis choices disclosed? | C-STATISTICS 3 | spectra and pressures shown |
| P-20 | Is the scatter what the method should give? | C-STATISTICS 4 | R(T), Tc(P) |
| P-21 | Uncertainty stated for reported quantities? | C-UNCERTAINTY 1 | pressures, Tc, lattice constants, Hc2 |
| P-22 | Uncertainty carried through? | C-UNCERTAINTY 2 | Hc2(0), ξ |
| P-23 | Calibration described? | C-UNCERTAINTY 3 | ruby pressure, XRD wavelength |
| P-24 | Is the resistive superconductivity backed by a test of the superconducting fraction or of Te inclusions (Te is reported to superconduct under pressure, and Te impurity is a stated caution for tellurides)? Benchmark: Zhao et al., arXiv:2312.10489 | ad hoc | §3.2 |
| P-25 | Is the pressure medium stated for transport and XRD? Unverified judgement | ad hoc | §2.2 |
| P-26 | Does each refined structure come with cell, positions and fit indices, and is it physically possible (volume per atom, systematic absences)? Benchmark: Toby, Powder Diffraction 21, 67 (2006) for fit indices and their limits | ad hoc | §3.3, Figs. S6, S7 |
| P-27 | Is the starting material's phase identity established, given that Si2Te3 is the compound that Si-Te phase-diagram studies report? Benchmark: arXiv:2511.00675 | ad hoc | §2.1, §3.1 |

No core-card item was dropped.

## Part B: Reference triage

The paper gives no DOIs. Identifiers were found through Crossref and checked with the lookup script: 40 records match; [10] differs in year (2021 as cited, 2022 issue); the lookup for [15] gives a first author other than the one cited (record: Sahoo; cited: A. K. Srivastava) for the cited volume and article number. No correction or retraction notice was reported by the lookup on any looked-up record. [4], [25]-[29], [32] and [41] were not checked by the script (background).

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| [19] Mishra 2016 | existence and structure of SiTe2 | p.3, p.5 | matches | high |
| [20] Bhattarai & Shen 2020 | band gaps, structure, effective mass, "consistent with" the activation energy | p.3, p.5, p.12 | matches | high |
| [22] Zhang et al. 2022 | predicted Tc of SiTe2 and Bi-SiTe2 | p.3, p.11 | matches | medium |
| [45], [46] | Te superconductivity, the control | p.8 | matches | medium |
| [8], [11], [14] | Hc2 comparison with TMDs | p.7, p.12 | matches | high |
| [21] Rau & Kannewurf 1966 | optical gaps | p.3 | matches | medium |
| [23] Prajapat 2017, [24] Li 2024 | synthesis, lattice constant | p.4, p.5 | match | medium |

Background, low priority (record matches unless noted above): [1]-[7], [9], [10], [12], [13], [15]-[18], [25]-[44], [47]-[50].

**Incomplete citations.** References [41]-[44] are listed but not cited anywhere in the main text or supplement. No placeholder citations.

**Relevant work not cited.**
- L. Zhao et al., "Pressure-induced superconductivity in tellurium single crystal", arXiv:2312.10489 (Phys. Rev. B 108, 214518): Te Tc(P) and Hc2 by phase, and a caution about Te impurity in tellurides.
- A. Göbgen et al., Inorg. Chem. 56, 11398 (2017), doi:10.1021/acs.inorgchem.7b01847: the Si-deficient Si2Te3-type phase and the question of SiTe2.
