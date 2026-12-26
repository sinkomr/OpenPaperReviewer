# Phase 3: Group D, Collector comparison: set-up and pulse shapes

### D-01: Only the collector varied

**Claim (verbatim).** "To ensure a controlled and systematic comparison, only the phonon collector was varied across the three detectors, while all other components, including the TES, bonding technique, 55 Fe calibration sources, and detector holder, were held identical." (§4.2, p. 8)

**Internal evidence.** Table 1 confirms common absorber size, wire and TES design. The 'collector' differs in material, area (3, 3, 2.13 mm²), thickness (0.20, 0.25, 1/0.6 µm) and shape. The paper itself states that 'each detector was operated under different noise conditions' (p. 9); Fig. 5 shows up to about three orders of magnitude in noise power. Whether 'identical TES' means the same design or the same chip, and the Tc and operating points, are not stated.

**Literature.** None.

**Authors' reply considered.** Area, thickness and layout are properties of the collector, so varying them is varying the collector, and Table 1 states them. That supports a comparison of three collector designs, not of materials. It does not cover run conditions: p. 9 reports different noise, and the conclusions (§5) attribute the gain to heat capacity, coupling and pair breaking without returning to it.

**Alternatives.** Differences in TES chip, operating point, run conditions or electronics can produce the resolution differences.

**Standard practice.** Matched noise and operating points, or repeats with swapped chips and several devices (P-5, P-17).

**Strongest reading.** Three assemblies of the same component designs with different collectors, measured under unequal conditions.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Table 1, Fig. 4, Fig. 5, p. 9
- **Would settle it:** Tc, bias, bath temperature, run and chip identity for each detector; repeat at matched noise.
- **Summary:** Component designs match, but noise differs by orders of magnitude, and collector material, area, thickness and layout all change together.

### D-02: Collector heat capacities

**Claim (verbatim).** "Heat capacity (µJ K−1 ) 7.7 × 10−7 1.5 × 10−6 1.3 × 10−7 (Au)" (Table 1, p. 9)

**Internal evidence.** Calculation: C = γ_v V T with γ_Au ≈ 71 and γ_Cu ≈ 97 J m⁻³ K⁻² (recalled textbook values). V(Au) = 3 mm² × 0.2 µm = 6×10⁻¹³ m³, so C/T = 4.3×10⁻¹¹ J/K² and the printed 7.7×10⁻⁷ µJ/K = 7.7×10⁻¹³ J/K corresponds to T = 18 mK: the unit and the Au value are consistent with a W TES temperature. V(Cu) = 7.5×10⁻¹³ m³ gives T = 21 mK for 1.5×10⁻⁶ µJ/K; at one temperature the Cu/Au ratio would be 1.7, against 1.95 in the table. The Al/Au entry 1.3×10⁻⁷ µJ/K gives 18 mK with a Au area of 0.17 mm² (300×300 µm + 2×500×80 µm, as drawn in Fig. 4) but 23 mK with the printed 0.13 mm²; at 18 mK the printed area would give about 1.0×10⁻⁷ µJ/K.

**Literature.** None needed beyond the constants.

**Alternatives.** Different constants or a different temperature per detector could account for the ratio; neither is stated.

**Standard practice.** State formula, γ values, temperature and volumes (P-14).

**Strongest reading.** The magnitudes are right for millikelvin operation and the ordering Al/Au < Au < Cu holds.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 4
- **Would settle it:** State the temperature, constants and Au area used.
- **Summary:** Magnitudes and ordering fit about 18-20 mK; the Al/Au value needs 0.17 mm², not the printed 0.13 mm², and Cu/Au is 1.95 against 1.7 expected.

### D-03: Pulse shapes of the three detectors

**Check.** Templates peak at about 83 ms (Au), 91 ms (Cu), 90 ms (Al/Au) for a common onset near 81-82 ms; at 200 ms they are about 0.07, 0.43 and 0.16. The rest of the sentence (Al/Au rise like Cu, decay between) agrees. No time constants or uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 5 shows this; Al/Au lies between in decay with a rise like Cu.

