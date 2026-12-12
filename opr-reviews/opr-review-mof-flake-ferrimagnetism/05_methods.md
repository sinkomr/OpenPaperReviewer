# Phase 5: Methods deep-dive

## Topic 1: SQUID magnetometry of the oriented ensemble

**What the paper does.** Several tens of >100 μm crystals aligned on a 3 × 3 mm sapphire plate under PPC (p. 3, Fig. S5); rotation at 2 K/15 kOe; loops at 0°, 45°, 90°; ZFC M(T) at three fields and angles (Fig. 2). Outlying points in the rotation data are shown, not removed, and possible causes are named (p. 3–4).

**What standard practice requires.** Sample mass and mounting, background of substrate/encapsulant measured and subtracted, moment converted to μB per formula unit, FC as well as ZFC with stated protocol, remanent-field handling at low fields (P-24, P-25, P-28, P-53, P-54).

**Assessment.** Sound for the qualitative anisotropy (B-03): the angular, loop and M(T) data agree and the effect is large. Gap for anything quantitative: no mass, no background subtraction described, no moment per formula unit, no FC curves, no uncertainties. Without the moment per formula unit, the data cannot test the ferrimagnetic spin count (8 μB/f.u.) that E-01 relies on.

**Claims affected.** E-01, B-08, B-10.

**What would close it.** Report the ensemble mass and background procedure; give Ms in μB/f.u.; show FC/ZFC and ensemble Hc(T).

## Topic 2: RMCD microscopy

**What the paper does.** Reflection geometry, 633 nm, ~1 μm spot, perpendicular field, one encapsulated 58 nm flake; loops 2–70 K; map at 1 T (Fig. 3).

**What standard practice requires.** Detection scheme and calibration of ΔRMCD; laser power and a check for heating; off-flake reference; field calibration and remanent-field correction for loops whose coercivity is ≈ 0.01–0.1 T; measurements above the claimed vanishing temperature (P-33, P-34, P-53, P-39).

**Assessment.** Gap. The temperature series is a strength: 18 loops show a systematic evolution. But no detection or calibration details; Fig. 3a and 3b disagree in sign and magnitude (Q-2); the 70 K loop and its plotted Hc contradict the text (C-06); loops at 30–70 K appear centred at a small positive field, which would be expected if the magnet's remanent field were not corrected (Q-9, P-53); no data above 70 K.

**Claims affected.** C-04, C-06, C-07.

**What would close it.** Methods paragraph with detection scheme, laser power, field calibration; loops to ≥ 90 K; explanation of the Fig. 3a/3b sign.

## Topic 3: Scanning NV microscopy

**What the paper does.** Iso-B mode at a fixed microwave frequency, 10 K, six fields from −1 to +1 T on one flake; one PL map on another (Fig. 4).

**What standard practice requires.** NV axis orientation, stand-off distance, microwave frequency at each field, quantitative field maps or at least stated iso-B contours, topography, reference images above T_order or off-flake, and remanent-state imaging when the bias field is changed [C-007] (P-31, P-32, P-34).

**Assessment.** Gap, and the most consequential one. None of the listed parameters is given. Since edge-enhanced stray field is the expected signature of uniform magnetization [C-007], and the iso-B condition itself depends on the bias field, the field series cannot be read as a magnetization map without these controls.

**Claims affected.** D-01, D-02, D-04, D-05, D-06, E-02, E-03.

**What would close it.** Quantitative ODMR maps at remanence after each field step, with topography, NV orientation and stand-off distance, plus one image above T_order.

## Topic 4: Sample state, degradation and solvation

**What the paper does.** Inert-atmosphere synthesis and handling; h-BN encapsulation; one cooling cycle per sample because Raman shows oxidation after cycling (p. 3, Fig. S2b).

**What standard practice requires.** Characterize the state of each measured sample (redox, solvation) and relate it to the property measured (P-44, P-51, P-52, P-56).

**Assessment.** Partly sound: the paper identifies degradation and limits cycling, which is the right mitigation. Gap: the solvation state of powder, ensemble and flakes is not given, although ref. [37] describes the compound as a DMF solvate [C-002] and solvation alone shifts the ordering temperature of a related framework from 26 to 80 K [C-004]; redox state, which the paper shows shifts Tc from 25 to 87 K (Fig. S1), is not measured on the RMCD or SNVM flakes.

**Claims affected.** B-10, C-07, C-08, E-03.

**What would close it.** Solvent content (TGA/elemental analysis) of each sample type and Raman of the measured flakes.

## Topic 5: Consistency between techniques

**What the paper does.** Reports three ordering temperatures (25, 52, ≈70 K) from three criteria and notes they "need not coincide" (p. 5); reports Hc from SQUID (0.55 T at 2 K) and RMCD (0.06–0.1 T at 2–14 K) without comparing them.

**What standard practice requires.** Common criteria for cross-technique comparisons, and an account of differences in the same observable (P-3, P-16, P-41).

**Assessment.** Gap. The paper is candid that the criteria differ, which is to its credit, but then draws a headline comparison from them (C-07). The factor-of-eight coercivity difference between ensemble and flake is not mentioned.

**Claims affected.** C-07, E-03, B-10.

**What would close it.** Remanence or Hc versus temperature for both ensemble and flake, compared on one criterion.

## Topic 6: Fitting and uncertainties

**What the paper does.** Harmonic fit of M(θ) with and without 4θ term; exponential fit of Hc(T) over 14–70 K excluding 2–10 K (stated).

**What standard practice requires.** Parameter uncertainties, residuals, a criterion for adding a component, justification of the fit range (P-46–P-49).

