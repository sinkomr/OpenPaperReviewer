# Phase 5: Methods deep-dive

The PDF has no Methods section (Fig. 1 caption refers to one) and no supplementary material, so instrument settings, fabrication and analysis details are largely unstated. Each topic says what can be assessed from the PDF.

## Topic 1: Which samples carry which evidence

**What the paper does.** Raman on Sample M1 (Fig. 1a–c), STM on graphene-capped Sample M2 (Fig. 1d–l), transport on Devices 1 and 2 (Fig. 2), a further device (S7), a Hall bar (S9) and a bilayer (S6), tunneling on Device 3 (Fig. 3g–i). The crystal axis of the transport devices is "assigned … using polarization-resolved Raman measurements (Fig. 1b)", which is Sample M1. Layer number for M2 comes from a 770 pm step (Fig. 1d); for the transport devices it is not stated (the monolayer "is invisible due to its low contrast", Fig. 2a caption).

**What standard practice requires.** Characterization that supports the claim taken on the samples that show the effect (P-67); layer number confirmed per device (P-35).

**Assessment.** Gap. The three pillars — CDW, crystal axis and anisotropic transport — are measured on different samples, and the link between them in the transport devices is assumed. This is the single methodological gap that most affects the headline interpretation.

**Claims affected.** A-07, A-08, B-02, B-11, F-01, F-04.

**What would close it.** Polarized and temperature-dependent Raman (PA, PZ) on Devices 1 and 2 through their encapsulation, with the contact directions registered; layer-number confirmation (Raman or contrast through hBN) for each device.

## Topic 2: STM imaging and Fourier processing

**What the paper does.** Topography at 78 K and 31 K (Fig. 1e–f), FFTs (1g–h), inverse-FFT filtered images (1i–j), line profile (1k) and I5b/IG at four temperatures (1l), normalized by the graphene peak (S4). Setpoints are "in Methods" (absent).

**What standard practice requires.** Features visible before filtering, several fields of view and tips, setpoints stated (P-40, P-42, P-45, P-70, P-71); a modulation distinguished from moiré and artefacts (P-58).

**Assessment.** Sound in part. The stripes are faintly visible in the raw 31 K topography and the 5b peaks are sharp and paired; the temperature dependence argues against a graphene moiré. Gaps: single sample, single field of view per temperature, no data between 52 and 78 K, scan streaks in the 78 K image, setpoints absent.

**Claims affected.** A-05 (Supported, Medium), A-06, A-07.

**What would close it.** Large-area images at several temperatures between 50 and 90 K with the same tip, setpoint series, and the bilayer control (S5).

## Topic 3: Directional transport with radial contacts

**What the paper does.** Eight radial graphite contacts at 45°; "R" in a given direction is a four-terminal resistance with source/drain and voltage probes as sketched in the insets (Fig. 2a, 2d). Excitation current, contact resistances, and the contact assignment per angle are not given. R90/R0 is reported as a resistance ratio.

**What standard practice requires.** Contacts and configuration per data set, contact ohmicity, excitation level, conversion to resistivity, and independence from contact configuration (P-28–P-31). For direction-dependent superconducting transport, [C-006] used both van der Pauw and Hall-bar configurations, small currents (two orders of magnitude below Ic), and noted that a resistance peak just above Tc in van der Pauw geometry "is likely to reflect the extrinsic geometric effect of the VDP method" (P-76).

**Assessment.** Gap. (i) Two of four 180°-related pairs in Device 2 differ by ×5 and ×120 at 2 K (B-08), which is not explained; whether rotated configurations are reciprocal cannot be judged without the contact list. (ii) The weak a-axis peak at ~10 K just above the drop in Device 1 (Fig. 2a) resembles the geometric artefact described in [C-006]; this affects only a minor feature. (iii) The b-axis rise begins near 65 K, far above Tc, so it is not that artefact. (iv) The Hall-bar device (S9) that could confirm the anisotropy in a standard geometry is not in the PDF. The qualitative dichotomy (insulating vs superconducting) is robust to these points; magnitudes and symmetry statements are not.

