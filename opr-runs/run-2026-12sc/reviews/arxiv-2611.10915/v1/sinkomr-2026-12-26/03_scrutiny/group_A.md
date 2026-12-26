# Group A: Device, linear response and mechanism

### A-01: single passive junction-free resonator

**Claim (verbatim).** "Here we demonstrate microwave nonreciprocity in a bias-free, passive platform, a single nonlinear superconducting resonator patterned in one film without Josephson junctions." (Abstract; Figs. 3b,c, 4)

**Internal evidence.** Fig. 4 shows forward and backward maps that differ only at high power; Fig. 3d shows reciprocity at low power (median difference 0.10 dB). The DC port was unbonded for these data (Methods). Single lithography and no junctions follow from the fabrication description.

**Literature.** Passive, bias-free nonlinear Fano nonreciprocity is established in photonics (silicon metasurfaces with a thermo-optic contribution [C-007]; on-chip Kerr resonators [C-008]); the superconducting junction-free microwave version is the new part.

**Alternatives.** Unequal line attenuation would also offset the two directions. The linear calibration and a separate branch measurement bound it at about 0.5 dB, against a 2.43 dB offset (Methods, Calibration), so it cannot produce the effect.

**Standard practice.** Low-power reciprocity is the right null (P-4) and is shown. One chip, one device (P-13).

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 3b,c; Methods, Device design and fabrication
- **Summary:** Both directions measured at equal source power differ strongly with no field, pump or bias applied; linear response is reciprocal.

### A-02: linear Fano profile and reciprocity

**Check.** Eq. (1) with the fitted tb, c and epsilon gives a minimum of -49.8 dB at 10.032 GHz and a maximum of -4.0 dB, matching. Absolute levels carry 0.7 dB systematic uncertainty (Methods).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d
- **Summary:** Fig. 3d shows both traces overlapping; positions agree with the fitted parameters.

### A-03: two-port model cannot fit

**Claim (verbatim).** "The measured depths are inconsistent with a single loss. The zero corresponds to ε ≈ 0.06, whereas the reflection dips require ε ≈ 0.26, and the best fit restricted to the two signal ports misses the zero by 12 dB" (Device and linear response, Fig. 3d,e)

**Internal evidence.** Fig. 3d inset shows the two-port miss. Independent of the reflection traces: the maximum (-3.9 dB) lies 3.1 dB below 4rho/(1+rho)^2, implying substantial loss, and with that loss a two-port zero would be near -35 dB, not -50 dB.

**Literature.** Coupled-mode constraints follow the standard theory cited as [25], not opened here [C-010].

**Alternatives.** Reflection traces are self-calibrated by the same fit (Methods), and finite circulator isolation can distort reflection dips [C-001]. That could change the 0.26 figure but not the transmission-only argument above.

**Standard practice.** No independent cryogenic reflection calibration (P-7); optional for this claim.

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; Methods, Coupled-mode model
- **Summary:** The transmission maximum sits 3 dB below the lossless bound while the zero is -50 dB, which a two-port single-loss model cannot reconcile.

### A-04: third channel fits all traces

**Claim (verbatim).** "With this channel the model reproduces the magnitude and phase of all four traces with a 6.4 times smaller residual (Fig. 3d,e) and predicts each reflection trace withheld from the fit" (Device and linear response, Fig. 3d,e)

**Internal evidence.** Fig. 3d,e shows a close fit. Withheld-trace test: port 2 within 0.1 dB, port 1 within 5 dB (Methods). Residual ratio and phase fit are not plotted. Path factors (delay times cubic complex polynomial per port pair) are solved for every parameter set, so calibration and device model are not independent.

**Literature.** Circulator leakage adds a coherent background that biases extracted losses in reflection [C-001]; the path model has no additive leakage term.

**Alternatives.** Additive leakage in the measurement chain; not tested. A general non-unitary background would also serve, which the paper words as an effective channel.

**Standard practice.** Independent reflection calibration (short-open-load or switched standards) would be expected for a quantitative third-channel claim (P-7).

**Strongest reading.** An effective extra reciprocal loss channel describes the self-calibrated data much better than a two-port model.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Coupled-mode model; Methods, Calibration; C-001
- **Would settle it:** Refit with path factors fixed by an independent cryogenic calibration, or with an additive leakage term, and report the change in γp, ρ and ε.
- **Summary:** The three-channel model fits far better, but calibration is co-fitted with it, and the withheld port-1 dip is predicted only to within 5 dB.

### A-05: channel makes the zero deeper

**Check.** With Z = -0.941 + 3.25i: epsilon = 1 + Re Z = 0.059, ceiling 45.8 dB; (γp+γi)/γ = 0.31 gives 31.5 dB. Both match the text. This is a property of the fitted model (A-04).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), (2); Fig. 2e
- **Summary:** Recomputed from the fitted Z: depth 0.059 and ceiling 45.8 dB; incoherent loss would give 0.31 and about 31.5 dB.

### A-06: layout model origin of the channel

**Claim (verbatim).** "A layout model points to a likely origin, conversion of the coplanar wave into an undetected slot-line mode at the one-sided bridge." (Device and linear response; Methods, Layout model)

**Internal evidence.** Methods: conversion -10.3 dB, falling to -22 dB with a second bridge; wire bonds reflect 80-90 % of the slot-line amplitude; γp and its port split are not reproduced.

**Literature.** Slot-line excitation at asymmetric coplanar discontinuities is textbook practice; no source was opened for it.