### D-04: Cu slow because of heat capacity

**Claim (verbatim).** "The slower rise and decay times observed for the Cu phonon collector, relative to Au, can be attributed to its higher heat capacity" (§4.2, p. 8)

**Internal evidence.** Table 1 gives a factor of about 2 (1.7 by calculation, D-02). No thermal model is shown, and the decay in Fig. 5 differs by much more than a factor of 2 at late times.

**Literature.** None.

**Alternatives.** Different Tc or bias point, bath coupling, interface quality of the sputtered or evaporated film.

**Standard practice.** Lumped thermal model (P-7).

**Strongest reading.** Higher heat capacity is one contributor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table 1, Fig. 5
- **Would settle it:** Thermal-model fit with matched operating points.
- **Summary:** Cu has about twice the collector heat capacity, but no estimate shows this produces the observed slowing and run conditions differ.

### D-05: Cu coupling weaker than Au

**Claim (verbatim).** "and weaker electron-phonon coupling compared to Au [35]." (§4.2, p. 8)

**Internal evidence.** No evidence beyond the citation.

**Literature.** [35] is the same work as [29] (Tong et al.). It gives λ_ep(Cu) = 0.20 (DFT), 0.14 (experiment) against λ_ep(Au) = 0.18, 0.15 (C-002), computed or quoted for normal metals, mostly at 300 K. Nothing in it shows a weaker coupling in Cu at millikelvin temperature.

**Effect on conclusions.** The clause explains the slower Cu pulse only; the abstract and §5 do not use it, so removing it leaves every conclusion standing.

**Alternatives.** The millikelvin electron-phonon conductance G = 5ΣVT⁴ depends on film disorder and volume; it needs film-specific data.

**Standard practice.** Cite a low-temperature Σ for the films used (P-10).

**Strongest reading.** Not established either way by this citation for the regime of the experiment.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; paper: §4.2
- **Would settle it:** Measured or literature Σ for Au and Cu films of comparable thickness and resistivity at millikelvin temperature.
- **Summary:** The cited table gives nearly equal coupling constants for Cu and Au (higher for Cu in DFT, lower in experiment); it does not show Cu is weaker.

### D-06: Al/Au slowness not from heat capacity

**Check.** τ ≈ C/G: with smaller collector C, a slower pulse needs a smaller G or an extra process. The argument holds for the collector's own C; it assumes matched operating points, which are not shown (D-01).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** At equal conductances a smaller heat capacity cannot slow the pulse.

### D-07: Quasiparticle diffusion timescale

**Claim (verbatim).** "This additional diffusion step, absent in the Au-only design, may therefore introduce an extra timescale into the signal formation process [15], plausibly contributing to the slower pulse response" (§4.2, p. 9)

**Internal evidence.** No estimate is given. Calculation: t ≈ L²/D with L ≈ 1 mm and an assumed quasiparticle diffusivity of 10⁻³ to 10⁻¹ m²/s (assumption, not measured here) gives 10 µs to 1 ms, against a rise of roughly 8 ms (Fig. 5).

**Literature.** [15] (C-003) models diffusion with loss in 300 nm Al films and finds a diffusion length of about 130 µm, set by film thickness. It supports that diffusion and trapping occur, not a millisecond timescale.

**Alternatives.** Slow release from shallow traps, a weaker Al/Au or Au/wire conductance, operating point.

**Standard practice.** Vary Al pad length, or show the estimate (P-7).

**Strongest reading.** Diffusion adds a step; its contribution to the millisecond shape is not shown. The text's own wording is tentative.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §4.2; C-003
- **Would settle it:** Pulse shapes for Al pads of two lengths at matched operating points.
- **Summary:** An order-of-magnitude estimate puts diffusion over a 1 mm pad well below the millisecond scales seen.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-02
- Registry changes made in this phase: none
