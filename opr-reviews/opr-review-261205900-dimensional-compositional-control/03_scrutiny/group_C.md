# Group C: Angle dependence

Re-read: Sec. 3.2 (pp. 9–10), Fig. 2e,f (viewed at 300 dpi).

### C-01: extrema positions unchanged with tilt

**Check.** In Fig. 2e the extrema at 1/B ≈ 0.127 and 0.167 T⁻¹ (and the third near 0.21 T⁻¹ where visible) sit at the same 1/B for every angle from 0° to 45°, while the amplitude falls with angle. The figure shows what the text says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### C-02: FFT frequency falls from 24.8 T to 19.2 T (ratio 0.77)

**Claim (verbatim).** "The FFT analysis (Fig. 2f) reveals that the oscillation frequency decreases from 24.8 T at 0° to 19.2 T at 45° corresponding to a ratio of 0.77." (Sec. 3.2, p. 10)

**Internal evidence.** The traces in Fig. 2e span 1/B ≈ 0.11–0.35 T⁻¹, so the FFT resolution is about 1/0.24 ≈ 4 T, and the FFT peaks in Fig. 2f are ≈10 T wide; the 45° spectrum is a weak shoulder. No window, zero-padding or peak-fitting procedure is stated, and no uncertainty is given (P-30, P-3). More importantly, the shift is inconsistent with C-01: a maximum at 1/B = 0.167 T⁻¹ at 0° corresponds to n + γ = 0.167 × 24.8 ≈ 4.1; with the same index and phase at F = 19.2 T it would move to 1/B ≈ 0.216 T⁻¹; equivalently, the phase difference at 1/B = 0.167 T⁻¹ would be (24.8 − 19.2) × 0.167 ≈ 0.9 of a period. Fig. 2e shows no such shift. A change of Landau index cannot absorb it either: the phase differences at the two clear extrema (0.127 and 0.167 T⁻¹) would be ≈0.7 and ≈0.9 of a period, not the same integer. The extrema that the paper itself reports as unchanged imply that the frequency is nearly unchanged; the FFT peak shift reflects the changing envelope of a two-to-three-period signal, not a resolved change of frequency.

**Literature.** Not needed.

**Alternatives.** FFT peak pulling by the amplitude envelope and the short window is the ordinary explanation; nothing in the paper excludes it.

**Standard practice.** T-QUANTUM-OSCILLATIONS 1: state window and number of periods; with few periods, determine F from extrema positions (Landau index plot) rather than FFT peaks.

**Strongest reading.** Within the resolution of a ≈3-period window, the frequency does not change appreciably between 0° and 45°.

- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2e (extrema at fixed 1/B); Fig. 2f; Sec. 3.2 p. 9–10
- **Would settle it:** A Landau-index plot of the extrema positions at each angle, giving F(θ) with uncertainties.

### C-03: excludes a 2D (1/cos θ) channel

**Claim (verbatim).** "This behaviour is opposite to the characteristic 1/cos θ increase expected for a two-dimensional electron system25, which would yield a ratio of 1.41 at 45°, thereby ruling out an interface-confined transport channel." (Sec. 3.2, p. 10)

**Internal evidence.** For a strictly 2D Fermi surface F(45°) = 1.41 F(0°), so the extrema positions in 1/B would scale by cos 45° = 0.71: the maximum at 0.167 T⁻¹ would move to ≈0.118 T⁻¹. Fig. 2e shows the extrema fixed (C-01). This test does not need the FFT and is decisive for a strictly 2D sheet over 0–45°.

**Literature.** The 1/cos θ law is standard (ref. 25 is an example in a topological insulator; not opened).

**Alternatives.** None that would keep the extrema fixed for a single 2D sheet.

**Standard practice.** T-QUANTUM-OSCILLATIONS 3: wide angle range; 0–45° is enough to exclude 1/cos θ at the 40% level.

**Strongest reading.** As written, on the basis of the extrema positions rather than the FFT ratio.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2e

### C-04: Landau quantization originates from a 3D Fermi surface (headline)

**Claim (verbatim).** "The angle-dependent magnetotransport measurements establish that the Landau quantization of Γ-electrons in direct-bandgap GeSn originates from a three-dimensional Fermi surface which survives vertical scaling" (Sec. 3.2, p. 10; Abstract)

**Internal evidence.** The exclusion of a single strictly 2D sheet is sound (C-03). The positive statement, that the Fermi surface is "weakly anisotropic three-dimensional", rests partly on the 0.77 ratio, which the extrema do not support (C-02); the data are better described as angle-independent within resolution, which is what an isotropic 3D Γ pocket would give. Two limits remain. (i) The angle range stops at 45°, so a strongly elongated 3D pocket or a mixture cannot be mapped. (ii) The layer is 20–25 nm thick; for the 3D density implied by F = 24.8 T, kF ≈ 2.7 × 10⁸ m⁻¹ and λF = 2π/kF ≈ 23 nm, about the layer thickness, so only a few size-quantized subbands would be occupied and a quasi-2D multi-subband system is not excluded by a 0–45° test. The paper also uses a 2D density formula divided by thickness (SI Eq. 1), which is not consistent with the 3D picture it claims (B-03).

**Literature.** Refs. 26, 27 (3D anisotropic Fermi surfaces in semimetals) are analogies, not GeSn; not opened.

**Alternatives.** Few-subband quasi-2D electron gas in a ~λF-thick film; contribution from deeper, unthinned material (buffer interface). Neither is tested.

**Standard practice.** P-32: angles up to near 90°, comparison with the expected Fermi-surface shape; P-33.

**Strongest reading.** Over 0–45° the oscillation frequency does not follow 1/cos θ and is nearly constant, so the oscillations do not come from a single strictly two-dimensional interface sheet; the Fermi surface is consistent with a 3D, roughly isotropic pocket, but quasi-2D multi-subband transport in the ≈λF-thick film is not excluded.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: Fig. 2e,f; Sec. 3.2; SI Eq. 1
- **Would settle it:** F(θ) from extrema over 0–90° in several thicknesses, compared with the expected Γ pocket and with a subband calculation for a 20–25 nm film.

## Group C summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04 (headline, G-05)
- Registry changes made in this phase: none
