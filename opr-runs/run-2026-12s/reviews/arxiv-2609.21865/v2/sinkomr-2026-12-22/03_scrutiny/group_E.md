# Group E: Links between tunneling and RF

### E-01: RF and PCT gaps agree after two-step

**Claim (verbatim).** "the mean superconducting gap extracted from the PCT distributions is Δ = 1.51 meV, in excellent agreement with Δ = 1.49(3) meV obtained independently from the temperature dependence of the surface resistance" (Sec. IV, p.12)

**Internal evidence.** 1.51 (PCT) and 1.49 (RF, Eq. 5) agree numerically.

**Literature.** With the BCS prefactor of [C-001] the same Fig. 1b points give 1.73 meV (1/T only) or 1.68 meV (1/T and logarithm); see A-02. Both exceed the PCT peak and the bulk value near 1.5-1.6 meV.

**Alternatives.** Fit range and Rres covariance shift Δ too.

**Standard practice.** Model uncertainty in Δ before claiming agreement (P-10).

**Strongest reading.** RF and PCT gaps are of the same size, within about 0.2 meV.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-02
- **Basis:** paper: Eq. (5); Fig. 1b; C-001
- **Would settle it:** A Mattis-Bardeen fit with stated systematics.
- **Summary:** The agreement depends on omitting the 1/T prefactor; with it the RF value is 1.68-1.73 meV.

### E-02: Suppressed regions explain the EP gap

**Claim (verbatim).** "indicating that the effective superconducting gap probed by the cavity RF response is consistent with a heterogeneous surface containing locally suppressed superconducting regions" (Sec. IV, p.12)

**Internal evidence.** 1.33 meV lies inside 1.24-1.45, ranges quoted with spreads of ±0.52 and ±0.16.

**Literature.** Rs is weighted by exp(-Δ/kBT), not by Δ. With the prefactor of [C-001], the EP RF gap is 1.49-1.54 meV, the PCT main peak, leaving no discrepancy to explain.

