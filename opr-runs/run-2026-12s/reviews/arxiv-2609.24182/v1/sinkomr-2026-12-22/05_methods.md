# Phase 5: Methods deep-dive

## Topic 1: ST-FMR torque analysis

**What the paper does.** Lorentzian fits, then a three-term angular fit of V_S and V_A at 6 GHz (Eqs. 29-31, ED Fig. 4), efficiencies by Eqs. S1-S2; error bars are standard errors over frequencies.

**What standard practice requires.** The angular decomposition used is the one in ref. 42 [C-001].

**Assessment.** Sound in showing the raw angular data for every device, and in the SrRuO3/Py control. Gaps: the sigma_x coefficient in the fits is not reported; one device per angle; device-to-device scatter is not in the error bars; Fig. 2g does not follow sin phi_E.

**Claims affected.** B-06, B-07, B-09.

**What would close it.** A table of all coefficients and offsets, replicate devices, and angles over 0-360 degrees.

## Topic 2: Calibration and current density

**What the paper does.** rf current from Joule heating, parallel-resistor partition (SI Note 1, Eq. S3); dc density for switching over a 12 um x 11 nm section.

**What standard practice requires.** Calibration values consistent between text and figures.

**Assessment.** Gap: quoted I_rf and J_rf disagree with SI Fig. S2c and Eq. S3. The text also says the AMR of the phi_E = 0 device was characterized and then quotes R_AMR for the 90 degree device; SI mentions twelve devices, seven are shown.

**Claims affected.** B-08; absolute values in B-10.

**What would close it.** Per-device I_rf, J_rf, linewidth and R_AMR.

## Topic 3: Test of magnon transport

**What the paper does.** One BiFeO3 thickness (80 nm); thickness effect cited only.

**What standard practice requires.** Thickness dependence, or controls with the antiferromagnet removed or replaced; earlier BiFeO3 work used thickness dependence [C-002].

**Assessment.** Gap. The conventional efficiency is the same with 80 nm of BiFeO3 as without it (ED Figs. 5, 6d), which the paper does not discuss; ref. 42 has 0.010-0.023 at 40 nm [C-001].

**Claims affected.** B-06, B-11.

**What would close it.** Thickness series and BiFeO3/Py control from the same growth.

## Topic 4: Symmetry analysis and theory

**What the paper does.** Glide-mirror analysis, J1-J2-DM rotating-frame spin waves, projector response.

**What standard practice requires.** Little-group analysis for degeneracies; a transport quantity for a transport claim.

**Assessment.** The minimal model is a clear and internally consistent calculation, and the paper states that it is not a transport coefficient (pp23, 27). Gaps: degeneracy not protected by the glide alone (the polarization node is); the response is even in D; the splitting vanishes for momentum along the measured z direction at q_parallel = 0 and is odd in the k_parallel-to-q components that average out. The "observed 14 degree angle" (p25) matches no reported result (ξz/ξy at 90 degrees is about 0.3, that is, about 17 degrees).

**Claims affected.** A-02, A-03, A-07, B-12, E-01.

**What would close it.** A calculation with all symmetry-allowed terms and a non-equilibrium transport coefficient for the actual geometry.

## Topic 5: Ferroelectric switching and loop-shift measurement

**What the paper does.** Leakage-current hysteresis, loop shift by Eq. 32 with resolution-based error, VCMA loops.

**What standard practice requires.** Imaging of the ferroelectric (and magnetic) state to fix the switching path (Heron et al. report a two-step path for 180° reversal of the DM vector [C-010]); repeated loops for coercive-field statistics.

**Assessment.** Gap: no domain or cycloid imaging after gating; shift of 0.06-0.09 mT against a 0.05 mT step; no repeat statistics; control loops with a tenfold different coercive field. The separate-contact device that allows gating, current injection and Hall readout is a sound design.

**Claims affected.** C-01, C-02, C-04, C-05, C-06.

**What would close it.** PFM/NV on gated devices; repeated gate cycles.

## Topic 6: Switching and logic data

**What the paper does.** One pulse loop per state and one 16-point logic sequence.

**What standard practice requires.** The device's saturated Hall loop for the switching fraction; several devices.

**Assessment.** Zero-field reversal and gate-dependent loop sense are visible. Notes: switched levels exceed the Hall amplitude of the other gated-device data, partial states at 2.8 mA, number of devices unstated, so the switching fraction is unknown.

**Claims affected.** D-02.

**What would close it.** Field loops of the same device and repeated runs.

## Topic 7: Data availability

**What the paper does.** Zenodo identifier 10.5281/zenodo.21284586; no code statement.

**Assessment.** The record could not be reached in this run, so its contents are unchecked. No statement on spin-wave code.

**Claims affected.** none.

**What would close it.** Public data and code.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Uncertainties and scatter | departs | B-09, C-03, C-04 |
| P-2 | All fitted components reported | departs | B-07 |
| P-3 | Calibration consistent | departs | B-08, D-02 |
| P-4 | Null controls | complies | B-05, C-02 |
| P-5 | Text, figures, supplement agree | departs | B-08, D-02, E-02; Topics 2, 4 |
| P-6 | Data and code | not enough detail to tell | Topic 7 |
| P-7 | Devices and repeats | departs | C-03, D-01 |
| P-8 | Controls on same device | not enough detail to tell | C-02 |
| P-9 | Degenerate-antiferromagnet alternative | departs | B-01, B-12 |
| P-10 | Magnon-transport test | departs | B-06; Topic 3 |
| P-11 | Angular law discriminating | departs | B-12 |
| P-12 | Evidence for tier-3 claims | departs | B-12, C-06, E-01 |
| P-13 | Prior work | departs | D-04, E-02 |
| P-14 | Symmetry for full Hamiltonian | departs | A-02, A-03 |
| P-15 | Transport direction samples momentum dependence | departs | B-12 |
| P-16 | Switching path measured | departs | C-01 |
| P-17 | Switching data complete | departs | C-03, D-01 |

## Effect on verdicts

No verdict changed.
