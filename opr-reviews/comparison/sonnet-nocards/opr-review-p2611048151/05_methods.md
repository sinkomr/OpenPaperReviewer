# Phase 5: Methods deep-dive

## Topic 1: Josephson-origin test of the zero-bias feature

**What the paper does.** Fig. 1(c,d): spectra at one position for setpoint currents 10-150 nA at 30 mV (R_J 0.20-3.00 MOhm), zero-bias peak height g0 plotted against 1/R_J^2 with a line through the origin; the text cites [31, 43] for the phase-diffusive form.

**What standard practice requires.** [31] (C-002) fits current-voltage curves, extracts a noise temperature and environment impedance, and shows the amplitude's proportionality to normal conductance. A careful demonstration of a Josephson origin also states the environment, and often shows the peak vanish when the tip is made normal or the temperature is raised.

**Assessment.** Sound for the stated claim (A-06, A-08): the scaling is clear and discriminates from quasiparticle leakage. Gap: one position of unstated site type, no exponent fit with uncertainty, no environment parameters, no tip-quench or temperature control, a unit-label error in Fig. 1(d) (A-05), and g0 not defined (raw dI/dV at zero bias or peak above a baseline).

**Claims affected.** A-05, A-06, A-08, B-08.

**What would close it.** Scaling at one O and one Cu site with exponent and uncertainty, the g0 definition, and a field- or temperature-quenched tip control.

## Topic 2: Spatial mapping protocol and normal-conductance dependence

**What the paper does.** Maps taken at 30 mV, 85 nA setpoint; "the junction was stabilized at the specified set point before disabling the feedback, and the zero-bias differential conductance g0(r) was recorded". Topography in constant-current mode; lock-in at 973 Hz.

**What standard practice requires.** Because g0 is proportional to the square of the junction conductance (A-07), a map of g0 should state whether the set-point is re-stabilized at each pixel and should be accompanied by, or normalised with, the normal-state conductance map ([31], C-002: Ic proportional to G_N).

**Assessment.** Gap. The protocol is ambiguous and no normal-conductance map is given. The effect of the pixel-wise tip height on the O/Cu contrast is unknown, although the calculated LDOS (largest above Cu) suggests a G_N-driven artefact would reduce, not create, the observed O-site maxima in a constant-height map.

**Claims affected.** B-01, B-08, C-02.

**What would close it.** A statement of the protocol plus a simultaneous G_N map and g0/G_N^2.

## Topic 3: Atomic registry and scale calibration

**What the paper does.** Cu and O positions of the CuO2 plane are "assigned" and overlaid on topography of the BiO cleavage surface (Figs. 2a,b). The procedure is not described. Scale bars: 2 Å (Fig. 2), 2 nm (Fig. 1b). a = 3.83 Å in Fig. 4.

**What standard practice requires.** The registry of a surface layer with a buried plane should be argued (for example [46], C-003, states that the visible Bi atoms lie directly above Cu atoms) and the length scale calibrated against the known lattice constant.

**Assessment.** Gap. By my measurement of the rendered Fig. 2(a,b) the overlay's Cu-Cu spacing against the 2 Å bar is about 3.2 Å, the Fig. 2(c) distance axis gives about 3.6 Å, and Fig. 4 uses 3.83 Å (Q-8). If the topography bright spots are bond-centred and the overlay were offset by a half lattice vector, O and Cu assignments of the maxima would exchange (B-01).

**Claims affected.** B-01, B-03, C-05.

**What would close it.** A statement of the registry rule and a corrected, calibrated scale bar.

## Topic 4: Background, processing and uncertainty

**What the paper does.** Raw map and profiles of g0 (no baseline), spectral stacks offset vertically (Fig. 3c,e,f), no stated smoothing or binning, no error bars anywhere, lock-in modulation 200 uV stated for Fig. 1 only.

**What standard practice requires.** Stated processing steps, noise level, and an uncertainty or noise estimate for the contrast ratios and fits.

**Assessment.** Gap (minor). The raw character of the map is a strength (no hidden processing), and Fig. 2(c,d) profiles are shown in nS so the floor is visible. No uncertainty is quoted for any number, including the 3-5 fold contrast and the scaling exponent.

**Claims affected.** A-06, B-01, B-03, B-04.

**What would close it.** Noise level of the maps, exponent with confidence interval, and a measured background.

## Topic 5: Sampling, replication and controls

**What the paper does.** One crystal type, one Pb tip as far as stated, one cleave, a map of about 1.3 nm, two parallel line scans, eight spectra at "selected" sites. No statement of how many tips, crystals, areas or temperatures were used; no Tc or doping.

**What standard practice requires.** Reproduction with at least a second tip and area for an atomic-scale pattern, a control for the tip, and sample characterization (Tc, doping).

