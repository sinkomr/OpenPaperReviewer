# Group D: Nanowires (Ge0.88Sn0.12)

Re-read: Sec. 3.3 (pp. 10–12), Fig. 3 (viewed at 300 dpi), Fig. SI-2b–f, Fig. SI-3, SI S5 (Eq. 6).

### D-01: oscillations are SdH, not UCF

**Claim (verbatim).** "increases systematically with magnetic field and exhibits clear periodicity in inverse magnetic field (Fig. 3c), demonstrating that the observed oscillations originate from Landau quantization and therefore correspond to SdH oscillations rather than universal conductance fluctuations." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 3c shows two maxima (1/B ≈ 0.09 and 0.15 T⁻¹) and two minima above 1/B ≈ 0.18 T⁻¹ nothing resolvable; two maxima define a frequency (≈16.7 T) but cannot by themselves show periodicity in 1/B rather than in B (P-30). Other features do favour Landau quantization: the maxima at ≈10.8 and ≈6.5 T coincide with B = F/(n + ½) for F = 16.2 T and n = 1, 2; the pattern is symmetric in ±B (Fig. 3b); the amplitude grows with B and is damped smoothly with T; and the same extrema appear in the 2500-nm segment of the same wire (Fig. SI-2c), whereas UCF patterns of different segments are uncorrelated. The raw Rxx (Fig. 3a) shows the humps directly, so the feature is not created by background subtraction (P-18).

**Literature.** Not needed.

**Alternatives.** UCF: argued against by the reproducibility between segments and by symmetry. Magnetoresistance structure from the background subtraction: excluded by the raw data. A geometric (boundary) magnetoresistance peak where the cyclotron diameter matches the width: at 6–11 T the cyclotron diameter (E-07) is about 16–45 nm, far below 300 nm, so excluded.

**Standard practice.** T-QUANTUM-OSCILLATIONS 1: number of periods stated; with ≈2 periods a Landau-index assignment is the usual check, and it is consistent here but not shown by the paper.

**Strongest reading.** The nanowire magnetoresistance shows two Landau-level-like maxima whose positions, B-symmetry, temperature damping and reproducibility between segments are consistent with SdH oscillations at F ≈ 16 T; "clear periodicity" is not demonstrable from two extrema.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a–c; Fig. SI-2c
- **Would settle it:** Data to higher fields or lower T showing more periods, or a Landau-index plot with phase.

### D-02: Γ density 8 × 10¹⁶ cm⁻³

**Claim (verbatim).** "The oscillation frequency of 16.2 T corresponds to a Γ-electron concentration of approximately 8 × 1016 cm-3, consistent with the low-density Γ-electron transport channel established in the previous sections." (Sec. 3.3, p. 11)

**Internal evidence.** With SI Eq. 1, n2D = 3.9 × 10¹¹ cm⁻²; dividing by 50 nm gives 7.8 × 10¹⁶ cm⁻³, by the 40 nm GeSn:P thickness listed for 12 at.% in Table 1 gives 9.8 × 10¹⁶ cm⁻³. The thickness used is not stated. A spin-degenerate 3D sphere gives 3.7 × 10¹⁷ cm⁻³. The same convention issue as B-03 applies. "Established in the previous sections" refers to 3 × 10¹⁷ cm⁻³ (thinned) and 8 × 10¹⁶ (as-grown): the wire value matches the as-grown one.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-33.

**Strongest reading.** F = 16.2 T, similar to the frequency implied for the as-grown layer (≈16.5–18.5 T, B-03); the quoted density depends on an unstated thickness and a 2D convention.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.3; SI Eq. 1; SI S1 Table 1
- **Would settle it:** The thickness used and a 3D-consistent conversion.

### D-03: Γ-electron Landau quantization persists under lateral confinement (headline)

**Claim (verbatim).** "Even as the lateral dimensions approach the phase-coherence length, well-defined SdH oscillations persist, indicating that Landau quantization of Γ-electrons remains intact under lateral confinement." (Sec. 3.3, p. 11; Abstract)

