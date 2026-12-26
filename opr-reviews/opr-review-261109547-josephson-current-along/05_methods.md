# Phase 5: Methods deep-dive

## Topic 1: Device fabrication and junction geometry

**What the paper does.** A >1 µm thick, ~100 µm Ti2MnAl flake is placed on pre-patterned 100 nm Nb leads (10 µm wide, 2 µm gaps) and pressed once with an oxidized Si substrate (Sec. III, p. 3; Fig. 1 inset). The method is reported to give transparent, stable contacts for many materials (refs 18, 19, 21, 56-58).

**What standard practice requires.** For a lateral junction whose length and width enter every quantitative argument, the actual contact geometry (where the flake touches, overlap length, flake thickness over the gap) is shown, and several junctions are measured (T-REPRODUCIBILITY-ACROSS-SAMPLES item 1; T-TRANSPORT item 5).

**Assessment.** Gap. No image of the device, no statement of how many junctions or flakes were measured, no Rn, no overlap length. A pressed contact can touch at a few points; such filamentary contacts would produce nm-scale current paths with no magnetic origin (E-01, E-07). The protection of the interface by the substrate and flake is a real advantage of the method. The doubling of Ic and halving of resistive dV/dI between Fig. 3a (dilution refrigerator) and Fig. 3b (He cryostat) suggests the effective contact changed between cooldowns.

**Claims affected.** B-01, C-03, C-05, E-01, E-07.

**What would close it.** Optical/SEM image of the measured junction, junction count and yield, Rn for each, and Ic(B) for at least two junctions of different widths on the same flake.

## Topic 2: Ic(B) acquisition

**What the paper does.** At each field, 10 dc sweeps; Ic is the averaged breakdown position; "maximum Ic deviation ... is negligible" (Sec. III, p. 4).

**What standard practice requires.** Field step, sweep direction and history, error bars from the repeated sweeps, and a field step fine compared with the expected interference period (P-27, P-28; T-QUANTUM-TRANSPORT item 3 [card benchmark]).

**Assessment.** Gap. Field step and sweep protocol are not given; no error bars; no repeated or reversed trace. The expected perpendicular-field Fraunhofer period of a uniform 10 µm × 2 µm junction (≈0.1 mT) is far below the apparent point spacing (several mT), so undersampling is a live explanation of the "fast aperiodic fluctuations" (B-08). The averaging of 10 sweeps at each field is good practice as far as it goes.

**Claims affected.** B-06, B-07, B-08, D-03, E-06, E-07.

**What would close it.** Error bars on Fig. 5; up/down traces overlaid; a fine-step scan (≤0.05 mT) over a small window.

## Topic 3: Smoothing and period extraction

**What the paper does.** Black "smoothed" curves (Fig. 5) are used for the Fraunhofer identification, the minima, the periods and the zero-field feature (Figs. 5, 6; Sec. III-IV). The smoothing method is not stated.

**What standard practice requires.** Processing described and robustness to processing choices shown (C-PROCESSING items 1 and 3); periods with uncertainties (C-UNCERTAINTY item 1; T-MODEL-FITTING items 4 and 7).

**Assessment.** Gap. Because the raw data scatter by about half of Ic between neighbouring points, the positions of extrema in a smoothed curve are largely set by the smoothing window. The equidistance of minima, both periods, the Fraunhofer shape and the zero-field minimum all depend on this unstated step.

**Claims affected.** B-10, C-01, C-02, C-03, C-04, C-05, E-04, E-05.

**What would close it.** Name the smoother and its window; show the periods from a Fourier transform of the raw data and for two or three windows.

## Topic 4: Effective-area analysis

**What the paper does.** S = Φ0/ΔB, divided by L = 2 µm to give a thickness (parallel) or lateral spacing (normal) (Sec. III p. 5; Sec. IV p. 5).

**What standard practice requires.** Areas computed correctly, including penetration depth and flux focusing for planar junctions, and compared with the device dimensions (T-QUANTUM-TRANSPORT item 3; P-24). Cuevas and Bergeret [C-009] give the narrow-junction limit in which Fraunhofer lobes are absent.

**Assessment.** Gap. Both stated areas are low by a factor of about 2 (C-02, C-04). The in-plane field direction is not stated. Flux focusing and penetration depth are neglected. The parallel-field "period" (0.25 T) conflicts with the central-lobe width (~0.85 T). Every reading still gives a thin (≲5 nm) current layer if the decay is set by flux through the junction (C-03), which is a robust conclusion; the 10 nm spacing (C-05) is not.

**Claims affected.** C-02, C-03, C-04, C-05, B-10, E-04.

**What would close it.** Correct arithmetic; field direction stated; Ic(B) for both in-plane directions; a model including the lead geometry.

## Topic 5: Scale of the supercurrent

**What the paper does.** Reports Ic ≈ 0.08-0.2 mA and dV/dI ≈ 9-29 Ω (Figs. 3, 5) without discussing IcRn or Thouless energy.

**What standard practice requires.** For a claimed long junction, IcRn compared with the Thouless-energy scale eRnIc ≈ 10.82 E_Th [C-010] (P-7, P-26).

