# Group A: Powder diffraction: structure, moment and context

### A-01: LuInCo4 as an itinerant-electron ferromagnet

**Check.** The classification is taken from [22], whose abstract (C-006) calls LuInCo4 "a strong but unusual itinerant electron ferromagnet", with T_C = 306 K and Co-3d flat bands near E_F. The paper adds no measurement that tests itinerancy; it needs none for a label taken from its own earlier work.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the abstract of [22]; read at abstract level only.

### A-02: Same magnetic and paramagnetic cell

**Check.** Fig. 2(a) shows the 3, 50 and 200 K profiles fitted with nuclear plus q = 0 magnetic intensity, with flat residuals apart from the Lu2O3 impurity lines. No extra peaks or splitting are visible at the scale shown. The statement is hedged ("suggesting") and q = 0 is the ordinary case for a ferromagnet.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2(a) residuals show no extra or split peaks; q = 0 is standard for a ferromagnet.

### A-03: q = 0 collinear ferromagnetic structure describes the powder data

**Claim (verbatim).** "The powder neutron diffraction profiles at zero field are well described by a simple q = 0 collinear ferromagnetic structure" (Abstract; Sec. III A)

**Internal evidence.** Fig. 2(a) and Table I: R_Bragg 5.4 to 6.7 and R_mag 8.1 (3 K), 10.3 (50 K), 13.9 (200 K), with R_wp 6.5 to 8.8, using a single ferromagnetic model. The magnetic R factor rises as the moment falls, as expected for weaker magnetic intensity. The text states that [001], [110] and [111] moment directions give indistinguishable profiles (A-05). The refined Co moment, 0.88(3) µB at 3 K, equals M_sat/4 = 3.43/4 = 0.858 µB to within 0.7 σ (A-06): an independent line of evidence that the four Co moments per formula unit are parallel, because a canted or noncollinear arrangement would give a smaller net moment than the refined one.

**Literature.** FullProf [26, 27] is the standard refinement tool (record check matched; C-002 at metadata level).

**Alternatives.** Noncollinear q = 0 states are discussed in A-09. A Lu moment antiparallel to Co, which the paper says DFT predicts, is not refined; at the size implied by the paper this would not change the Co result materially (Lu moment "could not be detected", p. 7).

**Standard practice.** The refinement reports R factors, but the goodness-of-fit χ² is 0.585 to 0.940, below 1 (P-24), and the impurity phase, form factor and occupancies are not reported (P-25). These affect the size of the uncertainty, not whether the model fits.

**Strongest reading.** At 3, 50 and 200 K the magnetic intensity is described by parallel Co moments of about 0.9 µB on a q = 0 structure, with the moment direction undetermined.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Table I, p. 7; C-002
- **Summary:** A ferromagnetic q = 0 model fits the three magnetic data sets and matches M_sat/4; only this one model is shown.

### A-04: Co moment 0.88(3) µB at 3 K

**Claim (verbatim).** "The estimated magnetic moment of the Co site at T = 3 K is µCo = 0.88(3) µB." (Sec. III A, p. 7; Abstract "0.9 µB")

**Internal evidence.** Table I and Fig. 2(c): 0.88(3), 0.93(3), 0.77(4) µB at 3, 50, 200 K. Recomputed: M_sat/4 = 3.43/4 = 0.8575 µB, so the 3 K moment agrees with the bulk value (difference 0.02, 0.7 σ of the formal error). Rounding to 0.9 µB in the abstract is fair.

**Literature.** M_sat = 3.43 µB/f.u. at 5 K is in the abstract of [22] (C-006), so the comparison value is confirmed at abstract level.

**Alternatives.** The formal standard deviation is the refinement's own. The χ² of 0.585 (P-24) indicates that the weights overestimate the noise, which changes how the standard deviations are scaled, and the impurity fraction, form factor and scale-factor correlation are not given (P-25). A realistic uncertainty may be larger than ±0.03 µB; the paper gives no basis for a different value, so none is assigned here (speculation: of order ±0.05 to ±0.1 µB if the form factor and scale are uncertain).

**Standard practice.** An uncertainty is given (P-3); its origin is not described.

**Strongest reading.** The ordered Co moment at 3 K is about 0.9 µB, consistent with the bulk saturation moment per Co.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, Fig. 2(c); C-006
- **Summary:** Value agrees with M_sat/4 = 0.858 µB; the formal uncertainty may be understated.

### A-05: Moment direction undetermined

**Check.** A stated limitation: cubic powder data cannot separate [001], [110] and [111] directions. Correct as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard limit of cubic powder diffraction, stated by the paper.

### A-06: Co moment comparable to the saturation magnetization

**Check.** 0.88(3) µB against M_sat/4 = 0.8575 µB (4 Co per formula unit): difference 0.022 µB (0.7 σ). [22] gives 3.43 µB/f.u. at 5 K (abstract, C-006). Fig. 2(c) shows the M_sat/4 curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed 3.43/4 = 0.858 µB agrees with 0.88(3) µB.

### A-07: Moment "similar" to the DFT value of 1.3 µB

**Claim (verbatim).** "This value is similar to that obtained from DFT calculations (1.3 µB)" (Sec. III A, p. 7)

**Internal evidence.** No reference or figure is given for the 1.3 µB value. The ratio 0.88/1.3 = 0.68, so the refined moment is 32% below it, and the difference (0.42 µB) is about 14 times the quoted uncertainty.

**Literature.** [22] (C-006) is the likely source; its abstract confirms a DFT calculation but gives no moment, so 1.3 µB is unverified.

