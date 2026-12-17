# Group D: diode effect

### D-01: zero-field diode efficiency of −21%

**Check.** Fig. 6a shows repeated dc sweeps of both polarities: the positive branch switches at about 5 nA and the negative at about 7.5–8 nA, and the histograms in Fig. 6b are cleanly separated (about 5.0–5.5 nA against 7.5–8.0 nA). From the stated rounded values (5 and 8 nA) η = (5 − 8)/(5 + 8) = −23%; from the histogram centres (about 5.1 and 7.8 nA) η = −21%, so the quoted value follows from the figure. The quoted ±2% is not derived in the text (the histogram widths suggest the standard error of the means is well below 2 points, so the 2% is probably a systematic bound; this is not stated). The offset correction follows [44]'s procedure [C-005]: a current offset read off a differential-resistance minimum (175 pA in [44], about 3 points of η for currents of this size) and a voltage offset; the paper gives no offset value or how it was determined for this device. [44]'s own series-resistor control produces an apparent η of −7% (against −21% here), so a circuit artefact of that size is smaller than the observed asymmetry. The effect is large against the artefacts [44] documents.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Well-separated switching-current histograms give about −21%; the offset values used are not stated.

### D-02: the nonreciprocity cannot arise from interference between two reciprocal junctions

**Claim (verbatim).** "it cannot arise from interference between two individually reciprocal junctions [47]" (p. 3)

**Internal evidence.** The reference junction is "depleted" for this measurement. No resistance or switching current of the reference junction is given. The measurement is at zero applied field, but the target's remanent magnetisation shifts the pattern phase by up to about 0.4π (B-04), so the flux in the loop is not necessarily zero or a multiple of Φ0/2.

**Literature.** [47] was read in full: a diode effect appears in an interferometer of two reciprocal junctions when the flux is away from multiples of Φ0/2, the junctions are unequal and at least one is highly transmitting; it does not treat a depleted arm that keeps a small supercurrent, and it has no loop inductance [C-007]. "Cannot arise" therefore holds only in the limit of a fully off reference junction, which is the paper's inference, not [47]'s.

**Alternatives.** A residual supercurrent in the reference arm at V_BG = 10 V, V_PG = 5 V (the settings of the diode measurement, which are the settings where the reference is otherwise being gated against the target).

**Standard practice.** Report I_SW of the reference junction (or the resistance of the loop path through it) at the diode settings (P-29).

**Strongest reading.** If the reference supercurrent is negligible, the nonreciprocity belongs to the target junction. That is plausible and not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; End Matter Appendix B; C-007
- **Would settle it:** the reference junction's switching current or normal resistance at the diode settings, bounded against the target's 5–8 nA.
- **Summary:** True in the limit of a fully off reference arm, which is not quantified; [47] does not state the strong form.

### D-03: the field-free diode is additional evidence for intrinsic symmetry breaking

**Claim (verbatim).** "The independent observation of a field-free Josephson diode effect provides additional evidence for intrinsic symmetry breaking in the ferromagnetic hybrid junction." (p. 4)

**Internal evidence.** D-01 and D-02. A zero-field diode effect in a junction with remanent EuS magnetisation demonstrates broken time-reversal and inversion symmetry in the junction, which is what the claim says. It is not "independent" of the phase result in the sense of different physics: both come from the same magnetised EuS, so they corroborate rather than independently test the mechanism. [44] reports the field-free diode only in a remanent state reached by a prescribed demagnetisation, a history the paper does not state for its own measurement [C-005]; Fig. 6 is taken at H∥ = 0 with no stated history.

**Literature.** [44] supports a field-free diode in similar devices [C-005]; [21] and [46] tie the diode to φ0 and higher harmonics (D-04). [47] supports narrower claims (D-02).

**Alternatives.** The interferometer origin (D-02), and circuit offsets (D-01).

**Strongest reading.** A zero-field nonreciprocal switching current in the target junction, consistent with broken symmetries from the remanent EuS, with the proviso on the reference arm; not independent evidence of the mechanism for φ0.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; p. 4; Fig. 6; C-005; C-007
- **Would settle it:** the reference-arm bound of D-02 and the magnetic history of the diode measurement.
- **Summary:** Supports symmetry breaking in the target if the reference arm is off; it corroborates, not independently tests, the φ0 mechanism.

**Headline.** The flag in the registry was changed from yes to no: the title and abstract do not use the diode result, and the paper presents it as "additional evidence".

### D-04: the diode is linked to φ0 and higher harmonics

**Check.** [21] reports that φ0 is necessary but not sufficient for a diode effect, which also needs several channels and higher harmonics, in a 2DEG with an applied Zeeman field [C-002]. [46] shows in a model of this platform that nonreciprocity comes from the anomalous sin terms together with a second-harmonic-dominated current-phase relation; it points to [47] for the harmonic mechanism rather than stating the rule itself [C-006]. The sentence is a fair generic summary of the two works; the systems differ from the nanowire here.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** [21] states it directly; [46] supports the link in a model of this platform.

## Group D summary

- Verdicts: 2 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: D-03 headline flag changed from yes to no (reason in its block)