**Alternatives.** DC line, feed-line bends, package modes, or measurement-chain leakage; the paper says other origins cannot be ruled out.

**Standard practice.** A second-bridge or air-bridged control chip would test it (P-4); not made.

**Strongest reading.** The bridge is one candidate source of mode conversion. The paper itself words it as likely and offers a test.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods, Layout model of the parasitic channel
- **Would settle it:** Fabricate the two-bridge variant and compare ε with γi/γ.
- **Summary:** The model shows the bridge can launch a slot-line wave but does not reproduce the fitted leakage rate or its split between ports.

### A-07: coupling asymmetry from geometry

**Claim (verbatim).** "A layout model predicts ρ ≈ 2.2 for this shift and ρ ≈ 1.1 for a meander centred on the bridge" (Device and linear response)

**Internal evidence.** Only the two numbers are given. The fitted ρ = 2.41 is consistent with 2.2.

**Literature.** None cited.

**Alternatives.** Not assessable.

**Standard practice.** The layout model and its inputs would be needed (P-14).

**Strongest reading.** The measured asymmetry is of the size the authors say the geometry gives.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Device and linear response (Supplementary Information not supplied)
- **Would settle it:** Supply the Supplementary Information and layout code.
- **Summary:** The layout-model values rest on supplementary material and software not available with the preprint.

### A-08: direction-dependent storage mechanism

**Claim (verbatim).** "Unequal coupling with the two feeding ports makes its nonlinear resonance shift direction-dependent, and its sharp Fano lineshape converts this asymmetric response into a large transmission contrast when excited from opposite directions." (Abstract; Figs. 2, 4)

**Internal evidence.** Fig. 4: every nonlinear feature appears at lower power forward. The maps collapse with a 2.43 dB shift (A-09). Fig. 3e gives unequal coupling.

**Literature.** The mechanism is the established one for passive Fano isolators [C-007, C-008].

**Alternatives.** Line-attenuation asymmetry is bounded at about 0.5 dB. Heating from total incident power would be nearly port-independent and cannot give the offset.

**Standard practice.** Collapse and mode-orientation control (C-group, D-01) are good tests (P-4).

**Strongest reading.** The claim as written. The shift is partly delayed (C-05), so "Kerr" is effective.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; Fig. 5c; Directional transmission
- **Summary:** Forward features appear at lower power and the maps collapse under a power shift, as expected for an energy-driven shift with unequal port coupling.

### A-09: power-rescaling collapse

**Claim (verbatim).** "Shifting the backward maps along the power axis indeed makes them fall onto the forward maps, including the bistable jumps. The best shift, 2.43 dB, reduces the mean difference between the maps by a factor of 7.2." (Directional transmission)

**Internal evidence.** Backward switching edges in Fig. 4b,e sit about 2 dB above forward ones. The offset is 1.4 dB below 10 log10 ρ = 3.8 dB, which the paper states. The reflection-dip Kerr slopes (-1.01 and -1.40 Hz per photon) differ by the same ratio, 1.4 dB, suggesting that the relative drive (ρ or calibration) is off by that amount.

**Literature.** None needed.

**Alternatives.** Any port-dependent drive scale, including line attenuation, gives a collapse; the collapse tests that the nonlinearity depends on a scaled power, not where the scale comes from.

**Standard practice.** Residual maps after the shift would show the quality of collapse (P-1); not in the main text.

**Strongest reading.** The two directions are related by an effective drive ratio of 2.43 dB.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Directional transmission; Methods, Calibration; Fig. 4
- **Summary:** Fig. 4 is consistent with a fixed power offset; the factor 7.2 cannot be checked without the supplement.

### A-10: backward wave barely shifts the resonance

**Claim (verbatim).** "With the drive placed just below the Fano zero, a backward wave stores little energy, barely shifts the resonance and remains on the zero." (Operating principle; Figs. 1c, 2c captions)

**Internal evidence.** Contrast maximum: 10.0254 GHz (Directional transmission), i.e. ω-ω0 = -4.5γ (Fig. 2 caption). Low-power zero: 10.032 GHz, y = -c = -3.25. For the backward wave to sit on the zero there, its own Kerr shift must be 4.5γ - 3.25γ = 1.25γ = 6.7 MHz, more than half the 10.7 MHz full linewidth. Fig. 2d confirms it: at low power backward transmission is about -26 dB, and reaches the zero only just below the backward threshold. The Performance section also reports the backward minimum deepening near 0 dBm, where the backward wave sits.

**Literature.** None needed.

**Alternatives.** The sentence could describe a drive at the linear zero (Fig. 1b,c uses about -3.3γ); that is not where the 53 dB is measured.

**Standard practice.** Not applicable.

**Authors' reply considered.** 1.25γ is small beside the forward shift of about 4.8γ, so "barely" may be meant relatively. It is still 0.63 of the full linewidth and moves the backward wave from about -26 dB to the zero, so it is what keeps the wave on the zero.

**Strongest reading.** The backward wave shifts the resonance less than the forward wave, and at the best point its shift is what places the zero on the drive.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption and Fig. 2d; Fig. 4; Directional transmission; Performance
- **Would settle it:** State the backward shift at the operating point, or restrict the description to a drive at the linear zero.
- **Summary:** At the measured contrast maximum the drive is 1.23 half-linewidths below the linear zero, so the backward wave must itself shift the resonance by about 6.6 MHz.

## Group A summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-08, A-09
- Registry changes made in this phase: none
