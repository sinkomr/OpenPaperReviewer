# Group E: implications

### E-01: cooling burden and scalability

**Claim (verbatim).** "omission of semiconductor amplifiers reduces the burden on the cryogenic cooling system by orders of magnitude and improves the scalability and orbital-feasibility of nQL readout chains." (Sec. V)

**Internal evidence.** As in A-01, the drawn chain puts about 3 mW on 4.45 K against 10-15 mW for a HEMT. The pumps and bias are needed per chain. Both KTWPAs were run at 0.05 K, a stage that missions with 4-6 K coolers do not have; Sec. I cites 4 K operation of one KTWPA [C-003].

**Authors' best reply.** Removing the HEMT does remove 10-15 mW, and better feeds are proposed. But the pumps and biases that replace it put about 3 mW on 4.45 K, so the net saving of the built chain against a semi-QARC is a factor of about 4 to 6.

**Strongest reading.** A redesigned feed (superconducting bias, less pump attenuation or on-chip injection) could reach much lower heat; the demonstrated chain saves a factor of a few.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I; Fig. 5; C-003
- **Would settle it:** Heat budget and noise with both KTWPAs at the intended stage.
- **Summary:** Orders of magnitude apply to the chips, not to the built chain.

### E-02: nQL without semiconductor amplifier

**Check.** Fig. 3(a) shows QARC excess of about one quantum near 6.3-7.5 GHz. Even with the factors of B-02 this stays at a few quanta or less, the paper's sense of nQL.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The qualitative demonstration survives the analysis questions.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
