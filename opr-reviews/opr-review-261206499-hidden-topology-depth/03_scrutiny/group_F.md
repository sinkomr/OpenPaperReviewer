# Group F: Literature and comparison with experiment

Re-read before writing: Sec. I (pp. 1–2), Sec. III F (pp. 9–10), Fig. 7(a); Ref. [26] (C-001, arXiv:2008.00725v1, full text) and Ref. [27] (C-002, full text at nature.com).

### F-01: ~40 nm compact textures at 90 K in a 50 nm amorphous DyCo3 film [26]

**Check.** Ref. [26] reports compact skyrmions "for the class of amorphous alloys", in a "DyCo3 (50 nm)/Ta(3 nm) film", identified by "x-ray magnetic scattering, scanning transmission x-ray microscopy, and Hall transport", with "a characteristic core radius of about 40 nm" at 90 K [C-001]. The citation supports the sentence.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-02: Néel-type walls in projection at 26 K [27]

**Check.** Ref. [27]: "For all isolated ferrimagnetic skyrmions, we observe that the domain walls are of Néel-type", using XMCD- and XMLD-STXM at 26 K on a 50 nm DyCo3 film [C-002]. Supported. "In projection" is the paper's own, appropriate qualifier for a transmission measurement.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-03: experimental core radius 35–42 nm (±5 nm)

**Check.** Ref. [26]: "a skyrmion core or center radius of R=35 ± 5 and 42 ± 5 nm for the profiles along the vertical and horizontal direction" [C-001]. Supported. The same fit gives "a domain wall width of w = 50 ± 5 nm" [C-001], which the paper does not quote (see F-04).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-04: the radius map constrains (D, Keff) compatible with experiment

**Claim (verbatim).** "These values lie towards the smaller-radius part of the simulated isolated-skyrmion region in Fig. 7(a). The calculated radius map therefore constrains combinations of D and Keff that are compatible with the experimentally observed lateral length scale." (Sec. III F, p. 9)

**Internal evidence.** The first sentence is right: 35–42 nm sits at the dark (small-R) end of Fig. 7(a), at high Keff and low D. The second sentence leans on three things the paper does not address.

1. **Single-cell vs depth-resolved radius.** At the depth-resolved model's own parameters (Keff ≈ 57 kJ/m³, D = 0), Fig. 7(a) reads about 40–45 nm, but the ten-layer model gives ⟨R⟩ ≈ 64.5 nm (Fig. 4d, 5b). The approximation used for the map therefore underestimates R by roughly a third at this point, and the (D, Keff) region "compatible" with 35–42 nm would shift if the depth-resolved model were used. The paper notes in general terms that the single-cell model gives "approximate in-plane length scales" (Sec. II B), but does not quantify this or carry it into Sec. III F.
2. **Wall width.** The same experimental fit gives w = 50 ± 5 nm [C-001]. The simulated w spans 5.5–9 nm over the whole map (Fig. 7b). No point on the map reproduces both R and w. If the experimental w is resolution-limited (the STXM resolution is 65 nm [C-001]), the experimental R is likewise affected, and the comparison of R alone needs that caveat.
3. **Fixed A and Ms.** The constraint holds only for A = 6 pJ/m and Ms = 4.2×10^5 A/m. The paper says the constraint is useful "particularly when the remaining material parameters are known independently" (F-05), which is fair.

**Literature.** Ref. [26]'s own estimate is Keff = 2.5×10^4 J/m³ and D = 0.25–0.35 mJ/m² [C-001]. At that point Fig. 7(a) reads about 55–65 nm, not 35–42 nm. The paper does not note this discrepancy between its simulations and the cited work's parameter estimate. Ref. [27] reports radii of 45–65 nm at 26 K and 140–260 mT [C-002]; the depth-resolved R of 64.5 nm is closer to that, though the conditions differ.

**Alternatives.** Different definitions of R (θ = π/2 contour here, a profile fit convolved with a 65 nm beam in [26]) could account for part of the difference. Nothing in the paper reconciles them.

**Standard practice.** P-14, P-21: when simulations are compared with a measured size, the comparison normally uses the same model as the headline results, the same definition of the quantity, all measured quantities available (here R and w), and the parameter uncertainty.

**Strongest reading.** Within the single-cell approximation and at fixed A and Ms, experimental radii of 35–42 nm correspond to the high-Keff, low-D corner of the map. That this identifies DyCo3-compatible (D, Keff) is not established, given the roughly one-third shift between the two models and the unmatched wall width.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), Fig. 5(b), Fig. 7(a,b), Sec. III F; C-001
- **Would settle it:** depth-resolved runs at a few (Keff, D) points from the "compatible" region, with R and w computed the way [26] defines them (including convolution with a 65 nm beam), compared with both measured R and w.

### F-05: size alone is not a unique signature of finite DMI

**Check.** Fig. 7(a) shows R depending on both D and Keff along a family of contours, so a given R is reached by many (D, Keff) pairs. The statement follows directly, and its condition ("particularly when the remaining material parameters are known independently") is appropriate.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### F-06: normal-incidence measurements cannot by themselves resolve the ambiguity

**Check.** It follows from B-01 and G-01. Two states with the same mz profile give the same projected-mz contrast. Supported within the model.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

## Group F summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-04 (H-02)
- Registry changes made in this phase: none
