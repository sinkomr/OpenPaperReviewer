# Group D: High-field wing and damping

### D-01: the wing is ferromagnetic resonance

**Claim (verbatim).** "thermally oxidized bismuth (Bi/Bi2O3) hopper crystals exhibit both a broad ferromagnetic resonance (FMR) extending up to 7000 G" (Abstract)

**Internal evidence.** Fig. 1 is a smooth monotonic rise with no zero crossing, peak or resonance field. No magnetization measurement shows the crystal is ferromagnetic. No frequency dependence, temperature dependence or control is given.

**Literature.** [5] concerns other material and was not read [C-013].

**Alternatives.** Microwave loss of metallic bismuth depends on field. Bi has very large magnetoresistance at room temperature [C-009], and with a skin depth of a few micrometres (from a resistivity of about 1.3 µΩ m, recalled, not checked) the microwaves probe far more metal than a native oxide interface. A derivative of such a loss is zero at B = 0, rises and flattens. In this review's fit to the digitized Fig. 1, B/sqrt(B² + b²) with b = 3500 G has an rms residual of 0.029 units (0.6 % of full scale), against 0.098 for the best two-sided Lorentzian derivative, also when a dispersive (Dysonian) part of any phase is added [C-008] (0.086 with a free offset). This is a shape comparison, not proof; single-crystal Bi magnetoresistance is anisotropic, which would bear on B-02. Resonator and rod backgrounds are also not shown.

**Standard practice.** Empty resonator and unoxidized Bi spectra; magnetometry (P-6, P-7, P-17).

**Strongest reading.** A field-dependent microwave loss that rises up to 7000 G.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 1; C-009
- **Would settle it:** The same scan on unoxidized Bi of the same size and on the empty rod.
- **Summary:** No resonance or ferromagnetism is shown, and metallic-bismuth magnetoresistance is an untested alternative.

### D-02: Lorentzian derivative maximum

**Check.** For P ∝ Γ/((B-B0)² + Γ²) the derivative peaks at B0 - Γ/sqrt(3) with Γ the half width, as written. For widths comparable to the field both rotating components and the metallic line shape enter [C-008]; that limits its use in D-03, not the formula.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The formula is correct for a single Lorentzian.

### D-03: linewidth bound

**Claim (verbatim).** "characterized by a spin-orbit-broadened linewidth ΔBSOC ≳ 1.1 × 104 G" (Abstract)

**Internal evidence.** Sec. IV.C takes B_infl ≳ 7000 G and B_res > 10^4 G. Then ΔB = sqrt(3) (B_res - B_infl) > sqrt(3) × 3000 G = 5200 G, not 1.1×10^4 G, which would need B_res ≳ 13 350 G. B_res > 10^4 G is not derived: the absence of a zero crossing below 7000 G gives only B_res > 7000 G, and with B_res just above B_infl the formula permits a small ΔB, so there is no lower bound on ΔB from these two facts. For a single Lorentzian with B_res = 13 350 G and Γ = 11 000 G the derivative at zero field is 0.61 of that at 7000 G, while Fig. 1 has about 0. With both rotating components the derivative vanishes at zero field, but holding Γ = 1.1×10^4 G and B_res ≥ 10^4 G the best fit leaves an rms residual of 0.21 units against 0.10 with both free, the latter preferring B_res ≈ 500 G and Γ ≈ 1.0×10^4 G. The authors could cite that width, but the fit misses the data by about 2 % of full scale, puts the resonance far below the paper's B_res > 10^4 G, and does no better with a free dispersive part; every such fit with B_res ≥ 10^4 G has a residual of at least 0.13 units.

**Literature.** Broad resonances in metals need both components and a Dysonian shape [C-008].

**Alternatives.** The wing may not be a resonance (D-01).

**Standard practice.** A full line-shape fit with uncertainties, or higher fields or frequencies (P-3, P-16).

**Strongest reading.** No linewidth can be extracted.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Eq. (5); Sec. IV.C; Fig. 1; C-008
- **Would settle it:** Measure to fields above the absorption maximum, or at Q band.
- **Summary:** The paper's own equation and inputs give about 5200 G, and the resonance-field input is itself unsupported.

### D-04: Gilbert damping above one

**Claim (verbatim).** "an effective Gilbert damping parameter αSOC > 1, placing the interfacial spin precession deep in the overdamped spin-orbit regime" (Abstract)

**Internal evidence.** α = ΔB / 3500 G gives 3.1 from 1.1×10^4 G. The input fails (D-03). Even 5200 G would give 1.5, but that number also rests on the unsupported B_res.

**Literature.** Spin pumping into a Cu/Bi2O3 interface gave permalloy damping of 0.014 [C-007]; that is a different system, but shows the scale of interface enhancement. α above 1 is far outside it.

**Alternatives.** D-01. Inhomogeneous broadening would also inflate a linewidth without raising α.

**Standard practice.** Linewidth against frequency (P-10, P-16).

**Strongest reading.** No damping constant is determined.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Blocked by:** D-01, D-03
- **Basis:** paper: Sec. IV.C; C-007
- **Would settle it:** Multi-frequency FMR with a resolved resonance.
- **Summary:** The damping value rests on a linewidth that is not established and on an unshown resonance.

### D-05: damping time

**Claim (verbatim).** "where local spin precession damps out within a single Larmor cycle (τFMR ∼ (αSOC ω)−1 ≲ 10−10 s)" (Sec. IV.C)

**Internal evidence.** (3.1 × 2π × 9.8×10^9 s^-1)^-1 = 5×10^-12 s, within the bound; it inherits D-04.

**Literature.** None.

**Alternatives.** As D-04.

**Standard practice.** Propagate the assumptions (P-4).

**Strongest reading.** Follows only if α > 1.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-04
- **Basis:** paper: Sec. IV.C
- **Would settle it:** As D-04.
- **Summary:** Derived from an unestablished damping constant.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: none
