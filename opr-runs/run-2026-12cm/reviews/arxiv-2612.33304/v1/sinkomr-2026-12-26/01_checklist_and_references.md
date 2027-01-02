# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques behind the headline: femtosecond pump-probe reflectivity with multi-exponential fitting; FFT analysis of the residual as a time-domain Brillouin (coherent acoustic strain) signal. Ad hoc items were written for both.

| Item | Question | Source | Where |
|---|---|---|---|
| P-1 | Are data and analysis code available or described enough to repeat? | C-AVAILABILITY | S8, whole paper |
| P-2 | Do headline quantities carry uncertainties, carried into derived ratios? | C-UNCERTAINTY | Figs. 2, 4, 5 |
| P-3 | Is there a comparison in which the claimed magnetic effect should be absent? | C-CONTROLS | §II.B, II.C |
| P-4 | Are ordinary alternatives (fit model, heating, background residual) tested by measurement or analysis? | C-CONTROLS | §II |
| P-5 | Are fitting, background subtraction and FFT steps described with their parameters? | C-PROCESSING | S8, §II.B |
| P-6 | Do the features survive reasonable changes of model order, fit window and FFT window? | C-PROCESSING | Figs. 2, 4 |
| P-7 | Does each conclusion correspond to a result stated no more strongly? | C-EVIDENCE | abstract, §III |
| P-8 | Do the same conditions give the same values everywhere (text, figures, SM)? | C-CONSISTENCY | Figs. 2, S9, S10, S14, S16 |
| P-9 | Can derived numbers be recomputed from the inputs? | C-CONSISTENCY | pp. 12-14, S6 |
| P-10 | Is the number of samples, spots and runs stated? | C-STATISTICS | §I, S2 |
| P-11 | Do any quoted or derived values lie outside physical limits? | C-EVIDENCE | S4, p. 13 |
| P-12 | Are Brillouin frequencies checked against the FFT resolution (at least a few bins and periods in the window)? | ad hoc (mathematics of the discrete Fourier transform: bin spacing = 1/window; unverified judgement on "a few") | Figs. 4, 5 |
| P-13 | Is each frequency consistent with f = 2nv cos θ/λ for a plausible sound velocity? | ad hoc (Gusev and Ruello, arXiv:1806.03452) | p. 12 |
| P-14 | Is the number of exponentials justified by residuals or a goodness measure, and held fixed where parameters are compared across temperature? | ad hoc (unverified judgement) | Figs. 2, 3, S5 |
| P-15 | Is average-power (cumulative) laser heating estimated at low temperature, in addition to single-pulse heating? | ad hoc (unverified judgement) | S6 |

No core card was dropped. Protection against expectation (blinding) is not applicable to this kind of measurement.

## Part B: Reference triage

Numbering follows the main-text list; "S n" is the Supplemental Material list. Record checks used the registries by DOI found through title or author search; the paper prints no DOIs.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| 32 (= S1) Purwar 2023, PRMater. | sample, T_C, T_N, reorientation, density | pp. 3, 5, 8, 10, 13 | matches | none found | high |
| 6 (= S5) Anjan Kumar 2025 | magnetostrictive strain negative; model precedent | p. 14, S3 | matches | none found | high |
| 37 Bhartiya 2026 | magnetostriction of opposite signs | p. 3 | matches (10.1103/zjjt-nrsc) | none found | high |
| 49 Sato 1988 | refractive index n ≈ 2.1 | p. 12 | mismatch: the record for these authors and volume is "Magneto-optical effect in a single crystal of Cr3Te4" (10.1051/jphyscol:1988893); the paper gives no title and no page | none found | high |
| 53 Fujisawa 2020 | J11, J22, J12 | p. 14 | matches | none found | medium |
| 4 Marques 2025 | exchange-lattice coupling | pp. 9, 14 | matches (10.1038/s41567-025-02893-x) | none found | medium |
| 31 Purwar 2024 | topological Hall attribution | p. 3 | matches the arXiv record given | none found | medium |
| 5 Lovinger 2020 | strain perturbs exchange | pp. 14, 4 | matches | none found | medium |
| 52 Šiškins 2022 | Poisson ratio | p. 13 | matches | none found | medium |
| 48 Gusev 2018, 47 Tomoda 2023 | Brillouin relation | p. 12 | matches | none found | medium |
| 51 Eto 2001 | bulk modulus of CrTe | p. 13 | matches (10.1016/s0925-8388(00)01237-8) | none found | medium |
| 30 Purwar 2024, Phys. Scr. | low-T lattice contraction | p. 16 | not checked in Phase 1; matched in Phase 7 (10.1088/1402-4896/ad5ec3) | none found | medium |
| S7, S8 Lobad 2000/2001 | C_s ∝ -dM²/dT, τ_SL formula | S4 | matches | none found | medium |

Background, low priority: refs 1-3, 7-29 (other than those above), 33-36, 38-46, 50, 54-57, S2-S4, S6, S9-S16. Records of 40, 43, 45, 50, 46 and 7 were matched where a DOI was found; the rest were not checked (no DOI or arXiv identifier printed). No mismatch affecting a claim was found other than ref 49.

No placeholder citations found. No uncited work is listed: the search made (web search for ultrafast studies of Cr2.76Te4 and Cr3Te4) found none that a reader would require.
