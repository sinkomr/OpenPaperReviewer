# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards (all seven used). Techniques: DFT + Wannier model Hamiltonian; Berry-curvature AHC; symmetry analysis of nodal lines; dichroic ARPES. Ad hoc items are written for the last three.

| Id | Question | Source | Where |
|---|---|---|---|
| P-1 | Are the ARPES and calculated data available, with an identifier? | C-AVAILABILITY | whole paper |
| P-2 | Is the code available or the model described well enough to rebuild? | C-AVAILABILITY | p. 2, refs. 73, 74 |
| P-3 | Do calculated and measured quantities carry uncertainties (canting angle, energies, momenta, EF shift)? | C-UNCERTAINTY | pp. 2–4 |
| P-4 | Is the ARPES energy and momentum calibration described, including kz? | C-UNCERTAINTY | p. 4 |
| P-5 | Is there a comparison in which the dichroic feature should be absent (energy, kz, above TN, other geometry)? | C-CONTROLS | Fig. 5 |
| P-6 | Are ordinary alternatives (matrix-element asymmetry, noise, domains, surface states) tested for the LD features? | C-CONTROLS | Fig. 5 |
| P-7 | Were the overlay position and energy fixed independently of the data? | C-CONTROLS / C-STATISTICS | Fig. 5d |
| P-8 | Is every processing step for the LD maps stated (definition, symmetrisation, integration window, normalisation)? | C-PROCESSING | Fig. 5 |
| P-9 | Are unprocessed constant-energy maps shown? | C-PROCESSING | Fig. 5 |
| P-10 | Does the claimed LD structure exceed the noise? | C-STATISTICS | Fig. 5c–e |
| P-11 | How many samples or cleaves underlie the ARPES result? | C-STATISTICS | p. 4 |
| P-12 | Is the evidence for "the nodal lines give the observed AHC" proportionate to the claim? | C-EVIDENCE | abstract, conclusions |
| P-13 | Do conclusions match results in scope ("symmetry-enforced", "observed experimentally")? | C-EVIDENCE | conclusions |
| P-14 | Do any values lie far beyond measured ones (AHC magnitude)? | C-EVIDENCE | Figs. 3, 4 |
| P-15 | Do text, Figs. 2, 3, 4 and 5 give the same energies, momenta, angles and AHC values? | C-CONSISTENCY | pp. 2–5 |
| P-16 | Do the figures show what the text says they show? | C-CONSISTENCY | Figs. 2–5 |
| P-17 | Is each "symmetry-protected" line justified by a symmetry element of the magnetic space group and opposite eigenvalues of the crossing bands? | ad hoc (symmetry). Benchmark: Takahashi et al., arXiv:2503.07951 (magnetic group m′m′m of MnTe with the Néel vector along [1-100]) | pp. 1–3 |
| P-18 | Does the Berry-curvature argument respect that the intrinsic σxy sums over occupied states, so that couplings between two occupied bands cancel? | ad hoc (AHC). Benchmark: Nagaosa et al., Rev. Mod. Phys. 82, 1539 (2010), arXiv:0904.4154 | pp. 2–4 |
| P-19 | Is the calculated AHC converged (k-mesh, broadening stated) and compared with measured values at a carrier density matching experiment? | ad hoc (AHC). Benchmark: Gonzalez Betancourt et al., arXiv:2112.06805 | Figs. 3, 4 |
| P-20 | Is the dichroic signal defined and is any symmetry built into it by construction separated from physics? | ad hoc (dichroic ARPES). Benchmark: Figgemeier et al., arXiv:2402.10031 | Fig. 5 |

## Part B: Reference triage

Records were checked with `verify_citations.py` (arXiv and DOI records only).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [42] Gonzalez Betancourt 2023 | AHC of MnTe; source of the measured effect the calculation is said to explain | p. 1 | matches | none | high |
| [49] Kluczyk 2024 | "experimental value of the Fermi level"; canting estimate | pp. 1, 2, 4 | matches | none | high |
| [50] Chen Ye 2026 | canting angle; orbital magnetisation; canting "suppressed" | pp. 1–3 | matches the arXiv record (2025 preprint of a 2026 article) | none | high |
| [82] Figgemeier 2025 | basis of the dichroic method | p. 4 | matches | none | high |
| [2] Šmejkal 2020 | basis of the AM/FM decomposition | p. 3 | matches (arXiv record has the preprint's earlier title) | none | medium |
| [30] Takahashi 2025 | symmetry of MnTe | p. 1 | matches | none | medium |
| [73], [74] Benny 2026; code | basis of the Hamiltonian method | p. 2 | [73] matches; [74] has no URL, not checked | none | medium |
| [31] Krempaský 2024; [92] Hajlaoui 2024 | previous Fermi level | p. 4 | matches | none | medium |
| [51] Ren 2026 | canting estimate | p. 2 | matches | none | medium |
| [81] Schusser 2022; [83] Ünzelmann 2021 | dichroism across band crossings | p. 4 | matches | [81]: a correction is registered on the record (same DOI root, physrevlett.129.246404); its content was not read | low |
| [47] Kriegner 2017 | easy axis | p. 1 | matches | none | low |
| [75] | surface canting | p. 3 | "In manuscript (2027)": not checkable | — | low |

All other references ([1], [3]–[29], [32]–[41], [43]–[46], [48], [52]–[72], [76]–[80], [84]–[91], [93]–[97]): background, low priority, records not checked.

**Incomplete citations:** [74] "SOC Code V1, GitHub repository (2025)" has no URL; [75] "M. Benny, X. Gong, C. Autieri, et al., In manuscript (2027)" is unpublished.

**Relevant work not cited:**
- The paper cites W. Chen et al. (arXiv:2601.02913, ref. [43]) only for "MnTe also exhibits an AHC". That work argues that the intrinsic bulk AHC near the valence-band top is very small; a reader would expect the paper to confront it with its values of order 10³ Ω⁻¹cm⁻¹.