**Assessment.** Partly sound: the fits are simple, the fitted numbers recompute correctly (B-02, C-09), and excluded points are shown. Gap: no uncertainty on any fitted or extracted value, no residuals, the 4θ term judged by eye, and the 70 K point included in the fit despite the text calling the loop unresolved.

**Claims affected.** B-02, B-04, C-09, C-06.

**What would close it.** Uncertainties and residuals for both fits.

## Topic 7: Replication and availability

**What the paper does.** One ensemble; one RMCD flake; one SNVM field series. No data or code statement; SI not on arXiv.

**What standard practice requires.** Number of flakes made and measured, and how many showed the behaviour; data availability (P-1, P-17, P-50).

**Assessment.** Gap. Every flake-level claim rests on a single sample, and the SI holding PXRD, Raman, AFM, Hc extraction and the 87 K data could not be examined.

**Claims affected.** A-02, A-03, A-07, A-09, D-03, C-02, C-07, D-05.

**What would close it.** Report flake statistics; deposit the data; post the SI with the preprint.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | not enough detail to tell | C-05; Topic 7 (Fig. S7 missing) |
| P-3 | Same quantity, same value | departs | C-04, C-06; Topic 5 |
| P-4 | Derived numbers recompute | complies | B-02, C-09 |
| P-5 | Figures match text | departs | C-06, D-02, D-04 |
| P-6 | Separate panels independent | complies | Figs. 2, 3c, 4d inspected; noise differs between panels |
| P-7 | Control where effect absent | departs | D-02, D-04, D-05; Topic 3 |
| P-8 | Protection against expectation | not enough detail to tell | no statement; excluded points disclosed |
| P-9 | Alternatives tested | departs | B-10, C-07, D-05, D-06 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines per headline | departs | E-01 (all probes see net moment only); D-06 (one technique) |
| P-12 | Conclusions match results | departs | E-01, E-02, E-03, D-06 |
| P-13 | Values beyond limits | complies | ordering temperatures within the 26–105 K range of related frameworks [C-003, C-004] |
| P-14 | Processing steps described | departs | Topics 1–3 |
| P-15 | Unprocessed data shown | not enough detail to tell | raw loops shown; background treatment unstated |
| P-16 | Robustness to processing | departs | C-07 (criterion dependence) |
| P-17 | Sample size stated | departs | Topic 7 |
| P-18 | Effect sizes with uncertainties | departs | C-07 |
| P-19 | Analysis choices disclosed | complies | Fig. 3d excluded points; Fig. 2a outliers |
| P-20 | Scatter fits measurement | not enough detail to tell | Fig. 3d (no error bars) |
| P-21 | Uncertainty stated | departs | Topic 6 |
| P-22 | Uncertainty propagated | departs | Topic 6 |
| P-23 | Calibration described | departs | Topics 2, 3 |
| P-24 | Signal to moment; mounting | complies | Topic 1 (mounting described) |
| P-25 | Substrate/holder background | not enough detail to tell | Topic 1 |
| P-26 | Magnetic contamination | not enough detail to tell | not discussed; signal size makes it unlikely to matter |
| P-27 | Above detection limit | complies | Fig. 2d (10 Oe signal ≈ 2×10⁻⁴ emu) |
| P-28 | Normalization to per f.u. | departs | E-01; Topic 1 |
| P-29 | Demagnetization and shape | complies | B-03 (easy axis opposite to shape anisotropy) |
| P-30 | Definitions for M(T) quantities | complies | B-09 (dM/dT minimum stated, wording varies) |
| P-31 | NV stand-off and resolution | departs | D-01 |
| P-32 | Sensed component, calibration | departs | D-04, D-05 |
| P-33 | MCD geometry, non-magnetic contrast | not enough detail to tell | C-04; Topic 2 |
| P-34 | Probe influence | not enough detail to tell | Topics 2, 3 |
| P-35 | Long-range order vs freezing | not enough detail to tell | C-02, E-01 |
| P-36 | Order from main phase | not enough detail to tell | A-02 (PXRD missing); C-08 |
| P-37 | Disorder mimicking state | not enough detail to tell | C-02 (glassy alternative) |
| P-38 | Order parameter measured | departs | E-01 (no sublattice probe) |
| P-39 | Transition vs crossover | departs | C-06, C-07 |
| P-40 | Bulk thermodynamic signature | departs | E-01; no specific heat or χT on ensemble |
| P-41 | Broadened/inhomogeneous transitions | departs | B-10, C-07; Topic 4 |
| P-42 | Thickness determination | not enough detail to tell | A-09 (Fig. S6 missing) |
| P-43 | Bubbles, clean probed region | not enough detail to tell | C-04 (optical inset only) |
| P-44 | Processing history and air | complies | A-03; Topic 4 |
| P-45 | Encapsulation stated | complies | A-01; p. 3 |
| P-46 | Model choice justified | departs | B-04 |
| P-47 | Residuals shown | departs | Topic 6 |
| P-48 | Model comparison criterion | departs | B-02, B-04 |
| P-49 | Fitted uncertainties | departs | Topic 6 |
| P-50 | Yield and typical specimen | departs | C-02, C-07, D-05 |
| P-51 | Sources of sample variation | departs | B-10, C-07, E-03 |
| P-52 | Ageing and degradation | complies | A-03 (one cycle per sample) |
| P-53 | Remanent field | departs | B-07, Topic 2 (loop offset) |
| P-54 | Thermal/field history | departs | B-07, B-08 (ZFC only, protocol unstated) |
| P-55 | Sweep direction and rate | departs | D-04 (single sweep); RMCD rates unstated |
| P-56 | Atmosphere and exposure | complies | p. 3 (inert handling, encapsulation) |

## Effect on verdicts

No verdict changed.
