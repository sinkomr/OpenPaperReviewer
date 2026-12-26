# Phase 1: Checklist and reference triage

## Part A: Checklist

Core cards used: C-AVAILABILITY, C-UNCERTAINTY, C-CONTROLS, C-PROCESSING, C-EVIDENCE, C-CONSISTENCY, C-STATISTICS. No core item dropped. No user concerns (standard review).

Techniques that matter to the headline claims: two-tone spectroscopy against drive power, photon-number calibration, conditional-displacement readout, drive-induced transition measurement, Floquet and averaged-Hamiltonian theory. Ad hoc items were written for each.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are the data behind the main results available, and does the paper say where? | C-AVAILABILITY | Data statement; ref 54 |
| P-2 | Is the analysis code available, or the analysis described well enough to rewrite? | C-AVAILABILITY | Ref 54; App. E |
| P-3 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY | Table I, Table II, text |
| P-4 | Are uncertainties propagated into derived quantities, including calibration and model assumptions? | C-UNCERTAINTY | Photon number, collapse point, χz |
| P-5 | Is the calibration of each instrument described and how it enters the result? | C-UNCERTAINTY | App. E 2, Fig. 17 |
| P-6 | Is there a comparison in which the effect should be absent, shown to be absent? | C-CONTROLS | Figs. 3, 4 |
| P-7 | Were steps taken to stop expectations shaping the data (ordering, fixed analysis)? | C-CONTROLS | Figs. 3, 4, 19 |
| P-8 | Is every ordinary alternative to each headline interpretation tested by measurement? | C-CONTROLS | Collapse, inversion |
| P-9 | Is each step from raw data to plotted result described well enough to repeat? | C-PROCESSING | Figs. 3, 4, 14, 17 |
| P-10 | Is unprocessed data shown or available for the headline results? | C-PROCESSING | Figs. 14, ref 54 |
| P-11 | Do the features survive reasonable changes of processing parameters? | C-PROCESSING | Fig. 3 fit, Fig. 4 referencing |
| P-12 | Does the evidence for each tier-3 claim exclude ordinary explanations? | C-EVIDENCE | Abstract, results |
| P-13 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE | Figs. 3 and 4 |
| P-14 | Is each conclusion in the abstract and conclusion matched to a specific result? | C-EVIDENCE | Abstract, conclusion |
| P-15 | Does any value lie beyond an established limit or far beyond others' best? | C-EVIDENCE | Table I, App. E |
| P-16 | Are the same quantities given the same values everywhere? | C-CONSISTENCY | Text, tables, figures, appendices |
| P-17 | Can derived numbers be recomputed from values given? | C-CONSISTENCY | θac, χz, EJ2, φzpf |
| P-18 | Does each figure show what the text says, with axes, units and scales? | C-CONSISTENCY | All figures |
| P-19 | Do figures presented as separate measurements show different data? | C-CONSISTENCY | Figs. 4, 14, 19 |
| P-20 | Is the number of independent samples and runs stated? | C-STATISTICS | One device, two cooldowns |
| P-21 | Are conclusions based on effect sizes with uncertainties? | C-STATISTICS | Fit agreement, fidelity |
| P-22 | Are exclusion, selection and stopping choices disclosed? | C-STATISTICS | Post-selection, fit window |
| P-23 | Is the scatter what the measurement should give? | C-STATISTICS | Figs. 3, 4, 19 |
| P-24 | Is the tracked line identified as the 0-1 transition (and the faint line as 1-2) by something other than the fit? | ad hoc (Two-tone spectroscopy); benchmark: Koch et al. 2007 (ref 33), transmon spectrum [C-009] | Fig. 3, App. F |
| P-25 | Are line positions and widths extracted by a stated procedure, with residuals against the model? | ad hoc (Two-tone spectroscopy); benchmark: unverified judgement | Fig. 3 |
| P-26 | Is photon number obtained from a measurement independent of the model being tested (for example AC Stark shift)? | ad hoc (Photon-number calibration); benchmark: Schuster et al. 2005 [C-010] | App. E 2, Fig. 17 |
| P-27 | Are the coupling constants used in θac = pφzpf√n measured, and consistent with design values? | ad hoc (Photon-number calibration); benchmark: unverified judgement | Text, App. C, Table II |
| P-28 | Can the sign of the readout signal be fixed without a free sign, rotation or scale choice taken from theory? | ad hoc (Conditional-displacement readout); benchmark: unverified judgement | Fig. 4, App. D |
| P-29 | Are state populations during the drive measured, so that the signal is assigned to the intended dressed state? | ad hoc (Conditional-displacement readout); benchmark: Dai et al. (ref 16) [C-003] | Fig. 4, Fig. 19 |
| P-30 | Are population transfers quantified against power and classified by drive-frequency dependence? | ad hoc (Drive-induced transitions); benchmark: Dai et al. (ref 16) [C-003] | App. G |
| P-31 | Is the averaged Hamiltonian checked against Floquet numerics at the operating parameters? | ad hoc (Floquet and averaged theory); benchmark: Venkatraman et al. (ref 30) [C-007] | Fig. 2, App. C |

