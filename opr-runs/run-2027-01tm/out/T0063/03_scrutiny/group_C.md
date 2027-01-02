# Phase 3: Group C, Supporting transport

### C-01: No improvement on cooling

**Check.** Fig. S8D (300 mK) and Fig. S9D (37 mK) deviate from −h/6e² by more over much of the field range than the 4.6 K data, with more scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S8D, S9D
- **Summary:** The low-temperature cuts are no better.

### C-02: Cause of residual deviations

**Claim (verbatim).** "at 300 mK and below, residual deviations persist, likely dominated by bulk conduction that mixes longitudinal and Hall signals" (p. 3; Sec. S5)

**Internal evidence.** No test of the cause is shown. Rxx reaches about −550 Ω at 37 mK (Fig. S9C), so admixture is present, but neither bulk conduction nor its size is established: no symmetrized low-temperature data or second contact pair is given.

**Literature.** Not needed.

**Alternatives.** Contact or probe geometry, disorder-related oscillations (which Sec. S5 mentions), gain calibration, or backscattering through domain walls.

**Standard practice.** Antisymmetrized low-temperature data and several contact pairs (P-23, P-24).

**Strongest reading.** Low-temperature cuts contain longitudinal-Hall admixture.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S9C; Sec. S5
- **Would settle it:** Reciprocal contact configurations at ±B at 300 mK.
- **Summary:** Mixing is visible; bulk conduction as its origin is not tested.

### C-03: Size of symmetrization correction

**Claim (verbatim).** "the longitudinal resistance is minimally changed by symmetrization: comparing to the data shown in Fig. 2, the raw and symmetrized data differ by < 20 Ω for fields above 3 T. The antisymmetrized Hall resistance is 60 − 125 Ω larger than the raw data for fields above 3 T, which corresponds to 1.4% to 2.9% deviations from quantization." (Sec. S5, p. 17)

**Internal evidence.** The Rxx statement agrees with Figs. 2B and S7C. For Ryx, 60/4302 = 1.4% and 125/4302 = 2.9%: the percentages are the raw-to-antisymmetrized difference divided by h/6e². They are not the deviation from quantization, which Fig. S7D shows to be 2.8 to 4.2% between 3 and 8 T (antisymmetrized −0.171 to −0.174 h/e²).

**Literature.** Not needed.

**Alternatives.** None; arithmetic and Fig. S7D.

**Standard practice.** Quote the deviation of the antisymmetrized value from h/6e² (P-16).

**Strongest reading.** Symmetrization changes Rxx little and raises |Ryx| by 60 to 125 Ω, which takes it further from −h/6e².

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. S7D; Sec. S5
- **Would settle it:** Corrected sentence with the deviation read from the antisymmetrized curve.
- **Summary:** The quoted percentages are the correction size; the antisymmetrized data deviate 2.8 to 4.2%.

### C-04: Offset ascribed to gain drift

**Claim (verbatim).** "This amount of deviation from quantization is within the error expected from drift in the gain in our preamplifier and demodulation [60]." (Sec. S5, p. 17)

**Internal evidence.** No gain uncertainty, calibration or drift measurement is given. The deviation to be covered is up to about 4% (C-03).

**Literature.** The cited work, read as the arXiv preprint [C-006], is about voltmeter input resistance and capacitance producing a spurious residual Rxx = Rxy²/Rin + jωCRxy². It gives no preamplifier or demodulation gain-drift estimate. The abstract of the published version (J. Appl. Phys. 98, 013710), read from its Crossref record, also concerns the residual Rxx only; its full text was not opened.

**Alternatives.** A real departure from quantization through bulk or domain-wall conduction, which is the alternative that matters for the global-gap reading (E-01).

**Standard practice.** An error budget for the measurement chain (P-5).

**Strongest reading.** A gain error could in principle shift Ryx; none has been quantified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-006; paper: Sec. S5
- **Would settle it:** Measured gain accuracy and drift of the chain, or a reference resistor measured in the same setup.
- **Summary:** No error budget is given, and the cited preprint addresses a different error.

### C-05: 300 mK quantization level

**Claim (verbatim).** "we observe a similar level of quantization with deviations from the higher temperature data likely dominated by mixing." (Sec. S5, p. 18 (300 mK))

**Internal evidence.** Fig. S8D reads about −0.175 h/e² at 2 to 4 T, near −0.167 at 6 to 8 T and −0.160 at 10 to 14 T: within 2% only over part of the range, with excursions of about 4 to 7%. Sec. S5 also says the 37 mK cut is comparable; Fig. S9D reaches about −0.18 to −0.19 (8 to 14%) at 4 to 6 T.

**Literature.** Not needed.

**Alternatives.** Resolution of line-cut tracking, which the caption mentions.

**Standard practice.** State the spread.

**Strongest reading.** Low-temperature Ryx stays within roughly 15% of −h/6e² with more scatter than at 4.6 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S8D, S9D
- **Would settle it:** Quoted deviation ranges per temperature.
- **Summary:** Deviations are larger than at 4.6 K over much of the range.

### C-06: C = −10, −14 at finite D

**Check.** Figs. S14, S15 show both lines from neutrality with Ryx at −0.100 and −0.071 to −0.073 h/e² over part of the field range and Rxx of about 100 to 200 Ω. Sec. S6 states that the calculation also contains other even C that are not observed, apart from a poor C = −4, so the agreement is for these members of the sequence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. S13–S15
- **Summary:** Fan and line cuts show both states.

### C-07: C = −6 feature in device 2

**Check.** Fig. S23 shows a feature on the C = −6 line in all three contact pairs; no slope fit is given. The text states that Rxx is at least 1.8 kΩ and Ryx is not quantized (about −0.21 h/e² in Fig. S24B). Device 3 shows only a very faint Rxx feature, with Ryx = −0.16 h/e² there (Sec. S8, Fig. S25D).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. S23–S25
- **Summary:** The feature recurs; it is not quantized there.

### C-08: Domain walls inferred from ν = −4

**Claim (verbatim).** "The poor quantization and relatively large longitudinal resistance of Landau levels coming from ν = −4 in all devices compared to typical high-mobility graphene devices suggests the presence of supermoiré domain walls in all samples." (Sec. S8, p. 21)

**Internal evidence.** The main text (p. 5) says the poor quantization of these same features is "likely due to the sensitivity of states emanating from nonzero filling to twist-angle disorder". Both causes are offered; neither is tested.

**Literature.** Not checked.

**Alternatives.** Twist-angle disorder, ordinary disorder, contacts.

**Standard practice.** A test that separates domain walls from disorder (P-7).

**Strongest reading.** Features from ν = −4 are poorly quantized; the cause is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; Sec. S8
- **Would settle it:** Local imaging of the transport device, or nonlocal measurements.
- **Summary:** The observation does not single out domain walls, and the main text gives another cause.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07
- Registry changes made in this phase: none
