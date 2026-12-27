# Phase 5: Methods deep-dive

## Topic 1: Vertical tunnelling as a spectroscopy of the channel

**What the paper does.** Measures I versus V_Probe between a probe FLG and tMoS2 across a ≈ 2 nm h-BN barrier at fixed V_PG, differentiates numerically, and maps dI/dV against ν and D obtained from linear combinations of the two voltages (p. 2–3, Figs. 2–3). V_Probe changes the tunnelling energy and the channel density together (p. 3).

**What standard practice requires.** A tunnel conductance is read as a spectral quantity only with a model of the current and of how the bias divides over the barrier and the channel, as in h-BN-barrier tunnelling spectroscopy with device simulations [C-003]; vertical graphene/h-BN tunnelling devices show a current peak followed by negative differential conductance from alignment and momentum matching, which is not a spectral gap [C-005].

**Assessment.** Gap. The data are clean and reproducible as maps, and the feature at ν = 1 is density-locked, but there is no model of the tunnel current, no discussion of the negative conductance at ν = 1 (Fig. 3b: ≈ −1.7 µS beside a ≈ 9 µS peak), and Fig. 3a (0–5 µS) shows no negative values, its minimum along the same line reading ≈ 1.5 µS.

**Claims affected.** A-01, D-01, D-03, E-01, G-02.

**What would close it.** A calculation of dI/dV(V_Probe, V_PG) for the stack with and without a gap, or a measurement of the same states by a second method.

## Topic 2: Device design and parasitic pathways

**What the paper does.** A patterned cutting h-BN defines the active region and is "designed to suppress edge and monolayer tunneling" (p. 2, Fig. 2b); the evidence is in Supplemental Sec. S2.

**What standard practice requires.** A control that shows the suppression: current from a region without the bilayer, or scaling of the current with area.

**Assessment.** Gap (not evaluable). Fig. 2c–d draw a double-barrier well with bottom FLG as an electrode, but k = 13.3 implies the bottom dielectric is much thicker than the barrier, so the drawing differs from the stack. The active region is a triangle of ≈ 20 µm² (sides of 6–7 µm).

**Claims affected.** A-02, A-04, A-01.

**What would close it.** Supplemental Sec. S2 and a spatial homogeneity map.

## Topic 3: Filling-factor and displacement-field calibration

**What the paper does.** ν and D come from d0 ≈ 2 nm (AFM), ε = 3.3 and a slope ratio k (13.3 and 6.5); ν = 0 at the current onset; ν = 1 at the integer feature (p. 3).

**What standard practice requires.** An independent check of the moiré density (twist angle with capacitance, or a field-dependence check), with uncertainties [C-001].

**Assessment.** Sound for device 1 and gap for the rest. By my check the stated inputs give 5.2×10¹² cm⁻² between the current onset and the ν = 1 feature, against 5.36×10¹² cm⁻² for 56.1° (ratio 0.98). That agreement supports the ν scale in device 1 for ε near 3.3 and d0 near 2 nm, with ±15–20% uncertainty. Device 2 cannot be checked from the printed material, no uncertainty is given, ν = 0 depends on the band-edge position, and the bias-induced offset of minima (S4) is not quantified. D = 0 is not defined.

**Claims affected.** B-02, B-03, B-04, E-01, F-01.

**What would close it.** Supplemental Secs. S3–S4, uncertainty budgets for ν and D, and the same density check for device 2.

## Topic 4: Data processing

**What the paper does.** Numerical differentiation of I–V; offsets and arbitrary units in Fig. 4a; hand-boxed features in Fig. 4c; tracked minima in Fig. 4d–e (p. 2–4).

**What standard practice requires.** The differentiation window, smoothing and offsets stated; raw I–V shown for key features; the tracking procedure described.

**Assessment.** Gap. Fig. 3b alone shows raw I–V, and only for ν ≤ 1; the differentiation procedure, noise level and tracking algorithm are not described; Fig. 4a is in a.u. while the text uses µS.

**Claims affected.** D-02, E-01, E-02, E-04, F-02.

**What would close it.** Raw I–V and the processing parameters for the 3/4 feature.

## Topic 5: Temperature and field dependence

**What the paper does.** A temperature series at one D (not stated), the ν = 0.75 and 0.81 conductances versus T (Fig. 4b), and field maps at D ≈ −67 and −154 mV/nm (Fig. 4d–e) with tracked minima and simulated Středa lines (p. 3–4).

**What standard practice requires.** A criterion for the loss of a feature and error bars [C-004], a background reference from neighbouring fillings, and a field analysis that removes common drifts.

**Assessment.** Gap. Fig. 4b's decline above 12 K is comparable to its scatter (E-02), the reference trace falls monotonically, the ν = 1 markers drift nearly as much as the 3/4 markers (E-04), and the ≈ 4 T discontinuity in Fig. 4d is not explained. The paper states the limits of the interpretation itself, which is a strength.

