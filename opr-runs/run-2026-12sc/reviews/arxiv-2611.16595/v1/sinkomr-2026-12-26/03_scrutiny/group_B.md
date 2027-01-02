# Group B: Spectroscopy and anharmonicity

### B-01: Tuning over several GHz

**Claim (verbatim).** "Gate-dependent microwave spectroscopy demonstrates electrostatic tuning of the qubit transition over several gigahertz." (Abstract, p. 1; Fig. 2b)

**Internal evidence.** Fig. 2b shows a continuous branch from about 7.15 to 9.4 GHz (±0.1), a span of 2.3 GHz. Fig. 2a shows the resonator moving with it. As a check by the review, a single dispersive coupling g/2π near 77 MHz reproduces the resonator frequencies at qubit frequencies of 7.2, 8.0 and 9.4 GHz (fr ≈ 6.1163, 6.1188, 6.1202 GHz, read to about ±0.0003), so the two panels are consistent.

**Literature.** Gate tuning of gatemon frequency is established behaviour (recall, not checked for this claim).

**Alternatives.** A spurious mode would not track the resonator shift in this way.

**Standard practice.** One device is shown; hysteresis and repeatability of the sweep are not reported (optional). (P-2, P-4)

**Strongest reading.** Gate tuning by a little over 2 GHz on the device shown. 'Several' is generous for 2.3 GHz but not wrong enough to change the verdict.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** The transition moves from about 7.15 to 9.4 GHz with gate voltage.

### B-02: Nonmonotonic gate dependence

**Check.** Fig. 2b shows local maxima and minima between -4 and 0 V. Ref. 34 shows the same kind of gate dependence in gatemons [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-005
- **Summary:** Visible in Fig. 2b.

### B-03: Large EJ consistent with expected high critical current

**Claim (verbatim).** "The larger EJ is consistent with the high critical currents expected for transparent shadow-defined InAsSb/Al junctions" (p. 3)

**Internal evidence.** With fq = sqrt(8 EJ EC) - EC and EC = 0.204 GHz, fq = 7.16 to 9.4 GHz gives EJ/h ≈ 33 to 57 GHz, or Ic = 4πe EJ/h ≈ 67 to 114 nA (review estimate). The paper gives no number for either the inferred or the expected Ic.

**Literature.** The cited works report gate-tunable supercurrents in shadow junctions [C-004; C-008]; no value for these devices exists.

**Alternatives.** High qubit frequency reflects the chosen EC and many or few channels; it does not by itself test transparency.

**Standard practice.** A transport measurement on a sibling junction, or a stated Ic estimate, would make the comparison testable. (P-2, P-5)

**Strongest reading.** The measured frequencies imply EJ of tens of GHz, or Ic near 0.1 µA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; Fig. 2b
- **Would settle it:** State the inferred Ic and compare it with transport Ic from junctions of the same growth batch.
- **Summary:** EJ follows from the measured frequency, but no expected critical current is given to compare with.

### B-04: Power broadening

**Check.** The fq feature widens steadily with power and a second line appears at lower frequency.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Broadening with power is plain in the panel.

### B-05: Anharmonicity value

**Claim (verbatim).** "we extract an anharmonicity of α ≈ −120 MHz." (p. 3)

**Internal evidence.** The heat map in Fig. 2c is an embedded image 373 pixels wide spanning 7.0 to 7.3 GHz (0.80 MHz per pixel). Fitting column profiles in power bands gives fq = 7.160 ± 0.001 GHz and f02/2 = 7.117 to 7.119 GHz over the range of power where each line is resolved. Then α = 2 × (7.117 − 7.160) GHz = −86 MHz, with a reading uncertainty of about ±4 MHz. α = −120 MHz would put f02/2 at 7.100 GHz, about 21 pixels below the line. The faint third line near 7.07 GHz at the highest power falls where a three-photon f03/3 = fq + α would lie for α = −86 MHz (7.074 GHz); for −120 MHz it would be at 7.040 GHz. That identification is the review's own and not needed for the result.

**Literature.** The formula is the standard one used in Ref. 22 [C-001].

**Alternatives.** A different f02/2 line: the panel shows only one strong second line. A different data set behind the number: none is mentioned; the text says the value comes from this spectrum.

**Standard practice.** The two frequencies should be stated with uncertainties (P-2); they are not. (P-2, P-6, P-8)

**Strongest reading.** The spectrum shows a reduced anharmonicity of about 86 MHz in magnitude at this bias. The qualitative conclusion (|α| < EC) is stronger with this value, so no conclusion falls; the quoted number does.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** State fq and f02/2 as fitted, with uncertainties, or show the data from which -120 MHz was obtained.
- **Summary:** The line positions in Fig. 2c give α ≈ -86 MHz, not -120 MHz.

### B-06: Smaller than designed EC

**Check.** e²/(2 × 95 fF h) = 204 MHz, as stated. |α|/EC is 0.59 with the quoted value and 0.42 with the value in Fig. 2c; both are well below 1. EC is a simulated design value without uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c; p. 3
- **Summary:** Holds with the paper's value and more so with the value read from Fig. 2c.

### B-07: Reduced anharmonicity consistent with high transparency

**Claim (verbatim).** "the power spectroscopy reveals a reduced anharmonicity consistent with a high-transparency semiconductor weak link." (Conclusion, p. 4)

**Internal evidence.** One gate voltage on one device.

**Literature.** Ref. 22 gives α ≈ −EC(1 − 3ΣT²/4ΣT) and found anharmonicity reduced about twofold in InAs/Al gatemons, attributed to a few highly transmitting channels [C-001]. With |α|/EC = 0.42 the weighted transmission ΣT²/ΣT is about 0.77 (0.55 with the quoted 120 MHz), in the short-junction model.

**Alternatives.** A long or diffusive junction also gives a non-sinusoidal current-phase relation; the claim says only 'consistent with'.

**Standard practice.** Anharmonicity against gate voltage would test the model (optional for a consistency statement). (P-5, P-8)

**Strongest reading.** The reduced anharmonicity is consistent with substantial channel transmission at this bias.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c; C-001
- **Summary:** The few-channel model of Ref. 22 allows such a reduction only with sizeable transmissions.

## Group B summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: none
