# Phase 5: Methods deep-dive

## Topic 1: Film preparation and characterization

**What the paper does.** PLD growth of Nd0.8Sr0.2NiO3 on LSAT with a two-unit-cell SrTiO3 cap, with substrate temperature, oxygen pressure, fluence, spot size and cooling rate given; CaH2 reduction at 300 °C for 2 h (Sec. 4.1). XRD 2θ scans before and after reduction (Fig. 1c); rocking curves in Fig. S1 (not supplied). R(T) with Tonset = 12.1 K and zero resistance near 4 K (Fig. 1d); Bc2 against angle and temperature (Fig. 1e, f).

**What standard practice requires.** Growth conditions in full (given), a measured thickness, a measured composition, and evidence beyond a symmetric scan for the phase of a film (T-THIN-FILM-GROWTH items 1, 2, 4; T-XRD item 8). Where a mechanism is placed at an interface, a measurement of that interface [C-004 shows how this is done for nickelate superlattices].

**Assessment.** Sound for growth conditions and phase identification. Gap: thickness "about 10 nm" without method; composition nominal; no cross-sectional or depth-resolved data, although the proposed mechanism (C-02) is an interfacial oxygen asymmetry.

**Claims affected.** A-02, A-05, A-06, C-02.

**What would close it.** XRR or Laue-fringe thickness; STEM-EELS cross-section of the measured film.

## Topic 2: Harmonic transport measurement and its disclosure

**What the paper does.** Four-terminal AC measurement with a Keithley 6221 and SR860 lock-in, first and second harmonics (Sec. 4.2), with in-plane fields to ±9 T and rotations in two planes (Figs. 2, 3).

**What standard practice requires.** Excitation current and frequency, lock-in phase and output, time constant, symmetrization, and the I-dependence of V2ω for a claimed γBI term (T-TRANSPORT item 6; T-LOW-NOISE-ELECTRONICS items 5–7; ad hoc P-72 [C-004]). Field alignment for "in-plane" data (T-SAMPLE-ENVIRONMENT item 1).

