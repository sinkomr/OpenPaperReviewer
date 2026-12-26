# Phase 3: Group A, Device, calibration and background states

### A-01: Heterostructure

**Check.** Stack and thicknesses are stated twice and agree with the gate-line slope of Fig. 6 (slope about −0.6 against 16/26 = 0.62).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b; Appendix A
- **Summary:** Fig. 1b and Appendix A describe the stack.

### A-02: Quality features

**Check.** Fig. 1c shows third and half fillings and sharp D-induced transitions; the n = 1 to n = 0 lines near 10 to 15 mV/nm are close to those in Supplementary Fig. 21 of [24] at 11.2 T [C-005]. No mobility or disorder width is quoted, so "ultra-clean" rests on these features.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c; C-005
- **Summary:** Fractional minima, sharp transitions and displacement-field scales match prior work.

### A-03: Daughter states

**Claim (verbatim).** "shallow σxx minima can be observed at ν = −3 + 7/13 and ν = −1 + 7/13 (see Appendix C, Fig. 8), that correspond to the predicted daughter states of a Pfaffian state" (p. 3; Fig. 8)

**Internal evidence.** Read at 900 dpi, each panel has a very shallow dip at the marked filling: about 0.003 e²/h at −0.46, and at −2.46 a dip comparable with the spread between the overlaid traces. The half-filling minima next to them are far deeper.

**Literature.** Ref. [24] reports daughter states near half-fillings in BLG and a Pfaffian/anti-Pfaffian alternation [C-005]; the assignment is consistent with it.

**Alternatives.** Mesoscopic fluctuations of similar size occur elsewhere in the same traces; they reproduce between neighbouring D values just as these dips do.

**Standard practice.** A daughter-state assignment normally uses a Hall plateau or a temperature dependence (P-10); neither is shown.

**Strongest reading.** Weak features exist at the two fillings; they are compatible with daughter states but do not identify them.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-005
- **Would settle it:** Rxy plateaus or activation data at the two fillings.
- **Summary:** Dips are at the noise level and only one daughter of the pair is seen.

### A-04: Gate conversion

**Claim (verbatim).** "Using the encapsulating top and bottom h-BN thicknesses dtg/bg and the dielectric constant of h-BN ϵ ≈ 3.4 allows converting (Vbg , Vtg ) into (ne , D)" (App. A, p. 7)

**Internal evidence.** With C = ε0 ε/d, d = 16 and 26 nm, ε = 3.4 and both gates at ±4 V, the formula D = [Ctg ΔVtg − Cbg ΔVbg]/2ε0 gives |D|max = 0.69 V/nm. The right panel reaches 0.20 V/nm, which equals (4/16 + 4/26)/2 V/nm, the formula with ε omitted. The ne axis reaches ±6.6 ×10¹² cm⁻², where the formula gives ±7.6 ×10¹². The sign of D in the right panel is also opposite to the formula (the corner Vtg = Vbg = −4 V plots at positive D). Separately, Fig. 12 implies a density scale 1.115 times ν eB/h (claim D-07).

**Literature.** Ref. [24] plots the same n = 1 to n = 0 transitions at similar D values [C-005], which suggests, on a different device, that the main-text maps use the formula as written.

**Alternatives.** Fig. 6 may plot the field inside h-BN rather than D/ε0, with a different ε or thickness for ne; the paper does not say so.

**Standard practice.** One stated conversion should reproduce every axis (P-5, P-14).

**Strongest reading.** The stack allows the conversion; Fig. 6 does not show the result of the conversion as written.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Appendix A; Fig. 6
- **Would settle it:** The conversion constants actually used for Fig. 6 and for the main-text D and density axes.
- **Summary:** The D axis of Fig. 6 is about 3.4 times smaller than the stated formula gives.

### A-05: Unquantized ν = −1 plateau

**Check.** With R = h/e² = 25.8 kΩ, C = 300 nF and f = 5 to 10 Hz, ωRC = 0.24 to 0.49, so |V/V0| = 1/√(1+(ωRC)²) = 0.90 to 0.97; the plotted 0.965 lies in that range. At h/2e² the same estimate gives under 3 % error.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Appendix B; Fig. 2c
- **Summary:** An RC estimate with the stated filter gives a deficit of the observed size.

## Group A summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
