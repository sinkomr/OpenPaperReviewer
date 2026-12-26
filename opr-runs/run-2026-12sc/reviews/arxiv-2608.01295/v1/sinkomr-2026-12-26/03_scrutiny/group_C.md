# Group C: Critical fields and dimensionality

### C-01: Linear and square-root Hc2(T)

**Claim (verbatim).** "𝐻c2⊥𝑎𝑏 (𝑇) displays a typical linear temperature dependence, whereas 𝐻c2∥𝑎𝑏 (𝑇) exhibits a distinct non-linear square-root dependence" (p. 6)

**Internal evidence.** The H∥ab points in Fig. 3c form nearly vertical columns: Tc shifts by about 0.2 K (90%) and 0.4 K (50%) from 0 to 9 T (±0.1 K, read at 600 dpi), and Fig. 3b curves coincide. The dashed square-root line is a model drawn through that; its shape is not tested by points spanning at most about 1% of Tc. The figure is a 220 ppi raster: the 90% markers move about 0.1–0.2 K and the 50% markers about 0.4 K, close to one marker's positional uncertainty, so intermediate fields cannot separate a square-root from a linear law. The H⊥ab points (to 9 T, down to about 33 K at 50%) are consistent with a line near Tc. **Alternatives.** A linear, or any other, law fits the ∥ data as well. **Authors' best reply.** The square-root form is the standard 2D GL expectation and the shifts are compatible with it; compatibility is not a test, and films of this family depart from GL behaviour at low temperature [C-002, C-003]. **Strongest reading.** Hc2 is far more weakly suppressed by in-plane than out-of-plane field near Tc; linear near Tc for ⊥.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b,c
- **Would settle it:** H∥ab transitions in pulsed or high static field.
- **Summary:** For H∥ab the data move about 0.2–0.4 K in 9 T, which cannot distinguish a square-root from a linear law.

### C-02: Zero-temperature Hc2

**Claim (verbatim).** "zero-temperature upper critical fields of 𝐻c2⊥𝑎𝑏 (0) ≈ 84.1T and 𝐻c2∥𝑎𝑏 (0) ≈ 144.2T" (p. 6)

**Internal evidence.** With Hc2∥ ∝ (1 − T/Tc)^1/2, H0 = 9 T/(ΔT/Tc)^1/2. For Tc = 45.8 K, ΔT = 0.18 K gives 144 T; ΔT = 0.1 and 0.3 K give 193 and 111 T. No uncertainty is quoted. The ⊥ value extrapolates a line from about 0.9 Tc to 0. **Limits.** The weak-coupling Pauli value 1.84 Tc ≈ 84 T [C-003] is exceeded without comment. **Literature.** Measurements to 53 T on La2PrNi2O7/SrLaAlO4 give 42.8 T (⊥) and 106 T (∥), and note that a normal-state resistance taken above Tc (e.g. 50 K), as in earlier low-field studies, overestimates Hc2 near Tc and at 0 K [C-002] (different substrate and samples; the present paper says only that its RN is extrapolated, not how). Exceeding the weak-coupling value is not by itself impossible: the 106 T fit also does. **Strongest reading.** The initial slopes are large; T = 0 values are not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; C-002; C-003
- **Would settle it:** High-field transport at low temperature.
- **Summary:** Extrapolated from ≤9 T; 144 T exceeds the weak-coupling Pauli value by 1.7 times and rests on a ~0.2 K shift.

### C-03: 2D from temperature dependence

**Claim (verbatim).** "the stark dichotomy in the temperature dependence unambiguously demonstrates its 2D superconducting nature" (p. 6)

This follows from C-01: the square-root form for H∥ab is assumed, not observed. The angular data (C-05) are the better evidence and support quasi-2D behaviour near Tc (C-06), and the paper itself limits that conclusion to temperatures near Tc (p. 6). So the finding changes the stated ground, not the conclusion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c,d; p. 6
- **Would settle it:** Hc2∥(T) measured over a range wide enough to show its curvature.
- **Summary:** The temperature dependence does not demonstrate 2D behaviour; the near-Tc conclusion stands on the angular data.

### C-04: Thickness excludes interfacial superconductivity

