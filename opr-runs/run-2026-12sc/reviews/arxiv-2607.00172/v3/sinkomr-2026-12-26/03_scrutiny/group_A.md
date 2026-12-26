# Group A: Methods, calibration and availability

### A-01: Notch resonators are loss-dominated

**Check.** Fig. 8 shows Qc above Qi throughout (smallest margin D1, Qc about 8×10^4 against Qi 3.5×10^4), so Ql is set mainly by Qi. Zero-field Qi digitised from Fig. 8 agrees with Table I within a few per cent.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 8 shows Qc of about 0.8 to 3×10^5, above Qi for every design.

### A-02: Two-level systems are saturated

**Check.** Recomputed: hf/kB = 0.096 K at 2 GHz; tanh(hf/2kBT) = tanh(0.024) = 0.024 at 2 K, a roughly 40-fold suppression from the zero-temperature value. The claim is worded as an expectation; no power sweep tests it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Thermal polarisation at 2 GHz and 2 K is about 0.02, so resonant TLS loss is strongly suppressed.

### A-03: Inductance extraction validated

**Claim (verbatim).** "the low-frequency admittance-matrix fitting procedure accurately extracts inductance values in the range relevant to the superconducting spiral devices" (App. E)

**Internal evidence.** Fig. 6 and App. E: 99±2 nH against a nominal 100 nH part of 5 % tolerance.

**Literature.** Not needed.

**Alternatives.** An error in the affine background correction could shift L by a few per cent and still land inside the tolerance band.

**Standard practice.** A standard measured independently to better than the claimed precision, at more than one value (P-12).

**Strongest reading.** At one value near 100 nH the method agrees with the nominal value within the part's ±5 nH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: App. E
- **Would settle it:** Measure the reference part, or two or three parts, on a calibrated impedance analyser or with a full cryogenic calibration, and compare to 2 nH.
- **Summary:** One 100 nH part with 5 % tolerance checks the method to about 5 %, not to the quoted 2 nH.

### A-04: Inductance uncertainty of 2 to 3 nH

**Claim (verbatim).** "gives rise to a typical uncertainty of ±2–3 nH for these inductance measurements" (App. D)

**Internal evidence.** App. D gives the bond-wire term (4±1 nH; Eq. D1 recomputed gives about 0.7–0.8 nH/mm for 1–2 mm wires, so 4 mm is consistent). The other term, imperfect de-embedding, has no number. App. C: a complex affine correction is 'determined jointly with the circuit parameters' from the first cryogenic data set; its coefficients and their covariance with L are not given. A gain-like term and a series impedance can trade against each other.

**Literature.** None cited for the error budget.

**Alternatives.** A common offset in L from the correction would leave L(T) and L(B) shapes nearly unchanged but move Lg.

**Standard practice.** A cryogenic calibration, or a stated sensitivity of L to the correction (P-3).

**Strongest reading.** Point-to-point changes are smooth at well below 1 nH (Fig. 3b); the absolute value carries an uncertainty of at least the bond-wire 1 nH.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. D
- **Would settle it:** Refit with and without the affine correction, or with its coefficients varied within their covariance, and report the spread in L.
- **Summary:** The affine correction is fitted together with the circuit parameters and its effect on L is not shown.

### A-05: Formula used for geometric inductance

**Claim (verbatim).** "The geometric contribution Lg is calculated from the designed spiral geometry using the modified Wheeler expression [43, 44]" (App. A, Eq. A1)

**Internal evidence.** Eq. A1 is (µ0 n² davg/2)[ln(2.46/ρ) + 0.2ρ²].

**Literature.** Mohan et al. [C-001], read in full: this is their Eq. 2, the current-sheet approximation, with the circle coefficients of Table II (1.00, 2.46, 0.00, 0.20). Their modified Wheeler expression is Eq. 1, with coefficients (Table I) for square, hexagonal and octagonal layouts only.

**Alternatives.** None.

**Standard practice.** Name the expression used (P-13). Recomputing with din = dout − 2n(w+g) reproduces Table I's Lg within 1 %, so only the name is wrong.

**Strongest reading.** Lg is computed with the current-sheet expression.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: App. A, Eq. A1; C-001
- **Would settle it:** Rename the expression.
- **Summary:** Eq. A1 is Mohan et al.'s current-sheet expression for circles; their modified Wheeler formula is different and has no circular case.

### A-06: Effective self-capacitance in Table I

**Claim (verbatim).** "f0 is the resonant frequency, Cself is the effective spiral self-capacitance, and Qi is the internal quality factor" (Table I caption)

**Internal evidence.** Recomputed C = 1/[(2πf0)² L] with Table I's f0 and Lcalc: 50.2, 45.1, 48.1, 48.3, 31.1, 51.7 fF for D1–D6, matching the column. With Lmeas, D2 gives 43.9 fF (the text's 44 fF) and not 45. The table does not say which L was used, and only D2, D4 and D6 have a measured L.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** State the inputs and propagate their uncertainty (P-2): a 2 nH error on 113 nH alone is 0.8 fF, and the calculated-inductance formula has errors of several per cent [C-001].

**Strongest reading.** Effective capacitances of about 30–50 fF, given the calculated inductance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I; Sec. III; C-001
- **Would settle it:** State the L used for each row and give the propagated uncertainty.
- **Summary:** The tabulated values follow from the calculated, not measured, L, and ±1 fF leaves out that choice.

### A-07: Data availability

**Claim (verbatim).** "The data supporting the findings of this study are openly available in the University of Strathclyde’s Pure repository [42]." (Data availability)

**Internal evidence.** A dataset DOI is given.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** P-1: deposit of the data behind the figures, including D4–D6 temperature sweeps.

**Strongest reading.** The paper names a repository record. The host was refused by this session's network settings, so neither existence nor contents were checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Data availability
- **Would settle it:** Open the deposit and check that it holds the Fig. 3, 5 and 8 data, including D4–D6 versus temperature.
- **Summary:** The repository was not reachable from this session, so its contents were not seen.

## Group A summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-06
- Registry changes made in this phase: none
