# Phase 3: Group C: Theory and symmetry

### C-01: Phenomenological current

**Check.** For a structure of C1 symmetry all of these photocurrents are allowed, as stated here and in [C-001]. The particular assignment of Ξx and Ξy in Eq. (5) assumes isotropic carriers; tellurene's own anisotropy would add independent coefficients.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eq. (5); C-001
- **Summary:** Allowed terms follow from the low symmetry.

### C-02: Both asymmetry components nonzero

**Claim (verbatim).** "In particular, the structure is chiral because it has no mirror reflection planes, and both components Ξx and Ξy are nonzero." (Sec. I, p. 2)

**Internal evidence.** Ξ = average of E²∇V (Eq. 4). The grating of Fig. 1 is periodic along x and its stripes are uniform along y over the 23 µm flake, and the text itself writes V(x+d, y) = V(x, y). For stripes uniform in y, ∂V/∂y = 0 and Ξy = 0. A nonzero Ξy needs variation along y (flake edges, finger ends, bus bars, an irregular flake outline). Symmetry permits it; no calculation, image or measurement shows its size.

**Literature.** The theory the paper builds on [C-002] treats modulation along x only and finds the circular current along y: its Eq. (1) gives j_x only linear and polarization-independent terms, and j_y the γP_circ term, both proportional to the x-derivative of V. [C-004] discusses a Ξy that appears when a finite flake covers a 2D antidot array only partly; it is an extra structural feature, identified there by imaging.

**Alternatives.** The micrograph shows a flake whose outline is not a simple rectangle, so edge-induced Ξy is possible (speculation). Tellurene's anisotropy could also give a circular current along x without any Ξy.

**Standard practice.** Estimate or simulate Ξy/Ξx, or measure the transverse current, where an ideal grating puts the circular ratchet signal (P-11).

**Strongest reading.** The device has no mirror plane (Sec. I, Fig. 1a), so no symmetry forces Ξy = 0 and an irregular outline gives some nonzero value. Only this symmetry sense is established; that Ξy is large enough to produce the measured current is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 1, Eq. (4), Sec. I; C-002
- **Would settle it:** Measure the circular current along y, and simulate the near field and potential of the real device outline to get Xi_y/Xi_x.
- **Summary:** Ξy is symmetry-allowed; stripes uniform along y give none, and its size is not shown.

### C-03: Expected direction of the circular current

**Claim (verbatim).** "the first term in Eq. (5) shows that the helicity-driven ratchet current in tellurene-based devices is expected in the direction x corresponding to the chiral axis c." (Sec. I, p. 2)

**Internal evidence.** Eq. (5) puts Ξy, not Ξx, in front of γP_circ for j_x. So the term exists only to the extent that the grating asymmetry is along y, the direction in which the grating is not modulated. For the designed asymmetry Ξx, the same symmetry gives the circular current along y (perpendicular to c).

**Literature.** [C-002] Eq. (1), and the same paper's statement that a lateral superlattice along x has a mirror plane perpendicular to y, put the circular current perpendicular to the modulation direction.

**Alternatives.** A current along x from helicity can come from mechanisms outside this model: the intrinsic side-jump or Berry-curvature-dipole currents of tellurene [C-001], possibly enhanced or reshaped by the grating's near field (speculation).

**Standard practice.** Measure both in-plane directions (P-11). Only x was measured.

**Strongest reading.** Eq. (5) allows a circular current along x in this low-symmetry device (Sec. I, Fig. 1a). It does not make x the direction where the designed asymmetry puts it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: Eq. (5), Fig. 1; C-002
- **Would settle it:** Both current directions on one device, with a computed Xi_y/Xi_x.
- **Summary:** A current along c is allowed, but the designed asymmetry drives the circular current perpendicular to c.

### C-04: Sensitivity to dispersion and disorder

**Check.** I re-evaluated Eqs. (S5) and (S11) with the stated scattering times symbolically: Eqs. (8), (9) and (10) are reproduced, and the curves of Fig. 6 behave as described. The short-range linear-dispersion formula as printed does not (C-05), but the figure does.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (8)-(10), Fig. 6, SI; C-002
- **Summary:** Reproduced from the paper's own definitions.