**Internal evidence.** SdH-like oscillations persist in 300- and 200-nm wires (D-01, D-06). The attribution to Γ electrons rests here on the frequency (D-02) alone. By the criterion the paper used for the thinned layers (B-05: mass lighter than the ~0.08 m0 L mass), the wire oscillations do not qualify: the fitted mass is 0.157 ± 0.015 m0 (Fig. 3e) and 0.166 ± 0.019 m0 (Fig. SI-2f), twice the L reference. The paper attributes the heavy mass to buffer damping (E-06), which is not demonstrated. "Well-defined" describes two maxima in the 300-nm wire; the 200-nm wire data (Fig. SI-2e) are irregular at 2–3 K and the SI calls them "modulations akin to SdH oscillations". lφ is of order 100–300 nm (D-05), so the dimensions are indeed comparable.

**Literature.** Not needed.

**Alternatives.** A light-mass Γ pocket with extra temperature damping (the paper's view), or oscillations from another, heavier pocket. The frequency, close to the as-grown Γ frequency and far below what the 3.5 × 10¹⁹ cm⁻³ L electrons would give, favours the Γ pocket; the mass does not. Neither alternative is tested.

**Standard practice.** P-31 (frequency assignment), P-34.

**Strongest reading.** SdH-like oscillations at a frequency close to the as-grown Γ-electron frequency persist in 200–300 nm wires whose width is comparable to lφ; the mass extracted is not that of the Γ electrons, so the Γ attribution rests on frequency alone.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01, E-06
- **Basis:** paper: Fig. 3c,e; Fig. SI-2e,f; Sec. 3.1 p. 8 (0.08 m0 criterion)
- **Would settle it:** A mass measurement free of the buffer contribution (e.g. at fixed lowest temperatures with a buffer-isolated wire, or after correcting with measured buffer conductance), giving a Γ-like mass.

### D-04: τq 0.25–0.28 ps and μq ≈ 3000 cm²/Vs

**Claim (verbatim).** "yields quantum scattering times of approximately 0.25–0.28 ps at 1.6 K, corresponding to quantum mobilities approaching 3000 cm² V⁻¹ s⁻¹, comparable to those obtained for the vertically scaled heterostructures." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. 3d fits three amplitudes (500 nm spacing) and four (2500 nm) to give μq = 2966 ± 420 cm²V⁻¹s⁻¹. The Dingle exponent depends on m/τq only, so μq is determined directly; τq follows from the assumed mass. Recomputed: τq = 0.28 ps with 0.157 m0 gives 3140 cm²V⁻¹s⁻¹, so the τq values were obtained with the apparent 0.157 m0 that Sec. 3.4 says is not the intrinsic mass; with 0.061 m0, τq would be ≈0.11 ps. Three points cannot test the Dingle form (P-38). "Comparable" to the thinned layers holds for μq (3500 ± 600) and, against the figure value 0.11 ps (B-06), for τq only if the masses differ as fitted.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-35, P-38, P-42.

**Strongest reading.** μq ≈ 3000 ± 400 cm²V⁻¹s⁻¹ from three to four extrema; the τq values depend on a mass the paper itself regards as spurious.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d,e; Sec. 3.4
- **Would settle it:** Dingle fits on more extrema with residuals, and τq stated with the mass used.

### D-05: lφ ≈ 325 nm (HLN), quasi-1D regime

**Claim (verbatim).** "Hikami–Larkin–Nagaoka analysis of the weak-localization correction yields a phase-coherence length of approximately 325 nm at 1.6 K, highlighting values comparable to the nanowire dimensions which hints that the electronic transport approaches a quasi-1D regime." (Sec. 3.3, p. 11)

**Internal evidence.** Fig. SI-3 gives 2D HLN lφ = 325 nm (300-nm wire) and 306 nm (200-nm wire; SI text says 300 nm), and 1D fits 87 and 141 nm (main text: "90-130 nm"). The two analyses are mutually inconsistent in their own regimes: the 2D formula assumes lφ < W, but gives lφ > W; the 1D formula assumes lφ ≫ W, but gives lφ < W. The SI acknowledges this ("not fully 1D"). The printed SI Eq. 6, ΔG = G0 − (2Ae²/ħL)(1/lφ² − e²B²w²/3ħ²), is not the standard 1D result: Beenakker and van Houten [C-005] give δG = −(e²/h)(1/L)(1/Dτφ + 1/DτB)^{-1/2} with 1/DτB = W²/(3lm⁴) = e²B²W²/(3ħ²), i.e. a plus sign and a −½ power, and state it for "lφ, lm ≫ W ≫ l". As printed Eq. 6 is dimensionally inconsistent (e²/ħL × 1/lφ² is not a conductance); whether the printed or the standard form was fitted is not stated. The 1D fit in Fig. SI-3b,d follows the data well, which suggests a correct form was used. No uncertainties.

**Literature.** C-005 (full text): the 1D form and its condition lφ ≫ W.

**Alternatives.** Not applicable.

**Standard practice.** T-QUANTUM-TRANSPORT 4 (P-36), P-43 (model comparison). A crossover formula, or fitting with W as a check, would be usual.

**Strongest reading.** WL in the wires gives lφ of order 100–300 nm at 1.6 K, comparable to the width; the regime and a single value are not determined.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-3; SI S5, Eq. 6; C-005
- **Would settle it:** A fit with a 2D–1D crossover expression and uncertainties, and the correct Eq. 6.

### D-06: reproducible across nanostructures

**Claim (verbatim).** "Similar SdH oscillations are observed for increased contact spacings (Fig. SI-2b,c) and in 200 nm wide nanowires (Fig. SI-2d,e), confirming that this behaviour is reproducible across independently fabricated nanostructures." (Sec. 3.3, p. 11)

**Internal evidence.** SI-2c (same 300-nm wire, 2500-nm segment) reproduces the 1/B ≈ 0.09 and 0.17 T⁻¹ extrema; this is the same wire, not an independent structure. SI-2e (200-nm wire) shows extrema near 0.09 and 0.12–0.16 T⁻¹ but with extra structure and erratic 2–3 K traces. So: one additional wire, on the same chip and wafer (P-48). The panels differ in noise and detail, as separate measurements should (P-16). How many wires were fabricated and measured is not stated (P-47).

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** T-REPRODUCIBILITY 1, 2.

**Strongest reading.** The oscillations are reproduced in a second segment of the same wire and, less cleanly, in one 200-nm wire from the same wafer.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. SI-2b–e
- **Would settle it:** The number of wires measured and the fraction showing the oscillations.

### D-07: key features of coherent transport preserved under confinement

**Claim (verbatim).** "The key features of coherent transport, Landau quantization, high quantum mobility, and long phase-coherence lengths are preserved even under nanoscale confinement." (Sec. 3.3, pp. 11–12)

**Internal evidence.** Landau-quantization-like oscillations persist (D-01, D-03), μq ≈ 3000 cm²V⁻¹s⁻¹ (D-04), lφ of order 100–300 nm (D-05). Each component holds in a narrower form; the Γ attribution and a definite lφ are not established. "Preserved" compared with the planar layers: lφ in the wire (87–325 nm depending on model) brackets the planar values; μq comparable.

**Literature.** Not needed.

**Alternatives.** See D-03.

**Standard practice.** P-11.

**Strongest reading.** SdH-like oscillations, μq ≈ 3000 cm²V⁻¹s⁻¹ and WL with lφ of order 10² nm are observed in 200–300 nm wires.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-03, D-05
- **Basis:** paper: Fig. 3; Fig. SI-3
- **Would settle it:** A buffer-free Γ-like mass in the wires and an lφ from a fit valid in the wires' regime.

## Group D summary

- Verdicts: 0 Supported, 7 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03 (headline, G-05); D-05 (lφ in wires, E-03)
- Registry changes made in this phase: none
