# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques: high-pressure resistivity in a DAC; Hall effect and magnetoresistance with two-carrier analysis; upper-critical-field analysis; synchrotron XRD; DFT structure search and topology. Ad hoc items were written for the first four and for the DFT work. Core cards used: all seven. None dropped.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data, code, supplementary material available? | C-AVAILABILITY | whole paper |
| P-2 | Do Tc, Hc2, densities and pressures carry uncertainties and stated criteria? | C-UNCERTAINTY | Figs. 1, 5 |
| P-3 | Are there controls: repeat runs, bulk-sensitive probe, decompression, impurity phases excluded? | C-CONTROLS | pp. 13–14 |
| P-4 | Are fits and reductions shown with data and residuals? | C-PROCESSING | Eq. (1), Fig. 1d, Fig. 3b |
| P-5 | Is the evidence proportionate to the mechanism claims? | C-EVIDENCE | pp. 12–15 |
| P-6 | Do text, captions and figures agree? | C-CONSISTENCY | whole paper |
| P-7 | Are correlations supported by sample size and selection? | C-STATISTICS | Figs. 5c, 6 |
| P-8 | Is the pressure medium stated and the run-to-run spread explained? Benchmark: Tomita et al. [C-002] report that published dTc/dP values for MgB2 differ with pressure medium and shear stress. | ad hoc | pp. 4–5, Fig. 5d |
| P-9 | Do the two-carrier parameters reproduce ρyx, zero-field ρ and MR together? Benchmark: the paper's Eq. (1) and the standard two-band expressions (textbook, not opened: unverified judgement). | ad hoc | Figs. 2, 5a |
| P-10 | Do Hc2 slopes, Tc criterion and extrapolation agree with the plotted points? Benchmark: the paper's GL expression; unverified judgement otherwise. | ad hoc | Fig. 1d |
| P-11 | Is each high-pressure structure shown by a refinement with quality factors? Unverified judgement. | ad hoc | Fig. 3, S2 |
| P-12 | Is spin-orbit coupling stated, and are Z2 and surface states documented for the pressure concerned? Unverified judgement. | ad hoc | p. 5, Fig. 4 |

## Part B: Reference triage

Record checks with `verify_citations.py`; no correction or retraction notice was reported for any record checked.

| Ref | Role | Where cited | Record | Priority |
|---|---|---|---|---|
| 28 Song 2021 | sole support for ambient structure, surface superconductivity, Dirac and surface states; growth method | pp. 3–6, 12 | matches | high |
| 8 Zeng 2022 | Ta4CoSi Tc and distance; Fig. 6 | pp. 3, 15 | matches | high |
| 47 Petrov 2021 | Fig. 6 α-Ga point | p. 15 | matches (2D Mater. 8, 035056; doi:10.1088/2053-1583/ac0713) | high |
| 27 Wang 2018 | FePX3 superconductivity under compression | p. 3 | matches | medium |
| 46 Bordet 2000 | Fig. 6 CaSi2 point | p. 15 | matches | medium |
| 3 Nagamatsu 2001 | MgB2 Tc | p. 15 | matches | medium |
| 9 Ryu 2011 | Nb4NiSi | pp. 3, 15 | matches | medium |
| 13 Carnicom 2018 | TaRh2B2 | pp. 3, 15 | matches | medium |
| 25 Zhang 2025 | LaP2 point | p. 15 | matches (doi:10.1103/t445-8hck) | medium |
| 30 Pei 2023 | MoB2 points; DAC method | pp. 4, 15 | matches | medium |

Background, low priority, record checked and matching: 1, 2, 4, 5, 6, 7, 11, 14, 21, 23, 26, 32, 36, 38, 44, 45. The remaining references were not checked.

Incomplete citations: none found. The superconducting Tc of 14 K used for CaSi2 in Fig. 6 comes from Sanfilippo et al., Phys. Rev. B 61, R3800 (2000), which is not in the reference list (ref. 46 is a structural study). Relevant work not cited: Tomita et al. [C-002] on the negative pressure derivative of Tc in MgB2, which bears directly on p. 15.
