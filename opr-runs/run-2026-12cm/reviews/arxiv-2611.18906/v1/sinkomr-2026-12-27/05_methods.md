# Phase 5: Methods

## Topic 1: Time-resolved PL and fitting

**What the paper does.** Biexponential fits (Eqs. 1-2) to WSe2 decays; 100 ps pulses, APD with nominal 30 ps resolution (p. 6, 16); IRF drawn in Fig. 1e.

**What standard practice requires.** Stated fit window and IRF deconvolution, parameter uncertainties and residuals (unverified judgement).

**Assessment.** Gap. Showing the IRF is good, but no fit procedure is described. The XA constants (250-290 ps) are far longer than the few-ps free-exciton decay reported for monolayer WSe2 (C-009), and only the slow constant is shown; amplitudes, which carry most of a valley signal, are not.

**Claims affected.** B-01, B-02, B-04, B-05.

**What would close it.** Publish raw decays, IRF, fit window, amplitudes and both time constants with covariances.

## Topic 2: Uncertainty and replication

**What the paper does.** Error bars in Fig. 2 and Fig. 4b,c, undefined. One heterostructure.

**What standard practice requires.** Defined uncertainties and independent repeats (unverified judgement).

**Assessment.** Gap. In Fig. 2d, adjacent temperatures differ by up to about 23 ps with 2-4 ps bars (helicity differences: rms 11 ps over 11 points), so the bars do not describe repeatability.

**Claims affected.** B-01, B-02, D-02.

**What would close it.** Repeated runs and a second device.

## Topic 3: Controls

**What the paper does.** Compares 695 and 532 nm on one stack, both below TN and above it.

**What standard practice requires.** A reference where the magnetic effect is absent. Excitation detuning can change valley polarization in monolayer WSe2 (C-014), although not in every sample (C-015).

**Assessment.** Gap. The temperature series is a useful internal test. There is no bare-WSe2 reference, no field reversal, and excitation colour also changes spot size (892 vs 683 nm) and fluence.

**Claims affected.** B-05, C-01, C-02, D-03, E-01.

**What would close it.** Bare WSe2 at both lines; opposite field cool-downs.

## Topic 4: Magnetic state

**What the paper does.** Infers the Néel-vector direction from the XA helicity difference.

**What standard practice requires.** Independent magnetometry, or field-controlled optical magnetometry (C-013 shows the latter for CrI3).

**Assessment.** Gap. Neither layer number (which sets net moment, C-002, C-016) nor direct readout is given, although the XM emission is collected and could carry it.

**Claims affected.** A-06, C-01, C-02, E-04.

**What would close it.** XM circular polarization versus field, or MOKE/NV imaging, under each pulse condition.

## Topic 5: Excitation conditions

**What the paper does.** Reports pulse energy, spot sizes and photon flux (p. 16). This is done well: the values recompute (0.66 pJ × 38.1 MHz = 25.1 µW; fluxes 8.7×10^13 and 6.7×10^13 s^-1 at 25 µW).

**What standard practice requires.** Also absorbed density and power dependence.

**Assessment.** Gap. Fluence differs between lines (3.7×10^14 vs 4.8×10^14 cm^-2); absorption and carrier density are not given.

**Claims affected.** A-03, C-02, D-03.

**What would close it.** Absorption spectrum of the stack and power series.

## Topic 6: DFT

**What the paper does.** DFT+U, force-theorem anisotropy under rigid electron doping; parameters listed (p. 16-17).

**Assessment.** Sound for the question "what would electron doping do", with a U scan in the (unsupplied) Fig. S5. It does not model electron-hole excitation or connect to the achieved density.

**Claims affected.** C-02, C-05, C-06.

**What would close it.** Constrained-occupation calculation and the experimental carrier density.

## Topic 7: Availability

**What the paper does.** No data or code statement; the supplementary figures are not with the arXiv version.

**Assessment.** Gap.

**Claims affected.** B-01, B-02, D-01.

**What would close it.** Post the supplement and raw decays.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainty against scatter | departs | Topic 2; B-01, B-02 |
| P-3 | Devices and repeats | departs | Topic 2; E-02 |
| P-4 | Reference sample | departs | Topic 3 |
| P-5 | Fit and IRF description | departs | Topic 1 |
| P-6 | Alternatives separated by measurement | departs | B-05, D-03 |
| P-7 | Text, figures, conclusions agree | departs | B-02, B-04, D-06 |
| P-8 | Derived numbers recompute | complies | D-02, D-07 |
| P-9 | Detuning separated from magnetism | departs | Topic 3 |
| P-10 | Field reversal or domains | departs | Topic 3 |
| P-11 | Degree of circular polarization | departs | E-04 |
| P-12 | Direct magnetic measurement | departs | Topic 4 |
| P-13 | DFT doping against achievable density | not enough detail to tell | C-02 |
| P-14 | Layer number stated | departs | Topic 4 |

## Effect on verdicts

No verdict changed.
