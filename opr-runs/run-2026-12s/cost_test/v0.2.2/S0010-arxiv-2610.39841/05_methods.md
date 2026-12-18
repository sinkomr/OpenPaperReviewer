# Phase 5: Methods deep-dive

## Topic 1: Growth, annealing and structural characterisation

**What the paper does.** Sputtered YIG(40)/GGG(t)/Pt(t_Pt)/YIG(30) on GGG(111), annealed in air at 800 °C for 80 min (p. 16); cross-section HAADF-STEM at 200 kV and an EELS line scan or map (pp. 5, 16-17; Figs. 1, S2). Insulation checked by one I-V line (Fig. S1).

**What standard practice requires.** Structure on the macroscopic film as well as a local image: XRD with rocking curves or reciprocal-space maps for epitaxy and phase purity; nanoparticle size and coverage statistics; composition profiles with a stated width of the mixed zone. A published example with a similar structure (YIG over Pt on GGG, annealed) reports crystallographic and FMR data together [C-009].

**Assessment.** Sound in what it shows: the lattice-resolved images of Fig. 1d, e and the dewetting contrast in Fig. 1b, c are direct. Gap: one lamella, no XRD, no Pt-particle statistics, no spacer thickness after annealing, no stated position of the lamella relative to the device area, and a mismatch between the main-text and Fig. S2 descriptions of the interdiffusion (A-04). Whether the particles touch both garnet layers cannot be read from Fig. 1c at its resolution and determines whether Pt can carry spin across the spacer (D-05).

**Claims affected.** A-02, A-03, A-04, A-06, D-05.

**What would close it.** XRD rocking curves of the stack, a particle-size and coverage histogram from plan-view and cross-section images, and quantitative Y/Fe/Gd/Ga profiles for each t_GGG.

## Topic 2: VSM and identification of the AP state

**What the paper does.** VSM at 300 K on films (Figs. 2, S3) and 10-300 K in a PPMS (Fig. S4); the high-field step is attributed to the top YIG. SSE-derivative peaks give the switching fields in devices (Figs. 4, 5).

**What standard practice requires.** Layer-resolved magnetometry or reference films to assign switching events, and evidence for a collinear antiparallel plateau (for instance minor loops). Here one reference film shows a high Hc for GGG(5)/Pt(1)/YIG(30) (Fig. S4d), which supports the assignment at 300 K; at low temperature, where the inner and outer peaks merge, the assignment relies on the interpretation.

**Assessment.** Gap. There is no magnetisation plateau in the AP window of Fig. 2b (7 nm) or in the SSE loops of Figs. 4b and 6a, so the "AP state" is an intermediate state with an unknown angle distribution. The 300 K VSM loops come from films and the SSE loops from patterned devices with 40% higher switching fields (D-04).

**Claims affected.** B-03, B-04, D-01, E-04, E-05.

**What would close it.** Minor loops that find the B-YIG switching with the T-YIG saturated, and VSM or MOKE on patterned devices.

## Topic 3: FMR and damping analysis

**What the paper does.** Field-modulated lock-in FMR on three single films on GGG substrates (2-16 GHz), asymmetric-Lorentzian fits, Kittel fit for gamma, linear fit for alpha and ΔH0 (pp. 8-9, 17; Fig. 3).

**What standard practice requires.** A linear regime with both signs of the linewidth intercept understood, alpha with a realistic uncertainty, and Ms − Ha reported (P-24, P-25). The benchmark films of [23] and [28] reach α of 2.2e-4 and 6e-5 [C-008, C-010].

**Assessment.** Sound for the extraction of alpha: recomputation from the plotted lines reproduces 2.4-2.6e-3 and 2.0-2.1e-3 (C-03). Gaps: no FMR on the junction's own top layer; the control films have α about 9-30 times above the best YIG values of [23] and [28]; ΔH0 and Ms − Ha are not discussed although they differ strongly between the films (C-06); the NiO linewidth data are curved so the linear fit is poor (C-04); γ differs between samples by 7 quoted standard errors (C-02), indicating that quoted errors are fit errors.

**Claims affected.** C-02 to C-07, F-05.

**What would close it.** FMR on top YIG of an actual junction, and on NiO-spacer stacks, with ΔH0, Ms − Ha and XRD alongside α.

## Topic 4: SSE device and measurement

**What the paper does.** 3 nm Pt on the annealed stack; heater and electrodes patterned with SiO2 insulation; PPMS with Keithley 2400 and 2182; I² and angular checks (Fig. 4c, d); loops at 10-325 K (pp. 10, 11, 17).

**What standard practice requires.** Device geometry, heater resistance and power, temperature rise across the stack, offset subtraction and field-sweep protocol; a control that shows the loop's origin (single YIG on the same spacer; a stack without B-YIG) (P-5, P-26, P-27). [8] shows I² and device details in its own methods.

**Assessment.** Sound for the SSE assignment: the I² and angular dependences of Fig. 4c, d are as expected for longitudinal SSE (D-02). Gaps: strip dimensions, heating current used for Figs. 4b, 4e, 5, 6, heater resistance and the thermal gradient are not given; the Oersted field of the heater current is not discussed (and cannot be quantified here because the strip width is not given); no reference device shows what the P/AP difference looks like without a transmitting spacer (D-05).

**Claims affected.** D-01 to D-05, E-01.

**What would close it.** Device dimensions and thermal data, SSE at several currents, and the two controls above.

## Topic 5: MJR extraction and data processing