### C-05: Short-range formula for linear dispersion

**Claim (verbatim).** "For the linear energy dispersion εp = v0 p, relevant to the vicinity of the Weyl point (at small positive UG ), the expressions for γ SR and γ Coul take form" (Sec. IV, Eqs. (10), (11); SI (S12), (S13))

**Internal evidence.** Inserting τ1 = τ εF/ε, τ2 = τ1/2 into (S11) and (S4) gives γ_SR,lin = -γ_Coul,lin × Ω²(2Ω⁴+Ω²+8)/(Ω²+4)², with Ω = ωτ. Eqs. (11) and (S13) print Ω¹. Checked symbolically at Ω = 0.1, 0.91, 1, 3, 10: the ratio of derived to printed is exactly Ω. The plotted curve in Fig. 6b (slope ≈ -1 at small Fermi energy, i.e. large Ω) matches the Ω² form, so the figure appears right and the printed formula wrong.

**Literature.** The definitions (S11) match [C-002] Eq. (21).

**Alternatives.** A different definition of Ω for this formula would be another explanation; none is stated.

**Standard practice.** Printed results should follow from printed definitions (P-9).

**Strongest reading.** Eq. (10) is correct; Eq. (11) is missing one factor of Ω.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (11), (S11), (S13), Fig. 6b; C-002
- **Would settle it:** Correct Eq. (11) and (S13).
- **Summary:** Eq. (11) lacks a factor of omega*tau relative to (S11) and Fig. 6b.

### C-06: Plasmon far from the drive frequencies

**Claim (verbatim).** "In the structures under study, however, the 2D plasmon is far from the frequencies used in our experiments" (Sec. IV, p. 5)

**Internal evidence.** No value of ω_pl is given. Estimate (calculation): q = 2π/5 µm, n = 4.8×10¹² cm⁻². Back-gate-screened, ungated strips (s² = ne²·90 nm/(m·3.9ε0)) give ω_pl/2π ≈ 1.2 THz (m = 0.1 m0) and 0.9 THz (0.19 m0), next to the 1.07 THz drive; strips screened by the top metal (15 nm Al2O3, ε ≈ 8) give 0.34 and 0.25 THz. The resonance factor in Eq. (8) nevertheless differs from the ω_pl = 0 value by at most about 13 % at 1.07 THz and 25 % at 2.02 THz (hole side), because ωτ < 1.

**Literature.** None cited for the plasmon frequency.

**Alternatives.** A partially gated structure has a mode between the two estimates, which could lie near either drive frequency.

**Standard practice.** Quote the estimate (P-9).

**Strongest reading.** The plasmon is overdamped and changes Eq. (8) little; it is not shown to be far in frequency.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, Eq. (8)
- **Would settle it:** State the plasmon frequency estimate for the device.
- **Summary:** An estimate puts the ungated plasmon near 1 THz; damping, not detuning, makes it unimportant.

### C-07: Boltzmann relation for linear dispersion

**Claim (verbatim).** "For the linear energy dispersion this relation (between" (Sec. IV, after Eq. (12); SI after (S14))

**Internal evidence.** The full sentence says that the relation γ_SR(T) = γ_SR Nπħ²/(m k_BT) also holds for linear dispersion. A linear band has no mass m. Moreover Eq. (12) relies on γ_SR being independent of energy, while for linear dispersion with short-range disorder τ ∝ 1/ε and γ depends on energy (Eq. 11), so it cannot be taken out of the average; and N/T² rather than N/T relates density to occupation for a linear spectrum.

**Literature.** [C-002] gives the energy-dependent graphene result at degenerate statistics only.

**Alternatives.** None: this is algebra.

**Standard practice.** Derive the non-degenerate linear case separately.

**Strongest reading.** Eq. (12) holds for the parabolic case with short-range scattering only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (12), Eq. (11), (S14)
- **Would settle it:** Derive the Boltzmann average of the linear-band expression.
- **Summary:** The relation contains a mass and assumes an energy-independent gamma; neither applies to a linear band.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 1 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
