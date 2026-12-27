# Phase 3: Scrutiny, group B (Single-dot characterization and pairing)

### B-01: Two dots with different gate coupling

**Claim (verbatim).** "The Coulomb peaks in Fig. 2c can be grouped into two families according to their slopes (red and yellow arrows), indicating that transport is dominated by two separate QDs, QD1 and QD2, with different electrostatic coupling to the two topgates." (Results; Fig. 2c, Fig. 2d, Fig. 3a)

**Internal evidence.** The two slopes are visible in Fig. 2c and Fig. 3a, and the branches repel where they meet.

**Alternatives.** A single dot gives one slope. A dot plus a charge trap would not give two conducting families. The data exclude both.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c, Fig. 3a
- **Summary:** Two distinct slopes with anticrossings are what two coupled charge islands give.

### B-02: Addition energy

**Check.** The apex of the diamond read from Fig. 2d is about 0.3 mV (±0.05 mV), consistent with 350 ± 50 µeV. The paper does not show the fit.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The diamond height in Fig. 2d is about 0.3 mV, consistent with the quoted value.

### B-03: QD1 coupling geometry

**Claim (verbatim).** "QD1 is tuned approximately equally by both gates, while QD2 is mainly controlled by VG2 ." (Results, Characteristic Energy Scales; Fig. S5)

**Internal evidence.** Sec. S5 gives α11 = (2.6 ± 0.1)e-4 and α12 = (9.6 ± 0.5)e-4, so α12/α11 = 3.7. For QD2 α22/α21 = 15/0.8 = 19. The red-family slope in Fig. 2c (dV_G2/dV_G1 ≈ -0.3) agrees with α11/α12 = 0.27, not with 1. The statement about QD2 holds; the statement about QD1 does not.

**Alternatives.** A different index convention would also change the QD2 statement, which matches the numbers.

**Strongest reading.** Both dots couple more to gate 2; QD2 much more so than QD1.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. S5, alpha11 = 2.6e-4, alpha12 = 9.6e-4
- **Would settle it:** Correct the sentence, or show that the lever-arm indices are defined otherwise.
- **Summary:** The quoted lever arms give QD1 3.7 times more coupling to gate 2 than to gate 1.

### B-04: Lever arms independent of resonance and opposite gate

**Check.** Fig. S5b,c shows no clear trend for α within error bars. The error bars on α12 and α22 reach 30-70% at some points, so only large variation is excluded. α21 rests on two points.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** No trend beyond the (large) error bars is visible.

### B-05: Splitting above a pairing field

**Claim (verbatim).** "The Coulomb resonances bifurcate above a characteristic pairing field, BP , with a splitting that increases linearly with B. Consistently, bias spectroscopy reveals a doubling of the Coulomb-diamond structure above BP (Fig. 2e)." (Results; Fig. 2d-f, Fig. 3g)

**Internal evidence.** Fig. 2f shows the resonance near V_G1 = -0.4 V single at low field and split at higher field, with a splitting that grows about linearly; Fig. 2e shows doubled diamonds at 3 T.

**Literature.** The same signature identifies a paired ground state in a gate-defined LAO/STO dot [C-004].

**Alternatives.** A repulsive dot would show split (odd and even) resonances already at zero field with a large Coulomb spacing; the single resonance at B = 0 argues against this. The onset field itself is blurred by the linewidth (see B-06).

**Strongest reading.** As written for the QD1 resonance shown.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d-f, Fig. 3g; C-004
- **Summary:** Single resonances at low field split at higher field and the diamonds double at 3 T.

### B-06: One pairing field for all resonances and both dots

**Claim (verbatim).** "Within fitting uncertainties, BP = 0.4±0.1 T and g = 1.5±0.1 do not vary among different resonances of the same QD, between the two QDs, or with VG1 and VG2 (Supplementary Section S5)." (Results, Characteristic Energy Scales; Fig. S5)

**Internal evidence.** Fig. S5b, read at 500 dpi: the QD2 (blue) B_P points are about 2.05 ± 0.03, 1.9 ± 0.03 and 1.15 ± 0.25 T, none compatible with 0.4 ± 0.1 T. The QD1 points range from -0.9 ± 0.2 T to 1.3 ± 0.8 T, with many neighbours differing by several error bars. The g points run from about 0.9 to 2.4, and in Fig. S5c the two QD1 resonances separate (about 2 against about 1.1-1.3) at V_G2 above -0.8 V.

**Literature.** Negative and widely scattered extrapolated B_P values also appear in the earlier membrane study by an overlapping author list [C-007], so the extrapolation is noisy in these devices.

**Alternatives.** Underestimated fit errors would explain the QD1 scatter but then the quoted ±0.1 T is too small; they do not explain QD2 points that all lie above 1 T.

**Standard practice.** A weighted mean is meaningful only when the scatter matches the errors (P-7).

**Strongest reading.** The weighted average over mostly QD1 resonances is near 0.4 T; QD2, with few points, gives larger values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5b,c
- **Would settle it:** A table of B_P and g per resonance and per dot with a reduced chi-square, and a dedicated field sweep on a QD2 resonance away from anticrossings.
- **Summary:** Fig. S5 shows QD2 pairing fields of 1.1 to 2 T and scatter far outside the error bars.

### B-07: Size of the attraction

**Claim (verbatim).** "Finally, the on-site interaction is estimated as |U| = gµB BP = 35 ± 8µeV." (Results, Characteristic Energy Scales)

**Internal evidence.** 1.5 × 57.88 µeV/T × 0.4 T = 34.7 µeV, as quoted. The blue (QD2) points in Fig. S5b give g µ_B B_P = 1.3 × 57.88 × 2.05 = 154, 1.4 × 57.88 × 1.9 = 154 and 2.0 × 57.88 × 1.15 = 133 µeV. The model (Table III) uses one U for both dots. The quoted ±8 µeV does not include the scatter of B_P.

**Literature.** The relation |U| = gµ_B B_P is the standard one [C-004]. Earlier data on these membranes give -20 to -40 µeV [C-007].

**Alternatives.** QD2 points could be biased by overlapping resonances; the paper does not say so or exclude them.

**Strongest reading.** |U| of a few tens of µeV for QD1; QD2 not determined and possibly several times larger.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S5b; C-004
- **Would settle it:** Separate |U1| and |U2| with uncertainties that include the scatter.
- **Summary:** The arithmetic gives 35 µeV for QD1; the QD2 points imply roughly 130-155 µeV.

### B-08: Pairing persists beyond superconductivity

**Claim (verbatim).** "Notably, the pairing persists above both the superconducting transition temperature and the critical magnetic field (Supplementary Section S4)." (Results; Fig. S4)

**Internal evidence.** Fig. S4 shows a split resonance evolving with field at 300 mK. T_c ≈ 220 mK and B_c ≈ 150 mT are stated in S4 without data from this device. At 300 mK, k_BT = 26 µeV is close to |U| = 35 µeV.

**Strongest reading.** As written, taking the quoted critical values.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S4
- **Summary:** Splitting is still seen at 300 mK with 200 mT perpendicular field.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-05, B-07
- Registry changes made in this phase: none
