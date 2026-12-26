# Group B: Sensing with directly coupled qubits

### B-01: Transparency at high power

**Check.** Fig. 2(c) rises from about 0.06 to 0.97.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Seen directly in Fig. 2(a,c).

### B-02: Extinction on resonance

**Check.** Lowest points of Figs. 2(b,c) are about 0.06. The quoted rates give a minimum of (1-0.765)^2 = 0.055. Consistent; no uncertainty is quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Agrees with the plotted minimum.

### B-03: LP2 rates

**Claim (verbatim).** "we obtain the characteristic rates of the LP2 qubit: Γ1 = (2.08 ± 0.04) MHz, Γ2 = (1.36 ± 0.03) MHz, and Γφ = (0.32 ± 0.03) MHz." (p. 5)

**Internal evidence.** The values are angular rates in 10^6 s^-1 (the Fig. 2(c) fit curve is reproduced to rms 0.002 with them and A_L = 74.45 dB), although labelled MHz. The half width at half depth of |t|^2 at low power equals Γ2 (angular). The fit curve drawn in Fig. 2(b), read from vector coordinates, has FWHM 0.574 MHz and is matched by Γ2 = 1.80e6 s^-1; Γ2 = 1.36e6 gives 0.43 MHz and a peak curve deviation of 0.14 in |t|^2. A fit to the data points of Fig. 2(b) gives Γ2 = 1.82 ± 0.06e6. The Fig. 2(a) map near the lowest power gives Γ2 = 1.4-1.5e6, closer to the text, but the colour scale clips values above 1.

**Literature.** Not applicable.

**Alternatives.** Power broadening by the factor needed (1.3) would require Ω^2/(Γ1Γ2) = 0.7 and lift the dip minimum to about 0.3; the observed minimum is about 0.06. Frequency drift could broaden a trace; the paper reports drifts (SM A) but the rates would then not describe the trace either.

**Standard practice.** Fit curve and quoted parameters come from the same fit (P-14).

**Strongest reading.** The ratio Γ1/(2Γ2) near 0.77-0.80 is supported; the absolute rates are uncertain by about 30 %, not 2-3 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b) vector curve, p. 5
- **Would settle it:** Release the Fig. 2(b) trace and the fit script; state whether rates are Γ or Γ/2π.
- **Summary:** Drawn fit and linewidth imply Γ2 about 30 % above the quoted value.

### B-04: Supplementary fit curves and rates

**Claim (verbatim).** "The orange lines denote fits to the experimental data using Eq. B36." (SM Figs. B3 and B4 captions, pp. S9-S10; rates on pp. S7-S8)

**Internal evidence.** At 6 GHz the drawn curves of Figs. B3c and B3d have FWHM 0.59 MHz (Γ2 = 1.84e6 s^-1) against quoted 1.14 and 1.26e6, and fits to the 201 data points give 1.64 and 1.87e6 (±0.1): 1.4-1.5 times the quoted values. The three curves of Figs. B4d-f have the same shape and the same width on the page, on panels of equal width, although the quoted Γ2 are 1.18, 1.48 and 1.83e6. On the printed axis labels (spans 6, 5 and 5 MHz; rounded labels, so the last two scales are less certain) the drawn widths imply 1.84, 1.54 and 1.54e6 and the data give 1.84, 1.98 and 2.56e6, 1.3-1.6 times the quoted values. All five drawn curves reach the same minimum (|t|^2 about 0.045), whereas the quoted rates give minima from 0.011 to 0.081.

**Literature.** Not applicable.

**Alternatives.** Power broadening is excluded by the dip depth (see B-03). Fit curves of one depth for qubits with different quoted rates are not explained by any physical effect. An error in the B4 axis labels could change the B4 widths, not those of B3 (labels span exactly 6 MHz) or the curve depths.

**Standard practice.** Each panel shows the fit of its own data (P-15).

**Strongest reading.** The data widths rise in the same order as the quoted rates, so the qubit-to-qubit trend is consistent; the absolute values and the drawn curves are not.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SM Figs. B3(c,d), B4(d-f), pp. S9-S10
- **Would settle it:** Replot each panel with the fit that produced the quoted rates and report those fits.
- **Summary:** Drawn curves do not reflect the quoted rates, and data widths exceed them by 1.3-1.6.

### B-05: Fig. 2(c) axes

**Claim (verbatim).** "The result of the fit, with AL being the only fitting parameter, is shown in Fig. 2(c) with the top and bottom x-axes denoting PRT and Pfeed , respectively." (p. 5, Fig. 2(c))

