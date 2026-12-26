# Scrutiny, group F: Energy, speed and outlook

### F-01: Minimum switching energy

**Claim (verbatim).** "the minimum theoretical energy required to induce a switching event ... is on the order of 2Δ ... this energy is approximately ~1.5 meV" (p. 6)

**Internal evidence.** For weak-coupling BCS, which the paper invokes, 2Δ(0) ≈ 3.53 kB·Tc. At Tc = 10 K that is 3.0 meV (4.9e-22 J), not 1.5 meV (2.4e-22 J), which is Δ (P-11, P-12). The ratio 274 aJ / 2Δ is then ≈5.6e5, not 1.1e6. Separately, breaking one Cooper pair does not switch a wire: a finite volume must be driven normal, so 2Δ is not a practical lower bound, and the "headroom" is much overstated.

**Literature.** 273.8 aJ is what Wang et al. report [C-002].

**Alternatives.** Not applicable.

**Standard practice.** Estimate the energy for the switched volume.

**Strongest reading.** Present switching energies are far above the pair-breaking energy.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Recompute, and estimate the energy to drive the hotspot volume normal.
- **Summary:** The quoted 1.5 meV is Δ, not 2Δ, for Tc = 10 K.

### F-02: Ballistic time

**Check.** 40 nm / (4-6 km/s) = 7-10 ps. It is an order-of-magnitude lower bound; the paper does not equate it with the device delay.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic is right.

## Group F summary

- Verdicts: 1 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
