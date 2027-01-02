# 05 Methods

The published Supplementary Information was recovered only in part (pages 1-27 of 42, sections I-VII and the start of IX); section X (measurement details), XI-XV and Figs. S5-S15 were not seen.

## Topic 1: Multi-frequency lock-in detection

**What the paper does.** Drives current at ω_c = 17 Hz and the piezo at ω_m = 177 Hz, and reads the Hall voltage at ω_m, ω_m±ω_c, ω_m+2ω_c (p.5, 8). SI III says the dipole signals are in quadrature; SI VI says the ω_m±ω_c signals are in phase.

**What standard practice requires.** Frequency dependence is a routine test against capacitive coupling in second-order transport [C-002].

**Assessment.** Gap. Amplitude, current and frequency scalings are shown well. The signals grow with ω_m, and no test separates pickup from the piezo drive. Both phase components are not shown.

**Claims affected.** B-06, B-10, C-02, D-03.

**What would close it.** X and Y against ω_m; the same drive on the leads with no strain reaching the device; a dummy load of the same impedance.

## Topic 2: AC strain application and calibration

**What the paper does.** 10 V peak-to-peak on a Razorbill CS130 cell; device on a 300 nm SiN membrane; DC strain check through R_xx (Fig. 2f).

**What standard practice requires.** AC-strain transport reports the delivered strain and treats the resistance modulation it causes [C-003].

**Assessment.** Gap in what could be read: no strain amplitude in the main text or recovered SI pages. SI X.2 was not seen. COMSOL placement and the DC response are positive points.

**Claims affected.** A-03, C-02, D-03.

**What would close it.** Measured strain per volt at 1.5 K and against ω_m.

## Topic 3: Separating mechanisms

**What the paper does.** Uses I² scaling, D parity, and the -1/2 ratio.

**What standard practice requires.** Extrinsic contributions to the nonlinear Hall voltage are separated by scaling with conductivity [C-004]; ordinary elastoresistance is a known source of ω_c±ω_s voltages [C-003].

**Assessment.** Gap. The -1/2 ratio is an identity for any second-order response times a modulation, including a pickup current mixing in a nonlinear I-V (B-10). D parity does not separate quantities that follow gate voltages or dR/dn, including ones modulated electrically through a gate.

**Claims affected.** B-09, B-10, D-03, E-04, F-03.

**What would close it.** Static dR/dI and dR_xy/d(strain) maps, used to predict each demodulated signal with no free parameter.

## Topic 4: Theory and size estimates

**What the paper does.** Boltzmann treatment in relaxation-time approximation; pseudo-field from strain gauge potential.

**Assessment.** The valley-symmetry reasoning is sound (C-04). The ω_m factor in δΛ rests on an algebraic step that does not hold (B-06), one statement about real fields is broader than SI Table 2 allows (D-04), and no magnitude is compared with data (C-02, D-03).

**Claims affected.** B-06, C-02, D-03, D-04.

**What would close it.** Corrected eq. (3) and a numerical prediction of each signal.

## Topic 5: Samples, replication and data display

**What the paper does.** One TDBG and one BLG device in the main text; a 0.95° TDBG device with DC strain in SI XIV (not seen).

**Assessment.** Reproduction in two material systems is a strength for the existence of the signals. Line cuts show all points with visible scatter. No error bars, current or drive settings are missing for several cuts, and one twist angle disagrees with the stated densities (A-01).

**Claims affected.** A-01, F-04.

**What would close it.** A table of conditions per panel.

## Topic 6: Availability

**What the paper does.** Data on reasonable request; no code statement.

**Assessment.** Gap: raw demodulated data, including both phases, are needed to test the questions above.

**Claims affected.** none.

**What would close it.** Deposit of the raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 6 |
| P-2 | Uncertainties and strain calibration | departs | Topic 2 |
| P-3 | Control with effect absent | not enough detail to tell | Topic 1; SI X-XV unseen |
| P-4 | Alternatives tested by measurement | departs | Topic 3 |
| P-5 | Processing steps described | not enough detail to tell | SI X.3 unseen |
| P-6 | Evidence fits tier-3 claims | departs | B-10, C-02, D-03 |
| P-7 | Consistency of values | departs | A-01, B-04, D-04 |
| P-8 | Figures show what text says | departs | B-03, D-01 |
| P-9 | Independent devices and sweeps | complies | Topic 5 |
| P-10 | Capacitive coupling excluded | departs | Topic 1 |
| P-11 | Elastoresistance separated | not enough detail to tell | Topic 3; SI X unseen |
| P-12 | Extrinsic nonlinear Hall separated | not enough detail to tell | Topic 3; SI XI unseen |
| P-13 | Pseudo-field size compared | departs | C-02, Topic 4 |

## Effect on verdicts

No verdict changed.
