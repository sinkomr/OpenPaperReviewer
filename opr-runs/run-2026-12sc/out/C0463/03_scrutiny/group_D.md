# Group D: Mechanism and calculations

### D-01: Zero-field Fermi surfaces cannot explain the range

**Claim (verbatim).** "the corresponding upper bound set by the condition 2rc = L, shown as the orange dashed line in Fig. 2a, falls well below the observed extent of the superconducting phase" (Sec. II.C, p. 6)

**Internal evidence.** The bound recomputes to 2.5 to 2.8 T for n/n_s 1.8 to 2.3, below the 4 T zero-resistance pockets. It assumes closed cyclotron orbits of at most the main-cone size.

**Literature.** Not needed.

**Alternatives.** Edge states are also bounded by 2r_c = L in [C-001].

**Standard practice.** Order-of-magnitude criterion.

**Strongest reading.** Pockets exceed the simple bound by a factor of about 1.5 or more.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Even the largest semiclassical orbit gives a bound near 3 T, below observed pockets.

### D-02: Breakdown yields dispersive bands

**Claim (verbatim).** "once doping reaches n/ns ∼ 1.5, the electron Fermi level enters the domain of wide, overlapping bands of the Hofstadter spectrum" (Sec. II.D, p. 7)

**Internal evidence.** Fig. 3a at 1/5 and Figs. S19, S21 show flat levels below n/n_s = 1 and overlapping bands above. The model is the standard Moon-Koshino continuum with stated parameters. Not independently recomputed here.

**Literature.** Model from [29], not re-derived.

**Alternatives.** Interactions and disorder are neglected.

**Standard practice.** Adequate for a continuum calculation.

**Strongest reading.** Within the model, bands broaden and overlap above n/n_s of about 1.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 3a, S21
- **Summary:** The calculated spectra show broadened overlapping bands at higher filling.

### D-03: Threshold velocity

**Claim (verbatim).** "For the conditions of our experiment, the crossover regime ETh ∼ ∆ is reached at vH ∼ 0.42vF" (Sec. II.D, p. 6)

**Internal evidence.** E_Th = ħv_H/L = Δ gives v_H = ΔL/ħ = (1.4×10⁻³ eV × 2.0×10⁻⁷ m)/(6.58×10⁻¹⁶ eV s) = 4.25×10⁵ m/s. With v_F = 0.8×10⁶ m/s (p. 47) v_H/v_F = 0.53 and the square 0.28. The quoted 0.42 corresponds to v_F = 1.0×10⁶ m/s. The paper's next step uses 0.17 = 0.41²  (p. 7).

**Literature.** Not needed.

**Alternatives.** A longer effective length raises the threshold further; a smaller Δ near the field (not discussed, H_c2 ≈ 8 T) lowers it.

**Standard practice.** Use one v_F and the field-reduced gap.

**Effect on the conclusions.** The criterion marks where the short-junction limit is preserved, not where supercurrent ends: the paper states that for E_Th ≲ Δ the current is limited by E_Th rather than suppressed (p. 6, stated there for zero field), and asks only that ⟨v²⟩/v_F² be not "substantially lower" than the threshold (p. 7). The colour limits of Fig. 3d (0.1 to 0.5) do not use 0.17. At ⟨v²⟩/v_F² = 0.1, E_Th is still 0.6 Δ. The number needs correcting; no conclusion changes with it. A smaller Δ at high field would lower the threshold, but the paper does not use one.

**Strongest reading.** The crossover is at v_H ≈ 0.53 v_F on the paper's inputs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 6, 47
- **Would settle it:** Redo the threshold with Δ(B) and v_F = 0.8×10⁶ m/s.
- **Summary:** With the paper's Δ, L and v_F the value is 0.53, so ⟨v²⟩/v_F² is 0.28, not 0.17.

### D-04: Dispersive range narrows with field

