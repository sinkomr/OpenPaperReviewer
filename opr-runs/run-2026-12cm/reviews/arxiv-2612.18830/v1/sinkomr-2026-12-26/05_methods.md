# Methods deep-dive

## Topic 1: Samples and solutions

**What the paper does.** Six globulin extracts; three extracted here and resolubilized at pH 8, three from earlier work at pH 7 (pp. 20–21); solutions at 0.1 % extract (p. 22).

**What standard practice requires.** Equal protein concentration and one protocol when samples are compared.

**Assessment.** Gap. From Supplementary Table 1, protein content × solubility is 0.50 (BBG), 0.56 (KBG), 0.61 (PBG), 0.68 (PPG), 0.78 (MBG), 0.81 (LG): if 0.1 % refers to extract powder, soluble protein can differ by about 1.6-fold (calculated; solubility was measured at 1 %, so this is an estimate). The LB and GISAXS methods say "0.1 wt% protein" (pp. 23, 28); how that was set is not stated. Common beans are the low group and differ in protocol too.

**Claims affected.** A-02, E-08, E-10.

**What would close it.** Match measured soluble-protein concentration; one extraction route.

## Topic 2: LB-AFM and image analysis

**What the paper does.** Two films per condition, dried two days; threshold, PSD and skeleton analysis (pp. 23–27).

**What standard practice requires.** Transfer ratios and, for structural claims, an in-situ cross-check; unit of replication by film (unverified judgement, P-17).

**Assessment.** Sound in describing thresholds and analysis steps; gap in transfer ratio, film-level replication and accumulation control. Particle size cut-off is "4 pixels²" in Methods and "4 nm²" in Extended Data Fig. 3.

**Claims affected.** B-02, B-03, B-05, B-07.

**What would close it.** Transfer ratios, per-film statistics, trough-area record during holds.

## Topic 3: GISAXS

**What the paper does.** In-situ compression at ESRF, ratio maps and a broken-power-law residual fit (pp. 28–29; Supp. Notes 2, 3).

**What standard practice requires.** Stated resolution limit respected, radiation-damage check, blank and repeat (unverified judgement; P-18).

**Assessment.** Sound: in-situ measurement, water-interface model, residual maps shown, BBG limits and systematic misfits disclosed. Gap: ratio maps plotted far beyond the stated resolution; no repeat, damage test or protein-free compression; under a decade of q per exponent; BBG q_z offset corrected empirically.

**Claims affected.** C-01, C-02, C-04, C-06.

**What would close it.** Blank and repeat runs, fresh-spot test, physical DWBA model.

## Topic 4: Drop tensiometry and replication

**What the paper does.** 5–60 °C, 10,800 s, n = 2–4 per condition, means and SD shown (Ext. Data Fig. 4); γ0 from the IAPWS correlation.

**What standard practice requires.** Replicates and temperature-corrected reference tension, which are present; a transport test for diffusion control [C-013].

**Assessment.** Sound raw data presentation. Gap: diffusion regime not tested; late upturns at high temperature not discussed (evaporation or bubble drift are not excluded).

**Claims affected.** D-01, D-02.

**What would close it.** Bubble-area and volume traces, clean-interface blanks at each temperature, Ward–Tordai comparison.

## Topic 5: Relaxation fitting

**What the paper does.** Seven-point smoothing of mean curves, log-spaced weights, joint fit with temperature-law penalties, non-negative amplitudes, bootstrap of residuals (pp. 31–33; Supp. Table 2).

**What standard practice requires.** Independent fits first, identifiability and model comparison (unverified judgement; P-20).

**Assessment.** Gap. Constraints are disclosed, which is sound, but they impose the trends later reported. Residuals of the example are strongly correlated (Supp. Fig. 12f), so residual block bootstrap bands on mean curves do not include replicate-to-replicate scatter. No alternative model is compared. Weighting exponents p_j and penalty weights are not given.

**Claims affected.** D-02, D-03, D-04, D-07, D-08, D-09.

**What would close it.** Per-replicate, unregularized fits; profile likelihoods; comparison with barrier-adsorption and two-exponential models.

## Topic 6: Glass-versus-gel discrimination

**What the paper does.** Uses exponent values (p. 14).

**What standard practice requires.** A dynamical or mechanical criterion, for example gel-point rheology [C-012].

**Assessment.** Gap: no rheology or formed-film dynamics.

**Claims affected.** D-07, E-01, E-03.

**What would close it.** Interfacial rheology during film formation and at several ages.

## Topic 7: Statistics and availability

**What the paper does.** ANOVA/Tukey or Games–Howell on image values; no data or code statement.

**What standard practice requires.** Stated independent unit; data and code access.

**Assessment.** Gap: images, not films, appear to be the unit; no availability statement although AI-assisted analysis code is mentioned; "Source Data Fig. 4" is absent.

**Claims affected.** B-02, D-01.

**What would close it.** Deposit raw π(t), GISAXS frames, AFM files and fit code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis reproducible from text | departs | Topic 5 |
| P-3 | Uncertainties on quantities | departs | Topic 5; D-02 |
| P-4 | Instrument calibration | not enough detail to tell | Topics 3, 4 |
| P-5 | Negative comparison present | departs | C-06; Topic 6 |
| P-6 | Alternatives tested | departs | B-05, D-07, E-03 |
| P-7 | Processing steps described | not enough detail to tell | Topic 5 |
| P-8 | Unprocessed data shown | complies | Ext. Data Fig. 4 |
| P-9 | Robustness to constraints | departs | D-04, D-08 |
| P-10 | Evidence for tier-3 claims | departs | E-01, E-02, E-03 |
| P-11 | Conclusions match results | departs | E-04, E-08 |
| P-12 | Consistent values and samples | departs | C-05, D-06 |
| P-13 | Figures match text | departs | B-03, C-05, D-06 |
| P-14 | Separate data for separate measurements | not enough detail to tell | Fig. 1 images were not compared pixel by pixel |
| P-15 | Unit of replication | departs | Topics 3, 7 |
| P-16 | Scatter fits measurement | departs | D-04 |
| P-17 | Transfer and drying artefacts | departs | Topic 2 |
| P-18 | Resolution, range, damage | departs | Topic 3 |
| P-19 | Diffusion control tested | departs | D-01 |
| P-20 | Model discrimination | departs | D-02, D-07 |
| P-21 | Glass versus gel measurement | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
