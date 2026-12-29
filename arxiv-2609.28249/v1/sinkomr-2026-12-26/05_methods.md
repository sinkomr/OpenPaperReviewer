# Phase 5: Methods

## Topic 1: growth, annealing and composition

**What the paper does.** MBE of LaAgGe, anneal at 800–900 °C under Ag flux, standardless SEM-EDS for Ag/La (Methods A, B).

**What standard practice requires.** A full composition with a stated basis of accuracy; standardless EDS carries broad systematic error [C-004].

**Assessment.** Gap: no Ge content, no standards, per-film growth and anneal parameters not listed. Sound: each composition-series film was measured by XRD, EDS and transport on the same piece.

**Claims affected.** A-09, A-10, E-03.

**What would close it.** RBS, ICP or WDS with standards; a sample table.

## Topic 2: X-ray diffraction

**What the paper does.** θ–2θ, RSMs, φ-scans (Figs. 1, S2–S4).

**What standard practice requires.** Phase identification over a wide range and in-plane registry.

**Assessment.** Sound for phase sequence and lattice trend. Minor gaps: no uncertainties on a or c; φ-scans for two films.

**Claims affected.** A-07.

**What would close it.** φ-scans and fitted uncertainties for all films.

## Topic 3: STEM column analysis

**What the paper does.** 20-frame average, 1D profiles over 1.36 Å strips, paired Gaussians, brightness-based species labels (Methods C).

**What standard practice requires.** A stated position precision from a reference or simulation (reviewer's judgement; [C-005], abstract, is an example where the precision is measured).

**Assessment.** Gap: no precision, no reference, no pair count, no test of the species labels; one field of one film. Sound: the paper states that the distribution is not statistically representative, and describes the fit.

**Claims affected.** B-01, B-02, B-03.

**What would close it.** Run the pipeline on a planar reference or simulated images with matched noise, and on the as-grown film.

## Topic 4: critical-field analysis

**What the paper does.** 50 % criterion, GL-type fits, Pauli ratio from Tc,mid (Methods D, S2.B).

**What standard practice requires.** Fit function and free parameters stated; criterion dependence of the ratio [C-002].

**Assessment.** Gap: the stated in-plane fit does not reproduce the listed values; 10/90 % contours shown for one film only and not turned into ratios. Sound: the criterion is stated, data for 10/50/90 % are shown for the thinnest film, and the paper says no mechanism is identified.

**Claims affected.** D-04, D-05, D-10, D-12.

**What would close it.** Report fit parameters and ratios for all three criteria.

## Topic 5: internal consistency of figures and tables

**What the paper does.** Parameters in Tables S1–S3, plotted in Figs. 3–5.

**What standard practice requires.** One value per quantity; separate panels show separate data.

**Assessment.** Gap: Fig. 5f repeats the 29 nm out-of-plane data; in-plane ξ differs five-fold for one film (Figs. 4g, 5g); Table S3 rows for 7.3 and 29 nm disagree with Fig. 5e; Table S2 7.3 nm row is about twice the value its resistance gives; Table S1 gives RRR 1.08 for the 0.06 film while Figs. 3a, b show about 1.36.

**Claims affected.** C-03, D-06, D-07, D-08.

**What would close it.** Regenerate tables and panels from one analysis script and correct them.

## Topic 6: controls and replication

**What the paper does.** Parent film as non-superconducting control; one film per composition and per thickness.

**What standard practice requires.** Replicates for trends, and controls for minority phases.

**Assessment.** Partly sound: the parent control is good. Gap: no replicates; low-temperature data for the 0.06 and 0.74 films are not shown; no magnetic or thermodynamic measurement.

**Claims affected.** D-02 (noted, verdict unchanged).

**What would close it.** Low-temperature R(T) of the 0.06 film; replicate films.

## Topic 7: data and code

**What the paper does.** No availability statement; custom Python is mentioned.

**What standard practice requires.** Data and code in a repository.

**Assessment.** Gap.

**Claims affected.** none.

**What would close it.** Deposit R(T,H) data, STEM images and fitting code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | A-10, D-10; Topics 1, 2 |
| P-3 | Control where effect absent | departs | B-01; parent control complies for D-01 |
| P-4 | Alternatives tested by measurement | departs | B-01, B-02 |
| P-5 | Processing described and robust | departs | B-03, C-06, D-05 |
| P-6 | Evidence proportionate to tier 3 | departs | B-01, B-02, E-02 |
| P-7 | Conclusions matched to results | departs | E-01, E-02 |
| P-8 | Values agree and recompute | departs | Topic 5 |
| P-9 | Separate panels, separate data | departs | D-08 |
| P-10 | Numbers of samples and pairs | departs | B-01; Topic 6 |
| P-11 | STEM noise floor | departs | B-01; Topic 3 |
| P-12 | EDS standards | departs | A-09, A-10 |
| P-13 | Criterion dependence of Pauli ratio | departs | D-10, D-12 |

## Effect on verdicts

No verdict changed.
