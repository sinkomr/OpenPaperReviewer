# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques that carry the headline: TEM imaging with electron-dose series; polymorph comparison of heavy-ion tracks; classical MD with Monte Carlo initial conditions, plus two-phase crystallization runs. Ad hoc items are written for all three. No core card was dropped; the human and animal items of C-CONTROLS apply only in their general form.

| Item | Question | Source | Applies to |
|---|---|---|---|
| P-1 | Are data available, and where? | C-AVAILABILITY 1 | whole paper |
| P-2 | Is the analysis and code described well enough to repeat? | C-AVAILABILITY 2 | TEM sizing, MD |
| P-3 | Are samples, conditions and values the same everywhere? | C-CONSISTENCY 1 | Figs. 1–10, §4 |
| P-4 | Can quoted numbers be recomputed? | C-CONSISTENCY 2 | Eqs. 1–5, p. 11 |
| P-5 | Does each figure show what the text says? | C-CONSISTENCY 3 | Figs. 1–10 |
| P-6 | Do separate panels show separate data? | C-CONSISTENCY 4 | Figs. 1–4 |
| P-7 | Is there a comparison where the effect should be absent? | C-CONTROLS 1 | beam series |
| P-8 | Was expectation guarded against in choosing images and tracks? | C-CONTROLS 2 | Figs. 1–8 |
| P-9 | Are ordinary alternatives tested by measurement? | C-CONTROLS 3 | headline claims |
| P-10 | Is the evidence enough for the tier-3 claim? | C-EVIDENCE 1 | Fresnel claim |
| P-11 | Is there an independent line of evidence? | C-EVIDENCE 2 | headline claims |
| P-12 | Do conclusions match results? | C-EVIDENCE 3 | abstract, §3 |
| P-13 | Does any value lie outside established limits? | C-EVIDENCE 4 | Fig. 9e, Fig. 10 |
| P-14 | Are processing steps described? | C-PROCESSING 1 | Figs. 5, 6, 9e, 10 |
| P-15 | Is unprocessed data shown? | C-PROCESSING 2 | Fig. 9e |
| P-16 | Do features survive processing choices? | C-PROCESSING 3 | Fig. 9e smoothing |
| P-17 | Is the number of tracks or runs stated for each result? | C-STATISTICS 1 | Figs. 1–10 |
| P-18 | Are conclusions about effect sizes with uncertainties? | C-STATISTICS 2 | Fig. 6 |
| P-19 | Are selection choices disclosed? | C-STATISTICS 3 | representative images |
| P-20 | Is the scatter as expected? | C-STATISTICS 4 | Figs. 5b, 6 |
| P-21 | Does each quantity carry a defined uncertainty? | C-UNCERTAINTY 1 | diameters, heights, Ea |
| P-22 | Is uncertainty carried into derived values? | C-UNCERTAINTY 2 | ΔEa, ΔT |
| P-23 | Is calibration described (magnification, dose rate, beam current)? | C-UNCERTAINTY 3 | §4 |
| P-24 | Are dose rate, accumulated dose, defocus and camera given for every image used as "intrinsic", and is dose rate separated from accumulated dose? | ad hoc (TEM); benchmark: beam recrystallization of SrTiO3 tracks, doi:10.1039/D4NR01974A | Figs. 1–8 |
| P-25 | Is beam knock-on assessed from displacements per atom at the dose used? | ad hoc (TEM); benchmark: Egerton et al. 2004, doi:10.1016/j.micron.2004.02.003 (not opened: unverified judgement; the arithmetic is shown in C-03) | §2.1 |
| P-26 | Are the polymorphs compared at matched ion velocity, dE/dx, track length and thickness? | ad hoc (ion tracks); benchmark: track morphology depends on path length, arXiv:1806.09756 | Figs. 6–8 |
| P-27 | Is the interatomic potential checked against the polymorphs' measured relative stability and melting? | ad hoc (MD); benchmarks: doi:10.1073/pnas.251534898, arXiv:1908.03497 | §2.3, §4 |
| P-28 | Are MD cell size, boundaries, thermostat, repeats and interface orientation given? | ad hoc (MD); unverified judgement | §4 |

## Part B: Reference triage

Record checks were run on 45 references with a DOI (`verify_citations.py`): 44 match; [39] differs only in the printed form of the first author's surname ("Leite" against "Paula Leite"). [29], [36], [43] have no DOI (not checked; background). [41] carries a published correction (doi:10.1088/0022-3727/49/36/369501); it is a method background reference.

| Ref. | Role | Where cited | Record | Notices | Priority |
|---|---|---|---|---|---|
| [10] | support for zircon tracks | p. 2 | matches | none found | medium |
| [11] | prior observation of cones, voids, crystalline hillocks | pp. 2, 5, 9 | matches | none found | high |
| [12] | prior length-dependent morphology, Fresnel contrast, cone length | pp. 2, 3, 5, 9 | matches | none found | high |
| [13] | similar phenomena in CeO2 | p. 3 | matches | none found | medium |
| [17] | recrystallization factors | pp. 3, 16 | matches | none found | medium |
| [22] | density difference as factor | p. 3 | matches | none found | high |
| [23] | polymorph parameters close; thermal conductivity | pp. 3, 10 | matches | none found | high |
| [24] | crystalline tracks in SrTiO3 | p. 3 | matches | none found | medium |
| [25] | amorphous SrTiO3 tracks that recrystallize under beam | p. 3 | matches | none found | medium |
| [32] | displacement thresholds (key numbers) | p. 10 | matches | none found | high |
| [47] | basis of the MD | p. 22 | matches | none found | high |

Background, low priority (record checked, no mismatch or notice beyond those above): [1]–[9], [14]–[16], [18]–[21], [26]–[31], [33]–[35], [37]–[46], [48].

**Incomplete citations:** none. Table S1 and Figs. S1–S4 are cited but not supplied.

**Relevant work not cited:** A. Reinhardt, J. Chem. Phys. 151, 064505 (2019), arXiv:1908.03497, on the phase behaviour of Matsui–Akaogi-type TiO2 potentials; Ranade et al., PNAS 99, 6476 (2002), on the measured rutile–anatase enthalpy difference. A reader would expect both where an empirical potential is used to rank the two polymorphs.
