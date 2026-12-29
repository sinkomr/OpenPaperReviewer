# Group A: Background, device and processing

### A-01: earlier reports of proportional and derivative-like gate excitation

**Check.** Refs 10, 12, 13 and 18 describe derivative-like response to a gate drive [C-006, C-007, C-008, C-010]. Ref 14 reports two reflectance dips after a 0.5 ns square pulse and its text does not describe a derivative waveform [C-009]. Refs 16 and 17 are optical imaging studies whose traces are single lobes, in places with an opposite-sign swing, and do not state that the signal is proportional to the input [C-004, C-005]. Both behaviours are reported in the set as a whole.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Both waveform types appear in the cited work, though not every reference shows the type it is cited for.

### A-02: what determines the waveform remains unclear

**Claim (verbatim).** "However, what determines whether gate excitation produces a waveform proportional to the input voltage or its time derivative remains unclear." (p. 1)

**Internal evidence.** Asserted.

**Literature.** The paper's own ref 20 gives the lumped-capacitor coupling amplitude iωC_X/(σ_xy + iωC_X), which is differentiating for ωC_X ≪ σ_xy and frequency independent in the opposite limit [C-001]. That is the form of Eq. (3), so the controlling parameter was already written down.

**Alternatives.** An experimental demonstration that a gate bias moves a device between the two limits can still be new; no earlier one was found, and no systematic search was made.

**Standard practice.** A novelty statement should say what the earlier model already predicts (P-6).

**Strongest reading.** A bias-tuned experimental study of which limit applies had not been identified; the governing parameter ωC/σ_xy was known.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 1; C-001
- **Would settle it:** a sentence stating what ref 20 predicts for a capacitively coupled gate and what is new beyond it.
- **Summary:** The parameter separating the two limits is already in the paper's own ref 20; the bias-tuned demonstration is what is new.

### A-03: ohmic excitation is proportional to the input

**Check.** This is the usual description of voltage injection through a contact; ref 8 uses it for time-of-flight injection [C-003]. Ref 9, read as an abstract, injects by ohmic pulse and measures velocity, amplitude and broadening [C-002]; it does not by itself show frequency independence. The paper does not test it, and uses it as the reference in Eq. (2).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard picture of contact injection, assumed and not tested here.

### A-04: pinch-off voltage

**Check.** No pinch-off trace is shown. Figs. 2(a) and 2(b) change abruptly between V_off = −0.1 and −0.2 V, which brackets −0.15 V.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the jump in Fig. 2 between −0.1 and −0.2 V.

### A-05: crosstalk subtraction

**Check.** Reversing B to isolate direct coupling uses the chirality and is a sound control. The subtracted gate transmission extrapolates to near zero at low frequency (Fig. 2(b)), as expected for capacitive excitation. The raw and crosstalk traces are not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** A chirality-based null measurement, adequate for the purpose.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-03
- Registry changes made in this phase: none