**Assessment.** Gap. None of excitation current, frequency, phase, time constant or symmetrization is stated; Ixx enters γ directly (reviewer's back-calculation: about 70 μA rms, B-04). The I-scaling of V2ω is not shown. The field alignment for Fig. 2 is not described, which matters because Fig. 3c shows R2ω collapsing within a few degrees of the plane. The temperature of the Fig. 3 rotations is not stated.

**Claims affected.** B-02, B-04, B-10, C-06, C-07.

**What would close it.** A methods paragraph with these settings; R2ω against current and frequency; the alignment procedure and estimated misalignment.

## Topic 3: Thermal and thermoelectric alternatives

**What the paper does.** No measurement addresses heating, except the remark that the fall of VDC at high power "might correspond to the heating effect induced by the RF input" (p. 7).

**What standard practice requires.** For second-harmonic signals, separating thermoelectric voltages from current-induced ones [C-011]; for a superconducting film, recognizing that superconducting fluctuations generate a Nernst signal near and above Tc [C-012]; for a detector, showing whether the response is rectifying or thermal (T-PHOTODETECTORS item 3, by analogy; T-CRYOGENICS items 2 and 5).

**Assessment.** Gap, and the most important one in the paper. A Nernst voltage from a vertical temperature gradient with in-plane B ⊥ I is longitudinal, odd in B, can be sizeable near the superconducting transition, and has the in-plane angular dependence of I·(P×B). Joule heating in the film gives such a signal at 2ω; heat from the emitter (1–100 mW nearby) gives it at DC. Both the transport and the rectenna claims are therefore open to the same ordinary explanation, and their mutual agreement (D-03) does not discriminate.

**Claims affected.** B-04, B-10, D-06, F-02, F-03.

**What would close it.** Frequency and current dependence of R2ω; VDC with the emitter driven by DC current at matched dissipation; a thermometer on the chip near the film with RF on.

## Topic 4: Fitting and the γ analysis

**What the paper does.** Tinkham and 3D mass fits of Bc2(α); 2D GL fits of Bc2∥(T); γ = √2R2ω/(BRωIxx) and fits of γ ∝ (T−TBKT)^−3/2 and γ ∝ (1−R/RN)^2 at 1 T; phase-diagram boundaries "fitted using the 2D G-L formula".

**What standard practice requires.** Stated forms with sources, fixed and free parameters, fit ranges, residuals and uncertainties (T-MODEL-FITTING items 1, 4–7; CL-PHASE-TRANSITIONS item 5). For a ratio that diverges as the denominator vanishes, a check that the divergence is not set by an offset (C-PROCESSING item 3).

**Assessment.** Gap. No fitted parameter is reported anywhere (Bc⊥, Bc∥, ξGL, dSC, TBKT, RN). The low-temperature γ form is supported by theory [C-007], the high-temperature form has no source, and the same theory expects two features in γ(T) from vortices alone [C-007]. The phase-diagram point criteria are not given.

**Claims affected.** A-05, C-01, C-06, C-07, C-08.

**What would close it.** A table of fit parameters with uncertainties; fits at every field; the R2ω noise level at the lowest temperatures.

## Topic 5: RF setup, power calibration and detector figures of merit

**What the paper does.** A home-made nano-fabricated resistor near the film is driven by a signal generator; the DC voltage is read with a nanovoltmeter (Sec. 4.3). Attenuation of 15–20 dB is estimated from transmission between two emitters (Fig. S8, not supplied). The detection limit is taken as the power below which VDC departs from a linear fit (Fig. 5d). Responsivity is in Supplementary Note 7 (not supplied).

**What standard practice requires.** Power reaching the device from a calibrated measurement; noise measured at the operating point; NEP from responsivity and noise; bandwidth measured with the coupling separated; all figures of merit at one operating point (T-PHOTODETECTORS items 1, 4–8, by analogy).

**Assessment.** Gap. Emitter geometry and distance are not given; T and B for Fig. 5 are not given; no noise spectral density or NEP is reported; the "detection limit" is a linearity criterion, and the two stated thresholds (−20 dBm and 0.3 mW) disagree. The power reaching the film is not the transmission between two emitters. The frequency response is dominated by coupling structure (Fig. 5a), which the paper assigns to the emitter on the basis of a note not supplied.

**Claims affected.** E-01, E-03, E-05, E-06, E-07, E-08, F-03, F-04.

**What would close it.** Emitter description; VNA transfer to a calibrated pickup at the sample position; noise spectrum and NEP at 3.6 GHz; operating point for every panel.

## Topic 6: Processing and internal consistency

**What the paper does.** VDC data antisymmetrized in field (stated); the 14–40 GHz data multiplied by 20 (stated); R2ω processing not stated.

**What standard practice requires.** Every processing step stated and unprocessed data shown for headline results (C-PROCESSING items 1, 2); quantities consistent across panels (C-CONSISTENCY items 1, 3).

**Assessment.** Partly sound: the ×20 scaling is stated and the scaled peaks agree with the unscaled on/off steps in Fig. 5b; Fig. 3c and Fig. 3f agree at the shared orientation; Figs. 2b and 2d agree. Gaps: the symmetric part removed from VDC is never shown; the sign of VDC against B differs between Figs. 4b and 4c; the "sample resistance, around 350 Ω" (Fig. 4f) does not match Figs. 2b, 2d at 4 K, 9 T (about 75 Ω); detection thresholds disagree (E-05, E-06).

**Claims affected.** D-02, D-04, D-08, E-05, E-06.

**What would close it.** Raw ±B data; a corrected Fig. 4c; the two-terminal source resistance; a single stated detection criterion.

## Topic 7: Replication and availability

**What the paper does.** One film and one device throughout; no statement of how many were made; no data or code statement; supplementary material referred to but not available with the preprint.

**What standard practice requires.** Number of samples made and measured; independent replicates for headline claims; data availability (T-REPRODUCIBILITY items 1, 2, 5; C-AVAILABILITY).

**Assessment.** Gap. A materials-class claim (F-03) rests on one sample; ageing after reduction, which matters for nickelate films, is not mentioned.

**Claims affected.** F-03 and, in general, every claim.

**What would close it.** A second independently grown film showing R2ω and VDC; a data statement; posting the supplement.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 2, 4; C-08 |
| P-3 | Same value everywhere | departs | D-04, D-08, E-05, E-06; Topic 6 |
| P-4 | Derived numbers recompute | complies | E-07 (μW arithmetic), E-08 (slopes) |
| P-5 | Figures show text | departs | D-04; Topic 6 |
| P-6 | Separate panels, separate data | complies | B-06, E-01; Topic 6 |
| P-7 | Null comparisons shown | complies | B-02 (B = 0), B-09 (B ∥ I), D-07, E-04 (RF off) |
| P-8 | Protection against expectation | not enough detail to tell | Topic 5 (choice of frequencies) |
| P-9 | Alternatives tested | departs | B-04, D-06; Topic 3 |
| P-10 | Tier-3 evidence | not applicable | no tier-3 claims |
| P-11 | Independent lines of evidence | departs | B-04, D-06 (both rest on one symmetry argument) |
| P-12 | Conclusions match results | departs | D-10, F-03, F-04, F-05 |
| P-13 | Values beyond others | complies | F-01 |
| P-14 | Processing described | departs | B-02, D-02; Topic 6 |
| P-15 | Unprocessed data shown | departs | D-02; Topic 6 |
| P-16 | Robust to processing | departs | C-06 (ratio divergence) |
| P-17 | Sample number stated | departs | Topic 7 |
| P-18 | Effect sizes with uncertainty | departs | Topics 4, 5 |
| P-19 | Analysis choices disclosed | not enough detail to tell | Fig. 5 frequencies; Topic 5 |
| P-20 | Scatter fits measurement | complies | B-08 |
| P-21 | Uncertainties stated | departs | A-03, E-07 |
| P-22 | Uncertainty propagated | departs | E-07 |
| P-23 | Calibration described | departs | E-07; Topic 5 |
| P-24 | Zero resistance | complies | A-03 |
| P-25 | Tc criterion | complies | A-03; Fig. 1e caption |
| P-26 | Field response, criterion | complies | A-04, A-05 |
| P-27 | Claimed phase superconducts | complies | A-01 |
| P-28 | Terminals and contacts | not enough detail to tell | Topic 2; D-08 (two-terminal RF circuit) |
| P-29 | Uniform current | not enough detail to tell | B-04 |
| P-30 | Excitation and independence | departs | B-04; Topic 2 |
| P-31 | Growth conditions | complies | Topic 1 |
| P-32 | Thickness measured | departs | A-06; Topic 1 |
| P-33 | Composition measured | departs | Topic 1 |
| P-34 | Interface measured | departs | C-02; Topic 1 |
| P-35 | Signal from film | not enough detail to tell | Topic 1 (cap and substrate not tested) |
| P-36 | Peaks assigned | complies | A-01 |
| P-37 | Undetected phases | departs | A-01 (note) |
| P-38 | Beyond symmetric scan | not enough detail to tell | A-02 (Fig. S1 missing) |
| P-39 | Probe of BKT | departs | C-01 |
| P-40 | Transition or crossover | departs | C-07, C-08 |
| P-41 | Critical-form fits | departs | C-06 |
| P-42 | Transition width | not enough detail to tell | C-01 |
| P-43 | Background at reference | departs | E-05, D-02 |
| P-44 | Noise floor | departs | E-05, E-06; Fig. 5a band only |
| P-45 | Lock-in output and phase | departs | B-02 |
| P-46 | Time constants, sweep rates | departs | Topic 2 |
| P-47 | Harmonic not from heating | departs | B-04; Topic 3 |
| P-48 | rms or amplitude | complies | γ definition states rms |
| P-49 | Input loading, RF at voltmeter | not enough detail to tell | D-02 |
| P-50 | Model stated and justified | departs | A-05, C-06, D-09 |
| P-51 | Residuals | departs | A-04, C-06, D-09 |
| P-52 | Model comparison criterion | departs | A-04 (visual only; verdict unaffected) |
| P-53 | Fixed parameters | departs | C-06 |
| P-54 | Fit uncertainties | departs | Topic 4 |
| P-55 | Yield and sample count | departs | Topic 7 |
| P-56 | Independent replicates | departs | Topic 7 |
| P-57 | Ageing | departs | Topic 7 |
| P-58 | Comparison on equal terms | departs | F-01 (equipment-limited benchmarks), A-06 |
| P-59 | Sample at thermometer temperature | departs | D-06, D-08 |
| P-60 | RF heating checked | departs | D-06; Topic 3 |
| P-61 | Thermometry in field | not enough detail to tell | Topic 2 |
| P-62 | Settling time | not enough detail to tell | Topic 2 |
| P-63 | Field direction at sample | departs | B-02, B-07, B-11 |
| P-64 | Sweep direction and rate | not enough detail to tell | Topic 2 |
| P-65 | Power reaching device | departs | E-07 |
| P-66 | Rectifying or thermal | departs | D-06 |
| P-67 | Response against power | complies | Fig. 5c, d (shown); E-06 for the threshold |
| P-68 | Noise measured | departs | E-06 |
| P-69 | NEP | departs | E-06, F-03 |
| P-70 | Bandwidth and its limit | departs | E-01, E-02, E-03 |
| P-71 | One operating point | departs | B-05, D-07, D-08, E-01 |
| P-72 | V2ω ∝ I² | departs | B-04 |
| P-73 | Nernst excluded | departs | B-04, B-10, D-06 |
| P-74 | VDC compared with γ quantitatively | departs | D-06 |
| P-75 | Bandwidth comparison like for like | departs | F-01 |

## Effect on verdicts

No verdict changed. The Phase 3 verdicts already took account of these topics.
