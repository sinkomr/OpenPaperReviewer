# Phase 3: Group D, Superconducting transition

### D-01: Tc is robust

**Claim (verbatim).** "we show that the superconducting critical temperature of YPtBi has a remarkable robustness, with little variation across this span." (Abstract; Fig. 4)

**Internal evidence.** Fig. 4a: midpoints 0.93-1.03 K. Fig. 4b,c: 0.57-1.13 K, a factor of two, with no clear trend against rho_0 or n. The Tc criterion and the meaning of the error bars are not stated. All data are resistive except two unexplained "AC-chi" points (one disordered, one high purity); none covers Ca or Nd crystals.

**Literature.** Standard YPtBi has a resistive Tc = 0.77 K with an ac-susceptibility diamagnetic response [4] [C-001]. Prior half-Heusler work checks impurity phases when claiming superconductivity [C-011].

**Alternatives.** A filament, surface layer or minority phase would give a resistive transition whose temperature does not follow bulk carrier density or disorder, which is the reported pattern. [26] reports surface gaps and a small susceptibility signal above the bulk Tc in YPtBi [C-005]. Nothing in the paper excludes this for doped or substituted crystals. Against it: the observed Tc is near the known bulk value and bulk response exists for standard crystals.

**Standard practice.** Bulk probe and Tc definition (P-12, P-13).

**Strongest reading.** The resistive transition temperature of these crystals lies between about 0.6 and 1.1 K without a systematic trend in rho_0 or Hall density.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4; C-001; C-011
- **Would settle it:** Heat capacity or large-volume-fraction Meissner signal on a Ca crystal near 3e20, a disordered and an (Y,Nd) crystal.
- **Summary:** Resistive transitions stay at 0.6-1.1 K with no trend; bulk superconductivity is not shown across the series.

### D-02: Normalized curves show no variation

**Check.** Midpoints range from about 0.93 K (Nd, Ca) to 1.03 K (disordered): small, about 10 %, but not zero.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Would settle it:** Tc values with criterion and uncertainty.
- **Summary:** Midpoints differ by about 0.1 K.

### D-03: No change with disorder

**Check.** Tc ranges from 0.57 to 1.03 K. No trend with rho_0 is visible, so "no systematic change" holds; "no change" does not, and rho_0 mixes scattering with carrier density (see D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** A stated Tc criterion and a fit of Tc against mobility or Dingle temperature.
- **Summary:** No trend, but the scatter exceeds several error bars.

### D-04: No change with carrier density

**Check.** No trend over 3.7e17 to 3.2e20 cm^-3. The (Y,Nd) points at 1.11 and 1.13 K have no counterpart in Fig. 4b, whose (Y,Nd) maximum is 0.93 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c
- **Would settle it:** A table of every crystal with rho_0, n and Tc.
- **Summary:** No trend; values spread 0.69-1.13 K and two (Y,Nd) points are absent from panel b.

### D-05: Range of insensitivity

**Check.** Fig. 4c starts near 3.7e17 cm^-3 (the 1.3e17 QO point of Fig. 1d has no Tc shown). A resistivity of 5 mOhm cm is not a scattering rate; by rho = m/(n e^2 tau) some Ca crystals may scatter faster (see D-06).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c; Fig. 1c,d
- **Would settle it:** Tc and mobility for the same crystals.
- **Summary:** Lowest density with a Tc point is 3.7e17; 5 mOhm cm is a resistivity, not a scattering rate.

### D-06: Span of disorder and density

**Claim (verbatim).** "By varying levels of disorder and carrier densities by nearly two and three orders of magnitude, respectively" (Abstract)

**Internal evidence.** Density: 3.2e20/3.7e17 = 865, "nearly three orders" holds. Disorder: rho_0 spans 0.07 to 5.2 mOhm cm (factor 70), but the low end is the high-density Ca crystals. With mu = 1/(n e rho_0) and tau = mu m*/e (m* 0.07-0.18), hbar/(k_B tau) is about 13-23 K (standard), 19-73 K (high purity), 67-127 K (disordered) and 50-270 K (Ca, crystals not paired in the paper). The scattering-rate span is then about a factor of 20, and the dirtiest crystals need not be the disordered ones.

**Literature.** No source needed; Drude relation.

**Alternatives.** None.

**Standard practice.** Disorder should be quantified by a scattering rate (P-16).

**Strongest reading.** Carrier density spans nearly three orders and residual resistivity nearly two; scattering rate spans roughly one to one and a half.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d; Fig. 4c
- **Would settle it:** Mobility or Dingle temperature for each crystal that has a Tc.
- **Summary:** The density span holds; the disorder span is a resistivity span that mixes in density.

## Group D summary

- Verdicts: 0 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