## Part B: Reference triage

Record checks were run with `verify_citations.py` on the paper's list: 66 records match. Ref 54 (Zenodo dataset) was not resolved by the script (DataCite blocked here); the record was opened directly through the Zenodo interface and exists as cited. Ref 59 has no identifier in the paper and was not checked (the identifier this review first tried was its own guess).

| Ref | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| 16 | Basis for classifying transitions as extrinsic | Introduction, results, App. G | matches | none found | high |
| 28 | Method choice: high-frequency readout suppresses resonances | Introduction, implementation | matches (arXiv) | none found | high |
| 29 | Main support that the native cosine-cosine coupling is free of activated resonances | Introduction, implementation, App. B | matches (arXiv) | none found | high |
| 30 | Theoretical basis: Kapitza-type static effective Hamiltonian; cos 2φ route | Introduction, App. C, conclusion | matches | none found | medium |
| 31 | cos 2φ protected-qubit route | Introduction, conclusion | matches | none found | medium |
| 32 | Main outside support for parity lifetime after collapse; also theory of flux-driven renormalisation | Introduction, App. G, conclusion | matches | none found | high |
| 34 | Comparison: similar averaging in fluxonium | Concept | matches | none found | medium |
| 33 | Basis: transmon regime and pendulum analogy | Concept, App. B | matches | none found | medium |
| 54 | Data and code | Data statement | opened via Zenodo | none found | high |
| 22-26, 41 | Nonperturbative cross-Kerr coupling and readout | Introduction, implementation | match | none found | medium |

Background, low priority, record matches, no notice unless named: refs 1-6, 8-15, 17-21, 27, 35, 37-40, 42-53, 55, 57, 58, 60-71. Ref 7 (Lu et al., Nat. Commun. 14, 5767) carries a correction notice, doi:10.1038/s41467-023-41822-5; it is background for circuit symmetry and no claim of this paper rests on it. Refs 36 (Kapitza) and 56 (Mirrahimi and Rouchon) give no identifier and are not checked; ref 69 was checked separately and matches.

### Incomplete citations

None found in the text.

### Relevant work not cited

- C. M. Wilson, T. Duty, F. Persson, M. Sandberg, G. Johansson, P. Delsing, "Coherence times of dressed states of a superconducting qubit under extreme driving", Phys. Rev. Lett. 98, 257003 (2007), doi:10.1103/PhysRevLett.98.257003, arXiv:cond-mat/0703629. A driven single-Cooper-pair box whose gap is renormalised as EJ J_m(α), measured through the first Bessel zero. A reader would expect it because it is an earlier measurement of drive-induced collapse and revival of an effective Josephson energy [C-006].
