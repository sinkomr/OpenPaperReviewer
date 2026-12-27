# Group A: Sample and thermodynamic properties

### A-01: EDS composition

**Check.** Fig. S1(c) shows the EDS spectrum and the text gives Dy:Pt:Sb = 31.3:35:33.7 against 33.3 each. Dy is 2 at.% low and Pt 1.7 at.% high, which is within the usual +/-1-2 at.% of standardless EDS, so "close to the nominal stoichiometry" holds at that precision. It cannot test the defect level that matters for carriers near 10^18 cm^-3 (about 10^-4 of the site density of about 4.5 x 10^22 cm^-3), and no uncertainty or number of points is given (P-3, P-19). The related compound HoPtSb is reported to show atomic disorder by HRTEM [C-013], so composition by EDS and Laue patterns does not rule out site disorder; that is noted here and used in Phase 5, not held against this claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** EDS composition is within typical EDS accuracy of 1:1:1; it says nothing about defect levels at the 10^18 cm^-3 scale.

### A-02: Neel temperature 2.2 K

**Check.** Fig. 1(a) shows a susceptibility maximum near 2.3 K with the arrow at 2.2 K, the data stop at 2.0 K, and Fig. 1(d) shows a lambda-like heat-capacity peak at 2 K. Two independent thermodynamic probes agree on an ordering near 2.2 K. The antiferromagnetic assignment follows from the cusp, theta_P < 0 and the metamagnetic anomaly of A-05; no neutron or other structural probe of the order is given, which is not needed for the claim as worded ("indicating the onset of AFM ordering").

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** chi(T) and C(T) both show ordering near 2.2 K; AFM character is the natural reading.

### A-03: Curie-Weiss parameters

**Internal evidence.** Fig. 1(b) shows 1/chi against T with a red fit line; the text gives mu_eff = 10.41 mu_B and theta_P = -14 K, with no uncertainty or fit range other than "100-300 K". Reading the plot at 300 dpi (axis 0-25 emu^-1 mol Oe, about 19.9 px per unit): the line runs from about 1.2 at T = 0 to about 26.0 at 300 K, a slope of about 0.083 mol Oe emu^-1 K^-1, so C is about 12.1 emu K mol^-1 Oe^-1 and mu_eff = sqrt(8C) is about 9.8 mu_B (reading uncertainty about +/-0.1); the 100-300 K data alone give about 10.0 mu_B. The intercept gives theta_P = -1.2 x C = about -14.5 K, which matches the printed value. A mu_eff of 10.41 would need 1/chi(300 K) of about 23, against about 26.7 plotted.

**Literature.** Standard method; no citation needed.

**Alternatives.** A different normalisation (formula-unit mass, sample mass uncertainty) would rescale C without changing theta_P; the paper does not say how the moment was normalised.

**Standard practice.** A Curie-Weiss fit normally gives uncertainties and fit window, and says whether a temperature-independent term was included (P-3).

**Strongest reading.** theta_P = -14 K is supported by the figure; mu_eff is about 6 % below the printed 10.41 mu_B as read from the plot, still close to the free-ion range.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(b), slope read from the plot; paper: Sec. III A, p. 2
- **Would settle it:** the fit window, uncertainty, normalisation and the raw chi(T) data.
- **Summary:** theta_P matches the plot; the plotted slope gives mu_eff about 9.8-10.0 mu_B against the printed 10.41 mu_B.

### A-04: Moment close to the free ion, AFM exchange

**Check.** For Dy3+ (S = 5/2, L = 5, J = 15/2, g_J = 4/3) the Hund's-rule value g_J sqrt(J(J+1)) is 10.65 mu_B, not the 10.48 quoted, a 1.6 % difference that does not change the conclusion. A fitted moment of 10.41 (or 9.8-10.0 from the plot, see A-03) is close to the free-ion value, and theta_P = -14 K with T_N = 2.2 K is the usual signature of predominantly antiferromagnetic exchange, with some CEF contribution to theta_P below 100 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** moment is close to the free-ion value and theta_P < 0 indicates AFM exchange; the quoted free-ion value is 1.6 % off the Hund's-rule 10.65 mu_B.

