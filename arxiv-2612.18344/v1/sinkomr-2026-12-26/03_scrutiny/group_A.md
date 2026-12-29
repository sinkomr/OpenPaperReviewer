# Phase 3: Group A, Samples and gate-stack fabrication

### A-01: HDP consumes more cap than ALD

**Claim (verbatim).** "the oxide deposition technique affects the consumption of the crystalline Si cap: high-density plasma (HDP) deposition promotes more complete cap removal" (Abstract; p. 3; p. 10; Conclusions)

**Internal evidence.** Table 1: A1 (HDP) 0 nm; A2 (HDP) < 2 nm; A3 (HDP) < 5 nm; B and C (ALD) < 2 nm. The HDP wafers span the whole range and one of them (A3) may retain more cap than either ALD wafer. P. 5-6 say A1-A3 were made with 'different Si cap consumption conditions', which are never stated. P. 3 says that in A1 'the Si cap was almost completely consumed before oxide deposition', and that A2 and A3 were set before deposition too, so the one capless wafer is not evidence of what HDP deposition removes. No pre-deposition cap thickness is shown for any wafer, and STEM of the ALD wafers is only in the missing supplement.

**Literature.** The same group's preprint of ref 21 says the cap in this flow is gradually consumed by repeated native-oxide formation and HF dips, and completely consumed after HDP SiO2 deposition [C-001]. Consumption therefore depends on steps other than the deposition method.

**Alternatives.** Different pre-deposition cleans, air exposure or starting cap thickness would give the same Table 1. Nothing in the paper holds these fixed between the HDP and ALD wafers.

**Standard practice.** A split in which wafers with the same measured incoming cap receive HDP or ALD, with cap thickness measured before and after (P-5, P-22). (P-5, P-8, P-11, P-22)

**Strongest reading.** An HDP-based flow, including steps before deposition, can end with no crystalline cap (A1). The paper reports more consumption with HDP than with ALD (p. 3, p. 10), but the available material does not show it: A2 (HDP) and B, C (ALD) share the bound < 2 nm.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Table 1; p. 3, 5-6; C-001
- **Would settle it:** A same-lot HDP/ALD split with identical pre-clean and cap thickness measured before and after deposition.
- **Summary:** A1's cap was mostly consumed before deposition (p. 3), A2 and A3 (HDP) keep cap, and no controlled HDP against ALD comparison is shown.

### A-02: ALD gives better thickness control

**Claim (verbatim).** "This limits the process control and results in a larger wafer-scale variation in oxide thickness for HDP compared with ALD" (p. 10, Fig. 5(a); Abstract)

**Internal evidence.** Fig. 5a: A1 spread about 1.2 nm peak to peak; B and C about 0.2 nm. One wafer per process.

**Literature.** Consistent with the expected behaviour of a self-limiting process; no source needed.

**Alternatives.** Ellipsometry model error would affect the three wafers' absolute values more than their point-to-point spread.

**Standard practice.** More than one wafer per process would show wafer-to-wafer control; not needed for the within-wafer statement. (P-3, P-15)

**Strongest reading.** As written, for the wafers measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a
- **Summary:** Ellipsometry at 21 points shows about -0.5 to +0.7 nm for HDP and about 0.1 nm for ALD.

### A-03: A1 ends with SiGe/SiO2 interface

**Check.** Fig. 1b shows no Si enrichment at the A1 interface, unlike A2 and A3. The ref 21 preprint reports the same for this flow. One lamella.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** STEM/EDX of A1 shows no Si peak under the oxide.

### A-04: Cap ordering A3 > A2 > A1

**Check.** The ordering is visible in Fig. 1b. Table 1 gives only upper bounds (< 2, < 5 nm) while the abstract says 2-5 nm; no measured values or resolution are given (P-22).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The ordering is visible in EDX; the thicknesses are only upper bounds.

### A-05: ALD samples keep a cap like A2

**Check.** The evidence is only in Supporting.pdf, which is not in the arXiv record.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 10, 14
- **Would settle it:** The supplementary STEM/EDX of wafers B and C.
- **Summary:** The ALD STEM/EDX is in a supplement that was not available.

### A-06: Plasma characteristics explain consumption

**Check.** Offered with 'may'. No ion energy or flux data; cap consumption also occurs in native-oxide/HF steps [C-001].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** A-01
- **Basis:** paper: p. 3; C-001
- **Would settle it:** A controlled split varying plasma power at fixed pre-clean.
- **Summary:** No plasma property is measured, and the premise is not isolated from other process steps.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: splits or merges, or none: none