**Claim (verbatim).** "the range of densities δn where ⟨v 2 ⟩/vF2 > 0.1 narrows as B increases, dropping to δn ∼ 0.1ns at B = 5.3 T" (Sec. II.D, p. 7)

**Internal evidence.** Fig. 3c, 5.3 T: the axis ends at 0.1 and only a narrow group near n/n_s = 1.85 to 1.9 clearly reaches it; the trend with field is visible. The summed width cannot be read precisely.

**Literature.** Not needed.

**Alternatives.** The numbers depend on the window η and on the chosen fractions.

**Standard practice.** Show the width against B.

**Strongest reading.** Fewer densities exceed 0.1 at higher field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Basis:** paper: Fig. 3c
- **Summary:** Calculated peaks above 0.1 at 5.3 T are confined to narrow windows.

### D-05: 1/R map correlates with calculated velocity

**Claim (verbatim).** "This measured 1/R map in Fig. 3e clearly correlates with that of the numerical ⟨v 2 ⟩/vF2 in Fig. 3d" (Sec. II.D, p. 7)

**Internal evidence.** Both quantities grow above n/n_s ≈ 1.4 and weaken with B, and some peaks coincide (about 1.85). At 5.3 T theory peaks near 1.6 to 1.7 and 2.05 to 2.15 are much stronger relative to experiment than others; at n/n_s 1.1 to 1.4, 2 to 3 T, the measured map is bright where the theory map is below 0.1. At 5.3 T theory clears 0.1 only in narrow peaks that run off the plotted axis, so how often it reaches the threshold of D-03 (0.17 as quoted, 0.28 recomputed) cannot be read. The theory map uses one valley (Fig. 3 caption) while SI Eq. (55) averages two. The dashed maximum-field line is drawn from experiment on both panels.

**Literature.** Krishna Kumar et al. use mean-square group velocity at E_F as a conductivity proxy in the normal state, and find it much smaller for higher p [C-008]. The paper's linecuts use p = 4, 5, 6. That work does not test it as a predictor of supercurrent.

**Alternatives.** Both 1/R and ⟨v²⟩ rise with density of states or filling; a monotonic background would give the visual likeness.

**Standard practice.** P-15: a correlation coefficient against a null such as density of states or filling alone.

**Strongest reading.** Superconducting regions and calculated high velocity share a broad density and field range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c-e; C-008
- **Would settle it:** Point-by-point correlation of 1/R with ⟨v²⟩ at matched fields, compared with the same for DOS and for a shuffled or shifted theory map.
- **Summary:** Only a broad trend matches; peaks and regions differ, and no measure of correlation is given.

### D-06: Dispersive bands are why superconductivity survives

**Claim (verbatim).** "Comparison with Hofstadter-spectrum calculations reveals that superconductivity survives where the moiré potential transforms Landau levels with quenched group velocity into dispersive magnetic Bloch bands" (Abstract)

**Internal evidence.** The support is the visual correspondence of D-05 plus the absence of clear Landau levels (C-10). The paper calls its crossover criterion a conjecture (p. 6); the abstract and conclusion drop that qualifier. ⟨v²⟩ is a bulk, infinite-crystal quantity, while the location of the high-field current is not measured.

**Literature.** Edge-state explanations of high-field pockets exist [C-001] and are not tested in moiré devices.

**Alternatives.** Edge or filament Andreev states aided by the moiré potential; enhanced normal conductance (lower R_N, higher E_J) at band overlaps without a change of mechanism.

**Standard practice.** A test that varies the mechanism: length dependence of the maximum field against ⟨v²⟩, or width dependence.

**Strongest reading.** The high-field pockets in two moiré devices lie where the model has dispersive bands, which is consistent with the Hofstadter-band mechanism.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Would settle it:** Maximum field against L and W in devices of one twist angle, and a theory of I_c (not only ⟨v²⟩) with the junction geometry.
- **Summary:** A plausible explanation with qualitative support; alternatives are not tested.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
