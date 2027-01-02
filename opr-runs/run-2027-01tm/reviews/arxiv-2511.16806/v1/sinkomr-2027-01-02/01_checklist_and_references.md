# Phase 1: Checklist and reference triage

## Part A: Checklist

No user concerns (standard review). No core card was dropped. Techniques: pulsed-field magnetotransport, quantum-oscillation analysis (background subtraction, extremum indexing, Lifshitz-Kosevich damping), Landau-level modelling. Ad hoc items were written for the last two.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data and analysis available in enough detail to repeat? | C-AVAILABILITY | whole paper |
| P-2 | Do the derived quantities (v, EF, F0, kF, n, m) carry uncertainties that include input and model choices? | C-UNCERTAINTY | pp. 9, 10, 13–14 |
| P-3 | Is there a control that separates quantum oscillations from background or instrumental structure? | C-CONTROLS | Figs. 2, 4 |
| P-4 | Are headline interpretations tested against alternatives (DSI, Rashba, background artefact, moving EF)? | C-CONTROLS | Sections 2.3, 2.4, Discussion |
| P-5 | Is each processing step described, and do features survive reasonable changes? | C-PROCESSING | Figs. 2–5 |
| P-6 | Is the evidence proportionate to the tier-3 claims (new regime, mass enhancement, unification)? | C-EVIDENCE | abstract, Conclusion |
| P-7 | Do text, equations, figures and quoted values agree with each other? | C-CONSISTENCY | whole paper |
| P-8 | Are numbers of samples stated, and does scatter fit the measurement? | C-STATISTICS | Sections 2, 4 |
| P-9 | Does the oscillation phase used in the fit follow from the Landau-level quantization (phase 2πn(B), where n is the level index at EF)? | ad hoc, quantum oscillations; benchmark: Onsager quantization as in Shoenberg (not opened, unverified judgement); also checkable from the paper's own Eq. 2 | Eqs. 3–5 |
| P-10 | Do the model's level crossings fall at the measured extrema, with the fitted parameters? | ad hoc, quantum oscillations; benchmark: logic | Fig. 3 |
| P-11 | Is the n = 0 level of the massive Dirac spectrum treated as one state per spin? | ad hoc, Landau levels; benchmark: Jiang et al. (ref. 28), C-001 | Eq. 2 |
| P-12 | Are two-component LK fits identifiable (phase branch, mass degeneracy), and are the masses consistent with the band model? | ad hoc, LK analysis; benchmark: the amplitude formula itself (Eq. 6) | Fig. 4 |
| P-13 | Is a fixed chemical potential justified in the quantum limit of a low-density 3D system? | ad hoc, Landau levels; benchmark: level-degeneracy counting (unverified judgement) | Discussion |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on 48 references with DOIs (2027-01-02): all were found, none carried a correction or retraction notice. By hand: ref. 32 is printed as "Phys. Rev. Lett. 8, 021055" but the record is Physical Review X; ref. 39 is printed as "Phys. Rev. Lett. 95, 195119" but the record is Physical Review B. Refs. 1, 12 and 47 are books without identifiers (not checked).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 28 Jiang 2017 | theoretical basis (Eqs. 1, 2) | p. 6–7 | matches | none found | high |
| 45 Sun 2020 | source of g = 27 | p. 9 | matches | none found | high |
| 34 Wang H. 2018 | comparison: same oscillations, DSI explanation; carrier density | pp. 2, 3, 5, 9, 14 | matches | none found | high |
| 35 Xing 2024 | prior explanation (Rashba) | pp. 2, 3, 5 | matches | none found | high |
| 26 Mutch 2019 | growth method; gap; carrier density | pp. 3, 9, 14 | matches | none found | high |
| 19 Tang 2019 | comparison: 1/B samples' frequencies | pp. 12, 14 | matches | none found | high |
| 36 Chen 2015 | Hamiltonian | pp. 6–8 | matches | none found | medium |
| 44 Mizzi 2024 | related mechanism (YbB12) | p. 8 | matches | none found | medium |
| 46 Liang 2018 | EF in valence band | p. 9 | matches | none found | medium |
| 48 McCollam 2005 | two-component amplitude | p. 10 | matches | none found | medium (formula re-derived directly) |
| 4, 29 | 1/B frequencies | p. 14 | match | none found | medium |
| 1, 2, 3, 5–18, 20–27, 30–33, 37–43, 47, 49–51 | background and method; low priority. Mismatches: 32, 39 (above) | | | | low |

**Incomplete citations.** None with a placeholder. Ref. 29 and ref. 38 give truncated journal names.

**Relevant uncited work.** C. M. Wang, H.-Z. Lu and X. C. Xie, "Quantum oscillation beyond the quantum limit in pseudospin Dirac materials", Phys. Rev. B 102, 041204 (2020), doi:10.1103/PhysRevB.102.041204 (C-007): a theory of non-1/B oscillations beyond the quantum limit from the competition of Dirac Landau levels and Zeeman splitting, applied to 3D Dirac materials. A reader of a paper claiming a new regime with this mechanism would expect it.
