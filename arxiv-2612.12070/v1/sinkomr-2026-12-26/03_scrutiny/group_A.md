# Group A

### A-01: three devices

**Check.** S1 shows bulk data for D2 and edge maps for D3 (6 T, another refrigerator). Neither device has both, neither is inverted to c_q, gaps or α2D, and D2 shows MIM-Re peaks where D1 shows dips (S1: "peaks or dips at different fillings"). The qualitative features agree; quantitative results are from D1 only (P-10).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S1; S1
- **Would settle it:** Run the same inversion on D2 and report its gaps and α2D.
- **Summary:** Qualitative features recur; every quantitative result comes from D1.

### A-02: fractional states

**Check.** Fig. 1b shows resolved MIM-Im minima and MIM-Re structure at ν = ±1/3 and ±2/3 (also marked at thirds up to 8/3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Minima at the thirds are visible in Fig. 1b.

### A-03: conductivity-only model fails

**Claim (verbatim).** "This striking discrepancy indicates that the conductivity tensor alone cannot account for the MIM bulk response in the QH regime." (II, p. 3)

**Internal evidence.** Fig. 1e: data lie well inside the simulated dome, which is shown. The comparison uses a uniform σxx and one simulated geometry.

**Literature.** None cited for the failure itself.

**Alternatives.** Spatial averaging over regions of unequal σxx places points inside a dome; gain/offset calibration (s, b_Im are not quoted) and tip geometry move the dome; an added polarization branch (Fig. 3a) shifts it. None is tested against the added c_q. The c_q needed to explain the shrinkage is itself in conflict with graphene capacitance data (B-01).

**Standard practice.** A calibration on a sample of known σ with the same tip, and a quoted s and b_Im, would normally accompany this (P-5, P-9).

**Strongest reading.** The data do not lie on the single curve of the uniform-σxx model as computed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1e
- **Would settle it:** Quote s and b_Im and propagate them into the dome; test inhomogeneity averaging.
- **Summary:** Deviation from the simulated dome is shown; that a missing response-function term causes it is not isolated.

### A-04: MIM probes χ

**Claim (verbatim).** "We show that MIM probes the two-particle density response function through tip-sample Coulomb coupling." (Abstract; Eq. (1))

**Internal evidence.** Eq. (1)/(S2.3) follows from linear response with a point-charge tip and weak feedback. Checked: V_ts = e²Q∫GχG, I = −iωC_t V_ts, so Y = −iωe²C_t²∫GχG.

**Literature.** The paper states that Eq. (1) was derived earlier in Ref. 31; Wang et al. give such a linear-response framework [C-004].

**Alternatives.** Not applicable to a formal identity; its approximations (point tip, weak feedback) are stated.

**Standard practice.** Adequate for a theoretical relation.

**Strongest reading.** As written, within linear response.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (1), S2; C-004
- **Summary:** Standard linear-response relation, correctly derived.

### A-05: series RC network

**Claim (verbatim).** "In the bulk, the density response acts as a series network of resistors and capacitors set by the longitudinal conductivity and quantum capacitance, respectively" (Abstract; Eq. (3))

**Internal evidence.** Eqs. (S2.5)–(S2.11) and the drift-diffusion form (S3.5) give the same χ. Dimensions and the static limit (−c_q/e²) check.

**Literature.** This is the standard diffusive compressible response; quantum capacitance in series is textbook [C-001].

**Alternatives.** Hall terms drop out of a uniform axisymmetric bulk, as stated.

**Standard practice.** The relation is a derivation. Whether the values inverted from it are physical is judged in B-01.

**Strongest reading.** As a local long-wavelength model of a compressible diffusive sheet, the statement holds; the paper adds the polarizability term for insulators (p. 6).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (3), S2, S3
- **Summary:** The model relation is correct under its stated approximations; its quantitative use is judged separately.

### A-06: data availability

**Check.** The statement cites Zenodo doi:10.5281/zenodo.24331625 (Ref. 59). On 2026-12-26 the doi.org handle lookup returned "not found" (responseCode 100) and zenodo.org returned HTTP 404 for the record. The deposit may be embargoed or not yet published; its contents cannot be checked. No code is offered (P-1).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data Availability, Ref. 59
- **Would settle it:** Publish the Zenodo record, with raw line cuts, calibration constants and COMSOL files.
- **Summary:** The data DOI did not resolve on the review date.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-05
- Registry changes made in this phase: none
