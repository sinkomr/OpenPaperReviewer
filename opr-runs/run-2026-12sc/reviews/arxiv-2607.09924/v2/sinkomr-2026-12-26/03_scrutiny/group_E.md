# Phase 3: Group E, NMR and spin fluctuations

### E-01: Knight shift follows susceptibility

**Check.** Fig. S6b gives a straight K–χ line with slope −3.9 kOe/μB (recomputed −3.89), and Fig. 2d has its extremum near 30 K where χ peaks.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.5; Fig. 2d, S6b
- **Summary:** Linear K–χ with negative slope.

### E-02: orbital shift value

**Claim (verbatim).** "We estimated the hyperfine coupling constant Ahf = (−3.9 ± 0.1) kOe/μB and K0 = 0.011 % by fitting the data" (p.38, Disc. S6)

**Internal evidence.** The line in Fig. S6b reaches χ = 0 at K ≈ +0.11 %. Fig. 2d agrees: its minimum of −0.39 % equals the lowest K in Fig. S6b, about −0.28 %, minus 0.11 %. The text says K0 = 0.011 %.

**Literature.** Not citation-dependent.

**Alternatives.** None: a reading of the paper's plot.

**Standard practice.** P-7.

**Strongest reading.** K0 ≈ 0.11 %, which is what Fig. 2d evidently used.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. S6b, Fig. 2d, p.38
- **Would settle it:** Correct the number.
- **Summary:** Plots imply K0 ≈ 0.11 %, ten times the text value.

### E-03: similar temperature dependence of K and 1/T1T

**Claim (verbatim).** "The similar temperature dependence of Kspin and 1/T1T suggests predominant ferromagnetic spin fluctuations in nature." (p.5; Fig. 2d,e)

**Internal evidence.** Both have a broad extremum at 30–50 K. Above 70 K they differ: |Kspin| falls from about 0.33 % to 0.08 % while 1/T1T stays near 0.6 (sK)⁻¹ within its errors.

**Literature.** The Korringa framework is that of [C-007].

**Alternatives.** A q-independent or finite-q contribution to 1/T1 that does not follow χ(0).

**Standard practice.** The Korringa ratio (E-04) is the quantitative form of this argument.

**Strongest reading.** Below about 70 K the two rise and level together, consistent with q = 0 enhancement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d,e
- **Would settle it:** Plot 1/T1T against Kspin.
- **Summary:** Similarity holds only at low temperature.

### E-04: Korringa parameter value

**Claim (verbatim).** "α … decreases when cooling and levels off below 100 K till 1.6 K at α ~ 0.15, evidencing enhanced ferromagnetic fluctuations" (p.5; Fig. 2e inset)

**Internal evidence.** With the paper's definition and γN for 69Ga (10.2192 MHz/T), S = 4.57×10⁻⁶ sK. At 30 K (1/T1T ≈ 0.82, K = 0.392 %) α = 0.24. With the 71Ga value (12.9847), α = 0.151, and the inset is reproduced at 30, 100 and 250 K (0.15, 0.28, 1.74). The Methods say 1/T1 was measured on 69Ga.

**Literature.** The definition matches [C-007], which also warns that for transferred coupling to localized moments the crossover is 1/4 rather than 1.

**Alternatives.** Either the 71Ga constant was used with 69Ga data, or the data are 71Ga and the Methods are wrong.

**Standard practice.** P-13.

**Strongest reading.** α is below 1 at low temperature; for 69Ga data it is about 0.24, not 0.15.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5, p.14, Fig. 2d,e; C-007
- **Would settle it:** State the isotope of the 1/T1 data and recompute α.
- **Summary:** α uses the 71Ga constant although 69Ga data are stated.

### E-05: Wilson ratio

**Claim (verbatim).** "one can obtain the Wilson ratio … resulting in RW ~ 3.7 … strong spin correlations and significant spin fluctuations" (p.4–5)

**Internal evidence.** 72,900×0.0062/121 = 3.7 recomputes. The 0.0062 emu/mol is χ−χ0, with a fitted χ0 = −8.2×10⁻⁴ that includes more than core diamagnetism and the holder is removed separately. Without that subtraction χ ≈ 0.0054 and RW ≈ 3.2. The low-temperature curve also has a small upturn.

**Literature.** Ref. 31 was not opened by its own identifier; the same authors' definitions were read in [C-008].

**Alternatives.** Van Vleck and orbital terms inside χ raise RW.

**Standard practice.** An uncertainty or a spin susceptibility from Kspin would be expected (P-2).

**Strongest reading.** RW is about 3–4, well above 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.4–5, Fig. 2a, Supplementary Discussion S2
- **Would settle it:** Give RW with a range for the χ0 treatment.
- **Summary:** RW > 1 holds; 3.7 depends on the χ0 subtraction.

### E-06: Stoner Z near other nearly ferromagnetic metals

**Claim (verbatim).** "Z(Mo4PtGa17) ~ 0.73, comparable to other nearly ferromagnetic Fermi liquids … in the vicinity of ferromagnetism" (p.5)

**Internal evidence.** Z = 1 − 1/3.7 = 0.73 (0.69 with RW = 3.2).

**Literature.** [C-008] gives Z = 0.88 and 0.89 for YFe2Zn20 and LuFe2Zn20, 0.83 for Pd and 0.75 for YCo2, as quoted.

**Alternatives.** RW includes mass renormalization on both sides, so Z is a rough measure.

**Standard practice.** Adequate for a comparison.

**Strongest reading.** Z is near YCo2 and below Pd.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.5; C-008
- **Summary:** Benchmarks check out and Z is comparable to the lower ones.

### E-07: dominant ferromagnetic fluctuations

**Claim (verbatim).** "Thermodynamic, transport and NMR measurements reveal … dominant ferromagnetic spin fluctuations near a ferromagnetic instability." (Abstract)

**Internal evidence.** RW ≈ 3–4, a negative hyperfine K tracking χ, and α ≈ 0.24 at low temperature (E-04) all point to enhanced uniform susceptibility. There is no order, θCW is negative, and Z ≈ 0.7.

**Literature.** [C-007] uses α < 1 as the sign of ferromagnetic correlations for on-site coupling; for transferred coupling the line is 1/4, which 0.24 only just passes.

**Alternatives.** Finite-q fluctuations filtered at the Ga1 site. The paper says inelastic neutron scattering is needed.

**Standard practice.** The accepted NMR and thermodynamic indicators are used.

**Strongest reading.** Low-temperature spin fluctuations are Stoner-enhanced with a ferromagnetic character; how near an instability is not quantified.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a,d,e; C-007
- **Summary:** RW and Korringa ratio indicate ferromagnetic enhancement, with margin smaller than stated.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-04, E-05
- Registry changes made in this phase: headline flags set to no where neither title nor abstract states the claim (among B-02, C-01, C-04, C-06, C-07, D-06, D-10, E-03, E-04); no splits or merges
