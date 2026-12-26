# Phase 3, Group E: Background, significance, availability

### E-01: other crosstalk mechanisms

**Check.** Kosen et al. report PCB-level and wirebond contributions [C-002]. Song et al. find that, besides on-chip routing, coupling through the package volume (whose resonances are the box modes) dominates at large distances [C-003]. Refs. [13] and [14] were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard background; the two sources opened support it.

### E-02: parasitic capacitances neglected but exploitable

**Claim (verbatim).** "parasitic capacitances, which are often neglected during the design of superconducting quantum processors, influence crosstalk and can be exploited to mitigate it." (Sec. I)

**Internal evidence.** Influence follows from Sec. II and the fits; exploitation is shown only in the model (D-01).

**Literature.** Earlier work treats stray drive paths explicitly [C-001, C-003]; how often designers neglect them is not quantified.

**Alternatives.** Not applicable.

**Standard practice.** Cite the earlier treatments (P-14).

**Strongest reading.** Parasitic capacitances influence crosstalk and may be usable to reduce it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Secs. III, IV; C-001
- **Would settle it:** as for D-01.
- **Summary:** Influence is supported; exploitation is not yet demonstrated.

### E-03: data availability

**Claim (verbatim).** "All relevant data and figures supporting the main conclusions of the document are available on Zenodo [24]." (Data availability)

**Internal evidence.** The deposit holds data, the fitting notebook and numerics [C-007] (P-1). Its saved fit outputs differ from Table I. XY2: target islands 109.8 and 94.8, coupler 29.3, victim 2.66 and 9.97 aF, against 122.1, 105.6, 29.5, 2.5, 10.3. XY1: target 86.2 and 128.7, victim 2.5 and 7.3, coupler 15.7 aF, against 96.6, 145.4, 2.3, 7.7, 18.4. Fit weights, hand-chosen data slices and the 0.96 plotting factor are not described in the paper (P-2, P-7). The saved reduced chi-square values are 4890 (XY1) and 127 (XY2). The saved sets give nearly the same effective drive ratios as Table I (within about 1 % for XY1 and 8 % for XY2) and nulls within 0.012 GHz, so the difference lies mainly along the undetermined directions of C-01.

**Alternatives.** Saved outputs may predate the final run.

**Standard practice.** A script that regenerates Table I and the figures.

**Strongest reading.** Data and code are public; the saved outputs do not reproduce the Table I numbers, though they give nearly the same curves.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007
- **Would settle it:** a deposit version whose run reproduces Table I, with the processing described.
- **Summary:** Deposit exists; saved outputs differ from Table I.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
