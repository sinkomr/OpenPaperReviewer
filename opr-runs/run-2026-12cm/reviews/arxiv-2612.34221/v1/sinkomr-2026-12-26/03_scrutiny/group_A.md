# Phase 3: Group A: Background and method basis

### A-01: Prior transport identification

**Check.** Ref. 16 (read in full) reports a zero-field conductance step bounding the valley-polarized region in SIMOX wells, confirmed with 5.5 T oscillations [C-001].

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The cited transport study reports this.

### A-02: Capacitance probes thermodynamic DOS

**Check.** Eq. 2 is the standard relation between C_Q and dn/dμ; it holds with interactions included, when D is the thermodynamic (not single-particle) density of states. The latter distinction is taken up under D-04.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Thermodynamic relation; mobility does not enter in the low-frequency limit.

### A-03: Splitting at ordinary interfaces

**Check.** Ref. 16 states 0.2 to 2 meV for conventional Si MOS structures and finds a bias-linear splitting at the buried interface [C-001]. Refs. 2, 5, 7, 12-14 were not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the range stated in an opened source.

### A-04: SdH valley-fraction identification

**Check.** Ref. 15 could not be opened (publisher refused the page; no abstract in OpenAlex; only keywords naming Shubnikov-de Haas and valley splitting) [C-003]. Whether it reports valley-occupation fractions and tens of meV cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-003
- **Would settle it:** The full text of ref. 15, or a citation of the study that reports the fraction analysis.
- **Summary:** The cited source was not accessible.

### A-05: Zero-field conductance needs field check

**Check.** Ref. 16 confirmed its zero-field step with measurements at 5.5 T [C-001]. That this is 'limited evidence' is the paper's judgement, which is reasonable since a conductance step has several possible causes.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Ref. 16 did use field measurements for confirmation.

### A-06: Capacitance used for spin and valley gaps

**Check.** Ref. 23 (read as arXiv:cond-mat/0202505v2) extracts the valley gap at filling factors 1 and 3 from magnetocapacitance. It does not report a spin gap in silicon; spin gaps are mentioned only for GaAs work by others [C-004].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** C-004
- **Would settle it:** Cite a silicon spin-gap capacitance study, or drop 'spin'.
- **Summary:** Ref. 23 determines valley gaps, not spin gaps.

### A-07: Adequate response at 600 Hz

**Check.** Neither the loss nor any lower-frequency data are shown (P-25). An estimate makes the statement plausible: with sheet resistance Rs, R_eff about Rs*(L/W)/12, so Rs = 10 kohm gives R_eff = 1.7 kohm, and with C = 125 pF, omega*R*C = 3770 * 1.7e3 * 1.25e-10 = 8e-4. That estimate does not cover the localized regime near threshold.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** C and loss versus V_FG at two or three frequencies.
- **Summary:** The loss and frequency data are not shown.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
