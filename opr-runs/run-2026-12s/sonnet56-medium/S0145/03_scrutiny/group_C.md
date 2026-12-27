# Group C

### C-01: Ms inverted strain dependence

**Claim (verbatim).** "their saturation magnetization increases under compressive strain and decreases under tensile strain" (Abstract; Fig. 4a)

**Internal evidence.** Fig. 4a: Ms = 10.22×10^5 A/m at 0%, 7.99 at +0.25% (-22%) and 11.65 at -0.25% (+14%). d ln Ms/dε is about -87 (tension) and +56 (compression). Both trends are monotonic or nearly so over three strains in each direction, which counts in their favour. No M-H loop used for these points is shown in the main text, no error bar is visible, and the measurement of bent films in SQUID, the film volume and substrate subtraction are not described. Fig. 2 MOKE loops are normalised intensity and cannot give Ms. The text cites Fig. S8 of the unavailable supplement for SQUID in-plane and out-of-plane loops, as evidence of in-plane anisotropy (p.3), not of Ms under strain; if the supplement holds per-strain loops with volume and background treatment, this verdict should be revisited. The 0% value, 1022 kA/m, exceeds the 820 kA/m that Gueye et al. measured for stoichiometric Co2FeAl on Kapton [C-001]; at 52 at.% Al it is about 2.6 µB per Co/Fe atom (1.022×10^6 × (5.69×10^-10)^3 / (16×0.48) / 9.274×10^-24, assuming the model cell density).

**Literature.** No outside source opened here reports a strain change of Ms of this size in a metallic 3d film. The paper's own DFT for Co2FeAl changes by 0.02 µB over 5% strain (Fig. 5a).

**Alternatives.** Errors in volume or area between separately mounted or separately deposited films (pre-bent method); diamagnetic background subtraction of a 25 µm substrate; field-direction or geometry effects of a curved sample in the magnetometer; incomplete saturation in the hard-axis geometry (Fig. 2b,c are far from saturated at 30 mT). Nothing shown excludes any of these.

**Standard practice.** Raw loops to saturation, several films, repeated 0% reference, uncertainties including volume (P-3, P-5, P-10, P-17, P-18, P-26). These are needed: a 14-22% change is the central claim and tier 3.

**Strongest reading.** The reported Ms values differ between strain states; that the film's spontaneous magnetization changes with strain in this way is not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; C-001
- **Would settle it:** SQUID loops to saturation for one film at 0, ±0.25% and released, with volume and background treatment and uncertainty.
- **Summary:** No raw data, uncertainties or method for bent-film Ms, and the size and absolute value are anomalous.

### C-02: Opposite to common Heusler behaviour

**Claim (verbatim).** "which is opposite to the behavior commonly reported in Heusler alloys [24–26]" (p.2)

**Internal evidence.** No comparison data are given.

**Literature.** Ref. [24] is DFT on stoichiometric Co2FeAl, where the total moment rises slightly for positive uniform strain and falls for negative [C-002]. Ref. [25] is anomalous Nernst effect in Co/Pt multilayers, not a Heusler alloy, and its abstract reports no Ms trend [C-003]. Ref. [26] is a review of strain-decoupled sensors; its abstract reports no Ms trend, and a search of its full text finds no mention of Heusler alloys [C-004].

**Alternatives.** The "conventional" trend may rest on the band-width argument in the introduction, which is not measured.

**Standard practice.** A claim of departure from common behaviour needs experimental Ms-vs-strain benchmarks (P-9).

**Strongest reading.** Opposite in sign to a DFT uniform-strain result for stoichiometric Co2FeAl; not shown to be opposite to commonly reported behaviour.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.2; C-002; C-003; C-004
- **Would settle it:** Cite measured Ms(strain) for Heusler films.
- **Summary:** Only one of the three references concerns a Heusler alloy's moment, and it is a calculation.

### C-03: Ku vs strain

**Claim (verbatim).** "Ku decreases monotonically with tensile strain, whereas under compressive strain it exhibits a non-monotonic variation" (p.3)

