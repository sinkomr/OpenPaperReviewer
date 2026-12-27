# Group E: Magnetic response

### E-01: √2 × √2 superstructure at 1.5 T

**Check.** Fig. 4b and its FT inset show A/B intensity contrast in a doubled cell at 1.5 T, absent at 0 T (Fig. 4a); ED11c–i show it from 0.5 T up. The images are in panels of limited size (ED11) and an edge dislocation is present (caption).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a, b; ED11
- **Summary:** doubled cell with A/B contrast appears at finite field.

### E-02: Linear splitting, g = 16.0 ± 1.1

**Claim (verbatim).** "The splitting increases linearly as the magnetic field increases (Fig. 4f), corresponding to an effective g-factor of 16.0±1.1." (p. 10)

**Internal evidence.** Fig. 4f read at 300 dpi (meV, ±0.05 plus printed bars): B = 0: −0.10 ± 0.20; 0.5 T: 0.68 ± 0.20; 1 T: 0.90 ± 0.10; 1.5 T: 1.45 ± 0.14; 2 T: 1.55 ± 0.33. Weighted fits to these values (calculation, μB = 0.05788 meV/T): through the origin g = 15.9 ± 1.1 (χ² = 2.5 for 4 dof), reproducing the quoted value; with a free intercept g = 15.5 ± 2.4 (intercept 0.03 ± 0.15 meV); unweighted g ≈ 15 through the origin and ≈ 14 with a free intercept (Phase 7 recomputation). The quoted ±1.1 is the statistical error of the fit forced through the origin, using the printed error bars; it excludes systematic effects of the peak definition (the peaks in Fig. 4e are broad, ≈1–2 meV wide, compared with the 0.4–1 mV lock-in amplitude). The 2 T point is 0.9σ below the line and the 1.5→2 T step is 0.1 ± 0.35 meV, so linearity over the last interval is not tested. Linearity over 0–1.5 T is consistent.

**Literature.** For comparison, a spin Zeeman g = 2 gives 0.116 meV/T, about 8 times smaller (calculation).

**Alternatives.** A splitting determined from peaks near the limit of the lock-in broadening.

**Standard practice.** More field points and an uncertainty that includes the peak definition (P-3, P-11).

**Strongest reading.** ΔAB grows roughly linearly with B up to 1.5 T with slope 0.9 ± 0.1 meV/T (effective g ≈ 16, range 13–18 depending on whether the line is forced through the origin).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e, f; calculation above
- **Summary:** five points are consistent with g ≈ 16; the quoted error assumes a zero intercept.

### E-03: Large g indicates non-spin origin, consistent with opposite orbital moments

**Claim (verbatim).** "This large g-factor, far exceeding the free-electron value, indicates that the splitting is unlikely to arise from spin Zeeman coupling and is instead consistent with opposite orbital magnetization on the two crystal sublattices." (p. 10)

**Internal evidence.** The ratio to g = 2 is 8 (E-02), so a spin origin needs an enhancement that the paper does not offer; an orbital moment of order 8 μB per site (half of 16 μB for opposite signs) is not computed or compared with the band structure. The magnetic length at 1.5 T is ≈ 21 nm (calculation), close to the 30 nm period, and the flux per cell is ≈ 0.32 φ0 for a 30 nm, 82° cell (area ≈ 890 nm²) and ≈ 0.39 φ0 for the cell area implied by Fig. 2i (≈ 1075 nm², calculation); the itinerant carriers (filling factor n·φ0/B ≈ 25 at n = 0.9 × 10¹² cm⁻² and 1.5 T, calculation) are strongly affected by the same field, so a field-induced reorganization is not unique to a pre-existing staggered moment. There is no zero-field evidence of a staggered moment, and only one field polarity is shown.

**Literature.** Orbital moments of Berry-curvature bands: Xiao et al. (C-009, abstract read).

**Alternatives.** Landau-level or magnetic-translation effects on the crystal; an orbital Zeeman splitting of the valley-polarized itinerant carriers that is imprinted on the lattice.