**Assessment.** Gap. Two-path and four-site data within one area test only internal periodicity. The comparison with the concurrent independent Bi2212 data of [46] (C-003) partly offsets this, but is a different data set.

**Claims affected.** B-02, B-05, B-06, B-07, C-05.

**What would close it.** Replicate maps and the sample characterization.

## Topic 6: Calculation and its comparison with the data

**What the paper does.** Eq. (1) with bilayer tight-binding and Wannier functions; Fig. 4 shows LDOS and |Ic|; the symmetry argument that explains the zero lines.

**What standard practice requires.** Stated inputs (the paper lists Δ0, Δt, T and tip height) and a like-for-like comparison with the measured observable, which for the phase-diffusive regime is proportional to Ic^2 and depends on the tip height set by the measured setpoint. A contrast calculation for another pairing symmetry shows that the pattern discriminates.

**Assessment.** Sound for the symmetry statements (C-03, C-04; verified against [38], C-001). Gap for the claim of reproducing the pattern (C-02): no overlay or metric, |Ic| not Ic^2, no contrast, missing inputs (C-01), and the key features are symmetry-guaranteed independently of the bilayer or Wannier details, as [38] says. Fig. 4 reproduces the prediction of [38] and the paper does not say so explicitly.

**Claims affected.** C-01, C-02, C-05.

**What would close it.** Overlay of calculated Ic^2 on the background-subtracted map and an s-wave contrast calculation.

## Topic 7: Availability and internal consistency

**What the paper does.** No data or code statement. Values mostly consistent: setpoints and R_J agree (A-03); the g0 axis units of Fig. 1(d) do not match Fig. 1(c) inset (A-05); the zero-bias value in Fig. 2(b) (12.5 nS at 85 nA) agrees with the nS reading of Fig. 1(d) (about 14 at 1/R_J^2 of about 8 uS^2).

**What standard practice requires.** Data availability statement and consistent units (cards C-AVAILABILITY and C-CONSISTENCY).

**Assessment.** Gap in availability; one cosmetic unit error; otherwise consistent.

**Claims affected.** A-05.

**What would close it.** A data statement and a corrected axis label.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability stated | departs | Topic 7 |
| P-2 | Analysis repeatable or code available | departs | C-01, C-02; Topic 6 |
| P-3 | Uncertainty on each quantity | departs | A-06; Topic 4 |
| P-4 | Uncertainty carried to derived values | departs | A-06, C-02; Topic 4 |
| P-5 | Calibration described | not enough detail to tell | B-01; Topic 3 |
| P-6 | Control where effect should be absent | departs (Cu sites and diagonals serve as internal low-signal comparison; no tip-quench control) | A-04, A-08, B-04; Topic 1 |
| P-7 | Alternatives tested by measurement | departs | A-08, B-08, C-05; Topics 1, 2 |
| P-8 | Processing steps described | not enough detail to tell | B-04; Topic 4 |
| P-9 | Raw and processed shown | complies (maps and profiles appear unprocessed) | B-01; Topic 4 |
| P-10 | Robustness to processing choices | not enough detail to tell | B-04; Topic 4 |
| P-11 | Evidence proportionate for exceptional claims | not applicable (no tier-3 claim) | all |
| P-12 | More than one independent line of evidence | complies in part (spectra and maps from one technique; theory; concurrent study [46] outside the paper) | A-08, C-05 |
| P-13 | Conclusions matched to results | complies in part (hedged wording used; "reveal how" outruns the data) | C-05, C-06 |
| P-14 | Values beyond established limits | complies (values fit the nS reading; the uS label does not) | A-05 |
| P-15 | Same quantity, same value | departs (Fig. 1d vs 1c units; scale bars) | A-05; Topic 3 |
| P-16 | Numbers recomputable | complies | A-03; 07_verification |
| P-17 | Figures show what text says | complies in part | B-01, B-03 |
| P-18 | Separate measurements show different data | complies (paths A, B, C, D and panels differ) | B-03, B-06 |
| P-19 | Number of independent samples stated | departs | B-02, B-05; Topic 5 |
| P-20 | Effect sizes with uncertainty | departs | A-06; Topic 4 |
| P-21 | Analysis choices disclosed | departs (sites "selected", paths chosen without rule) | B-02, B-05 |
| P-22 | Scatter fits the measurement | complies (visible scatter in Fig. 1d and 2c,d; not too smooth) | A-06 |
| P-23 | Josephson origin by known fingerprints | complies in part (scaling shown; environment and quench control absent) | A-07, A-08; Topic 1 |
| P-24 | Registry explained | departs | B-01; Topic 3 |
| P-25 | Like-for-like comparison and contrast calculation | departs | C-02, C-05; Topic 6 |
| P-26 | Mapping protocol and G_N dependence | departs | B-08; Topic 2 |

## Effect on verdicts

No verdict changed.
