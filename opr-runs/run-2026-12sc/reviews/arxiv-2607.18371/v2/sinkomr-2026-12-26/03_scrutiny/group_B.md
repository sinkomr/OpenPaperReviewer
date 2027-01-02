# Group B: Measured features

### B-01: Ic skew in 1L and 2L

**Claim (verbatim).** "We find that this Ic is modulated by the LP effect but is also distinctly skewed within each n ≠ 0 lobe." (p. 1; also p. 2)

**Internal evidence.** Recomputed from the deposited raw data [C-007]. Against lobe centres at 0.161 and 0.321 T, the R0/RN minimum sits at +0.034 T in 1L and -0.026 T in 2L; the centroids of (1 - R0/RN) are +0.027 and -0.012 T. In 1L the raw dV/dI peaks (±33 nA at 0.195 T) move the same way. These values are unchanged by removing the smoothing or by taking RN from 60 or 80 nA upward. No uncertainty on the shift is given in the paper; the field step is 5 mT.

**Literature.** A right skew of Ic was predicted for this geometry [C-001].

**Alternatives.** Field offset or remanence: the zero-bias resistance at high temperature is symmetric about the drawn centres to within about 0.008 T, which argues against it. Fluxoid metastability on one sweep direction: not tested.

**Standard practice.** P-21: the size of the skew is never quoted. P-6: the high-temperature data serve as a control.

**Strongest reading.** Ic is shifted to higher field in 1L (clear) and to lower field in 2L (smaller, shallow signal) in the main device at VG = 80 V.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 3c, 3d; C-007
- **Summary:** The 1L and weaker 2L shifts are present in the raw data and robust to processing.

### B-02: R0/RN similarly skewed

**Claim (verbatim).** "This ratio is similarly skewed" (p. 1)

**Internal evidence.** Fig. 3d reproduced from the deposit: minimum 0.26 at 0.195 T in 1L, 0.84 at 0.295 T in 2L [C-007].

**Literature.** Consistent with [C-001].

**Alternatives.** RN itself varies with field (about 690 to 870 Ω across 1L, minimum left of centre), but R0 alone is skewed the same way.

**Standard practice.** Robust to the RN window and to smoothing.

**Strongest reading.** The measured ratio is skewed as stated.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3d; C-007
- **Summary:** Reproduced from raw data.

### B-03: Skew of core critical temperature

**Claim (verbatim).** "the critical temperature Tc of the core, that is, the temperature above which the hybridized semiconductor becomes normal, mirrors the skewnesses of Ic , most prominently in 1L" (p. 2)

**Internal evidence.** No Tc is extracted; the evidence is the zero-bias map. In the unsmoothed data at 0.25 K the 1L minimum is at +0.031 T. In 2L the centroid shift is +0.003 T, i.e. none resolved [C-007].

**Literature.** Not applicable.

**Alternatives.** The 98 mT-wide filter named in A-02 broadens the map but does not create the 1L shift.

**Standard practice.** Define Tc(B) and plot it with an uncertainty.

**Strongest reading.** The low-temperature zero-bias resistance is skewed in 1L; a 2L skew of a core Tc is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-007
- **Would settle it:** Tc(B) extracted at a stated resistance threshold, for both lobes.
- **Summary:** Skew visible in 1L; none resolved in 2L; no Tc is extracted.

### B-04: High-temperature features symmetric

**Check.** At 0.8 and 1.1 K the zero-bias resistance centroids lie within 0.008 T of the drawn lobe centres (mostly within 0.003 T) [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2b; C-007
- **Summary:** Symmetric within a few mT in the raw data.

### B-05: Ic vanishes at lobe edges, one-sided metallic regions

**Check.** R0/RN is 0.96-1.01 from 0.085 to 0.11 T and from 0.245 to 0.255 T, matching the description. Sweep direction is not stated, and lobe transitions in full-shell wires can be hysteretic [C-002], so the one-sidedness is established for the sweep shown only.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; C-002; C-007
- **Summary:** Seen in the data for the one sweep direction measured.

## Group B summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
