# Phase 3: Group B: RF model with magnet

### B-01: this choice gives an upper bound on the magnet

**Claim (verbatim).** "this choice gives an upper bound on the magnet loss." (p. 4)

**Internal evidence.** Rs = sqrt(ωμ0ρ/2) = 0.18 Ω and skin depth 8.4 µm recompute. Resistivity should not rise on cooling.

**Literature.** No source used.

**Alternatives.** Commercial NdFeB spheres are often Ni-plated (recalled, not verified); a magnetic, conducting coating at GHz could dissipate more than bare NdFeB.

**Standard practice.** State the coating, or measure the magnet's loss in the cavity.

**Strongest reading.** An upper bound for uncoated NdFeB with relative permeability near 1.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3–4
- **Would settle it:** State the coating and measure QL with the magnet resting on a spacer.
- **Summary:** It bounds a bare, weakly permeable conductor; coating and RF permeability are not addressed.

### B-02: provided that its dielectric loss tangent at 1.5 K is below

**Claim (verbatim).** "provided that its dielectric loss tangent at 1.5 K is below approximately 10−4 ." (p. 3)

**Internal evidence.** No participation ratio or derivation is given.

**Literature.** No source cited.

**Alternatives.** Ferrite magnetic (resonance) loss near 5 GHz could dominate over dielectric loss.

**Standard practice.** Show the electric and magnetic participation of the sphere.

**Strongest reading.** A lossless-dielectric sphere would avoid conductor loss.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Would settle it:** Simulate a ferrite sphere with complex ε and μ.
- **Summary:** No calculation is shown and magnetic loss of the ferrite is not considered.

### B-03: Here, α ≈ 0.7 nΩ/mG at 5 GHz and 1.5 K

**Claim (verbatim).** "Here, α ≈ 0.7 nΩ/mG at 5 GHz and 1.5 K [31]." (p. 4)

**Internal evidence.** Used linearly in Rs = RBCS + Ri + αB.

**Literature.** Bafia et al. extract S ≈ 0.7 nΩ/mG at 1.5 K for their 6 GHz cavity [C-003].

**Alternatives.** Sensitivity depends on mean free path, pinning and surface preparation, and here fields reach hundreds of mT, about 10^4 times the measured range.

**Standard practice.** Give a range for α and show the effect on Qflux.

**Strongest reading.** α of order 1 nΩ/mG at low trapped field.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-003
- **Would settle it:** Show Qflux for α varied by a factor of 3.
- **Summary:** The source gives 0.7 nΩ/mG at 1.5 K for 6 GHz, at small trapped fields.

### B-04: At a levitation height of 1 mm, the magnet is the dominant

**Claim (verbatim).** "At a levitation height of 1 mm, the magnet is the dominant source of loss: Qmag = 9.7 × 106 and Qflux = 4.2 × 107" (p. 4)

**Internal evidence.** 1/QL with the quoted terms gives 7.41×10^6; shares 76% and 18%; κ/2π = 5.37 GHz/7.4×10^6 = 725 Hz. Fig. 2d agrees.

**Literature.** Inputs as in B-01 and B-03.

**Alternatives.** Model assumptions (B-01, B-03) set the values.

**Standard practice.** No measurement with a magnet exists. (P-7)

**Strongest reading.** A consistent model budget.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The loss budget recomputes (76% magnet, 18% flux, QL = 7.4×10^6) within the model.

### B-05: a 1 µm displacement shifts the resonance by 5.46 kHz, 7.6

**Claim (verbatim).** "a 1 µm displacement shifts the resonance by 5.46 kHz, 7.6 times the linewidth, with a fractional change in QL of only 7 × 10−4 ." (p. 4; Abstract)

**Internal evidence.** The f(z) slope near 1 mm in Fig. 2d is about 5.5 MHz/mm; 5460/723 = 7.6.

**Literature.** Frequency pulling by a conductor near the stub is ordinary cavity perturbation.

**Alternatives.** Couplers 5 mm above the stub and mesh error could change the value; no convergence test is shown.

**Standard practice.** Experimental check with a positioned magnet would be normal before hardware use. (P-6, P-7)

**Strongest reading.** A model prediction, internally consistent.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with the slope of Fig. 2d and the quoted linewidth; it is a simulation, and the abstract says so.

### B-06: Qmag is below Qflux up to about 4–5 mm in Fig. 2d.

**Check.** Qmag is below Qflux up to about 4–5 mm in Fig. 2d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Qmag is below Qflux up to about 4–5 mm in Fig. 2d.

### B-07: 1/(1/3.3e9 + 1/1.3e8 + 1/7.3e10) = 1.25×10^8.

**Check.** 1/(1/3.3e9 + 1/1.3e8 + 1/7.3e10) = 1.25×10^8.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** 1/(1/3.3e9 + 1/1.3e8 + 1/7.3e10) = 1.25×10^8.

## Group B summary

- Verdicts: 4 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-04, B-05
- Registry changes made in this phase: none
