# Phase 5: Methods deep-dive

## Topic 1: Thermoelectric measurement and calibration

**What the paper does.** Steady-state chip heater in a PPMS, chromel–AuFe thermocouples, ΔT 2–3 % of T, both field polarities, same crystal for electrical and thermoelectric data (p. 11; SI Fig. S1).

**What standard practice requires.** Voltage-contact geometry and thermometry stated with their uncertainties [C-001].

**Assessment.** Sound in design: the field loops (SI Figs. S3, S4) show clean hysteretic jumps, and using one crystal for all four coefficients removes a major inconsistency. Gap: no contact distances, geometry errors or in-field thermocouple calibration.

**Claims affected.** B-01, B-03, A-07.

**What would close it.** L_x, L_y and their uncertainties; calibration statement.

## Topic 2: Deriving α_yx and the angles

**What the paper does.** α_yx from four coefficients (Eqs. 1, 2), then rewritten as α_xx (tanθ_H + tanθ_N).

**What standard practice requires.** The same combination, with signs stated [C-001, C-007].

**Assessment.** Eqs. (1) and (2) are right and the panels add up (Fig. 2). Gaps: the labels S_xy and S_yx are mixed (Fig. 1f, SI Fig. S4); text and figures disagree on the angle signs; SI Eq. (S4) has a sign error; the angle form is an identity, not a result.

**Claims affected.** C-01, C-04, C-05, A-05.

**What would close it.** One sign convention, stated once, and the exact prefactor.

## Topic 3: Sample-to-sample spread and uncertainty

**What the paper does.** One crystal per composition, no error bars.

**What standard practice requires.** Replicates or propagated uncertainty when compositions are compared [C-001].

**Assessment.** Gap. Ding et al.'s nominally identical crystals differ by about 1 A m⁻¹ K⁻¹ at the maximum. The paper's SI notes that its x = 0.15 crystal lacks the low-temperature upturn seen in the earlier x = 0.15 crystal of the same group, and the x = 0.05 AHC differs from Ref. [25] (1470 against 1850 Ω⁻¹ cm⁻¹ [C-006]): crystals of one nominal composition can differ.

**Claims affected.** B-01, B-03, C-08.

**What would close it.** Two or three crystals at x = 0, 0.10, 0.15; measured composition of the measured bars.

## Topic 4: Fits (TYJ and ln T)

**What the paper does.** Linear fits of AHC against σ_xx² (SI Fig. S5); dashed ln T guides (Fig. 3b,c).

**What standard practice requires.** Fit range, uncertainties and excluded data stated.

**Assessment.** The ln T form survives refitting (R² 0.96–0.999). Gaps: no fit ranges or parameters; the window is about half a decade; TYJ intercepts for doped crystals are long extrapolations; x = 0.20 is omitted from TYJ with the reason only implied.

**Claims affected.** D-02, D-03, D-05.

**What would close it.** A table of fit parameters with ranges and errors.

## Topic 5: Calculations and their comparison with experiment

**What the paper does.** PBE DFT, Wannier interpolation, Mott integral for α(µ) of undoped Co3Sn2S2 (SI section 6); literature curves from Ref. [17].

**What standard practice requires.** µ fixed independently of the data compared, for example from carrier counts [C-004].

**Assessment.** The calculated AHC and its derivative are mutually consistent (D-07). Gap: no µ is assigned to any x; Fe is not in the calculation; agreement is asserted by eye and fails at 50 K (D-08).

**Claims affected.** D-06, D-08, D-09, D-10.

**What would close it.** µ(x) from measurement; calculated and measured α overlaid.

## Topic 6: Consistency between text, figures and sources

**What the paper does.** Text, captions and figures are meant to carry the same signs and values; Fig. 5 compiles literature.

**Assessment.** Gap: two baseline values (1.59, 1.63); two reversed sign statements (p. 8); "−ln T" for a curve with positive slope; Ref. [22] duplicates [23] and is cited for ARPES; an editing note in Chinese remains in the Fig. 5 caption ("YbMnBi2 的 Bi 写错了。") and the bar is labelled YbMnB2 (the published version drops the note); the AHC prefactor is wrong dimensionally; Fig. 5's Co2MnGa angle does not match its source [C-008].

**Claims affected.** B-01, C-04, C-05, D-04, D-13, E-03.

**What would close it.** A proofreading pass against the figures and sources.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI available with the published version, not with the preprint. The published version adds a statement that data are available from the corresponding author on reasonable request.

**Assessment.** Gap for the preprint: Figures S1–S4 are cited but not attached to arXiv.

**Claims affected.** None.

**What would close it.** Upload the SI and numerical data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 7 |
| P-2 | Uncertainties on headline values | departs | claim B-01; Topic 3 |
| P-3 | Thermometry and geometry described | not enough detail to tell | Topic 1 |
| P-4 | Apparatus reproduces known values | departs | claim A-07 |
| P-5 | Alternatives to interpretations tested | departs | claims C-06, D-05, D-10 |
| P-6 | Processing steps described | not enough detail to tell | Topic 4 |
| P-7 | Conclusions matched to results | departs | claims D-09, E-05, E-06 |
| P-8 | Values far from published ones | departs | claims B-05, E-03 |
| P-9 | Text, captions and figures agree | departs | Topic 6 |
| P-10 | Separate panels, separate data | complies | SI Figs. S3, S4 show distinct loops; Figs. 1e and S3f replot the same data and say so by cross-reference |
| P-11 | Replicates and spread | departs | Topic 3 |
| P-12 | Analysis choices disclosed | departs | claim D-02; Topic 4 |
| P-13 | Consistent α decomposition | departs | Topic 2 (equations right, signs and labels mixed) |
| P-14 | Crystal spread smaller than effect | not enough detail to tell | claims B-01, B-03 |
| P-15 | Optimization judged on device quantity | departs | claims E-04, E-05 |
| P-16 | Logarithm tested against alternatives | departs | claims D-03, D-05 |
| P-17 | µ fixed independently | departs | claims D-06, D-08, D-10 |

## Effect on verdicts

No verdict changed.