**Claims affected.** B-07, B-08, B-11, F-06.

**What would close it.** A table of contacts per angle; R(T) at two excitation currents; Hall-bar devices along a and b; resistivities extracted with a stated anisotropic model.

## Topic 4: BKT analysis

**What the paper does.** Fits V ∝ I^α to I–V curves (dashed lines, Fig. 3a, 3d) and reads α(T) (insets); compares with R(T) (Fig. 3f). Fitting ranges and α uncertainties are not stated.

**What standard practice requires.** α = 3 as the critical-scaling criterion [C-007], cross-checked with a Halperin–Nelson fit of R(T), and attention to inhomogeneity and finite-size tails below TBKT [C-010] (P-72–P-75).

**Assessment.** Sound for the hole-doped state: α crosses 3 at ~3.6 K and R reaches ~0 at ~3.3 K (C-06). Gap for the pristine state: α crosses 3 at ~2.3–2.5 K and saturates at ~3.4, with ~4% residual resistance (C-02). By the paper's own criterion this is a weak BKT-like crossing broadened by inhomogeneity as much as an absence of BKT; the distinction the paper draws is quantitative, not qualitative, and data stop at ~1.6 K.

**Claims affected.** C-02, C-04, C-05, C-06.

**What would close it.** Data below 1.6 K; Halperin–Nelson fits for each doping; α with fitting windows and uncertainties.

## Topic 5: Gating

**What the paper does.** Dual-gate maps (Fig. 2b–c) with n and D axes indicated; carrier density up to about ±1.6×10¹³ cm⁻² (Fig. 3e). Device 3 has only a back gate. Capacitances, hBN thicknesses, leakage and hysteresis are not given.

**What standard practice requires.** Density calibration and leakage/hysteresis checks (P-32–P-34).

**Assessment.** Not enough detail to tell for calibration; the qualitative effect (suppression of the b-axis resistance on both sides of neutrality) is plain in the maps. The missing density range of Device 3 limits the transport–tunneling comparison (D-03).

**Claims affected.** B-05, D-03, D-04.

**What would close it.** Gate capacitances and hBN thicknesses for all devices; Hall density calibration; gate leakage.

## Topic 6: Planar tunneling spectroscopy

**What the paper does.** dI/dV of a MoTe2/hBN/graphite junction at 1.6–9 K and versus back gate (Fig. 3g–i); gap estimated in Supplementary Note 2 (absent).

**What standard practice requires.** Gap extraction method with uncertainty (P-44); following a gap attributed to an ordered phase through its ordering temperature (P-43).

**Assessment.** Sound for the superconducting gap (clear coherence peaks, consistent with earlier work [C-002], [C-003]); gap for the ±50 mV feature, which is shown only up to 9 K.

**Claims affected.** D-01, D-02.

**What would close it.** Spectra to above 100 K; Note 2 fitting with uncertainty.

## Topic 7: DFT and mean-field model

**What the paper does.** DFT band structure and Fermi surface (Fig. 4a); folding by experimental QCDW (4b–c); mean-field superfluid stiffness with intrapocket singlet pairing (4d; details in Note 3, absent). Functional, SOC and convergence are not given.

**What standard practice requires.** Stated functional and settings; a calculation that could have disagreed with the interpretation (P-60–P-64).

**Assessment.** Gap in disclosure; and the model is used to illustrate rather than test: QCDW and the CDW gap are inputs. To the paper's credit, the Discussion states plainly that the model predicts 2D coherence in the undoped state, contrary to the experiment, and its stiffness anisotropy (≤ ~5.7) is far smaller than the transport anisotropy. Nesting as the mechanism is not supported by a susceptibility or energy calculation [C-011].

