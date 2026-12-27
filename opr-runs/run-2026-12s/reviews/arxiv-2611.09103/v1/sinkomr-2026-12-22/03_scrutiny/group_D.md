# Phase 3: Group D: Raman analysis

### D-01: Raman intensity gradient

**Check.** Medians read here rise from 101 to 180 counts (E'2g) and from 175 to 287 counts (A1g) from top to bottom third (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Both intensities rise toward the bottom, opposite to the PL.

### D-02: Caption says decrease

**Check.** The maps show both intensities falling from the bottom edge to the top, which is the direction of the arrow and distance axis in Fig. 3a; the text's "increase" is the same trend read toward the defective end (P-13). The caption is right in that direction but does not name it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Intensity decreases along the arrow of Fig. 3a; the caption should name that direction.

### D-03: Twofold greater A1g increase

**Claim (verbatim).** "The A1g optical phonon, which corresponds to the out-of-plane lattice vibration, exhibits a greater (more than twofold) increase in Raman scattering intensity in contrary to in-plane E12g mode." (Results, p. 7)

**Internal evidence.** Map medians: A1g ×1.64, E'2g ×1.78. Fig. 3d peaks: A1g ×1.57, E'2g ×1.62. In absolute counts A1g rises more (about 112 against 79, a factor 1.4), still not twofold.

**Literature.** Not applicable.

**Alternatives.** The statement might mean absolute counts; that gives 1.4–1.5, not more than 2.

**Standard practice.** State the measure used (P-14).

**Strongest reading.** A1g gains more counts than E'2g; the relative gains are alike.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b,d
- **Would settle it:** Quote region-averaged ratios for both modes.
- **Summary:** Both modes rise by a similar factor, about 1.6–1.8.

### D-04: Raman slopes

**Claim (verbatim).** "Both modes are fitted with a linear function, giving slopes of (0.041 ± 0.003) and (0.075 ± 0.004) cm⁻¹/μm for the E12g and A1g modes, respectively." (Results, p. 7, Fig. 3e,f)

**Internal evidence.** Red-line end points read from the embedded image: E'2g 382.49 → 383.84 cm⁻¹ and A1g 402.71 → 405.19 cm⁻¹ over 0.12–15.0 µm, giving 0.090 and 0.167 cm⁻¹/µm (±0.003). Ratios to the stated values: 2.20 and 2.23. Both match the paper's α = 2.22, so the stated numbers look like slopes divided by α (units of 10¹³ cm⁻²/µm), applied to E'2g too, where that α does not apply.

**Literature.** None needed.

**Alternatives.** A mislabelled distance axis: the arrow in Fig. 3a is about 15 µm on the scale bar, so no.

**Standard practice.** Recomputable numbers (P-14).

**Strongest reading.** Both modes stiffen toward the top; the A1g/E'2g slope ratio of about 1.8 is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3e,f
- **Would settle it:** Restate slopes as about 0.090 and 0.167 cm⁻¹/µm with refitted uncertainties.
- **Summary:** The plotted lines are 2.2 times steeper than stated.

### D-05: Mode sensitivity to doping

**Check.** Chakraborty et al. report 4 cm⁻¹ A1g softening and about 0.6 cm⁻¹ for E'2g at 1.8×10¹³ cm⁻² [C-001] (P-20); Michail et al. use the same values [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-001
- **Summary:** The cited gating study reports exactly this.

### D-06: Raman: doping is primary cause

**Claim (verbatim).** "Therefore, the analysis of the Raman modes mapped across the flake indicates that electron doping is the primary cause of the gradient, particularly in the bottom region." (Results, p. 7)

**Internal evidence.** The mode separation changes by 0.7 cm⁻¹ between map thirds and 1.1 cm⁻¹ end to end, which a common-mode drift cannot produce. The two-variable estimate (C-01) puts about 90 % of the A1g change on carrier density.

**Literature.** Method follows [C-001][C-002].

**Alternatives.** Photo-induced doping at 10 mW: in Fig. 4f the two spots coincide below 1 mW and separate above it, so the contrast may not be a property of the as-grown flake.

**Standard practice.** Map at non-perturbing power; Michail used below 0.7 mW [C-002] (P-22).

**Strongest reading.** Under 10 mW illumination the Raman positions are consistent with more electrons, and more tensile strain, at the bottom.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e,f; paper: Fig. 4d,f; C-001; C-002
- **Would settle it:** Maps and line cuts repeated below 1 mW, decomposed into strain and doping.
- **Summary:** At 10 mW the A1g slope is mostly doping under a two-variable model; strain also contributes and the difference fades at low power.

### D-07: Strain cannot explain the A1g shift

**Check.** With γ_A ≈ 0.15 [C-002], 2.5 cm⁻¹ of A1g softening needs about 2 % strain, which would move E'2g by about 13 cm⁻¹ against 1.35 observed. The figure meant is presumably 3f, not 3b (P-19).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-002
- **Summary:** A1g is weakly strain-sensitive; explaining its shift by strain would need far more E2g shift than seen.

### D-08: Doping enhances Raman intensity

**Claim (verbatim).** "As the electron density (and A- trion population) increases in the defective region, more phonons are generated in the scattering process, and a stronger Raman signal is observed" (Results, p. 7)

**Internal evidence.** Offered as further evidence of doping. Spontaneous Raman intensity is not set by the number of phonons generated by free carriers. Fig. 4c,e show only 1.1–1.2 times more intensity in the defective spot at 10 mW, against 1.6–1.8 times in the maps.

**Literature.** The gating study reports A1g broadening with doping, not an enhancement mechanism [C-001].

**Alternatives.** Resonance with a shifted exciton, thin-film interference, focus, substrate coupling.

**Standard practice.** Normalise to the Si peak (P-7).

**Strongest reading.** Raman intensity is higher at the bottom; why is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** Intensity against gate-controlled density at fixed optics, normalised to Si.
- **Summary:** No mechanism is established and alternatives for the intensity change are untested.

### D-09: Density change across the flake

**Claim (verbatim).** "the net change in doping density across the studied MoS2 flake is estimated to 1.13 × 1013 𝑐𝑚−2." (Results, p. 7)

**Internal evidence.** 2.48 cm⁻¹ / 2.22 = 1.12×10¹³ cm⁻², reproducing the value from the plot (not from the stated slope, which would give 0.51×10¹³). Strain correction: about 1.0×10¹³. No uncertainty is given.

**Literature.** Coefficient from gated exfoliated devices [C-001]; transfer to illuminated CVD flakes is an assumption. Ref. [34] was not opened [C-012].

**Alternatives.** The trion–exciton splitting should grow by the change in Fermi energy [C-003]: for Δn = 1.1×10¹³ and m* = 0.35 m₀, about 39 meV. Fig. 2d,e show 39 and 37 meV. Fig. 4f shows 0.6 cm⁻¹ between the spots at 10 mW and none below 1 mW. Either the static change is much smaller or these spectra are not representative (B-04).

**Standard practice.** Uncertainty and a cross-check (P-4, P-21).

**Strongest reading.** If all residual A1g softening at 10 mW is doping, the end-to-end difference is about 1×10¹³ cm⁻².

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3f; paper: Fig. 2d,e; C-001; C-002; C-003
- **Would settle it:** Low-power Raman decomposition with an uncertainty budget, checked against transport or gating.
- **Summary:** About 1.0–1.1×10¹³ follows from the A1g shift at 10 mW, but other data disagree with a static change of that size.

### D-10: Agreement with literature range

**Claim (verbatim).** "This value agrees with the reported range of values for CVD-grown MoS2" (Results, p. 7)

**Internal evidence.** No range is stated.

**Literature.** Ref. [11] was not reached [C-009]; its title concerns atomic defects, so whether it gives a carrier-density range needs checking.

**Alternatives.** Not applicable.

**Standard practice.** Quote the range (P-13).

**Strongest reading.** Not assessable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-009
- **Would settle it:** State the range and the source that reports it.
- **Summary:** The cited paper could not be opened and no range is quoted.

## Group D summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