**What the paper does.** η = (V_P − V_AP)/(V_P + V_AP) with V_P at saturation and V_AP at "the differential minimum between the two differential peaks" (p. 14), taken from noisy SSE loops and their numerical derivative; MJR left undefined where the AP window has closed.

**What standard practice requires.** A rule for V_AP that does not depend on the reader's judgement, an uncertainty from repeated sweeps and devices, raw and processed data side by side, and robustness to the field chosen (P-7, P-10, P-11).

**Assessment.** Gap with a quantified effect: with V(H) lacking a plateau the field choice moves η by about 20 points per 0.3 mT at 225 K (E-01). The derivative is computed without stated smoothing. The undefined-MJR rule selects the points near the boundary of the AP window (E-09). The definition measures the ratio of the two layers' SSE contributions (E-02), which makes comparisons with η_mv of [8] and with the theory of [16] non-trivial.

**Claims affected.** E-01, E-02, E-07, E-08, E-09, E-10.

**What would close it.** η(H) plotted for the whole AP window; a stated, automated rule; η with its spread from repeated sweeps; and the J_B/J_T decomposition from single-layer references.

## Topic 6: Statistics and replication

**What the paper does.** One film or device per condition throughout (FMR: one film per type; SSE: one device per t_GGG); fit errors only; no sample count stated.

**What standard practice requires.** Counts of independent samples, stated, with a spread between them (P-20, P-21).

**Assessment.** Gap. The headline numbers (43% MJR, the temperature dependence, the 22.5-fold damping ratio) come from single samples without sample-to-sample uncertainty; "among all fabricated samples" implies others exist but they are not shown.

**Claims affected.** C-04, C-05, D-03, E-01, E-07, E-09.

**What would close it.** At least three devices per t_GGG with a plotted spread.

## Topic 7: Temperature dependence and the coupling analysis

**What the paper does.** Hc of the T-YIG from SSE-derivative peak positions against T (Figs. 5, 6b), compared with Hc(T) of two standalone films (Fig. S4), to infer a changing interlayer coupling (p. 13).

**What standard practice requires.** A measurement of the coupling (minor-loop shift, mode splitting) on the same devices; a baseline of the same layer; a stated peak-assignment rule.

**Assessment.** Gap. The baseline film (S4d) has a different Hc scale (3.3 to 6.8 mT) from the devices (Fig. 6b: 1.85 to 0.35 mT for 5 nm), peak identities at low T are assumed and no coupling strength is given (E-05).

**Claims affected.** E-03 to E-10.

**What would close it.** The measurement of E-05's "would settle it", on the same devices.

## Topic 8: Availability

**What the paper does.** No data, code or analysis detail is offered; the Supporting Information (Figs. S1-S4) is in the PDF. A statement says ChatGPT was used for language polishing.

**What standard practice requires.** A data statement and a repository for the main loops (checklist card C-AVAILABILITY).

**Assessment.** Gap (P-1, P-2): the loops of Figs. 4-6 and the fits of Fig. 3 are not available in numerical form, so η and the fits cannot be recomputed except from plots.

**Claims affected.** E-01, C-03.

**What would close it.** A data deposit of the loops and fits.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis detail, V_AP rule | departs | E-01; Topic 5 |
| P-3 | Uncertainty on headline quantities | departs | E-01, E-07, E-08; Topic 6 |
| P-4 | Propagation of uncertainty | departs | C-04 (ratio 22.5 ± 7) |
| P-5 | Calibration (fields, heating) | not enough detail to tell | Topic 4 |
| P-6 | Controls | departs | D-05, B-03, C-07 |
| P-7 | Protection against expectation | departs | E-01; Topic 5 |
| P-8 | Alternatives tested | departs | D-05, E-05, E-09 |
| P-9 | Processing steps described | departs | Topic 5 |
| P-10 | Raw and processed data | complies | Figs. 4b, 5 show raw V(H) with derivatives; Topic 5 |
| P-11 | Robustness to processing choices | departs | E-01 |
| P-12 | Evidence proportionate to claim | departs | E-09 |
| P-13 | Independent lines of evidence | departs | E-05, E-09 |
| P-14 | Conclusions match results | departs | F-05, E-09, C-07 |
| P-15 | Values beyond limits | complies | C-02 (γ within 1.2% of free electron value); no value beyond established limits |
| P-16 | Consistency of samples and values | departs | A-04 (text vs Fig. S2 caption), E-06 |
| P-17 | Recomputable numbers | complies | C-04 (22.5), E-01 (43% from markers), F-04 (0.057%) |
| P-18 | Figures show what text says | departs | D-03 (four peaks), A-04 |
| P-19 | Separate measurements, separate data | complies | Figs. 4e, 5: panels differ in noise and shape; no duplication seen |
| P-20 | Number of independent samples | departs | Topic 6 |
| P-21 | Effect sizes with uncertainties | departs | E-01, C-04 |
| P-22 | Analysis choices disclosed | departs | E-01 (maximum over T and "all samples"), E-07 |
| P-23 | Scatter fits stated uncertainty | departs | C-03 (29% on alpha, noisy points), C-04 (curved NiO data) |
| P-24 | FMR damping extraction | departs | C-03, C-04, C-06 |
| P-25 | Kittel analysis, Ms − Ha | departs | C-06 |
| P-26 | SSE decomposition J_P/AP = J_T ± a J_B | departs | D-05, E-02, E-09 |
| P-27 | SSE signatures | complies | D-02 |
| P-28 | AP assignment and plateau | departs | B-03, D-01, E-01 |

## Effect on verdicts

No verdict changed.
