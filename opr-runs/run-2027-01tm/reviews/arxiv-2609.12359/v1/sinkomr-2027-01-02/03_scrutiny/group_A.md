# Phase 3: Group A, Samples and static SHG

### A-01: No resistivity curve or sample count is shown.

**Check.** No transport data, crystal count or crystal-to-figure mapping is shown (P-20). A 138 K peak for CVT crystals is reported in an opened source [C-003], so the value is ordinary.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2, no transport data shown
- **Would settle it:** The R(T) curve of the measured crystal.
- **Summary:** No resistivity curve or sample count is shown.

### A-02: Fig. 1b shows only noise for ZrTe5 next to clear ZnTe lobes.

**Check.** The ZrTe5 trace, scaled by 500, is irregular with no symmetric lobes, while ZnTe measured the same way shows them. The statement is about this sensitivity and this geometry (P-28).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** Fig. 1b shows only noise for ZrTe5 next to clear ZnTe lobes.

### A-03: The ZnTe value, Fresnel and absorption corrections behind the number are not given.

**Claim (verbatim).** "This comparison bounds the static second-order susceptibility of ZrTe5 near 800 nm to below 0.5 pm V−1." (p. 2)

**Internal evidence.** The noise in the x500 trace reaches roughly the ZnTe lobe radius, so the ZrTe5 intensity is below about 1/500 of ZnTe, an amplitude ratio below 1/sqrt(500) = 0.045. A bound of 0.5 pm/V then needs the ZnTe value times the ratio of optical factors to be about 0.5 x sqrt(500) = 11 pm/V (dimensionless ratio times pm/V). The paper states neither the ZnTe value used nor the correction for reflection geometry, absorption at 400 nm or Fresnel factors in the two materials.

**Literature.** The ZnTe reference [31] could not be opened from this environment; no value from it is used here.

**Alternatives.** A different ZnTe value or optical factor rescales the bound proportionally.

**Standard practice.** A bound of this kind normally lists the reference value and the conversion (P-26).

**Strongest reading.** The static SH intensity of ZrTe5 is at least several hundred times weaker than that of ZnTe in this set-up.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 2
- **Would settle it:** The ZnTe value, the optical factors and the noise level used in the conversion.
- **Summary:** The ZnTe value, Fresnel and absorption corrections behind the number are not given.

## Group A summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: A-02
- Registry changes made in this phase: none