### A-05: Metamagnetic anomaly at 0.8 T

**Check.** The inset of Fig. 1(c) shows a maximum of dM/dB at about 0.8 T at 2 K (arbitrary units, shown only to 2 T). A broad maximum of dM/dB in an antiferromagnet is the usual sign of a spin-reorientation or metamagnetic crossover; the claim is worded as a weak anomaly "indicating" a metamagnetic transition, which the plot supports. It is a crossover maximum, not a step, and no hysteresis or temperature dependence of B_c is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** dM/dB shows a maximum near 0.8 T at 2 K, consistent with a metamagnetic crossover.

### A-06: M approaches about 6 mu_B at 7 T

**Check.** Fig. 1(c) shows M(2 K, 7 T) of about 5.6 +/- 0.1 mu_B per formula unit, matching the "approximately 6". The curve is still rising with visible slope at 7 T, so "gradually approaches saturation" is loose, but the value is as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** M(2 K, 7 T) is about 5.6 mu_B per formula unit, still slowly rising.

### A-07: Strong CEF influence

**Check.** The saturation moment of free Dy3+ is g_J J = 10 mu_B; M(7 T) at 2 K is 56 % of it. The Brillouin argument g_J J mu_B B/(k_B T) is about 23 at 7 T and 2 K, so a free ion would be almost saturated; a strongly reduced moment therefore points to a crystal-field ground state with a reduced moment, together with incomplete polarization of an antiferromagnet. The paper compares M with the effective moment 10.48 mu_B and not with the saturation value 10 mu_B; the difference is small and does not change the reading. Fig. 1(b) (1/chi deviation below 100 K) and the Schottky hump (A-09) are consistent with CEF splitting. No CEF scheme is fitted, which the claim as worded does not need.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** a 56 % reduced moment at 7 T and 2 K indicates crystal-field influence, though AFM exchange also contributes.

### A-08: Lambda anomaly, bulk AFM

**Check.** Fig. 1(d) and its inset show a lambda-type peak of about 12 J mol^-1 K^-1 at 2 K. A thermodynamic peak of that size in the specific heat confirms a bulk transition (not a surface or impurity effect), consistent with A-02. At high temperature C(200 K) is about 74 J mol^-1 K^-1 against 3nR = 74.8 (n = 3), a good calibration check.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** a lambda-type specific-heat peak confirms bulk ordering; C(200 K) matches the Dulong-Petit value.

### A-09: Schottky anomaly from CEF

**Check.** A broad hump near 8-10 K in the total C(T) is plausibly a Schottky contribution from CEF levels of Dy3+, as the paper says citing [6]. It is not isolated: no lattice (phonon) reference such as the non-magnetic analogue, no CEF level scheme and no entropy are given, so the attribution rests on the shape and on the general behaviour of rare-earth half-Heuslers. The claim is worded "can be attributed to", which the evidence supports.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the broad hump near 8 K is reasonably attributed to CEF splitting; no lattice subtraction or level scheme is shown.

### A-10: AFM suppressed above about 3 T

**Check.** In the inset of Fig. 1(d), the sharp peak at 0 T and 1 T broadens and moves down at 2 T, and at 3 T only a broad hump remains, with none at 5 T. The statement "suppresses above approximately 3 T" matches the inset. It is a thermodynamic statement about C(T); it does not by itself show that the moments are spin polarized at 3-4 T, and M(B) (Fig. 1c) is still rising to 7 T (see F-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** the specific-heat peak disappears above about 3 T in the inset of Fig. 1(d).

## Group A summary

- Verdicts: 9 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06, A-10 (used for the 4 T argument in F-01).
- Registry changes made in this phase: none.
