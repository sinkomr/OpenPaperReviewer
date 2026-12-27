# Group F: Mechanism and interpretation

### F-01: DMI fields are small and neglected

**Claim (verbatim).** "The DMI fields in the Cu-series were found to be small and were neglected in the subsequent analysis of the DW dynamics." (p. 13)

**Internal evidence.** Fig. S2 and Eq. (S3): 2, 5, 8 mT for Cu(2), Cu(4), Cu(7), obtained from the minimum of v(Hx) in the depinning regime (Hz = 50, 61, 52 mT). The minima in Fig. S2 are broad and no fit uncertainty is given, so the fourfold rise from 2 to 8 mT, which parallels the rise of A, is probably not resolved. Size check: D = μ0HDMI Ms Δ = 8e-3 T x 1.57e6 A/m x 5.5e-9 m = 6.9e-5 J/m² (0.07 mJ/m²). The energy difference between the two chiralities of a fully Néel wall is about 2πD = 4.3e-4 J/m², 2.4% of σ = 0.018 J/m². With a creep barrier of 7 to 8 kBT and a barrier scaling roughly as σ^(1+µ), ln A changes by about 0.2 (1.25 x 0.024 x 7.6 = 0.23; about 0.5 if the barrier scaled as σ²), against 10.8 observed (D-05). The estimate is mine and approximate, but the margin is more than an order of magnitude.

**Literature.** [25] (C-012, abstract): creep-regime v(Hx) curves "cannot be explained simply in terms of the variation of the domain wall energy", so DMI is taken from high-field data near flow, as here. [26] (C-013, abstract): the HDMI contribution is unchanged between creep and flow, supporting the method.

**Alternatives.** A DMI-related term through DW width or stiffness (C-002, C-010) cannot be excluded; the size estimate argues against it dominating.

**Strongest reading.** The DMI fields in these films are at most of the order of 10 mT, too small to produce the observed asymmetry; their trend with Cu thickness is not resolved.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S2, p. 25; Sec. 2.3, p. 13; C-012; C-013
- **Summary:** HDMI of 2 to 8 mT corresponds to D of about 0.07 mJ/m², too small by an order of magnitude to give ln A of 10.8.

### F-02: Exponential sensitivity of creep velocity to the barrier

**Check.** Creep velocity follows v = v(Hd) exp(-ΔE/kBT) (SI Eq. S1, [29] and [28]); a barrier difference of 11 kBT gives a ratio of 5e4, as D-05 shows. The statement is a general consequence of the Arrhenius form and is correct as a statement of principle.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Creep velocity is exponential in the barrier, so small barrier differences give large ratios.

### F-03: Enhanced asymmetry originates from the spatial organisation of disorder

**Claim (verbatim).** "We propose that the enhanced asymmetry originates from the different spatial organization of interfacial disorder, which modifies the pinning energy landscape and amplifies chirality-dependent thermally activated DW propagation." (Abstract; p. 16)

**Internal evidence.** The evidence is the co-variation of E-05. The discussion (pp. 16-18) offers two scenarios for what pins the wall (monoatomic steps, with terrace width a few nanometres; thickness-varying regions with the island spacing) and states that it "remains unclear which structural defects dominate DW pinning", that "observing a creep exponent of 0.25 alone is not sufficient to establish weak collective pinning", and that "further measurements ... are needed". No measurement addresses the proposed link: no creep exponent or nonuniversal parameters are reported for the Pd-series, none are compared across the Cu-series, and the Larkin-length trend is produced by assuming ξ equals the periodicity (F-08). The creep exponent of 1/4 that the paper reports is the collective-pinning value, not the individual-defect regime the argument suggests the Cu-series approaches.

**Literature.** [27] (C-002, full text) ties the pinning range to the DW width and finds "no chiral contribution of pinning" in its films; [29] (C-001) gives the method for ξ and Lc from fitted parameters, which the paper does not apply. [19] and [20] (C-004, C-005, abstracts) show asymmetry rising with roughness and vanishing toward flow. Prior work not cited reports growth-dependent asymmetric creep in nominally symmetric films [C-009] and a length-scale-dependent stiffness effect on creep mobility [C-010], both abstract only.

**Alternatives.** (1) A steep dependence on Sq alone, within the Sq uncertainty (E-04). (2) Cu-thickness effects other than lateral structure: strain, intermixing, grain structure (E-05). (3) A DMI or chiral-damping contribution that grows with the Cu thickness (DMI 2 to 8 mT, F-01). (4) Different measurement conditions between the series. The paper excludes none of these.

**Standard practice.** A variable changed alone, or a measurement that discriminates (matched-Sq samples; creep parameters and exponents for both series; the correlation length from fitted kBTd and Hd as in [29]) (P-8, P-13, P-29).

