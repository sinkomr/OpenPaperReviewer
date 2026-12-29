# Phase 5: Methods deep-dive

## Topic 1: Stiffnessometer geometry and calibration

**What the paper does.** Applies a vector potential with a NbTi coil through the ring, calibrates the SQUID with a Pd standard, derives Aec at Rpl = 8.5 mm (SM Eqs. S1–S10) and compares As/Aec there with a numerical solution (Eq. A1).

**What standard practice requires.** The method paper justifies treating the coil as long compared with the ring [C-007].

**Assessment.** Sound in principle: zero applied field on the film, calibrated moment. The printed calibration chain checks numerically (κ = 3.778e10 V/Wb from the stated Pd values, against 3.7754e10). Gap: with 30 and 60 mm coils, the vector potential at the ring differs from the 1/r extrapolation of Aec(Rpl) by about 14% and 4%, and Eq. A1 uses the 1/r form (A-03).

**Claims affected.** A-03, B-03, B-02.

**What would close it.** Use the finite-coil A(r) in the inversion and give a geometry uncertainty.

## Topic 2: Joining the two cryostats

**What the paper does.** Fig. 2 combines ZGFC data from a ³He insert (below 1.8 K) with GFC data from ⁴He (1.8 K up).

**What standard practice requires.** Overlapping temperatures compared for each sample before datasets are merged.

**Assessment.** Gap, with limited reach. At 1.8 K and low flux the ³He/⁴He moment ratio is about 1.16 for the 80 nm pristine ring and 1.11 for the hybrid; about 1.10 is expected from the two coils. The pristine mismatch grows at 1.9–2.0 K, and the Fig. 2b stiffness steps from 1.41 to 1.13 nH⁻¹ between 1.7 and 1.8 K. The pattern is consistent with a temperature error in the ³He insert, whose weak thermal coupling the SM reports. The low-temperature stiffnesses, all from ³He, are not affected by such an error. The fitted onset temperatures T1 (1.63–1.75 K) sit at the join.

**Claims affected.** A-04, B-02, D-01.

**What would close it.** Overlap runs on all six rings, with an independent thermometer check.

## Topic 3: Samples and controls

**What the paper does.** Three thicknesses, one hybrid and one pristine ring each, co-deposited.

**What standard practice requires.** Characterization showing the two films of a pair differ only in the underlayer, or a control that removes the proposed mechanism.

**Assessment.** Co-deposition and three consistent pairs are good design. Gap: no resistance, gap, composition or structure data; no gate, spacer or other underlayer.

**Claims affected.** F-03, F-04, D-01.

**What would close it.** Transport and tunnelling on witness films; a spacer or gate control.

## Topic 4: Relaxation analysis

**What the paper does.** Fits Eq. 6 to ms(t)/m1 and reports Ueff and μ.

**What standard practice requires.** Comparison between samples at matched drive relative to critical current and matched reduced temperature.

**Assessment.** The algebra from S11 to S19 is consistent (the logarithmic approximation is the stated step). The runs start from the critical state (Φec > Φc), which matches the drive between rings. Fits to the ring shown are good. Gap: Φec is printed for one ring of six, Φc for none, and fits for five rings are not shown.

**Claims affected.** E-01, E-02, E-03, E-06.

**What would close it.** A table of Φec and Φc per ring, and the fitted curves for all.

## Topic 5: Junction model

**What the paper does.** ρ = ρ0 D(T) exp(−L(T)/ℓ) with an assumed L(T).

**What standard practice requires.** A statement of free parameters and a test that could fail.

**Assessment.** The expressions for D(T) follow from the stated junction formulas. The model describes the curves but has no independent test, and SIS and SGS differ only in ℓ.

**Claims affected.** D-01, D-02.

**What would close it.** A fixed-parameter prediction for a new thickness or gate value.

## Topic 6: Availability and uncertainty

**What the paper does.** Data on request; no code. Error bars in Fig. 2 are not defined.

**What standard practice requires.** Deposited data and a stated uncertainty budget (C-UNCERTAINTY, C-AVAILABILITY cards).

**Assessment.** Gap. Fit parameters and Ueff carry uncertainties; their origin and the geometric terms are not stated.

**Claims affected.** B-02, B-03.

**What would close it.** Deposit ms(T, Φ, t) for the six rings and the inversion code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and their origin | departs | Topic 6; B-03 |
| P-3 | Null and control comparisons | departs | C-02, F-04; Topic 3 |
| P-4 | Alternatives tested by measurement | departs | F-03, F-04 |
| P-5 | Processing described and robust | departs | A-05; Topic 2 |
| P-6 | Evidence proportional to mechanism | departs | F-04 |
| P-7 | Agreement across datasets and text | departs | A-04, E-02 |
| P-8 | Number of independent samples | complies | p. 1: one ring per condition, stated |
| P-9 | Geometry assumptions of extraction | departs | A-03; Topic 1 |
| P-10 | Matched drive and temperature | partly: drive matched by critical-state start; no comparison at matched T/Tc | E-03, C-03 |
| P-11 | Creep formula and μ regime | departs | E-01, E-02 |
| P-12 | Model can fail | departs | D-01; Topic 5 |

## Effect on verdicts

No verdict changed in this phase. Phase 7 later changed B-02, C-03, E-03 and E-06 (07_verification.md).