**Assessment.** Gap. eIcRn ≈ 1.5-1.8 mV is of the order of the Nb gap, a short-junction value; for L = 2 µm a diffusive bulk would need D of order 8000 cm²/s. This points to an effective supercurrent path shorter than 2 µm, or to Rn not describing the supercurrent path. Not decisive (Rn includes all parallel paths), but unaddressed.

**Claims affected.** B-01, D-04, E-07.

**What would close it.** Rn and IcRn reported, a junction-length series, and Ti2MnAl resistivity and carrier density.

## Topic 6: Magnetization

**What the paper does.** VSM (Lake Shore 8604, N2-flow cryostat) on 4.55 and 5.81 mg flakes at 80-150 K, angle-dependent; holder-plus-grease background checked (Sec. II; Fig. 2).

**What standard practice requires.** Moment given in absolute units and shown above the practical floor with repeated runs and controls; magnet remanence considered (T-MAGNETOMETRY items 1 and 4 [card benchmarks]); measurement on the sample and at the temperature of the claim (P-18).

**Assessment.** Sound in parts, gap in others. Absolute moments are given, the holder background was checked, and two flakes agree, which is good practice. The low-field loop is only a few µemu wide, near the noise; no repeat loops, no remanent-field calibration, no protocol dependence; measured 1-3 orders of magnitude in temperature above the transport data and on flakes far larger than the device flake. Net moment per formula unit not extracted.

**Claims affected.** A-02, A-03, A-04, E-08, E-07.

**What would close it.** M(H) to 2 K with net-moment bound; remanent-field calibration with a paramagnetic standard; minor loops and cooling-protocol dependence; measurement of the device flake.

## Topic 7: Material characterization

**What the paper does.** Levitation melting; EDX "verified" composition (no numbers); powder XRD indexed to F-43m (Sec. II; Fig. 1).

**What standard practice requires.** Measured composition against nominal; phase-purity limit; site-order analysis where properties depend on it (T-CRYSTAL-GROWTH items 5 and 8; T-XRD items 1-2; CL-EXOTIC-GROUND-STATES item 4).

**Assessment.** Partly sound. The XRD shows the superstructure reflections of the ordered inverse-Heusler phase. Composition numbers and Ti/Mn disorder are not given, although compensation depends on disorder (ref 47). Which ingot piece each measurement used is not stated.

**Claims affected.** A-01, A-02.

**What would close it.** EDX table with uncertainty; Rietveld refinement with site occupancies.

## Topic 8: Controls and availability

**What the paper does.** No control junction; no data or code statement; one device shown.

**What standard practice requires.** A comparison where the effect should be absent (C-CONTROLS item 1); data availability (C-AVAILABILITY items 1-2).

**Assessment.** Gap. The interpretation is tier 3 and rests on excluding ordinary mechanisms; a junction made identically with a non-magnetic flake, or field-training of the domain state, is the comparison that would discriminate. No data availability.

**Claims affected.** D-05, E-07.

**What would close it.** Control device; Ic(B) after domain reset; data deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Smoothing described | departs | Topic 3; C-01 |
| P-3 | Uncertainties stated | departs | Topics 2-4; C-01, B-07 |
| P-4 | Control comparison | departs | Topic 8; D-05, E-07 |
| P-5 | Ordinary alternatives tested | departs | D-01-D-03, B-08, E-07 |
| P-6 | Evidence matched to tier-3 claim | departs | E-07 |
| P-7 | Values beyond limits (IcRn) | departs | Topic 5; B-01 |
| P-8 | Derived numbers recompute | departs | C-02, C-04, F-05 |
| P-9 | Figures match text | departs | B-10, E-05 |
| P-10 | Robust to processing | not enough detail to tell | Topic 3; C-01 |
| P-11 | Unit of replication | departs | Topic 1; B-01, B-07 |
| P-12 | Scatter vs stated stability | not enough detail to tell | B-06, B-07 |
| P-13 | Period vs area, periodic vs aperiodic | departs | C-01, C-05, E-01 |
| P-14 | Current distribution | departs | E-01; Topic 1 |
| P-15 | Topology established | departs (prediction only) | F-01, E-03, E-07 |
| P-16 | VSM above floor, artefacts | not enough detail to tell | Topic 6; A-03 |
| P-17 | Disorder quantified | departs | Topic 7; A-02 |
| P-18 | Order measured on transport sample | departs | Topic 6; E-08 |
| P-19 | Composition vs nominal | departs | Topic 7 |
| P-20 | XRD phase purity, site order | complies for phase identification; departs for site order | A-01; Topic 7 |
| P-21 | Electron temperature | not applicable (results temperature-independent below 1.2 K) | B-04 |
| P-22 | Lock-in settings | complies (frequency independence checked; 100 nA modulation small relative to Ic) | Sec. III |
| P-23 | Fit residuals and uncertainties | departs | C-01 |
| P-24 | Perpendicular envelope vs Φ0/(WL) | departs (not done; done here) | E-01, D-01 |
| P-25 | Parallel pattern vs Fraunhofer form, field direction | departs | B-10, C-03 |
| P-26 | IcRn vs Thouless energy | departs | Topic 5; D-04 |
| P-27 | Sweep hysteresis, trapped flux | departs | B-08, D-01, D-03 |
| P-28 | Field step vs expected period | departs | Topic 2; B-08 |

## Effect on verdicts

No verdict changed.