**Claims affected.** E-02, E-03, E-04, F-02.

**What would close it.** Depth versus T with error bars and a stated criterion; the Chern number and area behind the Středa lines; common-drift subtraction.

## Topic 6: Replication and statistics

**What the paper does.** Two devices at 56.1° and 56.4° (p. 3); no repeated cooldowns, no stated noise or error bars on any quantity.

**What standard practice requires.** The number of independent units named, effect sizes with uncertainties, and the choices behind the figures disclosed.

**Assessment.** Gap. The first device carries the headline data; the second reproduces ν = 1 and, faintly, 3/4. Dip depths differ between Fig. 3b (≈ 24%) and Fig. 4a–b (≈ 10%) without comment.

**Claims affected.** D-01, E-01, F-01, F-03.

**What would close it.** Line cuts with noise estimates in both devices and at least one repeat cooldown.

## Topic 7: Consistency of figures and text

**What the paper does.** States angles, devices, D and k in several places.

**What standard practice requires.** The same values everywhere, the device named on every panel, and axes in correct units.

**Assessment.** Gap (minor). The device is not named for Fig. 4a, 4d, 4e; the current axis in Fig. 3b is labelled A but is of order µA; W ≈ 15 meV disagrees with Fig. 1c (≈ 28 meV); the angles are stated consistently (56.1°, 56.4°) across the abstract, text and conclusion. Duplicate reference entries exist ([4]=[14], [5]=[13], [16]=[32], [28]=[30]). The separate-data check (P-19) found different data in the compared panels: Fig. 3b (D = −101.6) and Fig. 4a (a different, unstated D) show different noise and notch shape.

**Claims affected.** C-02, D-04, E-04, F-01.

**What would close it.** A corrected axis label, a device label on each panel and a definition of W.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** No data or code statement; Supplemental Material [21] is a placeholder with "[URL will be inserted by publisher]"; it was not supplied.

**What standard practice requires.** A data repository or a stated reason for not sharing (the Phase 1 availability card; its benchmark sources were not opened in this run).

**Assessment.** Gap. Four items (S1–S4) carry evidence for the band numbers, the parasitic-path control, the calibration and the offsets.

**Claims affected.** A-02 (Cannot Evaluate), B-01, B-03, C-01, C-02.

**What would close it.** The supplement and a data deposit.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 3, 4 |
| P-3 | Uncertainties on quantities | departs | B-02, B-04, C-02; Topic 6 |
| P-4 | Uncertainty carried into ν, D | departs | B-02, B-03 |
| P-5 | Calibration described | not enough detail to tell | B-03; Topic 3 |
| P-6 | Control where effect absent | departs | A-02, A-04; Topic 2 |
| P-7 | Protection against expectation | departs | E-01, F-01, F-02 |
| P-8 | Alternatives tested | departs | D-01, G-02; Topic 1 |
| P-9 | Processing steps described | departs | D-02; Topic 4 |
| P-10 | Unprocessed data shown | departs | E-01; Topic 4 |
| P-11 | Robustness to processing | not enough detail to tell | B-03; Topic 4 |
| P-12 | Evidence matches tier-3 claim | departs | G-02 |
| P-13 | Independent lines of evidence | departs | D-01, F-01, G-02 |
| P-14 | Conclusions matched to results | complies in part | G-01, G-02, G-03 |
| P-15 | Values beyond limits | not enough detail to tell | C-03, D-02; negative dI/dV in D-01 |
| P-16 | Same samples and values everywhere | departs | A-04, C-02, F-01; Topic 7 |
| P-17 | Numbers recomputable | complies | B-03 (density check), E-04 (Středa slope), E-03 |
| P-18 | Figures show what text says | departs | D-04; Topic 7 |
| P-19 | Separate measurements, separate data | complies | Topic 7 (Fig. 3b vs 4a) |
| P-20 | Number of independent samples stated | complies in part | F-01, F-03; Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | E-01, E-02 |
| P-22 | Choices disclosed | departs | D-02, E-01, F-01 |
| P-23 | Scatter fits the measurement | departs | E-02 |
| P-24 | NDC and resonance separated | departs | A-01, D-01; Topic 1 |
| P-25 | Energy window and bias drop stated | departs | A-01, D-01; Topic 1 |
| P-26 | Independent filling calibration | not enough detail to tell | B-03 (my check agrees for device 1; the paper's Sec. S3 was not supplied) |
| P-27 | Evidence beyond a minimum for charge order | departs | E-03, E-04 (the paper states this limit itself) |
| P-28 | W and U consistent with bands and [20] | departs | C-01, C-02, C-03 |

## Effect on verdicts

No verdict changed. (Phase 7 lowered the severity of A-02 from Major to Minor; see 07_verification.md.)
