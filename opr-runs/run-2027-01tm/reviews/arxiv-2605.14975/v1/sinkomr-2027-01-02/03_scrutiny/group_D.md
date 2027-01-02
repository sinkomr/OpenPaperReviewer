# Phase 3: Group D, Model inputs and calculation

### D-01: Ref. 5 model reproduces metal MOKE

**Claim (verbatim).** "While this model reproduces the magnitude of the MOKE signal observed in transition metals" (p. 1)

**Internal evidence.** Citation only.

**Literature.** Ref. 5: first-principles parameters do not match the data; agreement follows after the ac conductivity derivatives are changed by factors of 4 and 1/4 for Pt, with further fitted values for V [C-001].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** The model can be made to reproduce Pt and V with adjusted parameters.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001
- **Would settle it:** State that parameters were adjusted.
- **Summary:** Ref. 5 reproduces Pt and V only after adjusting first-principles energy derivatives (by factors 4 and 1/4 for Pt) and diffusion lengths.

### D-02: Calculation reproduces the x trend

**Claim (verbatim).** "As is evident, the calculation roughly reproduces the trend of the MOKE signal as a function of x." (p. 3; Fig. 4a)

**Internal evidence.** Fig. 4a (spin only): calculated/measured ≈ 1.7 (x = 0), 0.27 (0.12), 0.16 (0.20), 0.47 (0.28); calculated rises again at 0.28. With the orbital term (Fig. 7c) the shortfall for the alloys narrows to about 2× (0.12) and 3.5× (0.20), as p. 3 says it does. Fig. 7b: spin-only ηK/j at x = 0 is about +4 against measured −4.4 to −6.6; with orbital terms the total is about −1.5; at x = 0.12 it is about 0 against −2 to −3. The magnitude plot hides this; the l_o = 100 nm bar of Fig. 7b does reach the measured ηK at x = 0.

**Defence pass (Phase 7).** p. 3 states the magnitude shortfall itself, which on its own would be minor. The paper does not answer the unvaried ls, on which the agreement and the statement on p. 5 that the model 'can also account' for these films depend, so Major stands.

**Literature.** Ref. 32 supports a nearly constant σs [C-006].

**Alternatives.** ls is fixed at 18 nm (D-03) and only lo is varied. Ref. 23 found ls ≈ 2.3 nm in sputtered BiSb [C-004]; since the optically sampled accumulation scales roughly as ls^2 when ls is below the optical depth, that would lower the calculation by more than an order of magnitude (estimate, not computed).

**Standard practice.** No ls sensitivity is shown (P-22).

**Strongest reading.** The model gets order of magnitude at x = 0 and a falling trend, for an assumed ls.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a, Fig. 7a–c
- **Would settle it:** Compare θK and ηK separately with a measured diffusion length, including its sensitivity.
- **Summary:** The calculation falls from Bi to the alloys but rests on an unvaried diffusion length, and it misses ηK at the nominal lengths.

### D-03: Spin diffusion length source

**Claim (verbatim).** "ls for Bi (∼ 18 nm) was determined previously using transport measurements" (Appendix C, p. 7; also p. 3)

**Internal evidence.** p. 3 says 'estimated previously'; p. 7 says 'determined previously using transport measurements'.

**Literature.** Ref. 33 (read as arXiv:2011.06786v1) fits helicity-dependent photocurrent data with θSH and λs as fitting parameters; Table I lists λs = 18 nm [C-007]. Ref. 23 reports ≈ 2.3 nm for sputtered BiSb from spin-orbit torque thickness dependence [C-004].

**Alternatives.** The published version of ref. 33 was not opened and could differ.

**Standard practice.** A value carried from another film should be varied in the model (P-22).

**Defence pass (Phase 7).** p. 3 words it accurately ('estimated previously') and says 'We set ls ∼ 18 nm for all films'; the exponents of Tables I and II do not use the value. Correcting the method label in the Appendix leaves the conclusions as written; the sensitivity of the calculation to ls is carried by D-02. A photocurrent is read electrically, so 'transport' could be argued, hence Medium confidence.

