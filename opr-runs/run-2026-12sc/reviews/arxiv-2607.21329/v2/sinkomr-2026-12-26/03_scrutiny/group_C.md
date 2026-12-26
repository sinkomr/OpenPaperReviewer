# Phase 3: Group C, QP energy and gap difference

### C-01: QP energy width is not small

**Claim (verbatim).** "As we now show, assumption δEqp ≪ h̄ω01 must be ruled out." (Sec. IV A, p. 6)

**Internal evidence.** The first argument (finite ΔΓ↑ on the fluxonium) is weakened by the leakage the paper later invokes. The second is independent: transmon ΔΓ↑ = 3 and ΔΓ↓ = 81 ms⁻¹ at 3.81 GHz give kBTqp/h = 3.81/ln 27 = 1.16 GHz, well above f01 = 0.28 GHz.

**Literature.** Thermalised QP distributions with nonequilibrium density are reported in [C-004], there at much lower temperature after no injection.

**Alternatives.** Transmon excitation from another source during injection (photons): not tested on the transmon.

**Standard practice.** One measurement, no uncertainty on the 3 ms⁻¹ (P-2). (P-9, P-14)

**Strongest reading.** QPs shortly after injection are not confined far below hf01 at half flux.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. IV A
- **Summary:** The co-fabricated transmon shows excitation consistent with about 1.2 GHz.

### C-02: Effective QP temperature

**Check.** 3.81 GHz/ln(81/3) = 1.16 GHz. It assumes the transmon sees the same distribution as the fluxonium. Fig. 10 fits give 1.2-2.1 GHz across devices with different injection settings.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputed 1.16 GHz; no uncertainty, and the fit is sensitive to it (see D-04).

### C-03: Gap difference from thickness

**Check.** Δ = 180 µeV + (600 µeV·nm)/t gives 195 and 187.5 µeV, a difference of 7.5 µeV = 1.81 GHz. Marchegiani et al. [C-002] state the relation and note that a depends on deposition.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputes from the cited relation.

### C-04: Resonance at 1.72 GHz

**Claim (verbatim).** "We observe a peak at ω02 /2π ≈ 1.72 GHz [Appendix J 2], consistent with the thickness-based estimate." (Sec. IV B, p. 7)

**Internal evidence.** ΔΓ02 near 0.1 Φ0 reaches about 2 ms⁻¹ with error bars near ±1, over a floor below 1. A similar rise appears near −0.09 Φ0, which supports a symmetric feature. The width spans roughly 0.06-0.15 Φ0, or f02 = 1.60-1.85 GHz (recomputed). The model in Fig. 14(a) predicts a sharp spike of about 12 ms⁻¹ there; none is resolved. The fit that omits Γ20 and Γ21 also biases Γ02 low (F-05).

**Literature.** A resonance at hf = δΔ was seen in a transmon by Diamond et al. [C-005].

**Alternatives.** A two-level system or a readout artefact at that flux: not excluded.

**Standard practice.** Position quoted to three digits without uncertainty (P-2). (P-2, P-14)

**Strongest reading.** There is a weak feature near 1.6-1.85 GHz, compatible with the 1.8 GHz thickness estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 12(b); C-005
- **Would settle it:** A finer flux scan of the 0→2 rate with longer averaging and a fitted resonance position.
- **Summary:** A weak, broad bump with no fitted position or uncertainty.

### C-05: Equal-gap prediction

**Check.** Independent diagonalisation and numerical integration give 3.82 for equal densities and δΔ = 0, against a measured ratio of about 1.1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed as 3.82.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
