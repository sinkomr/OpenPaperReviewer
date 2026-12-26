# Methods deep-dive

## Topic 1: cross-run combination

**What the paper does.** Three runs with unscaled λ1 near 0.1 K of about 11.5, 2.5 and 1.47 µs^-1 are put on one curve with factors 1, 5.5 and 9.5 (p. 4, Fig. 3a).

**What standard practice requires.** The matching rule, the unscaled values and the uncertainty of each factor; agreement over several shared temperatures (unverified judgement).

**Assessment.** Gap. The M I–M II overlap gives 4.6 ± 0.3; M I and M II/III share only 0.05–0.1 K; everything from 0.1 to 1.7 K is from scaled runs; factor uncertainties are not propagated.

**Claims affected.** C-04, C-05, E-01, E-02, E-03.

**What would close it.** One run over 0.02–2 K at the M I settings.

## Topic 2: fit model and fixed parameters

**What the paper does.** Two exponentials with fractions fixed at 0.67/0.33 and one fs per run (Eq. 1).

**What standard practice requires.** Report fs, initial asymmetry, free-fraction tests and fit quality (unverified judgement).

**Assessment.** Gap: none of these is given. The fitted curves follow the plotted spectra, which is a strength of the display.

**Claims affected.** B-04, B-06, D-03.

**What would close it.** A table of fit parameters per temperature and run.

## Topic 3: static versus dynamic relaxation

**What the paper does.** Infers fast fluctuation from line shape and an estimate at 1.75 K (p. 4).

**What standard practice requires.** Longitudinal-field measurement, as used on this compound earlier [C-003].

**Assessment.** Gap.

**Claims affected.** B-05, E-07, E-08.

**What would close it.** LF spectra at 0.02 K and 0.15 K.

## Topic 4: muon site and dipole fields

**What the paper does.** Electrostatic site search and a static dipole map (Table 2, Fig. 4).

**What standard practice requires.** Stated settings, stacking and moment direction (unverified judgement).

**Assessment.** The static map is reproducible: a dipole sum made for this review matches the 2:1 split for every symmetry-equivalent site and the ratio near 22 at one angle. Gaps: settings, stacking and angle are not stated, and static fields are used to argue about fluctuation rates.

**Claims affected.** D-01 to D-06.

**What would close it.** Relaxation rates computed from a fluctuation spectrum with the measured ordering vector.

## Topic 5: stopping depth and sample

**What the paper does.** SRIM ranges (Table S1) and post-run XRD (Fig. 1).

**What standard practice requires.** Ranges consistent with sample thickness or an experimental momentum scan (unverified judgement).

**Assessment.** Gap: ranges equal or exceed the crystal thickness and do not support a surface-dominated signal. The paper states the discrepancy for M I openly. Using XRD to check the crystals after the runs is sound, within its limits.

**Claims affected.** A-01, C-01, C-02.

**What would close it.** Measured fs per run and a momentum scan.

## Topic 6: reporting, consistency and availability

**What the paper does.** Gives Table 1 of model-independent losses. It adds up row by row, but its early and late values do not match the spectra of Fig. 2 (B-02).

**What standard practice requires.** Data availability statement; consistent attributions.

**Assessment.** Gap: no data or code statement; Table 1 cannot be reproduced from Fig. 2. Small inconsistencies: "Xiang et al. [11]" where [11] is Sheng et al. (p. 2); Cm/T attributed to [11] in the Fig. 3 caption and [11,12] in the text; "squares" in the caption where diamonds are plotted; [26] dated 1955, record says 1956 [C-010]; the field-squared relation cited to a study of Pr pyrochlores [C-008].

**Claims affected.** A-01, B-02, E-02.

**What would close it.** Correct the attributions; deposit the asymmetry spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 6 |
| P-2 | Analysis repeatable | departs | Topics 1, 2 |
| P-3 | Consistent values, attributions | departs | Topic 6; A-01, A-02 |
| P-4 | Derived numbers recomputable | departs | C-04, D-05; B-05 numbers agree |
| P-5 | Figures match text | departs | E-01, E-02 |
| P-6 | Separate data in panels | complies | Fig. 2 panels differ |
| P-7 | Null comparison | not enough detail to tell | Topics 2, 3 |
| P-8 | Alternatives tested | departs | B-05, C-02, D-03 |
| P-9 | Evidence matches claim | departs | E-03, E-07 |
| P-10 | Conclusions match results | departs | E-01, E-08 |
| P-11 | Beyond limits | complies | B-05: Δ of expected size |
| P-12 | Processing described, robust | departs | Topics 1, 2 |
| P-13 | Unscaled values shown | departs | C-04; Fig. 2 and factors only |
| P-14 | Uncertainties, calibration | departs | Topics 1, 2 |
| P-15 | Runs, points, scatter | not enough detail to tell | B-07, E-06 |
| P-16 | Longitudinal field | departs | Topic 3 |
| P-17 | Fraction and asymmetry calibrated | not enough detail to tell | Topic 2 |
| P-18 | Calculation inputs stated | departs | Topic 4 |
| P-19 | Stopping profile checked | departs | Topic 5; C-01 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 changed several; see 07_verification.md.
