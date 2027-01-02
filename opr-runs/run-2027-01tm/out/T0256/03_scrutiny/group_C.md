# Phase 3: Group C, Magnetotransport

### C-01: SdH and quantum Hall from about 0.5 T

**Check.** Rxx oscillations are visible from about 0.55 T. Figs. 3 and 4B show no Hall plateau below about 0.9 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4B
- **Summary:** Oscillations start near 0.55 T; Hall plateaus are visible only from about 1 T.

### C-02: Density from SdH and Hall agree

**Check.** The low-field slope of Fig. 4B gives about 1.95 to 2.0 x 10^11 cm^-2; n = ν e B/h for the resolved minima ν = 3 to 8 gives 1.83 to 1.96 x 10^11 cm^-2. The two separate values and their uncertainties are not quoted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 3, 4B; Table 1
- **Summary:** Plateau and minimum positions give 1.8 to 2.0 x 10^11 cm^-2, matching the Hall slope.

### C-03: Hall mobility 7.1 x 10^4 cm^2/Vs

**Claim (verbatim).** "a total Hall mobility of µ = 7.1 × 104 cm2V-1s-1" (Sec. IV A, p. 4; Sec. IV D, p. 8)

**Internal evidence.** With n = 1.9 x 10^11 cm^-2, 7.1 x 10^4 cm^2/Vs corresponds to a sheet resistance of 463 Ω, matching Rxx(0) ≈ 450 Ω only if L/W is about 1, which is not stated. Page 8 says about 10^5.

**Literature.** None cited.

**Alternatives.** Not relevant.

**Standard practice.** State device geometry and one value.

**Strongest reading.** The mobility is of order 7 x 10^4 cm^2/Vs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4 and p. 8
- **Would settle it:** Hall-bar W and L, and one value used throughout.
- **Summary:** The paper gives 7.1 x 10^4 once and about 10^5 once; W/L is not stated.

### C-04: Model reproduces Landau level occupancy

**Check.** Fig. 4B plateaus and Fig. 4A minima coincide above about 0.9 T, with fitted parameters (C-06). The statement is limited to occupancy; Rxx amplitudes are judged in F-03. Knobel et al. [C-002] is the source of the broadened-level model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4
- **Summary:** Plateaus and minima at ν = 2 to 5, 7 and 8 line up above 0.9 T.

### C-05: Missing ν = 6 and ν = 11 from level crossings

**Claim (verbatim).** "absence of SdH oscillations and quantum Hall plateaus corresponding to 𝜈𝜈 = 6 and 𝜈𝜈 = 11 in the experiment which is precisely reproduced in the calculated model" (Sec. IV B, p. 5; Figs. S1, S2)

**Internal evidence.** At ν = 6 (B about 1.25 to 1.31 T) both data and model show a maximum, which supports the claim. For ν = 11 the paper gives B = 0.62 T, but Table 1 lists a minimum at 0.62 T as ν = 12. With n = 1.9 x 10^11 cm^-2, ν = 11 falls at 0.71 T, where Fig. S3 has a minimum that Table 1 labels ν = 10; with the model's 1.8 x 10^11 it falls at 0.68 T, between minima. Table 1's own ν B spans 7.0 to 8.1 T, so labels at ν ≥ 9 are uncertain by about one.

**Literature.** None needed.

**Alternatives.** Unresolved spin or subband splitting, or overlapping oscillations of two subbands, also remove or shift low-field minima.

**Standard practice.** A fan diagram of measured minima, ν against 1/B, fixes the labels (P-6).

**Strongest reading.** The missing ν = 6 feature is reproduced by a crossing in the calculation.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Figs. S2, S3
- **Would settle it:** An index plot of all minima against 1/B with the density fixed from the Hall data.
- **Summary:** ν = 6 is clearly absent; the ν = 11 identification conflicts with Table 1 and the measured density.

### C-06: Agreement obtained with model parameters

**Check.** The parameters are listed openly, and the broadened Landau level transport model follows Knobel et al. [C-002]. How the values were chosen, and how Fig. 4 changes with them, is not stated. The offset of 3.8 meV is comparable to E_F minus the band edge (about 4.4 meV), so it matters.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 5; C-002
- **Summary:** The paper discloses the adjusted density, offset and broadenings.

### C-07: Transport lifetime consistency check

**Claim (verbatim).** "corresponds to a transport relaxation time of 𝜏𝜏~ℏ/𝛾𝛾ext = 2.6 ps, consistent with the value of 2.0 ps" (Sec. IV B, p. 5)

**Internal evidence.** ħ/0.25 meV = 2.6 ps; μ m/e with 7.1 x 10^4 and 0.054 m0 gives 2.2 ps. Both arithmetic steps are about right.

**Literature.** In Knobel et al. [C-002] the extended-state width accounts for the energy spread of conducting states; it is not introduced as a momentum relaxation rate.

**Alternatives.** The match in order of magnitude can be accidental.

**Standard practice.** Compare a Dingle-derived quantum lifetime with quantum widths, and the Hall lifetime separately.

**Strongest reading.** The chosen width corresponds to a time of the same order as the Hall transport time.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5; C-002
- **Would settle it:** Dingle analysis against field, compared with the level broadening used.
- **Summary:** The numbers are close, but γ_ext is an extended-state width, not a transport rate.

## Group C summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03, C-04, C-06
- Registry changes made in this phase: none
