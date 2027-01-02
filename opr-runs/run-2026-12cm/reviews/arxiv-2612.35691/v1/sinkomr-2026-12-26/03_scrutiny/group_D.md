# Phase 3: Group D, motion correction

### D-01: Sequential scan skews times

**Check.** Slices are recorded 1/fps apart, so a moving body is sheared in time across z.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Slices are recorded 1/fps apart, so a moving body is sheared in time across z.

### D-02: Particle motion correction

**Claim (verbatim).** "To remove this bias, particle positions are temporally corrected so that all coordinates correspond to a common acquisition time." (App. F, p. 20)

**Internal evidence.** Eq. 12 is correct linear interpolation to t1 (checked: the weight is (ztot - z0)/(ztot + z1 - z0)). It assumes uniform velocity over 20 ms and a same-direction scan each cycle (Fig. 4 shows a sawtooth). No corrected-versus-uncorrected comparison and no moving benchmark; the translation test is static.

**Literature.** None cited.

**Alternatives.** Near an advancing tip particle accelerate and turn within a stack period, where linear interpolation errs.

**Standard practice.** Validate on a known motion at comparable speed (P-14).

**Authors' reply.** App. F states the assumption of locally linear motion, and Eq. 12 is standard interpolation. The assumption is stated; that the correction was never tested on a known motion is not, and the dynamic fields depend on it.

**Strongest reading.** The method removes the first-order time skew for motion that is linear over one stack.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: App. F, Eq. 12; Sec. 3.2
- **Would settle it:** A constant-velocity and an accelerating target imaged in dynamic mode, with and without correction.
- **Summary:** The interpolation is algebraically right for linear motion but never tested, and its effect is not shown.

### D-03: Surface motion correction

**Claim (verbatim).** "To remove the motion artifact, we apply the same temporal interpolation strategy used for particle motion correction." (App. G, p. 22)

**Internal evidence.** The weights in Eq. 15 are right for linear interpolation in time. Averaging signed distances of two displaced boundaries approximates the intermediate boundary only when the displacement is small against its radius of curvature. The sign of d is given oppositely in the text (p. 22) and in the Fig. 17 caption; the zero level set is unaffected.

**Literature.** None cited.

**Alternatives.** Crack-front shape could be rounded where the front moves far in 20 ms.

**Standard practice.** Show a surface before and after correction (P-14).

**Strongest reading.** A first-order correction of surface time skew for slowly moving fronts.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: App. G, Eq. 15, Fig. 17
- **Would settle it:** Corrected and uncorrected surfaces with the front displacement per stack.
- **Summary:** Eq. 15 is consistent for small front motion; interpolating distance fields is not tested for large motion.

## Group D summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: none
