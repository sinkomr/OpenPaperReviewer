# Phase 3: Group D: Diode effect under microwaves

### D-01: No diode effect at half flux

**Check.** Consistent with Fig. 4(b) and with symmetry at half flux; one point near 8 dBm reads about -13 nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b),(c)
- **Summary:** The difference stays within about 5 nA of zero.

### D-02: Stable maximum at -0.36 Oe

**Claim (verbatim).** "a pronounced maximum in ∆Ic emerges at B = -0.36 Oe. This maximum remains stable at lower microwave powers but gradually diminishes at higher microwave power levels" (Sec. II.B, p. 4; Fig. 4(c))

**Internal evidence.** Low-power value agrees with Fig. 4(b).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(c)
- **Summary:** The difference stays between about 95 and 115 nA up to a few dBm, then falls.

### D-03: Near-zero-flux jumps are non-intrinsic

**Claim (verbatim).** "the corresponding ∆Ic displays a discontinuous behavior [Fig. 4(c) or Fig. 5(c)], which is also a non-intrinsic effect as mentioned previously" (Sec. II.B, pp. 4-5)

**Internal evidence.** At -0.07 and 0.06 Oe the difference jumps to about +95 and -100 nA near 10-13 dBm, four times the dc value. The explanation points back to a hedged statement about another feature.

**Literature.** Heating-related explanations exist [C-007].

**Alternatives.** Threshold placement when the zero-voltage branch disappears; overheating; a real drive-induced enhancement.

**Standard practice.** An extraction rule and a test.

**Strongest reading.** The jumps coincide with the region where the 0th and ±1st step boundary fades.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c),(f),(g); Fig. 5(c)
- **Would settle it:** Test heating and the threshold definition: vary duty cycle and temperature, and show raw I-V curves at these powers.
- **Summary:** No measurement shows the jumps are extrinsic.

### D-04: Power dependence of the non-reciprocity

**Claim (verbatim).** "The microwave power dependence of the JDE is summarized in Fig. 4(c)" (Sec. II.B, p. 4; Fig. 4(c))

**Internal evidence.** At the lowest powers Fig. 4(c) gives 0 ±5 nA at -0.07 and 0.06 Oe; Fig. 4(b) at the same fields gives about +25 to +30 and -25 to -30 nA. Between about -3 and +2 dBm the same two curves rise to about +55 and -45 nA and then return to zero. The curves at -0.36 and -0.65 Oe agree with Fig. 4(b). The two figures use different thresholds (start of resistance rise against 20 % of normal resistance), which the paper does not discuss as a source of difference. At 18 dBm Fig. 4(c) at -0.36 Oe is slightly positive while Fig. 5(i) at the same flux reads about -10 nA.

**Literature.** Not applicable.

**Alternatives.** Different threshold definition; field drift or a different cool-down between measurements; extraction error.

**Standard practice.** One definition throughout, or both shown (P-6).

**Authors' best reply.** The text states the different extraction rule and calls the near-zero-flux jumps non-intrinsic. The rule does not remove the dc difference at -0.36 Oe, and no test of the explanation is shown (D-03).

**Strongest reading.** The behaviour at -0.36 and -0.65 Oe is as shown; the low-field curves need reconciliation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); paper: Fig. 4(c)
- **Would settle it:** Fig. 4(c) recomputed with the same threshold as Fig. 2, with the low-power curves shown against the dc values.
- **Summary:** Two of four curves start at zero where the dc data give a clear non-zero difference.

### D-05: Non-canonical steps at 12.5 dBm

**Claim (verbatim).** "At the lowest power of 12.5 dBm, the HISSs emerge within a transition region between adjacent integer steps" (Sec. II.B, p. 5; Fig. 5(a),(b))

**Internal evidence.** The text places the dashed boxes in Figs. 4(e) and 4(g); they are drawn in 4(f) and 4(g).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(a),(b)
- **Summary:** The maps show strongly distorted steps with half-integer dips at this power.

### D-06: Power dependence of half-integer steps

**Claim (verbatim).** "As the microwave power increases to 15.0 dBm [Figs. 5(d) and 5(e)], well-defined HISSs become clearly visible" (Sec. II.B, p. 5; Fig. 5)

**Internal evidence.** Line cuts in Fig. 5(j) agree with the maps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(d),(e),(j)
- **Summary:** Half-integer dips are clear at 15 dBm and weak at 18.2 dBm.