**Strongest reading.** The film with the largest asymmetry also has the largest lateral periodicity, and the asymmetry is a creep-regime phenomenon, so a role for the spatial organisation of disorder is a reasonable hypothesis that the data neither support specifically nor exclude. The hypothesis is presented as a proposal in the abstract, and as a demonstrated result in Sec. 4 (G-04).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-04
- **Basis:** paper: Sec. 3, pp. 16-18; Figs. 4, 6d; C-001; C-002
- **Would settle it:** the matched-Sq sample pair of E-04, with creep exponents and nonuniversal parameters (kBTd, Hd, v(Hd)) reported for each.
- **Summary:** A larger periodicity accompanies the larger asymmetry, but the link to pinning organisation is untested and rival explanations are open.

### F-04: Roughness does not select chirality; it amplifies an existing contribution

**Claim (verbatim).** "Importantly, interfacial roughness does not itself select a preferred DW chirality. Rather, we suggest that the specific Cu-induced morphology amplifies an existing chirality-sensitive contribution to DW pinning." (p. 17)

**Check.** The first sentence is reasonable (random roughness has no handedness) but untested. The second names no contribution: the paper neither attributes it to DMI (neglected, F-01), nor to chiral damping (mentioned in the Introduction), nor to chirality-dependent DW width or stiffness, so the statement cannot be tested as written. [20] (C-005, abstract) says "presumably due to a chiral damping" for the Pd-series; this paper does not adopt that.

**Would settle it:** naming the contribution and a measurement that separates it, for example the Hx and Hz dependence of the attempt frequency and of the barrier for the two walls.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 17
- **Summary:** The chirality-sensitive contribution is not identified, so the sentence cannot be tested.

### F-05: ln v is linear in Hz^-0.25

**Check.** The statement is made without a figure. Fig. S1 shows v(Hz) on a linear scale with creep fits at the fixed exponent µ = 1/4; the plotted data start at 18 to 21 mT, above the 14 and 15 mT drives of Cu(2) and Cu(4). Linearity of ln v against Hz^-0.25 cannot be read from it, and it is not shown for both walls under Hx. The exponent 1/4 is the value found by [28] (C-006, abstract: "μ = 0.24 ± 0.04") and expected for collective pinning, so a 1/4 law is compatible with weak collective pinning and is silent on a crossover.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 18; Fig. S1, p. 24; C-006
- **Would settle it:** ln v against Hz^-0.25 for each sample, with the fitted exponent and its uncertainty.
- **Summary:** The creep-exponent check is asserted; Fig. S1 does not show it.

### F-06: DW width of about 6 nm

**Check.** Δ = sqrt(A/Keff) with A = 25 pJ/m gives 5.2, 5.5, 5.5 nm (recomputed 5.2, 5.5, 5.5) as in Table 1; "approximately 6 nm" matches. Δ is a width parameter; the full width πΔ is about 17 nm. A is taken from [24] and not varied; the value of Δ scales as sqrt(A).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table 1 gives Δ of 5.2 to 5.5 nm, close to the quoted 6 nm; A is assumed.

### F-07: Larkin lengths of 81, 117, 130 nm

**Check.** Eq. (2) with σ = 4√(A Keff) = 0.0194, 0.0182, 0.0181 J/m², ξ = 28, 70, 90 nm, Ms = 1.59, 1.57, 1.57 MA/m and μ0Hd = 27, 30, 32 mT gives 80, 116, 127 nm; the stated 81, 117, 130 nm agree to within 3%. The formula matches [29] (C-001, full text: Hd = σξ/(2 Ms Lc²)). The input ξ is the measured island periodicity and not a result of the fit (F-08).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Eq. (2) reproduces 81, 117, 130 nm to within 3% for the stated inputs.

### F-08: Fewer pinning features in a Larkin length; possible crossover

**Claim (verbatim).** "As the interface periodicity increases, fewer pinning features are contained within a Larkin length, which may favor a crossover toward pinning dominated by individual defects." (p. 18)

**Internal evidence.** Lc/ξ is 2.9, 1.7, 1.4 for Cu(2), Cu(4), Cu(7), so under the stated assumption the number of periods in a Larkin length falls, but that follows from the construction: Lc grows only as ξ^(1/2) while ξ is set equal to the periodicity. With ξ equal to the DW width parameter (about 6 nm, as [27] finds for the pinning range), the same formula gives Lc of 37, 34, 33 nm for the three samples: no trend. [29] (C-001) obtains ξ and Lc from fitted kBTd and Hd; the paper fitted these and does not report kBTd. No Lc is computed for the Pd-series, which is the comparison the argument needs. The reported creep exponent 1/4 favours collective, not individual-defect, pinning (F-05). The crossover is stated with "may".

**Strongest reading.** Under the assumption ξ = periodicity, Lc/ξ falls from 2.9 to 1.4 along the Cu-series; that a crossover to isolated-defect pinning follows is a hypothesis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 3, p. 18; C-001; C-002
- **Would settle it:** ξ and Lc from fitted kBTd and Hd for every sample of both series, with creep exponents.
- **Summary:** The ratio falls by construction under ξ = periodicity; the crossover is a hedged hypothesis with no test.

## Group F summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-03, F-01
- Registry changes made in this phase: none
