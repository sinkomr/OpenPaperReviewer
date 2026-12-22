# Methods deep-dive

## Topic 1: Simultaneous transport and reflectivity

**What the paper does.** Four-probe van der Pauw resistance at about 9 Hz and 521 nm LED reflectivity on the same temperature ramps (End Matter, Fig. EM1).

**What standard practice requires.** Common time base, stated filter time constants, and a check that apparent hysteresis does not come from channel delay (unverified judgement; no source opened).

**Assessment.** Sound in recording both at once over 3.3 decades of resistance. The paper states linear ramps and ±10 mK control (End Matter) and calls rate-dependent width well-known (pp. 1-2); neither addresses the two channels separately. Gap: no time constants or delay test, while the R loop widens with rate by about 2 K and the optical loop by about 0.5 K (Fig. 1a,b).

**Claims affected.** A-05, B-02, B-03, D-02.

**What would close it.** Time-constant disclosure, a constant-time-shift test on the raw data, ramps that stop mid-transition.

## Topic 2: Phase-fraction calibration

**What the paper does.** Scales reflectivity linearly to p between the loop ends.

**What standard practice requires.** An independent phase-fraction check or optical model; one VO2 study used XRD [C-006].

**Assessment.** Gap. The thick-film pc of 0.89 (Fig. S9) is a warning that the mapping may not give volume fraction.

**Claims affected.** A-02, B-01, D-01, D-02, E-02.

**What would close it.** Imaging or XRD calibration, or thin-film optics calculation.

## Topic 3: Analysis: thresholds, fits, scaling

**What the paper does.** Takes pc from sigma = sqrt(h), fits a GEM with pc2 = 1 - pc1, and scales with t = s = 1.3.

**What standard practice requires.** Tests independent of the assumed symmetry; variation of the scaling variable; accepted 2D exponent t ≈ 1.31 [C-002].

**Assessment.** The formulas are applied correctly; u = 1/2 is consistent with duality [C-001]. Gap: pc, the threshold sum and the collapse all build in what they are read as showing. t = 2.25 (fit) and 1.3 (scaling) are not reconciled. h is taken as temperature independent.

**Claims affected.** B-04, B-08, B-09, B-10, C-01, C-02, C-03.

**What would close it.** Independent thresholds; h varied over decades.

## Topic 4: Network simulation

**What the paper does.** Kirchhoff solver in a four-contact geometry, benchmarked (Fig. S5), finite-size checked (Fig. S7); inverse fit by rejection; patch model (EM2).

**What standard practice requires.** A forward model or null test for an inverse fit (unverified judgement).

**Assessment.** Solver checks are sound. Gap: the inverse fit cannot fail by construction of the acceptance rule.

**Claims affected.** D-04, D-05.

**What would close it.** Forward prediction; null target.

## Topic 5: Samples, replication, uncertainty, availability

**What the paper does.** One about 40 nm film characterized by XRD, rocking curve and AFM; one about 100 nm control; data deposit on Zenodo.

**What standard practice requires.** Stated repeats and uncertainties.

**Assessment.** Structural characterization and the thick-film control are good. Gap: no repeat cycles, no uncertainties on pc, t, h; deposit not opened.

**Claims affected.** A-04, B-01, E-06.

**What would close it.** Repeat ramps, second 40 nm film, error bars.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | not enough detail to tell | E-06 |
| P-2 | Calibration and uncertainties | departs | A-02; Topic 5 |
| P-3 | Controls and nulls | departs | D-04; S9 control in E-01 |
| P-4 | Processing creating result | departs | B-09, C-01 |
| P-5 | Evidence proportional | departs | B-02, C-02, C-03 |
| P-6 | Internal consistency | departs | B-06, D-03, Topic 3 |
| P-7 | Repeats and samples | departs | Topic 5 |
| P-8 | Channel delay or lag | departs | A-05; Topic 1 |
| P-9 | Phase fraction cross-check | departs | A-02 |
| P-10 | Scaling variable varied | departs | C-01 |
| P-11 | Limits of duality theorem | departs | B-02, B-07 |
| P-12 | Accepted exponents | complies | C-04 |

## Effect on verdicts

No verdict changed.
