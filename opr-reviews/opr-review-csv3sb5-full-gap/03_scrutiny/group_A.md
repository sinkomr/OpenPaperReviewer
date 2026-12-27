# Group A: Samples and surface

### A-01: RRR of the two batches

**Claim (verbatim).** "Measurements on one crystal from each growth batch give RRR = 323 for the high-RRR samples and 43 for the lower-RRR samples" (p. 1; Fig. 5; End Matter)

**Internal evidence.** Fig. 5(a): ρ(300 K) ≈ 85 µΩ cm, inset ρ(4 K) ≈ 0.26 µΩ cm, ratio ≈ 330. Fig. 5(b): ρ(300 K) ≈ 112 µΩ cm, ρ(4 K) ≈ 2.7 µΩ cm, ratio ≈ 41. Both agree with the stated 323 and 43 within plot-reading accuracy. The End Matter gives the ratio at four reference temperatures, which is a useful disclosure because the high-RRR curve is still falling at 4 K.

**Literature.** RRR of a few hundred is higher than commonly reported for CsV3Sb5 (e.g. RRR ≈ 48 in [C-003], ≈ 84 in [C-007]); the paper does not comment on this.

**Alternatives.** A resistivity ratio is insensitive to contact geometry errors, so geometry does not matter here. A low ρ(4 K) could reflect a partial superconducting or filamentary path above bulk Tc; the inset of Fig. 5(a) shows a flat ρ between 4 and 10 K, which argues against this.

**Standard practice.** Contact configuration, current and dimensions are not stated (P-33, P-34): optional for a ratio. No uncertainty (P-3). The claim says exactly what was done: one crystal per batch, not the STM samples (P-37, P-38).

**Strongest reading.** The claim as written.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5(a,b); End Matter p. 7

### A-02: TCDW and zero resistance of the high-RRR crystal

**Check.** Fig. 5(a) shows the kink near 95 K and the inset shows ρ reaching zero near 2.9 K. The zero-resistance Tc is somewhat above the commonly quoted 2.5 K, which the paper's introduction cites, but within the range reported for clean crystals ([C-006] gives 3.0 K at zero resistivity).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-03: Incomplete transition of the lower-RRR crystal

**Check.** The Fig. 5(b) inset shows ρ falling from ≈ 2.7 µΩ cm to a small but non-zero value by 2.7 K and staying finite to 2 K, as stated. The paper does not draw the consequence: the lower-RRR crystal does not show bulk zero resistance down to 2 K, so its superconductivity may be inhomogeneous; this matters for D-03 and D-06.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-04: Sb-terminated surface with 2×2 and unidirectional 4a0 order

**Check.** Fig. 1(d) shows a honeycomb lattice; Fig. 3(c) and Fig. 4(a,b) show Bragg, 2×2 and 4a0 peaks. The termination assignment follows [30], which identifies a honeycomb Sb surface with the same 2a0 and 4a0 modulations [C-001]. Routine.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### A-05: Assignment of dark depressions as SbV vacancies

**Claim (verbatim).** "The lattice overlay in Fig. 1(d) places the dark depressions at Sb1 sites in the V–Sb1 plane, directly beneath the centers of surface Sb2 hexagons. We denote these defects SbV vacancies." (p. 2)

**Internal evidence.** Fig. 1(d), viewed at 400 dpi, shows a periodic lattice in which every Sb2 hexagon centre is dark; the inset overlays the lattice on that periodic contrast. No isolated defect is visible in Fig. 1(d). The isolated dark depressions are in Fig. 2(a–c), which show no atomic lattice overlay. So the registry that the paper shows is of the regular hexagon-centre sites, not of the defects. The step from "isolated defect at a hexagon centre" to "missing Sb1 atom" is argued from the pz tunneling channel (p. 2), not measured.

**Literature.** [C-001] assigns a hole-like defect at the Sb site to an Sb vacancy, also from topography.

**Alternatives.** A substitutional impurity or an adsorbate at the hexagon centre, or a vacancy in a different layer that appears at the same lateral site, would look similar. Nothing in the paper excludes these; for the claims built on A-05 (C-01, C-03), the defect's identity matters less than its being a localized nonmagnetic scatterer.

**Standard practice.** An atomically resolved topograph containing the defect with the lattice overlay, or bias-dependent topographs, would establish the site; a chemical identification usually needs calculation or comparison with controlled doping (P-8, P-26).

**Strongest reading.** The defects are isolated point defects that appear as dark depressions on the Sb-terminated surface; their location at the Sb1 site and their identity as vacancies are consistent with [30] but not shown here.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1(d), Fig. 2(a–c), p. 2; C-001
- **Would settle it:** an atomic-resolution topograph containing an isolated defect with the lattice overlaid on that same image.

### A-06: Vacancy densities 0.3% and 3.2%

**Claim (verbatim).** "The lower-RRR sample has an SbV-vacancy density about ten times that of the high-RRR sample, 3.2% versus 0.3% of surface unit cells." (p. 2)

**Internal evidence.** Recomputed: with a0 ≈ 0.55 nm, a surface unit cell is (√3/2)a0² ≈ 0.26 nm², so a 45 × 45 nm² topograph holds ≈ 7700 cells; 0.3% is ≈ 23 vacancies and 3.2% ≈ 250. Fig. 2(a) shows a few tens of dark depressions and Fig. 2(b) many more, consistent with these numbers. The ratio 3.2/0.3 ≈ 11 matches "about ten times". The thresholding method is stated (4–6 σ).

**Literature.** None needed.

**Alternatives.** With ≈ 23 counts, the high-RRR value carries a counting uncertainty of about ±20%, and one field of view may not represent the sample; neither changes the order-of-magnitude contrast.

**Standard practice.** No uncertainty given (P-3); one field of view per batch (P-43); segmentation rule stated but its sensitivity to the 4–6 σ range not reported (P-42). These are notes; the order-of-magnitude difference stands.

**Strongest reading.** The claim as written, as a comparison of two fields of view.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b); End Matter p. 8

## Group A summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01 (framing of "clean"), A-03 (D-03, D-06), A-05 (C-01, C-03, C-07), A-06 (D-03)
- Registry changes made in this phase: none