**Claim (verbatim).** "the calculated effective superconducting layer thickness (d ≈ 4 nm) is remarkably close to the physical film thickness of ~6 nm. This agreement once again excludes the possibility of parasitic interfacial superconductivity" (p. 6)

d = √12 Φ0/(2π ξ Hc2∥(0)) = 3.99 nm (recomputed). d scales as √ΔT: 3.0 nm for ΔT = 0.1 K, 5.2 nm for 0.3 K. A GL thickness of 4 nm in a 6–7 nm stack would also be compatible with superconductivity confined to part of the film, including near the interface; it says nothing about where. The Sr-free substrate (A-11) argues against Sr-doped interfacial superconductivity independently.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3c; Methods p. 18
- **Would settle it:** Thickness-dependent films, or high-field Hc2∥ with propagated uncertainty.
- **Summary:** d comes from the unconstrained Hc2∥ and would range about 3–5 nm for a ±0.1 K change; it does not locate the superconducting layer.

### C-05: 2D Tinkham versus 3D GL

**Claim (verbatim).** "The experimental data reveal an extremely sharp cusp-like feature near 𝜃 = 0 degrees (H ∥ ab), which is perfectly captured by the 2D Tinkham model" (p. 6)

I fitted 17 points read from Fig. 3d (±0.1 K). Linearised Tinkham: rms 0.17 K. Linearised 3D GL with γ free: rms 0.22 K, for γ ≳ 30; with Tc0 fixed at 42.4 K the values are 0.20 and 0.30 K. With γ = 1.71 (the paper's Hc2 ratio) the 3D form fails (rms 1.7 K). The plotted dashed curve misses both end points. So the data show a large effective anisotropy (≳15) near Tc, which also conflicts with γ = 1.71; they favour, but do not exclusively select, the 2D form. The 3D formula in Methods divides H by dTc/dT, which has the wrong dimensions; dHc2⊥/dT is presumably meant.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d; Methods p. 18
- **Would settle it:** Report fit parameters and residuals for both models with anisotropy free.
- **Summary:** Tinkham fits well, but a strongly anisotropic 3D GL form fits nearly as well; the plotted 3D curve is not a best fit.

### C-06: Quasi-2D superconductivity

**Claim (verbatim).** "with magnetotransport measurements confirming a quasi-two-dimensional superconducting nature" (Abstract)

At 9 T, Tc,50% drops 9.3 K for H⊥ab and about 0.2 K for H∥ab, with a sharp angular peak (Fig. 3d). For a 6 nm film this is the usual signature of quasi-2D superconductivity near Tc. The text limits it to near Tc and leaves low temperature open (p. 6), which the abstract does not repeat; a finding in other films of 3D behaviour at low T [C-003] makes that limit worth keeping.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,d; p. 6
- **Summary:** A near-cusp and very weak in-plane field suppression show strong anisotropy, as expected for quasi-2D behaviour near Tc.

### C-07: Coherence length

**Claim (verbatim).** "zero-temperature in-plane coherence length 𝜉𝑎𝑏 (0) is approximately 1.98 nm, highly consistent with previously reported values" (p. 6)

ξ = (Φ0/2π·84.1 T)^1/2 = 1.98 nm (recomputed). Reference 18 gives about 1.7 nm [C-006]; a 53 T study gives 2.76 nm [C-002]. 'About 2 nm, comparable' is established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; C-002; C-006
- **Would settle it:** High-field Hc2⊥.
- **Summary:** The order of magnitude agrees; reported values span 1.7–2.8 nm and this one rests on a long extrapolation.

### C-08: 3D behaviour at low temperature in earlier films

**Claim (verbatim).** "previous ambient-pressure nickelate films often exhibit stronger three-dimensional superconducting characteristics in the zero-temperature limit under high magnetic fields" (p. 6)

Reference 42 concludes 3D bulk-like superconductivity at low temperature [C-003]. Reference 37 (preprint version) reports an anisotropy of 2.48 and, from angular data at 35 K, points to a 2D nature; it reports no low-temperature 3D behaviour [C-002].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-002; C-003
- **Would settle it:** Cite only reference 42 for this, or add sources.
- **Summary:** Reference 42 says this; reference 37 reports 2D behaviour near Tc and no 3D crossover.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
