# Phase 5: Methods

## Topic 1: Ambient single-crystal diffraction and superstructure refinement

**What the paper does.** Synchrotron data at 300 and 15 K on a CCD; reconstructions (Figs. 1, S1-S3); JANA2020 refinement in P21/n (Tables S1, S2).

**What standard practice requires.** Data statistics, twin treatment, residuals for the weak reflection class, CIF files (P-11; unverified judgement on the checkCIF criteria).

**Assessment.** Sound for detecting the superlattice reflections, which are clear at both temperatures. Gap in the refinement record: no reflection counts, Rint, wR, GoF, twin law or CIF; a polytype or second domain is not excluded; the text's structural summary does not match the coordinates.

**Claims affected.** B-06, B-07, B-08, B-11.

**What would close it.** Deposit CIFs and structure factors; report a metals-fixed refinement and superlattice-only R.

## Topic 2: CDW satellite search

**What the paper does.** Looks for extra reflections at 15 K, quotes 5×10⁻⁵ sensitivity and converts it through I ∝ u².

**What standard practice requires.** The searched wave vectors, line cuts with noise, and a structure-factor model for the displacement limit (P-12; benchmark C-002).

**Assessment.** Gap. The figure offered is a k = 0 section; no noise analysis; no per-sublattice limit. Trilayer satellites of 10⁻⁴ needed a brighter source [C-002].

**Claims affected.** C-01 to C-06.

**What would close it.** Cuts through q1, q2, 2q1, 2q2 with background σ; simulated intensities for O, Ni and La modulations.

## Topic 3: Powder diffraction under pressure

**What the paper does.** Room-temperature Le Bail fits with a monoclinic cell throughout, NaCl and ruby pressure, Birch-Murnaghan fit.

**What standard practice requires.** Stated pressure medium and uncertainties, instrumental widths, cell parameters in the setting of the assigned phase (P-14).

**Assessment.** The volume equation of state is internally consistent (sound). Gaps: medium not stated; cos β and a/2c cross instead of merging; c is plotted in the monoclinic setting under tetragonal labels; wavelength in the text disagrees with Table S5 and with the peak positions.

**Claims affected.** D-02, D-04, D-07, D-08, E-07, E-08.

**What would close it.** A cell-parameter table with esds, competing-model fits, calibrant widths.

## Topic 4: Single-crystal diffraction under pressure

**What the paper does.** He medium, 10 K, pair-intensity test (3σ), average-cell refinements (Tables S3-S5, Fig. S7).

**What standard practice requires.** Physically reasonable geometry and displacement parameters, completeness, tables for each point used (P-13; C-007).

**Assessment.** He medium and 10 K measurement are strengths. Gaps: the pair-ratio axis is mislabelled or misdescribed and lacks counts; the 3.5 GPa model is unphysical; only two points tabulated; reflection counts differ from the text.

**Claims affected.** D-05, E-01, E-03, E-04, E-05, E-06.

**What would close it.** CIFs and checkCIF reports for all pressures; restrained refinements.

## Topic 5: Samples and link to transport

**What the paper does.** Flux growth, EDX on two crystals; borrows Tc(P) from Li et al.

**What standard practice requires.** Oxygen content and treatment, and transport on the same batch when phases are matched to Tc (C-008 shows the sensitivity).

**Assessment.** Cation content is checked (sound). Gap: no oxygen determination or anneal, while the source of Tc annealed its crystals [C-001].

**Claims affected.** F-01, F-02, F-03.

**What would close it.** Annealing record and resistivity on crystals from this batch.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and structure files | departs: no statement, no CIF | Topics 1, 4 |
| P-2 | Analysis repeatable | not enough detail to tell | C-02, D-05 |
| P-3 | Uncertainties including calibration | departs: no pressure uncertainties | D-04, B-11 |
| P-4 | Positive control for null | departs | C-02 |
| P-5 | Twin, intergrowth alternatives | departs | B-01, D-05 |
| P-6 | Reconstruction processing described | not enough detail to tell | B-04, C-02 |
| P-7 | Conclusions match results | departs | C-09, F-03 |
| P-8 | Values and labels agree | departs | D-05, E-06, E-07, E-08 |
| P-9 | Derived numbers recompute | departs in part; cell relations comply | B-05, B-11, E-05 |
| P-10 | Sample numbers, effect sizes | departs: pressure crystals not counted | B-01, D-05 |
| P-11 | Superstructure refinement reporting | departs | Topic 1 |
| P-12 | CDW search and displacement limit | departs | Topic 2 |
| P-13 | Pressure refinement plausibility | departs at 3.5 GPa; complies at 18.5 GPa geometry | E-01, E-03 |
| P-14 | Phase assignment under pressure | departs | Topic 3 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changes are logged in 07_verification.md.
