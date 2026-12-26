# Group D: Model and interpretation

### D-01: Linear response of the orthorhombic strain

**Check.** Minimizing Eq. (1) gives φ = λε6/[a(T − T0)] at linear order and ε6 = σ6/C66(T), with C66 = C66,0(T − Ts^CW)/(T − T0) and Ts^CW = T0 + λ²/(aC66,0); Eq. (4) then has the form B + A/(T − Ts^CW). Re-derived, and the same as Ref. [25] [C-004].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard Landau result; algebra checks.

### D-02: The model explains the Curie–Weiss-like broadening

**Claim (verbatim).** "A mean-field model with bilinear nematoelastic coupling and spatially varying symmetry-breaking stress explains the Curie–Weiss-like broadening in terms of the renormalized orthorhombic compliance." (abstract)

**Internal evidence.** The model gives a width proportional to 1/C66 for a fixed stress spread, which has the observed Curie–Weiss form. It is not fitted quantitatively. Eq. (5) adds the background in quadrature while the data are fitted with a linear sum (poles move by 5–23 K between the two, B-04); the model's pole for a second-order transition is Ts, while the quoted pairs include 38/25 and 103/79 K; Δσ and λ are undetermined. The paper says the absolute value of T* can depend on the background and fitting range (Sec. IV, pp. 7–8), and claims an explanation of the form, not of the amplitude.

**Literature.** The elastic part is established [C-004]. Ref. [32] used the same reasoning for NaFe1−xNixAs [C-003].

**Alternatives.** Quenched compositional disorder giving a spread of Ts would also broaden the lowest points (A-03).

**Standard practice.** Fit the model as written, with the background fixed independently (P-18, P-20).

**Strongest reading.** As written, as a qualitative account.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (3)–(5), Sec. IV; C-004
- **Summary:** A sound qualitative account of the Curie–Weiss form; no quantitative test of pole or amplitude.

### D-03: The temperature-dependent width is governed by the nematoelastic response

**Claim (verbatim).** "the systematic doping evolution of T ∗ , the strong contrast between in-plane and c-axis responses, and the correspondence with elastoresistance in Ba(Fe1−x Cox )2 As2 show that the temperature-dependent part of εFWHM is governed by the nematoelastic lattice response." (Sec. IV, p. 7)

**Internal evidence.** Of the three supports, the doping evolution (B-04) and the shared trend with elastoresistance (B-05) hold; the c-axis contrast does not cover the relevant temperatures (B-06).

**Literature.** Refs. [31], [32] support the link in other pnictides [C-002] [C-003].

**Alternatives.** Splitting or a distribution of Ts near the transition (A-03).

**Standard practice.** A control covering the same temperatures (P-7).

**Strongest reading.** The doping dependence of the rise and its peak at Ts make a nematoelastic origin likely.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-06
- **Basis:** paper: Figs. 2, 3
- **Would settle it:** c-axis data from Ts to 250 K, or an overdoped non-nematic crystal measured in the same way.
- **Summary:** Likely, but the directional control offered is incomplete.

### D-04: The doping trends are strong evidence of quantitative information

**Claim (verbatim).** "The close parallel between the two doping trends therefore provides strong evidence that the strain-free in-plane d-spacing distribution carries quantitative information about the same underlying nematoelastic response." (Sec. IV, p. 7)

**Internal evidence.** Both quantities fall with x and agree within the plotted errors at most points (B-05). Many quantities here, including Ts, fall with x, so a shared trend alone does not test a quantitative relation. The elastoresistance error bars (±20 to ±35 K) are as large as the offset a test would need to resolve.

**Literature.** The model predicts a Larmor pole above the elastoresistance T* by the coupling shift of 30–40 K [C-001] [C-004]; the plotted curve through the stars passes close to the low-doping diamonds instead.

**Alternatives.** Any doping-dependent broadening that follows Ts would give a parallel trend.

**Standard practice.** Test the predicted relation between the two temperatures (P-20).

**Strongest reading.** The doping trend of the width is consistent with a nematoelastic origin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(f), Eq. (4); C-001, C-004
- **Would settle it:** Larmor T* − T0 against λ²/(aC66,0) from shear-modulus data, with uncertainties.
- **Summary:** Consistent trends, but not strong evidence of a quantitative link; the model's offset is not tested.

### D-05: A first-order transition explains Fe1.07Te

**Claim (verbatim).** "At zero field, the transition occurs before the Gaussian susceptibility can diverge. This provides a natural explanation for the absence of an extended Curie–Weiss-like regime in nominally strain-free Fe1.07 Te" (Sec. IV, p. 7)

**Internal evidence.** For Eq. (6) with u, v > 0 the transition is at R = 3u²/(16v) > 0, above the pole; the first sentence is right. The absence it explains is only that of a steep divergence (C-05).

**Literature.** First-order transition near 67 K confirmed [C-006]. The distortion there splits the two tetragonal axes (Fig. 1(b)), not the diagonal pair as in BaFe2As2 (Fig. 1(a)), so its soft channel is not C66; the paper calls Eq. (6) phenomenological and avoids a microscopic identification, but Eq. (7) reuses the compliance S66.

**Alternatives.** None needed for the first-order statement.

**Standard practice.** Name the elastic channel for each compound (P-21).

**Strongest reading.** A first-order transition can cut off the divergence before it becomes steep.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Figs. 1, 4(f), Eq. (6); C-006
- **Would settle it:** The unloaded and loaded comparison asked for under C-05.
- **Summary:** Theory sound; the observation it explains is narrower than stated.

### D-06: Eq. (7) captures the loaded Fe1.07Te data

**Claim (verbatim).** "This expression captures the main features of the pressure-applied Fe1.07 Te data." (Sec. IV, p. 8)

**Internal evidence.** Eq. (7) reads ε² = ε²bg + [Γ|g_hkl|S66Δσ]². The paper gives g_H00 = 1 and g_0K0 = −1, so |g| is the same and the equation predicts equal widths at (2,0,0) and (0,2,0) apart from the background. The text then explains the anisotropy by symmetry-preserving strain adding along the load direction; no such term is in Eq. (7). The observed difference, largely temperature independent (C-07), could only enter through ε_bg, which is not given. No fit of Eq. (7) is shown.

**Literature.** Ref. [31] shows anisotropic broadening under load [C-002]; that does not make Eq. (7) produce it.

**Alternatives.** An added A1g term with the correct cross-correlation could produce anisotropy.

**Standard practice.** Write the model that contains the feature claimed and fit it (P-4).

**Strongest reading.** Eq. (7) can describe a temperature-dependent growth common to both reflections; the anisotropy is explained only in words, outside the equation (Sec. IV, p. 8).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (7), Sec. IV text, Fig. 4(f)
- **Would settle it:** A version of Eq. (7) with the symmetry-preserving term, fitted to both reflections.
- **Summary:** Eq. (7) allows the common temperature dependence but gives no anisotropy, which the text supplies separately.

## Group D summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
