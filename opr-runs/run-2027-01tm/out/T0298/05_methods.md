# Phase 5: Methods deep-dive

## Topic 1: Polarization-resolved photocurrent measurement

**What the paper does.** Pulsed NH3 laser at 1.07 and 2.02 THz, λ/4 plate, current taken as the voltage on 50 Ω, fit to three angular terms (Sec. II, III; Figs. 2, 5).

**What standard practice requires.** Angle scans with raw points shown, power dependence, and a description of the detection chain [C-001].

**Assessment.** Sound: raw points are shown at two frequencies, the sin 2φ term is well separated from the 4φ terms, and linearity in intensity is shown at one gate. Gap: amplifier, bandwidth, averaging and the conversion to nA are not given; no fitted value has an uncertainty.

**Claims affected.** A-06, B-01, B-03, B-06.

**What would close it.** Describe the chain and quote fit uncertainties.

## Topic 2: Power and intensity normalization

**What the paper does.** Ps = P·S_device/S_spot with nominal pulse power and spot diameter (Sec. II).

**What standard practice requires.** A measured beam profile and a stated diameter convention [C-001].

**Assessment.** Gap: arithmetic agrees (0.54 and 2.8 W) but the convention, calibration and uncertainty are missing. The grating also changes the field on the flake, so Ps is a nominal incident power.

**Claims affected.** A-05, D-05, E-02.

**What would close it.** Beam profile and power calibration at both wavelengths.

## Topic 3: Controls for the ratchet attribution

**What the paper does.** One grating-free flake at 2.02 THz and U_G = +37 V (Fig. S1).

**What standard practice requires.** A control on the same footing as the signal, and a test that changes the asymmetry, for which gate-controlled structures are used [C-004]. The intrinsic helicity current of tellurene is known to be nonzero [C-001].

**Assessment.** Gap: the control is in arbitrary units with the circular term fixed to zero; the two separately contacted combs are not used to vary the asymmetry; the current along y, where an ideal grating puts the circular ratchet signal [C-002], is not measured.

**Claims affected.** B-05, C-02, C-03, D-01.

**What would close it.** J_circ along x and y versus TG1-TG2 bias, and grating-free flakes in nA/W over the same gates and frequencies.

## Topic 4: Modelling and its comparison with data

**What the paper does.** Boltzmann expressions for isotropic parabolic and linear bands with short-range and Coulomb disorder (Sec. IV, SI).

**What standard practice requires.** Computed curves on the data with stated parameters and regime [C-002], [C-003].

**Assessment.** Sound: Eqs. (8)-(10) follow from the stated expressions, and Fig. 6 behaves as described. Gap: Eq. (11) lacks a factor ωτ, Eq. (13) is inverted, no overlay is made, Fermi energies are not determined, the origin and gate dependence of V(x) are not stated, and Ξ is not computed.

**Claims affected.** C-04 to C-07, D-02 to D-09.

**What would close it.** Electrostatic and near-field simulation of the device, E_F(U_G), and a computed J_circ(U_G) overlay.

## Topic 5: Devices, replication and availability

**What the paper does.** Shows one grating device and one unpatterned flake; no data or code statement.

**What standard practice requires.** Number of devices stated; data available.

**Assessment.** Gap: the reader cannot tell whether the gate dependence repeats, and the fit data are not available.

**Claims affected.** B-01, B-05, D-10.

**What would close it.** State the number of devices and deposit the angle scans.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | data and code available | departs | Topic 5 |
| P-2 | uncertainties on fitted values | departs | A-04, D-05; Topic 1 |
| P-3 | power calibration | not enough detail to tell | A-05; Topic 2 |
| P-4 | control on same footing | departs | B-05; Topic 3 |
| P-5 | alternatives tested by measurement | departs | D-01, D-03, D-10 |
| P-6 | processing steps described | departs | A-06, B-03; guide curves in Fig. 4 undescribed |
| P-7 | conclusions matched to results | departs | D-07, E-02, E-03 |
| P-8 | internal agreement | departs | C-05, B-04, B-08; D-08 |
| P-9 | numbers recompute | departs | A-03, A-05 agree; C-05, C-07, D-05 do not |
| P-10 | replication | departs | B-01; Topic 5 |
| P-11 | geometry allows measured direction | departs | C-02, C-03 |
| P-12 | asymmetry varied | departs | D-01; Topic 3 |
| P-13 | intrinsic current bounded | departs | B-05 |
| P-14 | quantitative theory comparison | departs | D-02 to D-07 |
| P-15 | near field versus frequency | departs | D-05, D-06 |

## Effect on verdicts

No verdict changed.
