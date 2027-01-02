# Phase 3: Group C, Topological assignment

### C-01: Computed surface states

**Check.** Figs. 3d–f show surface-weighted bands near EF at Γ̄ with different dispersion along kx and kz; Fig. 3g is a schematic. The Z2 index and computational details are in the missing Supplement, so confidence is Medium. The cited papers for the saddle-state concept concern other compounds [C-011, C-012].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3d–f
- **Summary:** The slab spectrum shows surface bands with unlike dispersion along kx and kz.

### C-02: η assigned to surface state

**Claim (verbatim).** "Together, the measurements and calculations support assigning η to a saddle-like TSS" (p. 3; Abstract)

**Internal evidence.** For F ≈ 100 T, Onsager gives A = 2πeF/ħ = 2π × 1.602e-19 C × 100 T / 1.055e-34 J s ≈ 9.5e17 m⁻² = 9.5e-3 Å⁻², kF ≈ 0.055 Å⁻¹ for a circle. Figs. 3h–k show contours at -90 meV, the Van Hove energy, the Dirac point and +10 meV; none is identified as a closed orbit of this area at EF, and the text calls the contours quasi-one-dimensional, which by itself gives no closed orbit.

**Literature.** No source assigns this orbit. A bulk study lists no orbit near 100 T, its smallest being 163 T [C-015], which favours a film-specific origin without identifying it.

**Alternatives.** A small bulk pocket, a magnetic-breakdown or interference orbit, film quantum-well subbands, or an interface state at GaSb. The 1/cosθ law (B-11) does not separate these from a surface state.

**Standard practice.** Computed extremal area and mass at EF matched to data; thickness scaling of the sheet amplitude; gating or capping dependence (P-12). The two inputs from data, Berry phase and Dirac dispersion, are not established (B-10, B-12).

**Strongest reading.** η is a quasi-2D orbit of unknown origin; the calculation shows surface states exist.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 3h–k, Fig. 3a
- **Would settle it:** Report DFT areas and masses for every closed surface and bulk orbit near EF and show which matches η, with the EF shift needed.
- **Summary:** No computed orbit is compared with the measured 100 T area, mass or anisotropy.

### C-03: Transport weight explains direction selectivity

**Claim (verbatim).** "whose anisotropic transport weight naturally explains its detection for J ∥ [100] and absence for J ∥ [001]" (p. 3)

**Internal evidence.** No velocities, scattering model or conductivity calculation is given for the two directions.

**Literature.** None cited for it.

**Alternatives.** Device quality differences; a bulk orbit with anisotropic tunnelling or breakdown.

**Standard practice.** A Boltzmann or Kubo estimate of the oscillatory σaa and σcc. Note that resistivity mixes components through tensor inversion, so anisotropic velocity does not by itself remove an orbit from ρcc.

**Strongest reading.** An anisotropic surface state could produce anisotropic amplitude; whether it does here is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: p. 3
- **Would settle it:** Compute the oscillatory conductivity of the proposed orbit for both directions.
- **Summary:** No transport calculation is shown.

## Group C summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: splits or merges, or none: none
