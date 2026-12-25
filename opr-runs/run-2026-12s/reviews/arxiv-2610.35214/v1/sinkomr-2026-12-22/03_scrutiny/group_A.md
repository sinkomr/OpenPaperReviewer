# Group A: Platform and measurement conditions

### A-01: Uniform heating

**Check.** A description of a commercial heater; no uniformity map is shown, and data extend to 1273 K, above the "∼1200 K" quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Methods
- **Summary:** Instrument description; uniformity is the maker's specification, not shown.

### A-02: Manufacturer calibration

**Check.** Ref. [7] (opened, C-001) refers to an already calibrated membrane and reports a PL/blackbody agreement of ±5 K. The calibration uncertainty is not given here; that gap is judged under E-03 and C-06.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Ref. [7] uses a pre-calibrated membrane with a blackbody cross-check; accuracy is not quoted here.

### A-03: Bare sample photodoping

**Claim (verbatim).** "High-power illumination induces photodoping in the absence of hBN encapsulation, precluding PL measurements on this sample." (Fig. 1 caption, p. 4)

**Internal evidence.** No spectrum from the bare sample shows photodoping. The Introduction offers analogy with "related molybdenum dichalcogenides" [14].

**Literature.** [14] (C-003) reports laser-induced changes in MoSe2 and MoS2, not WS2.

**Alternatives.** Laser heating or damage at 1 mW would also remove the neutral exciton.

**Standard practice.** A before/after PL pair would be normal (P-7). (P-7)

**Strongest reading.** Photodoping is plausible for bare WS2 but not shown here.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1 caption; C-003
- **Would settle it:** PL of the bare flake before and after 1 mW exposure.
- **Summary:** No bare-WS2 PL or before/after spectra are shown; [14] studied Mo-based monolayers.

### A-04: Encapsulation suppresses photodoping

**Claim (verbatim).** "Encapsulation of the TMD monolayer between hexagonal boron nitride (hBN) layers suppresses this photodoping effect [14]" (Introduction, p. 2)

**Internal evidence.** The claim is imported.

**Literature.** [14] (C-003) compares SiO2, h-BN and gold substrates for MoSe2 and finds no laser modification on h-BN or gold. It does not test encapsulation or WS2.

**Alternatives.** Its authors raise heat sinking as a possible cause, as well as charge transfer.

**Standard practice.** Citing a source for the case it tested. (P-7)

**Strongest reading.** hBN substrates reduce laser-induced doping in MoSe2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** A source testing encapsulated WS2, or the bare/encapsulated PL comparison.
- **Summary:** [14] shows suppression for MoSe2 on an hBN substrate, not for hBN encapsulation of WS2.

### A-05: Simultaneous, identical conditions

**Claim (verbatim).** "The hBN-encapsulated sample allows simultaneous Raman and PL measurements under identical laser conditions, since hBN encapsulation suppresses the photodoping" (Results, p. 4; Fig. 2 caption)

**Internal evidence.** Methods (p. 2): Raman ~1 mW; for PL of the encapsulated sample "the power was reduced to ≲10 µW to avoid photo-induced heating". The Fig. 2 caption says the two were "performed simultaneously". Both cannot describe the same acquisition. Fig. 1(d) is labelled 10 µW. The Methods give the true powers, and neither the Abstract nor the Conclusion rests on simultaneity, so correcting the sentence leaves them standing (self-heating is judged under E-03).

**Literature.** Not a literature question.

**Alternatives.** The spectra may have been taken in sequence at each temperature step, which the text does not say.

**Standard practice.** Power, order and dwell time per step (P-12, P-17). (P-12, P-17)

**Strongest reading.** Both signals were measured on the same sample, at powers 100 times apart.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, p. 2
- **Would settle it:** An acquisition log giving power and order of Raman and PL at each temperature.
- **Summary:** Methods give ~1 mW for Raman and ≲10 µW for PL, a hundredfold difference.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
