# Phase 3: Group A, Design, background and aim

### A-01: More absorber materials

**Check.** [9] (C-001, full text of the preprint) operates Si and TeO2 absorbers with a TES on a separate wafer; TeO2 was read out without TES processing on the crystal. The claim is a design property and nothing contests it.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Cited first measurement reads Si and TeO2 with a separately fabricated TES.

### A-02: Tested on various targets

**Check.** [9] reports Si (87.8 eV) and TeO2 (193.5 eV) (C-001); [13] reports a NaI remoTES with 0.441 keV baseline resolution (C-006, abstract).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Si and TeO2 in [9]; NaI in [13].

### A-03: TES resolution and deployments

**Check.** Consistent with the 1.36 eV and 0.36 eV results opened for C-02. [1] and [2] were checked as records only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard background; records match, sources not opened.

### A-04: NaI incompatible with W deposition

**Check.** NaI is strongly hygroscopic and mechanically soft; wet lithography is not compatible with it. No evidence in the paper is needed beyond the statement.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Established material properties of NaI.

### A-05: Reproducible, scalable TES production

**Claim (verbatim).** "(iii) it enables scalable and reproducible TES fabrication on dedicated chips, facilitating wafer-level mass production for large-scale detector arrays." (§2, p. 3)

**Internal evidence.** No yield, device-to-device spread or wafer-level data appear. §4 uses one detector per collector.

**Literature.** [11] (record matches, not opened) is cited in §1 for the need for reproducibility, not as a demonstration.

**Alternatives.** Fabrication on a separate chip makes reproducibility plausible, but bonding and collector deposition on the absorber remain per-device steps.

**Standard practice.** Reproducibility claims need several nominally identical devices (P-17).

**Strongest reading.** Separate chips permit wafer-level TES fabrication; reproducibility of the assembled detector is expected, not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2, §4
- **Would settle it:** Baseline resolution and pulse shape of several nominally identical remoTES assemblies.
- **Summary:** No yield or reproducibility data; only one device per design.

### A-06: Initial phonon timescales

**Check.** Optical phonons in Si sit near 15 THz and decay on picosecond scales; acoustic phonons further down the cascade live much longer. [17], [18] concern optical phonons (records match; not opened). Nothing later depends on the number.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches known optical-phonon physics in Si (up to about 15 THz); not load-bearing.

### A-07: What sets boundary resistance

**Check.** Acoustic/diffuse mismatch plus interface condition is the standard account. Records of [20], [22], [23] match; content not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard Kapitza-resistance physics.

### A-08: Al heat capacity negligible

**Check.** With Δ/k_B ≈ 2.1 K and T ≈ 20 mK the BCS factor exp(−Δ/k_BT) is of order e^−100, so the statement holds.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Electronic heat capacity of superconducting Al is exponentially suppressed far below Tc.

### A-09: Al coupling larger than Au, Cu

**Check.** The source's table gives λ(Al) = 0.43 (DFT and experiment), λ(Au) 0.18/0.15, λ(Cu) 0.20/0.14 (C-002). This is a normal-state, high-temperature quantity; it does not give the millikelvin coupling of a superconducting film (see F-05).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited calculation gives λ = 0.43 for Al against 0.15-0.20 for Au and Cu.

### A-10: Aim of the work

**Check.** §4.1 addresses collector-to-TES and §4.2 absorber-to-collector. No thermal boundary resistance or conductance is extracted anywhere, so 'aimed at' is the most that holds; the wording claims no more.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Measurements on both interfaces are reported; no boundary resistance is itself measured.

## Group A summary

- Verdicts: 9 Supported, 0 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
