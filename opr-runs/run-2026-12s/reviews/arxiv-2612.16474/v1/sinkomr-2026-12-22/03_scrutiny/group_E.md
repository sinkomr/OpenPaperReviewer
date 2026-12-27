# Phase 3: Group E, Alternative explanations

### E-01: Quantum limit excluded

**Check.** (ħ/e)(2π⁴n²)^(1/3) with n = 3.2e24 m^-3 gives 83 T (96 T for the 4e18 the SI quotes, with units written wrongly as cm²/Vs).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (S15), Table 2
- **Summary:** Recomputed B0 is about 83 T for 3.2e18 cm^-3, far above 9 T.

### E-02: Current jetting excluded

**Check.** Liang et al. give B_cyc = A/µ with A = 5 to 10 [C-001]; 5/0.05 m²/Vs = 100 T. A spine/edge voltage test was not done; at µB < 0.5 it is not needed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: SI-4.2, Table 2; C-001
- **Summary:** With µ ≤ 500 cm²/Vs, B_cyc = 5/µ is about 100 T.

### E-03: Inhomogeneity and percolation excluded

**Claim (verbatim).** "We can exclude this class of mechanisms because our negative magnetoresistance has a monotonic and well behaved dependence on temperature and polar/planar angle dependencies consistent with the chiral anomaly mechanism." (SI-4.3, p. 28)

**Internal evidence.** TEM covers tens of nanometres. ECV shows hole density varying with depth by factors of 1.5 to 4.

**Literature.** Refs. 72, 74, 79 not opened.

**Alternatives.** Depth-dependent parallel conduction.

**Standard practice.** A measurement aimed at it (contact permutation) (P-5).

**Strongest reading.** No direct sign of macroscopic defects is reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-4.3, Fig. 1(b), Fig. S1(c)
- **Would settle it:** Contact-permutation measurements on the same bar.
- **Summary:** Micrometre-scale defects are unlikely, but smooth angle and temperature dependence does not exclude inhomogeneity, and density varies with depth.

### E-04: 2D localization excluded by thickness

**Check.** With the stated L_T = sqrt(2 l_in l_el) and l = 9, l_φ = 30 nm one gets 23 nm (16.4 nm without the factor 2). Using 23 nm changes nothing.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: SI-4.5
- **Would settle it:** Correct the number.
- **Summary:** sqrt(2 × 30 × 9) is 23 nm, not 16.5; the conclusion that L_T is far below 300 nm stands.

### E-05: Magnetic impurities and Kondo excluded

**Check.** The precursors contain no magnetic element. SIMS for magnetic species is not reported, and R0 rises on cooling in the carbon films (Fig. S1(d)), which the text does not analyse for Kondo behaviour.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI-4.4, Fig. S1(d)
- **Would settle it:** SIMS for transition metals and a fit of the R(T) upturn.
- **Summary:** No magnetic element is among the precursors, but no impurity measurement is reported and the low-temperature upturn is not analysed.

### E-06: Impurity conduction excluded

**Claim (verbatim).** "Furthermore, like many of the other mechanisms in this list, there is a relative insensitivity of the effect to angle, which is inconsistent with our experimental observations and that of the chiral anomaly." (SI-4.6, p. 29)

**Internal evidence.** See C-10: 88 % of the C12 drop at 9 T is the same at φ=0 and 90°. The θ dependence mixes in orbital MR, which would occur with any isotropic negative mechanism.

**Literature.** Refs. 85 to 87 were not opened; the judgement rests on the paper’s data.

**Reply from the paper.** SI-4.6 also argues that impurity-conduction MR should shrink with doping (refs. 85-87, not opened; n-type Si and Ge). That second argument is not settled here: C_W rises, but C_W/σ0 does not (B-05).

**Alternatives.** Impurity-band or spin-related negative MR plus orbital MR reproduces both angle dependences.

**Standard practice.** Separate the isotropic part (P-17).

**Strongest reading.** The argument excludes only mechanisms that give no dependence on θ and no added orbital MR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a,e,f)
- **Would settle it:** Fit the θ and φ data jointly with an isotropic negative term plus orbital MR.
- **Summary:** Most of the negative MR here is itself insensitive to the in-plane angle, so angle insensitivity cannot exclude these mechanisms.

### E-07: PHE/AMR cannot come from jetting or orbital transport

**Claim (verbatim).** "whose characteristic angular and magnetic field dependence cannot be explained by current inhomogeneity [47–49] or conventional orbital magnetotransport alone [6–8]." (Results, p. 9)

**Internal evidence.** C0, described in the paper as conventional, shows cos²φ AMR and sin 2φ PHE of the same sign (Fig. 3(b)).

**Literature.** Liu et al. (ref. 55, cited by this paper) conclude that the PHE of NiTe2 originates from orbital magnetoresistance, using the parametric plot [C-009].

The NiTe2 field dependence is a B^1.41 power law, not the paper's form; the contradiction is of the general statement, mainly its angular part.

**Alternatives.** Orbital anisotropy (C0 itself).

**Standard practice.** Parametric test referred to ρ0 (P-15).

**Strongest reading.** Angular forms alone do not identify the origin; the parametric test of the orbit positions can help.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b); C-009
- **Would settle it:** The test of ref. 48 applied as D-06 describes.
- **Summary:** Orbital magnetoresistance can produce the same angular forms: the cited NiTe2 study says so, and carbon-free C0 shows both signals.

### E-08: Exceptionally weak orbital MR

**Check.** Orbital MR scales roughly as (µB)²: (0.05 × 9)² = 0.2 for C6, consistent with about 15 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c), Table 2
- **Would settle it:** Name the comparison.
- **Summary:** Out-of-plane MR of 5 to 15 % at 9 T is small, as expected for mobilities of 120 to 500 cm²/Vs, but "exceptionally" has no benchmark.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
