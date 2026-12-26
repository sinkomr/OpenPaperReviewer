# Group A: Background physics and imported statements

### A-01: α, responsivity and loop gain

**Check.** Loop gain follows from Eq. 1. Responsivity also rises with loop gain but saturates as L/(L+1), so at large L the gain in responsivity is small; the claim as worded still holds. The textbook source [C-006] was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 1
- **Summary:** Follows from Eq. 1.

### A-02: Effective time constant

**Check.** Eq. 6 is the small-β_I, small-load-resistance form of the standard expression; the paper writes it as approximate, although it defines β_I just above. Judged from knowledge of the standard model; [C-006] not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. 6
- **Summary:** Standard limiting form.

### A-03: Two-body stability criterion

**Check.** Sonka et al. [C-002] give L < γ+1 plus a term they neglect, with γ the TES-to-heat-capacity conductance over G. Eqs. 7-8 match.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 7; C-002
- **Summary:** Matches the cited criterion.

### A-04: Excess noise is common

**Check.** Excess noise beyond the ideal terms is reported for Keck Ti TESs [C-005]. The cited source [6] only mentions such noise as future work [C-002], so a better citation is needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §2; C-005
- **Summary:** True, though ref. [6] only mentions it.

### A-05: Excess noise and transition sharpness

**Claim (verbatim).** "Previous studies have shown that this excess noise is correlated with the sharpness of the superconducting transition and can be reduced through TES transition engineering (§2, p. 4)"

**Internal evidence.** Asserted with one citation.

**Literature.** George et al. [C-003] show that structures on the TES lower α and loop gain. They attribute the excess noise in early prototypes to poorly coupled heat capacity and report no correlation of noise with α.

**Alternatives.** Excess noise from internal thermal fluctuation across a weak link would follow γ, not α.

**Standard practice.** A statement about noise needs a source that measured noise against α (P-11).

**Strongest reading.** Transition engineering lowers α and loop gain. The noise-sharpness correlation is not shown by the cited work; it is likely reported elsewhere in the literature, which was not verified here.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-003 full text
- **Would settle it:** A citation that reports excess noise against measured α.
- **Summary:** Ref. [7] shows α reduction, not the noise correlation.

### A-06: Purpose of the inverted process

**Claim (verbatim).** "an inverted TES fabrication process introduced to reduce magnetic pickup and improve fabrication robustness (§1, p. 2)"

**Internal evidence.** Asserted.

**Literature.** Ref. [5] could not be found or opened [C-007].

**Alternatives.** Not applicable.

**Standard practice.** A design statement needs an accessible source.

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: §1; C-007 not accessible
- **Would settle it:** A DOI or preprint for ref. [5].
- **Summary:** Only source not accessible.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-01, A-03
- Registry changes made in this phase: none