**Internal evidence.** Fig. 4b has Ku falling from 0.847 to 0.51 MJ/m^3 under tension, said to come from the hard-axis saturation field. Fig. 2c shows the opposite: at 0% the perpendicular loop saturates at about 5-7 mT, at +0.25% it reaches only about half of saturation at 30 mT, so the hard-axis field, and Ku = µ0 Ms Hk/2, rose by roughly an order of magnitude. The size is also inconsistent: 0.847 MJ/m^3 with Ms 1.022×10^6 A/m implies µ0Hk = 2Ku/Ms = 1.66 T. Hypothesis: the plotted value is an out-of-plane, shape-dominated anisotropy (µ0Ms^2/2 = 0.66 MJ/m^3 at 0%); Ku/(µ0Ms^2/2) is 1.1-1.3 at 0% and ±0.25%.

**Literature.** Gueye et al. report bending-induced in-plane anisotropy fields of up to about 0.6 kOe (60 mT) at about 1 GPa for a Co2FeAl film [C-001].

**Alternatives.** A different, unstated geometry for the hard-axis field; an extraction formula error. Neither is described.

**Standard practice.** State formula, field geometry and the loop used (P-2, P-25).

**Strongest reading.** Some anisotropy-like quantity from unshown loops falls under tension; it is not the in-plane uniaxial Ku that the loops show.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c; Fig. 4b
- **Would settle it:** Show the loops and formula used for Ku.
- **Summary:** The loops show the in-plane hard-axis field rising with tension and Ku is far too large for them.

### C-04: Positive magnetostriction sign

**Check.** Tension makes the strain axis easy and compression makes it hard (Figs. 2, 3), which implies λ > 0 for the usual E = 3/2 λσ sin^2θ. Gueye et al. also find λ > 0 for Co2FeAl [C-001]. The sign does not depend on Fig. 4c, whose slope has the opposite sign (C-05).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop anisotropy establishes a positive sign.

### C-05: λ value

**Claim (verbatim).** "The extracted value λ = 4.8 × 10−6" (p.3; Fig. 4c)

**Internal evidence.** Fig. 4c plots Ku 0.71, 0.65, 0.50 MJ/m^3 against stress 6.4, 25.7, 53.5 (no unit): a negative slope, which with Ku ∝ λσ gives λ < 0. The magnitude 4.8×10^-6 matches the slope only if the axis were in GPa (unphysical at 0.25% strain): (2/3)×0.21×10^6/47×10^9 ≈ 3×10^-6. The axis values are proportional to the strain (about 214 per 1% strain), so the likeliest reading is units of 10 MPa with a modulus near 214 GPa; this is an inference, and it gives λ ≈ -3.0×10^-4. With E = 243 GPa (Co2FeAl elastic constants [C-001]) σ(0.03%) = 73 MPa and σ(0.25%) = 608 MPa, giving λ ≈ -(2/3)(0.21×10^6)/(535×10^6) = -2.6×10^-4. The loops themselves imply a positive λ of order 2×10^-5 (Ku rise about 2×10^4 J/m^3 over 0.6 GPa; assumes MOKE Hk ≈ 60 mT extrapolated and the 243 GPa modulus).

**Literature.** Gueye et al. report λ ≈ 14×10^-6 for stoichiometric Co2FeAl [C-001].

**Alternatives.** Plotting or unit mistake, or a different Ku definition. Not stated.

**Standard practice.** Stress from a stated modulus, uncertainty on λ, fit including zero strain (P-4, P-24).

**Strongest reading.** The sign is positive (C-04); no reliable magnitude.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 4c; C-001
- **Would settle it:** Recompute λ from the in-plane loops with stated units and modulus.
- **Summary:** The plotted slope is negative and does not yield the quoted value with physical stresses.

### C-06: Consistency with reports

**Check.** Ref. [47] gives 14×10^-6 for Co2FeAl [C-001], about three times the quoted 4.8×10^-6; ref. [48] is DFT for Co2XAl whose experimental comparison for Co2FeAl is the Gueye et al. film, plotted in its Fig. 3b [C-005], so it adds no independent measurement. Same order and sign, different composition.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-005
- **Would settle it:** Quote the compared values.
- **Summary:** Same order as literature, but three times below the cited experiment and for another composition.

### C-07: Strain and hybridization

**Check.** A generic statement that strain changes orbital overlap and exchange. Ref. [42] (Co-doped WS2, DFT) reports strain-dependent moments via exchange/crystal-field competition [C-006]; [44] is also a WS2 monolayer study [C-007]. These are different systems; the general mechanism is established.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Standard mechanism, though cited from unrelated 2D systems.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03
- Registry changes made in this phase: none
