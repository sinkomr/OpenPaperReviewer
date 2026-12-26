# Phase 5: Methods deep-dive

## Topic 1: Transport measurement across the Nb transition

**What the paper does.** Two-terminal-looking measurements in a closed-cycle cryostat to 2 K with an in-plane field, forward and reverse sweeps; ΔR(H) = R(reverse) − R(forward) (p. 3-4; Fig. 3, 4, S1, S2).

**What standard practice requires.** The measurement scheme, the bias current and the electrode state must be known to read a barrier effect. The authors' own earlier work [34] limits its readout to a window where the electrodes are not resistive (C-004). A current- and magnetisation-odd resistance has a normal-state counterpart that is measured above the superconducting transition and as a function of current (C-007).

**Assessment.** Gap. The bias current, the scheme (two- or four-terminal, DC or lock-in), the sweep rate and the temperature stability are not given. The rough devices have a broad transition (8.3 K to about 3 K, levelling off at ≈ 0.44 Ω below ≈ 2.7 K, Fig. S2a, b) and R at 2 K spans 0.02-0.68 Ω across one sweep (Fig. 4a), against a flat 0.07 Ω for the smooth devices; the paper does not say whether the 0.44 Ω is barrier or electrode resistance. The raw R(H) curves are shown (Fig. 4a), which is sound practice and allowed this review to see the field-odd background.

**Claims affected.** D-02, D-03, D-04, E-01, E-05.

**What would close it.** The bias current and scheme; I-V curves; the ± I data of each device above and below the Nb Tc; ΔR against current magnitude.

## Topic 2: Device fabrication and geometry

**What the paper does.** UV lithography, then three-stage FIB milling (100 pA, 10 pA, then 5 pA at 87° tilt for two 60 nm slots); nominal pillar 300 × 200 nm² (p. 3, 6).

**What standard practice requires.** The actual cross-section and the state of the milled faces, since Ga milling damages Nb and Ni edges; the current path.

**Assessment.** Partly sound: the milling steps are described and the SEM cross-sections (Fig. 3, S1, S2) show the layers. Gap: the actual area, the sidewall damage, and the L-shaped current path (Fig. 3a, c white line) are not analysed, and they bear on the symmetry argument of E-01.

**Claims affected.** A-03, E-01.

**What would close it.** Measured areas, and TEM of the milled faces.

## Topic 3: Roughness control and its characterisation

**What the paper does.** Bottom Nb grown at 1 × 10^-2 mbar or an order of magnitude lower; AFM of 80 nm Nb films; SEM cross-sections of the devices (p. 3).

**What standard practice requires.** Roughness measured at the interface of interest in the stack used, and the other consequences of the control variable checked (Nb Tc, RRR, grain size).

**Assessment.** Gap. The pressure is the controlled variable, which is a clean design; but the interfaces of the device stacks are not measured, the pressures of the other layers are not stated, the Methods give "~1 Pa" for all films, and Nb quality at the two pressures is not given (A-02, A-03).

**Claims affected.** A-02, A-03, E-02, E-03.

**What would close it.** Cross-section TEM with roughness numbers, and Tc and resistivity of the Nb films for both pressures.

## Topic 4: Magnetometry and the state of the Ni layer

**What the paper does.** In-plane M(H) at 10 K of one full stack for each pressure; 10 K device MR (p. 3, Fig. 2c, 3).

**What standard practice requires.** Saturation criteria stated; out-of-plane or angle-dependent loops to infer canting, as done by [28] (C-003).

**Assessment.** Gap. In-plane loops cannot show an out-of-plane component, and the plotted curves do not reach saturation at the quoted fields (B-01, B-02). The 10 K device MR does show the Ni switching and its different window in the two sets (B-03): sound.

**Claims affected.** B-01, B-02, C-05, E-03.

**What would close it.** Out-of-plane and angle-dependent M(H).

## Topic 5: The Tc series as evidence of triplets

**What the paper does.** Zero-resistance Tc of Nb(40)/Pt(d)/Ni(100) films against d_Pt, with a Nb/Ni reference (Fig. 1).

**What standard practice requires.** A Nb/Pt reference, repeat films, and a control of the magnetic state, as in [35] (C-006).

**Assessment.** Gap. The Tc values are read consistently from the plot and the inset. The series is on a different stack from the devices, has one film per point, and no control that lacks the proposed triplet source.

**Claims affected.** C-01, C-02, C-03, C-09.

**What would close it.** Nb/Pt bilayers of the same thicknesses; angle- or field-resolved Tc.

## Topic 6: Controls and alternative explanations