**Strongest reading.** 18 nm is one optical-model fit value for Bi; its use for all x is an assumption.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; paper: p. 7
- **Would settle it:** An ls measured by transport or thickness dependence on these films, and model results across its plausible range.
- **Summary:** Ref. 33 obtained λs = 18 nm as a fit parameter of a helicity-dependent photocurrent model, not from transport measurements.

### D-04: 18 nm consistent with DP relaxation

**Claim (verbatim).** "Such assumption is consistent with Dyakonov-Perel (DP)-type spin relaxation, where ls shows little dependence on the resistivity" (p. 3)

**Internal evidence.** The algebra is right: D ∝ τ and τs ∝ 1/τ give ls independent of τ.

**Literature.** DP spin relaxation arises in systems lacking inversion symmetry [C-009]. Ref. 32 treats Bi and Bi-Sb as centrosymmetric [C-006].

**Alternatives.** Interface and alloy-scale inversion breaking could give some DP in a 60 nm film; nothing shows it dominates. With Elliott-Yafet, ls ∝ τ and the ρ exponent of the intrinsic Dirac model becomes 2.4–2.9 (Fig. 5a).

**Standard practice.** Symmetry should be addressed (P-26).

**Defence pass (Phase 7).** The exponent analysis does not rest on DP: p. 5 and Fig. 5a,b carry EY as well and say the mechanism cannot be determined. For the calculation, Elliott-Yafet gives ls ∝ µ n^(1/3), which with the read values runs from 18 nm (Bi) to about 8 nm (x = 0.28) (estimate by this review); the calculated signal would still fall with x. The justification needs correcting, the conclusions do not.

**Strongest reading.** Constant ls is an assumption; the DP justification for it is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (5), (6); C-009
- **Would settle it:** ls versus resistivity at fixed composition, or a stated source of inversion breaking.
- **Summary:** DP relaxation needs broken inversion symmetry, which bulk Bi and Bi-Sb alloys do not have on average; Elliott-Yafet is the expected bulk channel.

### D-05: Nearly constant σs(0)

**Check.** Fig. 7d agrees in x dependence with ref. 32 [C-006]; absolute values differ by about 2, which may be a unit convention.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7d; C-006
- **Summary:** Ref. 32 Fig. 2b shows the intrinsic spin Hall conductivity nearly flat up to about 30% Sb.

### D-06: Small derivative compared with metals

**Claim (verbatim).** "the magnitude of ∂σs[o] (ω)/∂E|EF of Bi1−x Sbx is more than one order of magnitude smaller than that of the transition metals" (Appendix C, p. 7)

**Internal evidence.** BiSb at x = 0: |∂σs/∂E| ≈ 50 and |∂σo/∂E| ≈ 60 (up to 160 for alloys), (Ω cm eV)^-1.

**Literature.** Ref. 5 Table II first-principles values: Pt 314+1540i (spin), −1620−5670i (orbital); V −16−101i (spin), 1770+1280i (orbital) [C-001].

**Alternatives.** None.

**Standard practice.** None.

**Strongest reading.** More than tenfold smaller than Pt in both channels and than V in the orbital channel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7e,f; C-001
- **Would settle it:** Say which metals and which channel.
- **Summary:** True against Pt and against V's orbital term, but V's spin derivative in ref. 5 is only about twice the BiSb value.

### D-07: Orbital scaling ruled out

**Check.** B = β + (1+δ)/2 − 2 = −3 or −2 for β = −1, against a measured µ exponent of +2. It inherits the fixed-nc assumption of E-02. Ref. 41 was not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table II
- **Summary:** Substituting β = −1 in Table II's free-electron B gives negative µ exponents (−2 or −3), opposite to the data.

### D-08: Mechanism cannot be determined

**Check.** Fig. 5a,b shows the overlap; the ρ exponent disfavours some variants but not with high significance.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5a,b
- **Summary:** The predicted ranges for the four Dirac variants overlap one another within the error bars for nc and µ.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