### D-07: Microwave evolution studied systematically

**Claim (verbatim).** "The evolution of the JDE under microwave irradiation is systematically studied, offering valuable insights into its potential applications under such conditions" (Abstract; Sec. III)

**Internal evidence.** Four fields against power and three powers against flux were measured at one frequency. In Fig. 5(f) Ic+ peaks at flux about -0.16 and |Ic-| at +0.16; in Fig. 5(i) Ic+ peaks at about +0.15 and |Ic-| at -0.12. The sign of the non-reciprocity at a given flux is therefore opposite at 18.2 and 15 dBm. The text does not mention this. See also D-03 and D-04.

**Literature.** Strong direction asymmetry under drive is known in asymmetric SQUIDs [C-008].

**Alternatives.** A flux-axis offset between runs could mimic part of the shift; the paper gives no axis calibration.

**Standard practice.** Report sign and size over the measured range.

**Strongest reading.** The non-reciprocity was measured against power and flux at 7.86 GHz and depends strongly on power.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 4(b),(c), 5(f),(i)
- **Would settle it:** A full power-field map of the difference with one threshold, stating where its sign changes.
- **Summary:** The data set is broad, but low-field curves disagree with dc values and a polarity reversal at high power is not reported.

### D-08: Enhancement near integer flux

**Claim (verbatim).** "This anomalous response is attributed to non-canonical features due to the missing of the boundary between the 0th and ±1st Shapiro steps" (Sec. II.B, p. 5)

**Internal evidence.** Fig. 5(c) shows steps of about 80 nA in Ic near integer flux where the zero-voltage branch merges into a slanted feature in Fig. 5(b).

**Literature.** Not applicable.

**Alternatives.** Real drive-induced enhancement; heating.

**Standard practice.** Show the raw curves.

**Strongest reading.** The extracted values jump because the zero-voltage boundary is ill-defined there.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(b),(c)
- **Would settle it:** Raw I-V curves through the jump, showing how the switching point was chosen.
- **Summary:** The jumps coincide with the fading boundary; the cause is not established.

### D-09: Well-defined effect at 15 dBm

**Claim (verbatim).** "within the stable range at 15 dBm, a well-defined canonical JDE clearly emerges, as demonstrated in Fig. 5(f)" (Sec. II.B, p. 5)

**Internal evidence.** Peaks shifted by about ±0.16 flux quanta between directions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(f)
- **Summary:** A smooth periodic non-reciprocity is visible at 15 dBm.

### D-10: Asymmetric minima at other powers

**Claim (verbatim).** "although the minimum values of |Ic+ | and |Ic− | are equal at 15 dBm, they exhibit substantial asymmetry at the other two microwave power levels" (Sec. II.B, p. 5; Fig. 5(c),(i))

**Internal evidence.** Read at 900 dpi: 12.5 dBm about 125 and 122 nA; 15 dBm about 92 and 90; 18.2 dBm about 23.5 and 21 to 23 (±2 nA). The maxima also agree.

**Literature.** Not applicable.

**Alternatives.** The authors may mean the shapes or positions of the minima, which do differ; the text says values.

**Standard practice.** Quote the numbers.

**Strongest reading.** The two directions have minima at different flux positions, not clearly different values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5(c),(f),(i)
- **Would settle it:** Tabulated minima with uncertainties at the three powers.
- **Summary:** The plotted minima agree within a few nanoamperes at all three powers.

### D-11: Harmonic content modulated by power

**Claim (verbatim).** "suggesting that the harmonic content of the CPR may be modulated by microwave power" (Sec. II.B, p. 5)

**Internal evidence.** The power dependence, including the reversed sign at 18.2 dBm, may well reflect power-dependent effective harmonics, but the argument offered is the minima.

**Literature.** Not applicable.

**Alternatives.** Ordinary Bessel-function rescaling of each harmonic of the zeroth step under drive, with the equilibrium CPR unchanged; heating.

**Standard practice.** A driven-model comparison.

**Strongest reading.** The effective, drive-averaged harmonics can depend on power.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** D-10
- **Basis:** paper: Fig. 5(c),(f),(i)
- **Would settle it:** Fit the flux dependence at each power with harmonics, compared with a driven-junction model.
- **Summary:** The premise about the minima does not hold and no harmonic analysis is made.

## Group D summary

- Verdicts: 5 Supported, 3 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-07
- Registry changes made in this phase: none