**What the paper does.** A set of smooth devices serves as the comparison; two arguments exclude a normal spin-Hall contribution (p. 5).

**What standard practice requires.** A control in which the claimed mechanism is absent while everything else is kept (above Tc, Pt replaced by a weak-SOC metal), and the alternatives of Topic 1 tested.

**Assessment.** Gap. The smooth-device comparison is informative as an observation (D-01) but differs from the rough set in electrode quality; no above-Tc, weak-SOC or Nb-electrode-only control is shown.

**Claims affected.** D-03, E-01, E-02, E-05.

**What would close it.** The measurements named in E-01.

## Topic 7: Processing, replication and statistics

**What the paper does.** ΔR is the difference of two branches (Fig. 4b); Lorentzian curves "to guide the eye" (Fig. 3); devices from the main text and S1, S2 are shown.

**What standard practice requires.** The number of devices and a statement of which were chosen; uncertainties; the raw data alongside.

**Assessment.** Partly sound: the raw R(H) of Fig. 4a is shown and ΔR is simply defined; the null result and the positive result are each shown in several devices. Gap: no count of devices made and measured, no uncertainty on any ΔR, Tc or RMS, two near-identical +I curves at 2 K (Fig. 4d) unexplained, and the identity of the devices in Fig. 4 and S2(c), (d) is not stated.

**Claims affected.** D-01, D-02, D-04, D-06.

**What would close it.** A device table (Ni thickness, area, R, Tc, ΔR, current) for every device measured.

## Topic 8: Availability of data and code

**What the paper does.** Data "within the Article and its Supplementary Information", further information "on reasonable request" (p. 6).

**Assessment.** Gap: no repository; the plotted data are reproduced only as figures.

**Claims affected.** none directly.

**What would close it.** A deposit of the R(H) and R(T) data for all devices.

## Topic 9: Film growth

**What the paper does.** Sputtering with a 2 × 10^-8 mbar base pressure, a 24 h bake, Ti sublimation pumping and RGA monitoring of H2O and O2 (p. 5-6).

**Assessment.** Sound as described: a careful vacuum practice that bears on Nb quality, though Nb Tc and resistivity are not reported to show it, and the deposition pressure of each layer is not given.

**Claims affected.** A-03.

**What would close it.** The Nb Tc, RRR and the pressures per layer.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis described to repeat | not enough detail to tell | Topic 7; D-02 |
| P-3 | Uncertainties stated | departs | Topic 7; A-02, B-01, C-01 |
| P-4 | Uncertainty carried into derived values | departs | D-06 |
| P-5 | Measurement scheme and calibration | departs | Topic 1; D-02, D-04, E-06 |
| P-6 | A comparison where the effect is absent | departs | Topic 6; C-03, D-01, E-02 |
| P-7 | Alternatives tested by measurement | departs | Topic 6; D-03, E-01, E-05 |
| P-8 | Processing steps described | not enough detail to tell | Topic 7; B-01 |
| P-9 | Unprocessed data shown | complies | Topic 7; D-03 |
| P-10 | Robustness to processing | not enough detail to tell | Topic 7 |
| P-11 | Tier-3 evidence strength | departs | E-01, E-02, E-07, C-09 |
| P-12 | Independent lines of evidence | departs | E-01, E-03, C-09 |
| P-13 | Conclusions match results | departs | E-07 |
| P-14 | Values beyond established limits | not enough detail to tell | E-01 (ΔR·A estimate, not tested against a source) |
| P-15 | Same values everywhere | departs | A-04, D-06 |
| P-16 | Numbers recomputable | departs | A-02, D-06 |
| P-17 | Figures show what the text says | departs | A-04, B-01, D-05 |
| P-18 | Separate panels show different data | complies | D-04 |
| P-19 | Number of samples stated | departs | Topic 7; D-01, D-02, D-04 |
| P-20 | Effect sizes with uncertainties | departs | D-02, D-06 |
| P-21 | Selection and choices disclosed | departs | Topic 7; D-01, D-02 |
| P-22 | Scatter fits the measurement | not enough detail to tell | Topic 7 |
| P-23 | Distinguishing a spin valve from unidirectional MR | departs | D-03, E-05 |
| P-24 | Current dependence and above-Tc control | departs | E-01, E-05 |
| P-25 | Resistance carried by the barrier | departs | Topic 1; C-08, E-01 |
| P-26 | Tc compared with controls | departs | Topic 5; C-03 |
| P-27 | Magnetometry able to see an out-of-plane moment | departs | Topic 4; B-02 |

## Effect on verdicts

No verdict changed.
