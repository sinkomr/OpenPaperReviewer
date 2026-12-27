# Phase 3: Group C, Quantitative QK analysis

### C-01: Mean QK dipole

**Claim (verbatim).** "corresponds to an effective electron-hole separation of about 0.36 nm, approximately 55% of the interlayer spacing d0" (p. 6, Fig. 3b,d)

**Internal evidence.** The P3 branch falls from about 1.551 eV at -0.09 V/nm to 1.507 eV at +0.032 V/nm, a slope of 0.36 eV nm/V. 0.36/0.65 = 0.55.

**Literature.** Ref. 34 finds about 0.3 e·nm for an indirect exciton in 3R-MoS2 [C-005].

**Alternatives.** The number scales directly with the definition of Eex (field in hBN or in WSe2), given only in the Methods.

**Standard practice.** No uncertainty is quoted (P-3). (P-3, P-5, P-16)

**Strongest reading.** About 0.36 nm in the paper's field convention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Summary:** Slopes read from Fig. 3b agree; field convention unseen.

### C-02: Field-dependent effective dipole

**Claim (verbatim).** "Both exhibit an overall increase with Eex , consistent with continuous redistribution of Q-valley electron weight while the K-valley hole remains in the top layer" (p. 6, Fig. 3d)

**Internal evidence.** μ_eff rises from about 0.32 to 0.40 nm for both replicas. A 10-point mean of adjacent-point slopes is in effect a two-point difference over ten steps, and neighbouring points are correlated.

**Literature.** A delocalized, polarizable Q state is consistent with ref. 46 [C-009].

**Alternatives.** A nonlinear gate-to-field calibration or field-dependent screening would act similarly; a second sweep or the AB interval would test it. The sign agrees with electron weight moving away from the top-layer hole as Eex increases.

**Standard practice.** Only one sweep and one interval are shown. (P-7, P-9)

**Strongest reading.** The trend is shown; the mechanism is consistent with it, as worded.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d
- **Summary:** Rise is visible and its sign fits the model.

### C-03: Built-in field and potential

**Claim (verbatim).** "we obtain Ein ≈ 0.091 V/nm, corresponding to an interlayer potential difference of 59.2 mV." (p. 6-7, Fig. 3b)

**Internal evidence.** 64.7 meV / (2 × 0.36 nm) = 0.090 V/nm; × 0.65 nm = 58 mV. The quoted 0.091 and 59.2 mV follow if μ/e ≈ 0.356 nm.

**Literature.** Ref. 39 obtains 0.102 V/nm and 66.3 mV optically for R-stacked WSe2 [C-007], 12% higher; the paper does not compare.

**Alternatives.** Field convention and d0 scale the result directly.

**Standard practice.** No uncertainty is given; three significant figures are not supported by any stated error budget (P-3). (P-3, P-4, P-16)

**Strongest reading.** About 0.09 V/nm and 59 mV in the paper's convention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b; C-007
- **Summary:** Arithmetic follows from the stated inputs.

### C-04: Agreement with transport, KPFM, theory

**Claim (verbatim).** "This value agrees with estimates from transport and Kelvin probe microscopy 6,47 and from calculations 46" (p. 7)

**Internal evidence.** 59.2 mV is compared with values in the Supporting Information.

**Literature.** Ref. 6 gives about 55 mV [C-001]; ref. 47 shows steps of about 110 mV, twice the bilayer potential [C-010]; ref. 46 calculates 66 (61) meV for WSe2 [C-009].

**Alternatives.** None.

**Standard practice.** Uncertainties would let 'agrees' be tested. (P-17)

**Strongest reading.** Agreement within about 10%. The optical value of ref. 39, 66.3 mV [C-007], is not mentioned.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001; C-010; C-009
- **Summary:** Cited values are about 55 to 66 meV.

### C-05: Valence-band offset against potential

**Claim (verbatim).** "This value is close to the interlayer potential difference analyzed above." (p. 7)

**Internal evidence.** eps_os = e d0 |E(i-ii)| with E(i-ii) ≈ 0.090 V/nm. For mirror-related stackings and linear branches turning at ±Et, the offset between parallel branches is identically 2 μ Et. So delta-eps/(2μ), used for Ein, and the turning field are two readings of one quantity, multiplied by the same d0.

**Literature.** Ref. 39 quotes its potential (66.3 meV) and offset (55.9 meV) from two separate measurements that differ [C-007].

**Alternatives.** None.

**Standard practice.** Present it as a consistency check of linearity and mirror symmetry (P-17). (P-13, P-17)

**Strongest reading.** The two readings are consistent, which checks the model's geometry; it is not corroboration of either value.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6-7, Fig. 3b
- **Would settle it:** An independent determination, for example KPFM on this device.
- **Summary:** The two numbers are not independent measurements.

### C-06: Quantification of electronic structure

**Claim (verbatim).** "These results establish an exciton-based quantification of the electronic structure in ferroelectric WSe2" (Abstract)

**Internal evidence.** The paper gives μ, Ein, eps_os, g, δ0 and |E*|. Those from Fig. 4 carry uncertainties; μ, Ein, delta-eps and eps_os do not. The values reproduce from the figures to within the precision of reading.

**Literature.** Ref. 39 had quantified the potential and band offsets of this material optically [C-007]; the two potentials differ by 12%.

**Alternatives.** The values scale with the unstated field convention and with the assumed d0 = 0.65 nm.

**Standard practice.** An error budget and the field definition (P-4, P-16). (P-3, P-10, P-16)

**Strongest reading.** An exciton-based set of estimates for one device, which the claim as written allows; it is not a claim of priority or of a stated precision.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: pp. 6-8
- **Summary:** Parameters are extracted; several lack uncertainties.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