**Alternatives.** Not applicable; the question is the wording.

**Standard practice.** A numerical comparison names its source (P-15).

**Strongest reading.** The refined moment is of the same order as, and about two thirds of, the DFT value the paper quotes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III A p. 7, Table I
- **Would settle it:** the reference for the 1.3 µB value and a statement of the size of the difference.
- **Summary:** "Similar" overstates a 32% difference; the DFT value has no citation.

### A-08: Temperature dependence follows M_sat

**Claim (verbatim).** "The value remains nearly unchanged between 3 and 50 K within the experimental uncertainty and decreases at 200 K [Fig. 2(c)], consistent with the temperature dependence of the saturation magnetization."

**Internal evidence.** Three points. 3 K against 50 K: 0.93 − 0.88 = 0.05, with combined error √(0.03² + 0.03²) = 0.042, i.e. 1.2 σ: nearly unchanged, as stated. 50 K against 200 K: 0.16 (3.2 σ, error 0.05). Against M_sat/4 read from Fig. 2(c) (±0.01): 0.858, 0.848, 0.72 at 3, 50, 200 K. The refined values lie 0.02, 0.08 and 0.05 µB above it, the 50 K point by 2.7 σ and the 200 K point by 1.2 σ.

**Literature.** M_sat(T) is from [22], not opened beyond its abstract (C-006).

**Alternatives.** The offset of the 50 K point is more likely a refinement effect (P-24, P-25) than a physical difference, since M_sat/4 should not rise.

**Strongest reading.** The moment is flat from 3 to 50 K and lower at 200 K, in the same direction as M_sat(T); three points cannot test the shape.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Trend matches M_sat(T) with three points; the 50 K value sits 2.7 σ above M_sat/4.

### A-09: Noncollinear states made less likely by the (200) intensity

**Claim (verbatim).** "our experiments show no significant difference in intensity at this position between T = 3 K and 400 K (see the left side of Fig. 2(b)), making such a noncollinear scenario less likely."

**Internal evidence.** Fig. 2(b): the (200) peak at 2θ ≈ 21.6° stands about 3 to 4 times the local scatter at both 3 K and 400 K; at 3 K its top is a little higher than at 400 K, but the 400 K data are noisier. No integrated intensity, uncertainty or calculated magnetic intensity for any noncollinear model is given.

**Literature.** [30, 31] (Tb2Sn2O7) and [32] (Gd2Mo2O7): the abstracts (C-007, C-008) confirm an ordered-spin-ice state in the first and a collinear ferromagnet with parallel moments in the second; the specific statement about (200) is not in the abstracts and was not checked.

**Alternatives.** A reduced noncollinear contribution at (200) could sit within the noise; the Debye–Waller change between 3 and 400 K also alters the nuclear (200) intensity. An independent consideration the paper does not use: the refined collinear moment equals M_sat/4 (A-06), so if the Co moments were all 0.88 µB the canting from a common axis would be small (cos θ ≥ 0.858/0.88 = 0.975, θ ≲ 13°; with ±0.03 on the moment, θ ≲ 20°; assumption: only Co carries moment).

**Standard practice.** An exclusion rests on a calculated intensity for each alternative against a measured integrated intensity with an uncertainty (P-26); here it is visual.

**Strongest reading.** No change of the (200) intensity beyond the noise is seen between 3 K and 400 K, which disfavours the noncollinear states that would add intensity there; the exclusion is not quantified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b), p. 7; C-007; C-008
- **Would settle it:** the integrated (200) intensity at 3 K and 400 K with uncertainties, against the intensity calculated for the q = 0 noncollinear models at 0.88 µB.
- **Summary:** Visual comparison of one weak reflection; the M_sat/4 match is a stronger argument that the paper does not make.

### A-10: Peak shift as "spontaneous volume contraction"

**Claim (verbatim).** "the positions of the peaks shift to higher scattering angles, indicating a spontaneous volume contraction."

**Internal evidence.** Table I: a = 7.0399 (400 K), 7.0229 (200 K), 7.0119 (50 K), 7.0111 Å (3 K). Contraction on cooling is shown: Δa/a = −0.24% (400 to 200 K) and −0.17% (200 to 3 K), −0.41% in all. The (311) shift in Fig. 2(b) is about 0.15° (±0.05°) and the expected shift 2 tan θ Δa/a is 0.15°. "Spontaneous" means a magnetovolume effect beyond normal lattice contraction; no thermal-expansion reference, no data between 200 K and 400 K and no non-magnetic analogue are given, so it cannot be told from ordinary contraction. The same shift is called "thermal contraction" on p. 9 (B-09).

**Alternatives.** Ordinary anharmonic thermal contraction produces the same trend.

**Strongest reading.** The lattice contracts by 0.41% between 400 K and 3 K, as normal for cooling; a magnetovolume contribution is not isolated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I, Fig. 2(b), pp. 6, 9
- **Would settle it:** a(T) across T_C = 306 K compared with a Grüneisen-type non-magnetic reference.
- **Summary:** Contraction is shown; "spontaneous" is not, and p. 9 calls it thermal.

### A-11: T_C and the low-temperature anisotropy, from [22]

**Check.** The abstract of [22] (C-006) gives the 306 K transition and states that "the magnetization is isotropic above ≈100 K, and saturates most easily in the [100] direction at low temperatures". The paper's statement is a fair account.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Matches the abstract of [22]; full text not opened.

## Group A summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04, A-10
- Registry changes made in this phase: none