**Internal evidence.** P_feed = P_RT - A_L requires equal dB spacing. Vector tick positions give 4.16 pt/dB (bottom) and 4.54 pt/dB (top). The offset between the axes runs from 76.3 dB at the left data points to 73.5 dB at the right, against the quoted 74.4 dB. The bottom axis is the consistent one (points 1.00 dB apart, offset at P_RT = -84 dBm is 74.45 dB).

**Literature.** Not applicable.

**Alternatives.** None: the two axes are linked by a constant.

**Standard practice.** Twin axes derived from one another.

**Strongest reading.** The bottom axis and the quoted A_L are mutually consistent; the top axis is mis-scaled.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** Set the top-axis limits to the bottom limits plus A_L.
- **Summary:** Top axis is mis-scaled by up to about 2 dB.

### B-06: LP attenuation at 6 GHz

**Claim (verbatim).** "we obtain best estimates and uncertainties for the directly coupled transmons of (74.7 ± 0.2) dB" (Abstract; p. 11; Table 1)

**Internal evidence.** Table 1 gives 74.8, 74.4, 74.8 dB; the recipe on pp. 10-11 gives 74.67 ± 0.18 dB (reproduced). My refit of Fig. 2(c) gives 74.28 ± 0.10 dB for LP2 (quoted 74.4 ± 0.2), with S-shaped residuals up to 0.04 in |t|^2. The ±0.2 dB holds fit noise and the three-qubit scatter only. It omits the radiative fraction (A-04; up to -1.5 dB at the formal bound, probably under 0.1 dB given the HP3 T1 of SM C.5), the linewidth discrepancy (B-03, B-04: if Γ2 is 1.3-1.5 times larger at fixed Γ1D/2Γ2, as the 6 GHz data suggest, A_L falls by 1.1-1.8 dB), and the room-temperature power calibration (A-03). The paper says on p. 11 that systematic contributions are not included, but the abstract and conclusions compare and validate with the quoted figure.

**Literature.** [18] (C-003) reports ±0.2 dB agreement among four flux qubits, which tests consistency, not a common-mode bias.

**Alternatives.** Common-mode effects (rates, Γnr, reference power, standing waves; Fig. B3(c) shows an asymmetric baseline) move all three qubits together and so are invisible in their scatter.

**Standard practice.** Independent cryogenic power reference, and a combined uncertainty with model terms (P-3, P-5).

**Strongest reading.** Three LP qubits agree within 0.4 dB at 6 GHz: the relative consistency is established. The absolute A_L is about 73-75 dB with model terms of order 1-2 dB.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 2(c), SM Figs. B3, B4; C-003
- **Would settle it:** Resolve the linewidth discrepancy and compare with a calibrated cryogenic noise source or power detector at the same plane.
- **Summary:** Consistent among qubits; ±0.2 dB is not an absolute uncertainty.

### B-07: LP qubits agree

**Check.** At 6 GHz 74.8, 74.4, 74.8 (chi^2 = 3.3 on 2 dof, p = 0.19); at sweet spots 75.4, 75.9, 75.9 (p = 0.06). [18] (C-003) reports ±0.2 dB agreement; [21] (C-006) supports the calibration method, not an agreement among qubits.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Qubits agree within 0.5 dB.

### B-08: LP power range

**Check.** Fig. 2(c) spans -158 to -125 dBm on the bottom axis; the steep part of the curve lies within -155 to -135 dBm. The range is given to 5 dB, which absorbs the 1-2 dB model terms of B-06. Sensitivity near the ends is low but not quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Range matches the plotted response at the stated rounding.

### B-09: Tunability

**Check.** Demonstrated at 6.0 GHz and near 6.8-6.9 GHz; stated as "in principle".

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Hedged and demonstrated at two frequencies.

### B-10: Frequency dependence of line loss

**Claim (verbatim).** "The extracted attenuation increases by approximately 1.0 dB upon increase of the frequency from 6.0 GHz to approximately 6.85 GHz." (pp. 9-11)

**Internal evidence.** 75.74 - 74.67 = 1.07 dB (reproduced). A sqrt(f) conductor-loss scaling of the 14.7 dB beyond the 60 dB attenuators predicts +1.0 dB, so the size is plausible. The two sets use different rates, and the possible Γnr bias differs between them (1.0-1.5 dB at 6 GHz, 0.5-1.0 dB at the sweet spots).

**Literature.** None needed.

**Alternatives.** Part of the difference could be a change of model bias between flux points.

**Standard practice.** Uncertainty of a difference with correlated terms.

**Strongest reading.** The extracted values differ by 1.1 dB, in the expected direction.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1
- **Would settle it:** Sweep one qubit across frequency and check smoothness of A_L.
- **Summary:** Plausible size; model bias of similar order not excluded.

## Group B summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-06
- Registry changes made in this phase: none
