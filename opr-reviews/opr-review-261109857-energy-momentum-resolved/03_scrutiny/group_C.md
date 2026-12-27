# Group C: Pair momentum

Re-read for this group: p. 4, Fig. 3d (rendered and viewed), Fig. 2a, Supp. Table 1; ref_33.md.

### C-01: Maximum at K = 0

**Claim (verbatim).** "A pronounced maximum is observed at K = 0" (p. 4)

**Internal evidence.** Fig. 3d is a coarse map (bins about 0.1 Å⁻¹, axes ±0.5 Å⁻¹) built from events within about 75 × 75 meV of the origin. Its brightest pixel is at K = 0; a second, weaker pixel lies near (0, −0.4) Å⁻¹ and several faint ones are scattered around. No uncertainty, counts or bootstrap band are given for this map, and no comparison map (200 K, or an off-peak energy window) is shown.

**Literature.** Not applicable to the observation.

**Alternatives.** A statistical fluctuation in a sparse map; not quantified.

**Standard practice.** Uncertainty for the K map, as was done for Fig. 3c (P-18).

**Strongest reading.** In the displayed map the maximum pixel is at K = 0.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: The correlated signal comes from pairs with zero momentum

**Claim (verbatim).** "indicating that the dominant contribution to the correlated signal arises from electron pairs with zero pair momentum, as expected for Cooper pairing in optimally doped Bi-2212 [20, 33]." (p. 4)

**Internal evidence.** The two 2e-ARPES acceptance regions (4 and 5 in Fig. 2a) are placed symmetrically about Γ, at kx ≈ ±0.9 Å⁻¹ with similar size. The set of K = k1 + k2 values that the apparatus can record is therefore the autocorrelation of the two windows, which is centred on K = 0 and largest there. Any correlated pair signal spread over both windows, whatever its intrinsic K distribution, will tend to show its largest count near K = 0. The paper does not normalize Fig. 3d by this acceptance, and does not show the K distribution for a control (200 K, or events away from E1 = E2 = 0) that would reveal the acceptance shape. P(2) divides by I(2) + I_acc, which partly normalizes for single-electron intensity but not for the geometric number of (k1, k2) combinations per K bin.

**Literature.** [33] predicts the condensate contribution only for k2 = −k1 [C-002], so K = 0 is the expected signature. The question is whether the measurement discriminates it.

**Alternatives.** Acceptance geometry (above): not excluded. Momentum conservation in ordinary (non-condensate) double photoemission also produces pair correlations in K ([C-006], abstract: pair diffraction when K changes by a reciprocal vector), which would be shaped by the same windows.

**Standard practice.** Show that the K distribution of the true coincidences is narrower than the acceptance autocorrelation, or compare with the K map of a control (P-16, P-26).

**Strongest reading.** The correlated events near E1 = E2 = 0 are consistent with K = 0; the map does not by itself show that they are concentrated at K = 0 more than the symmetric acceptance would make them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a; Fig. 3d; Supp. Table 1; C-002
- **Would settle it:** the acceptance-normalized K distribution, or the K map of a control window (off-peak energies or 200 K) processed identically.

### C-03: No pair-density-wave signature

**Claim (verbatim).** "At least for optimal doping, no signature of a pair-density wave, corresponding to a peak at non-zero K [33], is observed [34]." (p. 4)

**Internal evidence.** Fig. 3d shows no clear peak at a fixed non-zero K; one weaker pixel near (0, −0.4) Å⁻¹ is not discussed. A PDW period of about 8a would give Q ≈ 2π/(8 × 3.8 Å) ≈ 0.2 Å⁻¹, about two bins, so such a peak would in principle be resolvable in the map. But the sensitivity of the measurement (how strong a finite-K peak would have to be to be seen in this sparse map) is not stated, and the energy window used was centred at E1 = E2 = 0 for K = 0 pairs, while [33] places PDW pair emission from states near (±Q/2, ±π) [C-002], which may not lie inside regions 4 and 5.

**Literature.** [33] predicts a zero-energy peak at K = ±Q for a PDW [C-002]. Whether bulk PDW order is expected at optimal doping without a field is not claimed.

**Alternatives.** A PDW signal below the sensitivity, or outside the acceptance.

**Standard practice.** An upper limit on finite-K weight relative to the K = 0 peak (P-18).

**Strongest reading.** No finite-K peak is evident in this acceptance and statistics; no limit is set.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Fig. 2a; C-002
- **Would settle it:** an upper limit on P(2) at K = ±Q relative to K = 0, with the acceptance for PDW momenta shown.

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02 (B-05)
- Registry changes made in this phase: none