**Standard practice.** Field-direction reversal and the zero-field A/B symmetry check (P-27).

**Strongest reading.** The field-induced A/B splitting is too large for spin and is compatible with an orbital origin; the hedged "consistent with" is respected.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4f; calculation above
- **Summary:** exceeds spin by ×8; orbital is plausible; alternatives are not excluded.

### E-04: 50 mT sharpens the honeycomb pattern

**Claim (verbatim).** "a field as small as B = 50 mT noticeably sharpens the honeycomb pattern" (p. 10)

**Internal evidence.** Fig. 4g, h (VG = −2.3 V; B = 0 and 0.05 T): clearly sharper at 0.05 T. ED12a is prepared by a fast (2 V/s) gate cycle that traps a metastable state, per its caption; a slowly relaxed zero-field image is not shown. Fig. 3g shows a different zero-field honeycomb image (0.3 K) with domain and stripe features.

**Strongest reading.** In one image pair the honeycomb pattern is sharper at 50 mT than at zero field in a state prepared by a fast gate cycle.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4g, h; ED12a, b
- **Summary:** the observation is clear in one pair; the interpretation is judged in E-06.

### E-05: Honeycomb in the same region as the orbital-magnetic region

**Claim (verbatim).** "the honeycomb crystal emerges in the same region of the phase diagram where transport measurements previously identified orbital magnetism" (p. 10)

**Internal evidence.** The transport (ED2) is in a different device; the STM line is an estimate (A-01), with density reliable to about 10 % and field position unconstrained. In the density axis, the honeycomb range n = −0.37 to −0.85 × 10¹² cm⁻² lies within |n| ≤ 0.8 where ED2c shows the anomalous Hall response, apart from the part from −0.8 to −0.85. The caption of ED2 states that this region "varies from device to device". Ref. 10 (C-001) shows orbital ferromagnetism at n = −0.68 × 10¹² cm⁻² and describes the whole triangle as hosting it; ref. 59 (C-002) shows the anomalous Hall effect at the measured points n = −0.58 to −0.82 × 10¹² cm⁻² and reports it absent at low (≈ −0.5) and high (−1.0 to −2.5) density in another device, without giving a window, so the density range of the anomalous Hall region is device-specific in detail.

**Alternatives.** The honeycomb phase could lie in a different part of the (n, E) plane from the orbital-magnetic part.

**Standard practice.** A transport or magnetization measurement in the STM device, or a field calibration (P-8, P-13).

**Strongest reading.** The estimated STM line overlaps the orbital-magnetic part of the triangle seen in a different device, within the stated device-to-device variability.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: ED2; Fig. 1e; C-001; C-002
- **Would settle it:** a Hall or magnetization measurement in the STM device or the same geometry (for instance a tip-contact Hall response), or a calibrated (n, E) trajectory.
- **Summary:** overlap is inferred across devices with the field axis unconstrained.

### E-06: Alignment of orbital magnetic domains

**Claim (verbatim).** "The marked response to a small magnetic field may be interpreted as field-induced alignment of orbital magnetic domains." (p. 10)

**Internal evidence.** Only E-04. The zero-field state is the metastable state of a fast gate cycle (ED12 caption); the control of a slowly relaxed zero-field state, repeated cycles, or opposite field sign is absent. The paper's own explanation for the zero-field disorder is kinetic trapping, so a pattern that sharpens without any magnetic coupling (relaxation) cannot be ruled out. ED12c, d (0.5, 1 T) show a lattice-constant change and local suppression, while p. 10 says larger field has "little further effect".

**Alternatives.** Kinetic annealing; field-induced change in the itinerant carriers.

**Strongest reading.** A small field changes the domain texture; the attribution to magnetic domain alignment is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** none
- **Basis:** paper: Fig. 4g, h; ED12
- **Would settle it:** field-reversal and zero-field relaxation controls on the same area.
- **Summary:** sharpening is observed; the magnetic attribution lacks a relaxation control.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02, E-03, E-04, E-05
- Registry changes made in this phase: none
