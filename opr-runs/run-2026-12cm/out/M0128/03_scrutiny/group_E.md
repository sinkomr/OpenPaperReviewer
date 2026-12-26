# Scrutiny, group E: Hole filling and valence-band splitting

### E-01: Two MCD features assigned to the two valence-band fillings

**Claim (verbatim).** "It reveals two distinct features, highlighted by the red and blue dashed lines, which we associate with the successive onset of hole occupation in upper and lower valley-resolved WSe2 valence bands, respectively." (Results, p. 6; Fig. 5a,b)

**Internal evidence.** Fig. 5a: the dashed lines follow faint edges and ridges of a Gaussian-smoothed derivative map; the strongest ridge at positive D continues where no line is drawn. No extraction rule, filter width or uncertainty is given. Independent support: Fig. 5b (one D, -0.3 V/nm, thresholds 0.27 V apart); in Fig. S6a the derivative of E0 follows the red line, clearly for D at or below about 0.1 V/nm and weakly above; in Fig. S6b the fall of the X0 amplitude approximately follows the blue line, including its turn near D = 0.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** The second feature could be trion or exciton-polaron amplitude evolution within one valley rather than the second band.

**Standard practice.** An extraction algorithm with uncertainties and the sensitivity to the smoothing width (P-12, P-14); helicity-resolved trion intensity would test the valley assignment. (P-12, P-14, P-21)

**Strongest reading.** As written: an association of two doping-related features with the two valley bands, supported by two further fit quantities (Fig. S6). The unstated criterion affects where the lines sit (E-02), not whether two features exist.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a; paper: Fig. 5b; paper: Fig. S6; paper: Sec. S7, S8
- **Summary:** Two doping-related features also appear in the exciton energy and amplitude (Fig. S6); the valley assignment is offered as an association. The line-extraction criterion is not stated.

### E-02: Threshold separation increases at positive D

**Claim (verbatim).** "At positive D, however, the lower band (blue) bends towards more negative VG while the upper band continues with a similar D dependence. Consequently, their gate-voltage separation ∆VVB increases substantially." (Results, pp. 6-7; Fig. 5a)

**Internal evidence.** Reading the drawn lines: separation 0.20-0.32 V for D ≤ 0, 0.94 V at 0.38 V/nm. Confidence Low because it depends on the placement in E-01.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** No ordinary alternative that the data leave open was found.

**Standard practice.** Checklist P-3, P-14

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5a
- **Summary:** The drawn lines do separate, from about 0.3 V to 0.9 V; their placement is not independently checkable.

### E-03: Threshold separation as evidence for VB contribution to ΔE

**Claim (verbatim).** "Nevertheless, the increasing separation of the valley-dependent hole filling provides complementary evidence that an enhanced VB splitting contributes to the displacement-field-induced increase of ∆E" (Results, p. 7; Fig. 5c)

**Internal evidence.** Fig. 5c plots a·ΔV_VB + b with a = 0.98 meV/V, b = 1.74 meV chosen to match |ΔE|. With b = 1.74 meV of a 1.9-2.8 meV signal, most of the curve is the offset. The drawn separation changes by a factor of 3 (0.32 to 0.94 V, D = 0 to 0.38) to 4.7 (from -0.75 V/nm), against about 1.3-1.4 for |ΔE|. The match shows both rise together over D < 0.4 V/nm, not that one is proportional to the other. The paper states that the conversion is not calibrated.

**Literature.** No outside source is needed beyond those in the basis.

**Alternatives.** Any monotonic D-dependent quantity with a similar onset would fit with two free parameters. D-dependent screening or density of states would also move the thresholds. These are not excluded. The paper calls the comparison qualitative and says it does not determine the VB splitting or its contribution (Results p. 7; Sec. S7); the unequal relative growth is not a contradiction for an uncalibrated offset scale.

**Standard practice.** An independent gate capacitance and density-of-states conversion to energy. (P-8, P-14, P-16)

**Strongest reading.** As written, as qualitative complementary evidence: the thresholds move apart where |ΔE| rises (up to 0.4 V/nm), and the lower line agrees with the amplitude map of Fig. S6b.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 5c; paper: Sec. S7; paper: Fig. 5a
- **Summary:** Holds as the qualitative support the paper says it is. The overlay uses a free slope and offset, and the threshold placement cannot be checked independently.

### E-04: Spectra support the filling assignment

**Check.** The changes are visible near -1.6 and -1.9 V. The dip in Fig. 5b lies near 1.729 eV, against about 1.716-1.719 eV in Figs. 1d,e and S2 at similar settings; the paper does not explain the difference.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b; paper: Fig. S6
- **Summary:** The changes occur near the marked voltages; the X0 dip in Fig. 5b sits about 10 meV above its position elsewhere.

## Group E summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: splits or merges, or none: none
