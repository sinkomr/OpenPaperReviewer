# Group C: Quasi-lumped design method

### C-01: A quasi-lumped design method is established

**Claim (verbatim).** "we have established a design method for quasi-lumped element filters, in which the maximum element size is relaxed to a quarter wavelength" (Abstract; Sec. II-D)

**Internal evidence.** Sec. II-D gives four steps; Fig. 5 (full-filter Sonnet) shows that the procedure reaches three designs with the targeted passbands, and Table IV gives their dimensions (totals recompute: 1168.8, 993.4, 807.7 µm). The fine-tuning step has no stated objective, search ranges or stopping rule.

**Literature.** Quasi-lumped filter design is an established idea; what is offered is a specific CPW workflow. No outside source was needed to judge that it produces designs.

**Alternatives.** The final responses could come mostly from the unspecified fine-tuning; the designs would still exist.

**Standard practice.** A method paper states the optimizer and compares the fast model with full EM (P-2, P-16); neither is done, which limits reproducibility but not the existence of the method.

**Strongest reading.** A workflow that yields simulated designs with elements up to about λg/4.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II-D; Fig. 5; Table IV
- **Summary:** The workflow demonstrably yields designs; optimizer details are missing.

### C-02: Systematic frequency and bandwidth shifts

**Check.** No numbers or figure give the size of the shifts or show the preserved bandpass shape; the attribution to neglected parasitics is hedged. The final designs reaching target show that the iteration converges, not how large the shift is.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II-D step 3
- **Would settle it:** A table or plot of input against realized f0 and BW.
- **Summary:** The shifts are asserted without values.

### C-03: Cascaded matrices cost less than full EM

**Check.** Multiplying precomputed 2×2 matrices is far cheaper than solving a whole filter in an EM code; no timings or accuracy comparison are given (P-16).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II-D
- **Summary:** Cost saving follows from the method, though unquantified.

### C-04: Better bandpass performance and lower crosstalk

**Check.** No baseline design, without the exhaustive search or from another method, is shown, so 'better' and 'reduced' have nothing to compare with.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II-D
- **Would settle it:** Responses before and after the search, with the metric.
- **Summary:** No comparison is shown.

## Group C summary

- Verdicts: 2 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01
- Registry changes made in this phase: none