**Alternatives.** Order of magnitude, for Fig. 3a's roughly 6 of 71 junctions at Δ ≈ 0 taken as fully normal films of the paper's d = 1-10 nm with ρn = 1 nΩ m: Rs ≈ (ωμ0λ)²d/ρn times the area fraction is about 14-140 nΩ, against about 5 nΩ measured. This is not decisive (the patches' resistivity, proximity gap and junction quality are unknown), but it shows that the losses have to be computed rather than inferred from a mean gap.

**Standard practice.** Compute Rs from the measured DOS distribution (P-10).

**Strongest reading.** None for the quantitative link.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Tables I, II; Figs. 1b, 3a; C-001
- **Would settle it:** An effective-medium Rs(T) computed from the measured gap distribution and compared with Fig. 1b.
- **Summary:** An arithmetic mean of gaps is not what Rs measures, and the EP discrepancy goes away with the standard prefactor.

### E-03: Normal-layer thickness from α

**Claim (verbatim).** "Using the assumptions introduced in Eq. (3), together with λ ≈ 40 nm, we obtain a characteristic normal-region thickness of 𝑑 ≈ 6 nm" (Sec. IV, pp.12-13)

**Internal evidence.** 0.15 × 40 nm = 6 nm. Eq. (3) has ξS, not λ; NN/NS = 1 is not stated. No α values are shown.

**Literature.** Eq. (11) of [C-001] defines α as used, with ξS the dirty-limit coherence length.

**Alternatives.** A hydride DOS differing from Nb rescales d in proportion.

**Standard practice.** State ξS and NN/NS with ranges (P-8).

**Strongest reading.** d of order 1-10 nm under NN ≈ NS and ξS ≈ 40 nm.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (3); C-001
- **Would settle it:** Report α per junction and the assumed ξS and NN/NS.
- **Summary:** d = αξS assumes NN = NS and uses λ where Eq. (3) has ξS; α's spread and fit uncertainty are not shown.

### E-04: Proximity thickness compatible with HFQS onset

**Claim (verbatim).** "Remarkably, this estimate is comparable to the upper range of thicknesses derived independently from the Usadel analysis." (Sec. IV, p.13)

**Internal evidence.** p.12 gives HB ~ Φ0/(6λd), with λ the effective penetration depth of the normal region, but no value for it. p.13 instead applies the empirical scaling HB×d ≈ 1000 mT nm from Q-disease (10 mT, about 100 nm), in which λ cancels if both kinds of hydride share it. At 106 mT this gives 9.4 nm, not the 12 nm stated; either is at the upper end of 1-10 nm. With niobium's 40 nm in the formula, HB at 6 nm would be 1.4 T, so the scaling implies λ ≈ 0.34 µm, which the paper does not state.

**Literature.** The cited [29] makes the same scaling (about 100 mT implies d ≳ 10 nm), as a lower bound, with λN set by the hydride's electron density [C-002]; Fauchère and Blatter give Hb ∼ Φ0/(λN d) [C-003].

**Alternatives.** Q-disease and HFQS hydrides may differ in carrier density.

**Standard practice.** State λN and the assumption behind the scaling (P-5).

**Strongest reading.** An order-of-magnitude agreement of about 10 nm with the upper Usadel range, if hydride properties are those of the Q-disease case.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp.12-13; C-002; C-003
- **Would settle it:** State λN for the hydride and compute HB for the fitted d distribution.
- **Summary:** The ~10 nm scaling follows Ref. [29], but it gives 9.4 rather than 12 nm and rests on an unstated assumption about the hydride's penetration depth.

### E-05: Treatments differ in minigap fraction, not main gap

**Check.** Main-peak gaps are 1.50-1.56 meV throughout while minigap fractions range 1-29% (Γ/Δ also varies).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Table II
- **Summary:** Main-peak gaps are 1.50-1.56 meV throughout while minigap fractions range 1-29% (Γ/Δ also varies).

### E-06: Linear relation of onset field and minigap fraction

**Claim (verbatim).** "Comparison with RF cavity data further reveals a linear relationship between the fraction of minigap regions and the onset field, Eonset, of the high-field Q-slope (HFQS)" (Conclusion; Fig. 13)

**Internal evidence.** Fig. 13 has four points: two-step (1%, 49.5 MV/m), mild bake (5.6%, 39.5), EP (14%, 25), "Q-disease" (29%, about 2.3 MV/m, i.e. 10 mT). The fields are representative values, partly from the literature. Table II lists no coupon called Q-disease: 29% is EP 200 µm before annealing. The paper's ground for treating it as one is the PCT cooldown (p.7: 2-3 h at 85 K; p.8: conditions "could be analogous" to Q-disease, if hydrogen content is high; p.14). The text states that hold for the PCT measurements in general, so it applies also to the EP 100 µm coupon plotted as "EP". Longer EP may add hydrogen (p.9), but no hydrogen measurement or RF test shows that the 200 µm surface is Q-diseased while the 100 µm one is not.

The same coupon after two-step baking (15%) is not plotted. pp.8 and 12 attribute its fraction to lasting damage from the first cooldown, which is itself untested (D-05). The other three points are one coupon each and alone lie roughly on a line, but the 6% against 1% difference is not resolved (C-09). Two use EMAX, a lower bound for an onset.

**Literature.** No source opened reports a minigap fraction for a Q-disease surface.

**Alternatives.** The fourth point, far from the others, largely fixes the slope, and its pairing is assigned.

**Standard practice.** Plot every measured sample with paired RF data and x uncertainties (P-2, P-12). p.13 notes that coupons and cavities differ and says the line "suggests" a connection; the Conclusion states a linear relationship without that reserve.

**Strongest reading.** In the EP 100 µm series the EP coupon has more reduced-gap junctions than the baked ones, and baked cavities reach higher fields. That is a two-level contrast, not a linear relation.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table II; Fig. 13; pp.7-9, 13
- **Would settle it:** RF tests and PCT on matched sets, all coupons plotted, including a demonstrated Q-disease surface.
- **Summary:** The line's "Q-disease" point is an EP 200 µm coupon paired with a literature field, its two-step state is omitted, and the other points are single coupons; no linear relation is shown.

### E-07: Rres of 5-7 nΩ corresponds to Γ/Δ of 4-5%

**Check.** With the stated ρN, λ and f the prefactor is 3.37 µΩ and the range inverts to Γ/Δ = 4.1-4.8%.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. (6); C-001
- **Summary:** With the stated ρN, λ and f the prefactor is 3.37 µΩ and the range inverts to Γ/Δ = 4.1-4.8%.

### E-08: PCT broadening consistent with residual resistance

**Claim (verbatim).** "the samples exhibit mean quasiparticle broadening parameters Γ/Δ consistent with the residual resistance inferred from the temperature dependence of the surface resistance" (Conclusion)

**Internal evidence.** p.14 quotes 5-8% from PCT against 4-5% from RF. Table II averages also include 11% and 15% (EP 200 µm). Rres goes as roughly (Γ/Δ)²: Eq. (6) gives 8.5 nΩ at 5.3%, 18.5 at 8% and 57 at 15%, against 5.2-7.2 nΩ measured. Gamma-fit means (4-7%) sit closer. Averages carry spreads as large as the values (8 ± 15%).

**Literature.** The squared-ratio residual term is in [C-001], in the form Γ²/(Δ²+Γ²), which differs little here. A spatial average of Rs would weight <Γ²>, not <Γ>².

**Alternatives.** Trapped flux, oxide two-level losses and hydrides also set Rres; no trapped-field measurement is reported.

**Standard practice.** Compare predicted and measured Rres sample by sample with uncertainties (P-12).

**Strongest reading.** For the EP 100 µm series, Dynes broadening would give a residual resistance within a factor of about three of measurement.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table II; p.14; Fig. 14
- **Would settle it:** Sample-by-sample Rres predicted from the full Γ/Δ distribution, with measured trapped flux.
- **Summary:** Same order of magnitude for some coupons; at 8% the paper's clean-limit curve gives 18.5 nΩ against 7.2, and EP 200 µm values of 11-15% are left out of the range.

### E-09: Fig. 14 fit confirms the model trend

**Claim (verbatim).** "The fit using Eq. (6) gives a ratio λ3⁄2ρN = 2 10-5" (Sec. IV, p.14; Fig. 14)

**Internal evidence.** Points read from Fig. 14: (0, 0), (2.0, 2.7), (5.3, 5.7), (6.9, 5.2), (8.0, 7.2), (15, 40±10). The only 15% in Table II is EP 200 µm; the 40 nΩ is from a 1992 cavity [31] called 'Q-disease'. (0, 0) is not a listed measurement. Without the 15% point the four data rise only from 2.7 to 7.2 nΩ while Eq. (6) would predict a factor of about 14 from 2% to 8%. The text calls 2×10^-5 close to 3.2×10^-5 although the quoted error is ±1.6×10^-6. λ³/2ρN = (40 nm)³/(2 nΩ m) = 3.2×10^-14 m²/Ω, so the printed units are wrong (3.2×10^-5 corresponds to λ in µm and ρN in nΩ m). p.14 says the Q-disease cavity mimics the PCT cooldown, and that more statistics are needed to confirm the trend of Eq. (6); the Conclusion does not claim the trend. The EP 200 µm two-step point (11%) is also not plotted.

**Literature.** [31] could not be opened.

**Alternatives.** A monotonic trend with any exponent.

**Standard practice.** Measured points only, matched pairs (P-12).

**Strongest reading.** Rres and Γ/Δ are of compatible magnitude; no (Γ/Δ)² trend is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14; p.14; Table II
- **Would settle it:** Matched coupon-cavity pairs spanning a range of Γ/Δ.
- **Summary:** The fit is set by a point pairing a literature cavity with the EP 200 µm coupon; the other points are nearly flat. The paper itself calls the trend unconfirmed.

### E-10: Inelastic scattering contributes to residual losses

**Check.** The statement is hedged. Γ in a Dynes fit absorbs inelastic, magnetic pair-breaking, inhomogeneity and instrumental broadening; [C-001] treats it as phenomenological and [C-004] attributed similar broadening on Nb to magnetic scattering.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Conclusion; C-001
- **Would settle it:** Temperature and field dependence of Γ.
- **Summary:** Broadened subgap states can add residual loss, but a Dynes Γ does not show that the scattering is inelastic.

## Group E summary

- Verdicts: 2 Supported, 4 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-06
- Registry changes made in this phase: none
