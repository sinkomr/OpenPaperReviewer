# Group F scrutiny

### F-01: An automated pipeline

**Check.** Secs. 3 and 4 describe and run it on 24 datasets. Parameters may be re-set per dataset (Appendix B), so 'automated' means no per-event intervention.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The pipeline is described and applied.

### F-02: Successful correction and recovery

**Claim (verbatim).** "The proposed pipeline successfully corrects these events, allowing the recovery of affected data and enabling their use in subsequent CMB analysis." (Abstract)

**Internal evidence.** Figs. 9–11 show steps removed in a few detectors; Table 2 gives residuals below 0.4 σ for 9 jumps in 4 detectors. No success or failure fraction over the 648 events is given, no injected-jump test, and no power spectrum, map or noise estimate on corrected data. With 13 % of 2025 amplitudes well below the step (D-07), some corrections may leave large residuals.

**Literature.** No outside validation applies.

**Alternatives.** Failures could sit in the untested events; a real sky or drift change across a transition would be removed with the step (P-8).

**Standard practice.** Demonstrating recovery normally needs a truth test or a downstream metric (P-7, P-18).

**Strongest reading.** In the illustrated detectors the steps are removed to within the local scatter, which makes the data candidates for further analysis. Suitability for CMB analysis is not tested.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 4.2; Table 2
- **Would settle it:** Residual-step distribution over all events, an injection test, and the noise spectrum of corrected against jump-free data.
- **Summary:** Success is shown for examples, not measured; CMB usability is untested.

### F-03: Robust and scalable solution

**Claim (verbatim).** "the method provides a robust and scalable solution for flux jump mitigation in TES-based CMB experiments, improving both the accuracy of amplitude reconstruction and the reliability of event identification." (Sec. 5, p21)

**Internal evidence.** Scalable: run times of seconds per detector (Table C2). Accuracy: shown on examples only (E-04). Robust and more reliable identification: no parameter scan, false-alarm rate or miss rate (C-02, C-04, C-05).

**Literature.** None opened that tests this pipeline.

**Alternatives.** Performance may depend on per-dataset tuning.

**Standard practice.** Needs the truth test of C-05 (P-18).

**Strongest reading.** The method is computationally cheap and gives continuous timestreams in the examples shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Appendix B; Appendix C; Sec. 4
- **Would settle it:** Detection and residual statistics on data with known jumps, at fixed parameters.
- **Summary:** Scalability holds; robustness and reliability are not measured.

### F-04: Applies to other experiments

**Check.** No data from another instrument, and thresholds are in QUBIC ADU units.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5
- **Would settle it:** Run on another instrument's timestreams.
- **Summary:** Not tested elsewhere.

### F-05: Run time is low

**Check.** Table C2: 0.85 to 4.85 s per detector for 2.1×10^6 samples; for 15 affected detectors that is under about 75 s.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Table C2 shows seconds per detector.

### F-06: Jumps per dataset

**Claim (verbatim).** "on average, flux jumps affect approximately 15 out of the 256 TES, with each affected detector exhibiting around 5 flux jumps." (Appendix C, p23)

**Internal evidence.** 15 × 5 = 75 events per dataset, so about 750 for 10 datasets and 1050 for 14. Figs. 7 and 8 hold 291 and 357 events, about 29 and 26 per dataset (P-3).

**Literature.** Not needed.

**Alternatives.** The average might be over long observations only, such as the one timed in Table C2, or over detectors chosen differently; the text does not say.

**Standard practice.** State the event and detector counts per dataset.

**Strongest reading.** Affected detectors can show several jumps.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Appendix C; Figs. 7, 8
- **Would settle it:** A per-dataset table of affected detectors and events.
- **Summary:** Implies 2.5–3 times more events than Figs. 7 and 8 contain.

### F-07: Code is public

**Check.** The URL is printed. The repository was not opened: the request to attach it was refused by the session's permission control, so neither its availability nor its agreement with the text was checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p24
- **Would settle it:** Open the file at a tagged commit and compare it with Sec. 3.
- **Summary:** The code was not inspected.

## Group F summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