**Claims affected.** E-02, E-03, E-06, F-09.

**What would close it.** Settings disclosed; χ(q) and electron–phonon calculations; the model's prediction for transport compared quantitatively.

## Topic 8: Replication, uncertainty and availability

**What the paper does.** Two transport devices in the main text plus three referenced in missing figures; one Raman and one STM sample; one tunneling device. Uncertainties only in Fig. 1l. No data or code statement. Sample history (air exposure, time to measurement) not stated, although 1T′-MoTe2 monolayers are known to degrade [C-002].

**What standard practice requires.** Numbers made/measured/showing the effect; uncertainties; availability (P-1, P-2, P-17–P-23, P-37, P-65–P-68).

**Assessment.** Gap. The key qualitative observations are reproduced in two devices, which is good; how typical they are is not stated, and no quantity carries an uncertainty except I5b/IG.

**Claims affected.** A-03, B-07, B-09, B-11, D-02.

**What would close it.** Device yield table; uncertainties for TCDW, Tc, Δ, R90/R0; data and analysis code deposited.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 8 |
| P-2 | Analysis/code availability | departs | Topic 8; B-10, E-04 |
| P-3 | Same value everywhere | complies | TCDW ~80 K, Tc ~7 K, 5b consistent across text and figures |
| P-4 | Derived numbers recomputable | complies | B-07 (ratio ≈225), A-05, D-02 |
| P-5 | Figures show what text says | departs | B-08 (two-fold symmetry) |
| P-6 | Separate panels show different data | complies | Fig. 2a vs 3f differ in scale and doping as expected; Fig. 2d vs 2e consistent |
| P-7 | Control where effect absent | not enough detail to tell | T > TCDW shown (Fig. 1e, 2a); bilayer in S5/S6 missing; B-04 |
| P-8 | Protection against expectation | not enough detail to tell | Topic 8 |
| P-9 | Alternatives tested | departs | B-02, B-11, C-04, C-05, D-01 |
| P-10 | Tier-3 evidence strength | departs | C-05, F-01, F-04, F-09 |
| P-11 | Independent lines of evidence | complies | CDW: Raman + STM (A-07); anisotropy: transport only |
| P-12 | Conclusions match results | departs | F-02 (tunneling), F-09 ("establish") |
| P-13 | Values beyond limits | complies | Tc, gap within range of [C-002], [C-003] |
| P-14 | Processing steps described | departs | Topic 2 |
| P-15 | Unprocessed data shown | complies | Fig. 1e–f raw topographies |
| P-16 | Robust to processing | not enough detail to tell | Topic 2 |
| P-17 | Sample size stated | departs | Topic 8 |
| P-18 | Effect sizes with uncertainty | departs | B-07 |
| P-19 | Representative-data choices disclosed | not enough detail to tell | Topic 8 |
| P-20 | Scatter fits measurement | complies | Fig. 1l error bars plausible |
| P-21 | Uncertainties stated | departs | A-03, D-02 |
| P-22 | Uncertainty propagated | not enough detail to tell | Fig. 1l |
| P-23 | Calibration described | departs | Methods absent |
| P-24 | Zero resistance with resolution | departs | C-06 (no noise floor stated); C-02 residual ~4% |
| P-25 | Tc criterion | departs | "onset" only; Topic 4 |
| P-26 | Field/current response | complies | C-03 |
| P-27 | Phase carrying superconductivity | complies | graphite contacts not superconducting; monolayer-only Tc enhancement consistent with [C-001], [C-002] |
| P-28 | Contact configuration stated | departs | Topic 3; B-08 |
| P-29 | Resistance to resistivity | departs | Topic 3; F-06 |
| P-30 | Uniform current, configuration independence | departs | B-08 |
| P-31 | Excitation level | departs | Topic 3 |
| P-32 | Gate hysteresis | not enough detail to tell | Topic 5 |
| P-33 | Gate leakage | not enough detail to tell | Topic 5 |
| P-34 | Carrier density calibration | not enough detail to tell | Topic 5; D-03 |
| P-35 | Layer number per device | departs | Topic 1 |
| P-36 | Bubbles, folds located | departs | Topic 1; B-11 |
| P-37 | Processing history, air exposure | departs | Topic 8 |
| P-38 | Dielectric environment | complies | stated (hBN/graphene for STM; hBN for transport); A-04 notes cap effect |
| P-39 | STM signal stated | not enough detail to tell | Topic 2 (Methods absent) |
| P-40 | Tip independence | departs | Topic 2 |
| P-41 | Capped surface represents layer | not enough detail to tell | A-04 (S3 missing) |
| P-42 | Setpoint effects | departs | Topic 2 |
| P-43 | Temperature/energy resolution | complies | superconducting gap resolved at 1.6 K; D-01 range limited |
| P-44 | Gap extraction | not enough detail to tell | D-02 (Note 2 missing) |
| P-45 | Scanner calibration, processing | departs | Topic 2 |
| P-46 | Laser power/heating | not enough detail to tell | A-01 |
| P-47 | Raman calibration | not enough detail to tell | A-01 |
| P-48 | Mode assignment | not enough detail to tell | A-02 (S1, S2 missing) |
| P-49 | Polarization geometry | complies | Fig. 1b angular map shown (on M1) |
| P-50 | One cause for mode change | not enough detail to tell | A-02 |
| P-51 | Order parameter at transition | complies | I5b/IG (Fig. 1l), PA amplitude mode (S2) |
| P-52 | Transition or crossover | departs | A-06 (no points 52–78 K) |
| P-53 | Ordered fraction | not enough detail to tell | Topic 2 |
| P-54 | Transition width | not enough detail to tell | C-02, Topic 4 |
| P-55 | Static, long-range CDW | complies | Fig. 1h sharp peaks; single field |
| P-56 | Order in main phase | not enough detail to tell | Topic 1 |
| P-57 | Disorder quantified | departs | E-07 (Note 4 missing) |
| P-58 | CDW vs moiré/defects | complies | A-05 (absent at 78 K) |
| P-59 | Spontaneous anisotropy | departs | B-02, B-11 (CDW not on devices) |
| P-60 | DFT functional | departs | Topic 7 |
| P-61 | Convergence | departs | Topic 7 |
| P-62 | Structural model matches sample | not enough detail to tell | Topic 7 |
| P-63 | Spin–orbit coupling | not enough detail to tell | Topic 7 |
| P-64 | Calculation could disagree | departs | E-02, E-03 (QCDW input); discrepancy acknowledged (E-06) |
| P-65 | Device yield | departs | Topic 8 |
| P-66 | Independent preparations | not enough detail to tell | Topic 8 |
| P-67 | Characterization on effect-showing samples | departs | Topic 1 |
| P-68 | Ageing | not enough detail to tell | Topic 8 |
| P-69 | Scan drift, distortion | not enough detail to tell | Topic 2 |
| P-70 | Fourier masking artefacts | complies | stripes visible in raw Fig. 1f |
| P-71 | Fields of view | departs | Topic 2 |
| P-72 | α model and range | not enough detail to tell | Topic 4 |
| P-73 | Fit quality | complies | dashed fits overlay data in Fig. 3a, 3d |
| P-74 | α uncertainties | departs | Topic 4 |
| P-75 | BKT beyond α = 3 | departs | Topic 4; C-02 |
| P-76 | Anisotropy in two configurations, low current | departs | Topic 3 (Hall bar in S9, missing) |
| P-77 | Quasi-1D vs inhomogeneous 2D | departs | C-05 |

## Effect on verdicts

No verdict changed in Phase 5. The methods findings were already applied in the Phase 3 blocks (B-08, C-04, C-05). (C-02 was later re-judged in Phase 7; see 07_verification.md.)
