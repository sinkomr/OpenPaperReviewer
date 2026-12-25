# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards applied: all seven. Dropped: C-CONTROLS 2 (randomization/blinding; not applicable to these device measurements); C-AVAILABILITY 2 (code) folded into P-15.

Techniques with ad hoc items: ST-FMR torque analysis; anomalous-Hall loop shift and current-induced switching; magnon-transport torque through an antiferromagnetic insulator; symmetry/spin-wave classification; ferroelectric switching verification.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are uncertainties stated, and does the scatter fit them? | C-UNCERTAINTY 1, C-STATISTICS 4 | Figs. 2g, 3f |
| P-2 | Are all fitted components and fit choices reported, and is the raw angular data shown? | C-PROCESSING 1-3 | ED Fig. 4 |
| P-3 | Is the calibration of rf current, current density and device geometry consistent? | C-UNCERTAINTY 2-3 | SI Note 1, p12 |
| P-4 | Are there controls in which the effect should be absent? | C-CONTROLS 1 | ED Figs. 6, 10 |
| P-5 | Do the numbers agree between text, figures and supplement? | C-CONSISTENCY 1-3 | whole paper |
| P-6 | Are data and code available? | C-AVAILABILITY 1-2 | p34 |
| P-7 | How many devices and repeats stand behind each result? | C-STATISTICS 1, 3 | Figs. 2-4 |
| P-8 | Are controls measured on the same device and conditions as the effect? | C-CONTROLS 3 | Figs. 3, 4, ED Fig. 10 |
| P-9 | Would an antiferromagnet without momentum-dependent splitting give the same transverse component? | ad hoc (benchmark: magnon torque depends on Néel-vector orientation, Pu et al., arXiv:2601.05737) | Fig. 2 |
| P-10 | Is the magnon-transport origin shown by thickness dependence or insulating-spacer controls? | ad hoc (benchmark: Chai et al., Nat. Commun. 15, 5975) | p28 |
| P-11 | Is the angular law a discriminating test, or required by the film's symmetry? | ad hoc (benchmark: Liang et al., Nat. Commun. 17, 5140, symmetry analysis) | Fig. 2g |
| P-12 | Are the tier-3 claims supported by evidence that excludes ordinary explanations, and by more than one method? | C-EVIDENCE 1-3 | headline |
| P-13 | Is the comparison with prior work accurate, with prior demonstrations acknowledged? | C-EVIDENCE 4 | pp3-4, ED Table 2 |
| P-14 | Does the symmetry argument hold for the full Hamiltonian, not only the minimal model? | ad hoc (unverified judgement: representation theory of the little group) | pp4-5, Methods |
| P-15 | Does the measured transport direction sample the claimed momentum dependence? | ad hoc (unverified judgement: momentum-space argument from the paper's own Eq. 9) | Fig. 2 |
| P-16 | Is the ferroelectric switching path and resulting domain/cycloid state measured? | ad hoc (benchmark: Heron et al., Nature 516, 370) | ED Fig. 9 |
| P-17 | Are switching and loop-shift data complete, reproducible and consistent with the saturated Hall signal? | ad hoc (unverified judgement) | Figs. 3, 4 |

## Part B: Reference triage

Records were looked up by identifier with `scripts/verify_citations.py`; results in the last section.

| Ref | Role | Where | Priority |
|---|---|---|---|
| 42 Liang 2026 | prior work on the same stack; method of torque efficiency; sole support for thickness statement | pp8, 28, SI | high |
| 41 Chai 2024 | prior voltage-controlled magnon torque and logic in BFO | p3 | high |
| 18 Han 2020 | background on AFM magnon transport | p2 | medium |
| 61 Jeong 2014 | model parameters ("Model 2") | p21 | medium |
| 31 Xue 2021 | basis for chirality reversal | p3, p4, p10 | medium |
| 40 Huang 2024 | prior ferroelectric control of chiral magnon transport | p3 | medium |
| 51 Baek 2018 | loop-shift threshold | p11 | medium |
| 52, 53 | ferroelectric diode; 180° switching | p10 | medium |
| 36, 37 | cycloid imaging and switching | p3 | medium |

Background, low priority: all other references (1-17, 19-30, 32-35, 38, 39, 43-50, 54-60, 62-69).

Incomplete or placeholder citations: none found. The "observed 14° angle" (p25) refers to no result in the paper. ED Table 2's reference numbers do not match the list (claim E-02). Ref. 54 (exchange coupling in BFO heterostructures) is cited for the voltage-controlled magnetic anisotropy effect.

Relevant work not cited: none added; ref. 41 is cited but not for its logic-in-memory demonstration.

## Record checks

- Identifiers were assigned by bibliographic search where the paper gives none.
- Match: all references checked except those below.
- Ref. 11: the arXiv record is dated 2023; the paper prints 2024 (year of a later version is possible). Not treated as an error.
- Ref. 29 (Husain, Phys. Rev. Lett. 137, 036702): not checked; the search did not return this record and no identifier was found.
- Notices found on records: corrections on refs 4, 8, 14, 39 and 55. No retraction found. No claim verdict leans on these.
