# Phase 3: Group E

### E-01: unattended tomography by the same code

**Claim (verbatim).** "and drives an unattended electron tomography acquisition." (Abstract (sentence beginning 'The same code'); §3.2)

**Internal evidence.** §3.2 states that the series shown was acquired with NIMBUS v1, which did not write NeXus, and was converted afterwards (p.7). §1 describes v1.0.0 as lacking the vendor-agnostic control language and data layer (p.3). So the code this paper presents did not acquire the data. The v1 loop ran 29 projections without intervention after calibration and an operator teach pass (p.7). Fig. 4b draws the loop ending in an NXem record, which did not happen for this series.

**Literature.** The paper itself says automated tomography packages already exist, citing [12] (not read).

**Alternatives.** Not applicable to whether v1 ran; for 'the same code' the paper's own text rules it out.

**Standard practice.** P-5, P-6. A platform claim is demonstrated with the version being presented.

**Strongest reading.** An earlier release, NIMBUS v1, acquired a 29-projection tilt series unattended after setup. The present platform has not been shown to do so.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2, p.7; §1, p.3
- **Would settle it:** acquire one tilt series with v2.0.0 with acquisition-time NXem recording
- **Summary:** the series was taken with v1, not the presented code

### E-02: 29 projections without intervention

**Check.** Stated, with three frames in Fig. 4c. No log was examined; 'without operator intervention' follows calibration and teach steps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §3.2; Fig. 4c
- **Summary:** stated with frames shown

### E-03: usable range and projection count

**Check.** -65° to 65° in 5° steps is 27 projections, equal to 29 less the two ±70° frames.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §3.2
- **Summary:** arithmetic agrees

### E-04: reconstruction compensates missing wedge

**Check.** The method cited [44] (C-010) reports missing-wedge inpainting with an implicit neural representation. No settings, alignment residual, re-projection check or comparison with a conventional reconstruction is given for this data. Rough sampling limit: d ≈ πD/N with D ≈ 550 nm (read from Fig. 4c) and N = 180/5 = 36 gives ≈48 nm (C-014, unverified), larger than the small Au particles; a regularized method may do better, which is what needs showing. The strongest reading: the volume was reconstructed with that algorithm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d; C-010
- **Would settle it:** re-projection residuals, a held-out-tilt test and a SIRT comparison
- **Summary:** no validation of the reconstruction on these data

### E-05: Bayesian autofocus implemented

**Check.** No data on focus accuracy or dose. 'Dose-efficient' is unquantified.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2
- **Would settle it:** focus error against dose, versus the variance sweep
- **Summary:** no results; code not opened

### E-06: existing tomography packages cannot be modified

**Check.** Asserted without comparison. The claim covers 'existing' packages and vendor routines generally.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §3.2, p.6
- **Would settle it:** name the packages and the steps that cannot be replaced
- **Summary:** no evidence offered about other packages' modifiability

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
