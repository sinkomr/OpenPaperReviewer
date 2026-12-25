# Checklist and reference triage

## Part A: Checklist
Techniques that matter to the headline: MBE growth, XRD (theta-2theta, rocking curves, RSM), HAADF-STEM, EDX. Ad hoc items are written for MBE, XRD and STEM-EDX. XPS, RHEED and AFM are secondary and have no ad hoc items.

| Item | Question | Source | Applies |
|---|---|---|---|
| P-1 | Are data behind the main results available, with a working identifier? | C-AVAILABILITY | p. 8 |
| P-2 | Are analysis steps (FWHM, lattice constant, thickness) reproducible? | C-AVAILABILITY / C-PROCESSING | p. 4-7 |
| P-3 | Do headline numbers carry uncertainties and calibration? | C-UNCERTAINTY | p. 4-7 |
| P-4 | Is there a reference or control for quality claims (substrate, bare interface)? | C-CONTROLS | Fig. 2 |
| P-5 | Are ordinary alternatives tested for each interpretation? | C-CONTROLS | p. 6-7 |
| P-6 | How many films and regions support each result? | C-STATISTICS | all |
| P-7 | Does each conclusion match a result, no more strongly? | C-EVIDENCE | abstract, summary |
| P-8 | More than one independent line for each headline claim? | C-EVIDENCE | headline |
| P-9 | Same values and samples everywhere; numbers recomputable; figures show what text says? | C-CONSISTENCY | all |
| P-10 | Is cation stoichiometry (Ag:Ta) measured quantitatively? Unverified judgement. | ad hoc, MBE | growth, E-03 |
| P-11 | Are growth window and flux dosing reported well enough to repeat? Unverified judgement. | ad hoc, MBE | p. 4 |
| P-12 | Is the measured out-of-plane constant compared with the elastically expected strained value? Benchmark: the SI of ref. 29 (C-009). | ad hoc, XRD | p. 6 |
| P-13 | Can the RSM resolve the difference between coherent and relaxed positions? Unverified judgement. | ad hoc, XRD | Fig. 2b, e |
| P-14 | Do STEM/EDX statements about interface width account for beam broadening and projection? Unverified judgement. | ad hoc, STEM | p. 7 |

Core card items dropped: protection against expectation (randomisation and blinding, not meaningful for a growth report); effect sizes and thresholds (no statistical tests); separate-data check is kept under P-9.

## Part B: Reference triage
Record check: DOI records looked up with verify_citations.py for refs 15-18, 20-22, 26-29, 32, 33; all match their records (an apparent year mismatch on 27 was an error in the string typed for the lookup, not in the paper). No correction or retraction was reported for them.

| Ref | Role | Where cited | Priority |
|---|---|---|---|
| 29 KTaO3 ferroelectric | comparison; analogy for expanded c | p. 3, 6 | high |
| 26 Tachikawa AgTaO3 films | sole source of the 3.935 A comparison; "limited" thin-film work | p. 3, 6 | high |
| 20 Soon | sole support for R-3m and "no anomaly" | p. 3 | medium |
| 19 Belyaev | sole support for R3c assignment (no DOI; not found beyond citing works) | p. 3 | medium |
| 22 Li et al. | sole support for the phase sequence | p. 3 | medium |
| 32 Wolcyrz | source of bulk lattice constants, basis of mismatch values | p. 5 | high |
| 28 KTaO3 MBE | intermixing analogy; MBE background | p. 3, 7 | medium |
| 18 Francombe | first synthesis, orthorhombic | p. 3 | medium |
| 15, 17 | antiferroelectric storage potential | p. 3 | medium |
| 16 Valant review | permittivity, TGA statement | p. 3 | medium |
| 33 Kaspar | XPS assignment caveat | p. 6 | low |

Background, low priority, not checked beyond the list: 1-14, 21, 23-25, 27, 30, 31, 34-38.

- **Incomplete or placeholder citations:** the data DOI "10.34863/xxxx" (p. 8). Ref. 19 has no journal, volume or pages. Ref. 35 (Friedrich, Knipping, Laue 1913) is cited for "Laue fringes"; it is the discovery of X-ray diffraction, not a description of thickness fringes (from the reference's title only; not opened).
- **Uncited work a reader would expect:** Fu and Itoh's review of silver perovskite oxides (C-007), which discusses AgTaO3 as a quantum paraelectric.
