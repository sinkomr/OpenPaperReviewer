# Group F: Cited statements, sample preparation and reporting

### F-01: TaP prepared according to Ref. 34

**Check.** Ref. 34 (full text read, C-003): "We successfully obtained centimeter-sized single crystals of TaP using the vapor transport method." The sentence is a pointer to a growth route; the crystal's dimensions, contacts and orientation are not given in either paper for this sample (SI p. 16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-003
- **Summary:** Ref. 34 describes the TaP crystal growth the sentence points to.

### F-02: Large anomalous Nernst response in Co2MnGa

**Check.** Ref. 25 (full text, C-002) reports about 6.0 µV/K at room temperature in Bridgman-grown bulk crystals. The paper's sample is a 30 nm sputtered film, for which no value is quoted, so the statement is supported for the compound in bulk.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** Ref. 25 reports a large bulk anomalous Nernst coefficient for Co2MnGa; film values are not given.

### F-03: Token totals

**Claim (verbatim).** "The recorded usage totaled approximately 2.75 billion tokens, of which 97.5% were cached input, 2.3% uncached input and 0.2% output." (SI p. 16)

**Check.** Calculation from SI Fig. 8c: 2.753 B + 0.06478 B + 0.00700 B = 2.8248 B; from Fig. 8a: sum of the eleven bars = 2,824.5 M (656.0 + 650.9 + 560.6 + 439.6 + 199.6 + 131.3 + 73.5 + 72.9 + 22.4 + 17.5 + 0.244). The percentages are right for a total of 2.82 B (2.753 / 0.975 = 2.824 B). "2.75 billion" is the cached input alone. The error does not affect any conclusion.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI Fig. 8a and 8c; SI p. 16
- **Summary:** The total should read about 2.82 billion; 2.75 billion is the cached input only.

### F-04: The evidence archive

**Check.** The archive is described as "preserv[ing]" software, records and scripts. No repository, identifier or access route is given in the paper, and none was supplied; no data or code availability statement exists (P-1, P-2). The statement cannot be checked from what is available. The reproducibility of the agent decisions also depends on information not given: the model is named "OpenAI Astra Ultra" with no version or settings (SI p. 16).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: SI p. 16
- **Would settle it:** A public archive identifier and the model version and settings.
- **Summary:** The archive is described but not supplied, and no availability statement is given.

## Group F summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
