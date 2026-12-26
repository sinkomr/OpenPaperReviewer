# Phase 3: Group F

### F-01: Pair-breaking threshold

**Claim (verbatim).** "increase in σreal(ω) at a threshold frequency (ωth) of 1.5 THz, which correlates with the energy required for Cooper pair dissociation" (Sec. 2.9, p. 28, Fig. 6a)

**Internal evidence.** 2Δ = hf gives Δ = 3.1 meV. With Δ = 1.77 meV the threshold is 0.86 THz. The upturn starts at the same frequency at 30-90 K although Δ(T) is said to close.

**Literature.** None needed beyond the standard relation.

**Alternatives.** A feature of the source bandwidth or filters at 1.5 THz.

**Standard practice.** Spectra referenced to the normal state (P-4).

**Strongest reading.** σ1 rises above about 1.5 THz in the plot.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 28, Fig. 6a, Table 2
- **Would settle it:** Conductivity extraction with reference spectra and usable bandwidth.
- **Summary:** A 1.5 THz threshold means 2Δ = 6.2 meV, not the paper's 2Δ ≤ 3.5 meV, and the upturn persists at 90 K where the paper has Δ = 0.

### F-02: Gaps from conductivity

**Claim (verbatim).** "The calculated energy gaps Δ(T) at different temperatures based on the real part of the conductivity … by using Equation 13" (Sec. 2.9, pp. 28-29, Table)

**Internal evidence.** Ratios Δ(T)/Δ(30 K) in Table 2: 0.71 (50 K), 0.58 (60 K), 0.33 (80 K). BCS tanh(1.74√(Tc/T−1)) gives 0.93 and 0.56 for 50 and 80 K relative to 30 K; Eq. 13 as printed gives 0.51 and 0.16 relative to 30 K. Eq. 12 (Δ ∝ √σ) would give 0.79 and 0.67.

**Literature.** None.

**Alternatives.** An unstated procedure.

**Standard practice.** Stated algorithm with inputs (P-8).

**Strongest reading.** Table 2 lists decreasing numbers.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 13, Table 2
- **Would settle it:** The calculation that maps σ(T) to Δ(T).
- **Summary:** Eq. 13 contains no conductivity and the tabulated gaps follow neither it nor BCS.

### F-03: Conductivity consistent with superconductivity

**Claim (verbatim).** "optical conductivity measurements showed a temperature-dependent reduction in conductivity and energy gap, consistent with superconducting behavior" (Abstract)

**Internal evidence.** Taking Fig. 6b as the film conductivity below the gap, as the paper does: for a superconductor σ2 ≈ n_s e²/(mω): it is largest at low temperature and the 1/ω part vanishes at Tc. Fig. 6b shows σ2 ≈ 0.1 ×10⁴ and flat at 30 K, and the strongest 1/ω-like rise at 90 K.

**Literature.** Standard two-fluid electrodynamics; no source opened.

**Alternatives.** Swapped temperature labels would reverse the order; this is not stated, and the 30 K curve would then be the 90 K one, which the legend does not support.

**Standard practice.** σ1 and σ2 with sum-rule or penetration-depth check (P-9).

**Strongest reading.** σ1 at 1.5 THz falls with temperature; that alone does not indicate superconductivity.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** F-02
- **Basis:** paper: Fig. 6b
- **Would settle it:** Corrected spectra with transmission data and references at each temperature.
- **Summary:** The imaginary conductivity is largest at 90 K and almost zero at 30 K, the reverse of a superconducting condensate.

### F-04: ΔE order parameter

**Claim (verbatim).** "ΔE gradually decreases and approaches zero at approximately 90 K, behaving like an order parameter" (Sec. 2.9, p. 30, Fig. 6e)

**Internal evidence.** Fig. 6e shows smooth decay to near zero with fits.

**Literature.** None.

**Alternatives.** Any strongly temperature-dependent response would look similar.

**Standard practice.** Pump conditions and uncertainties (P-3).

**Strongest reading.** ΔE decreases toward zero near 90 K in the plotted data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6e
- **Would settle it:** Pump fluence, repeat scans.
- **Summary:** The plot shows ΔE vanishing toward 90 K, but the pump, units and repeatability are not given.

### F-05: Thermal resistance from BNT

**Claim (verbatim).** "This modification enhances the junction's ability to resist thermal disruptions" (Sec. 2.9, p. 31, Fig. 6f)

**Internal evidence.** Fig. 6f plots "normalised" nT with no normalisation, fit parameters or gap values; the thick-barrier junction and the single film differ in thickness and THz absorption.

**Literature.** The cited [83], [84] were not opened.

**Alternatives.** Different optical absorption, film quality or signal size.

**Standard practice.** Fit parameters with uncertainties (P-3, P-5).

**Strongest reading.** Two plotted curves differ.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6f, Eq. 14
- **Would settle it:** Extracted Δ and N(0) for both samples with uncertainties.
- **Summary:** A lower normalised quasiparticle density is not shown to mean a larger gap or better stability.

## Group F summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
