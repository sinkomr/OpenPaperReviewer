# Group E: Theory, field penetration and imported results

### E-01: momentum sum removes spin-momentum locking

**Check.** The momentum-summed Dirac Green function is proportional to the identity. The printed density ω/4πv² should be |ω|/4πv², and the cutoff term lacks v²; neither affects the conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 21-24
- **Summary:** The momentum-summed Dirac Green function is proportional to the identity. The printed density ω/4πv² should be |ω|/4πv², and the cutoff term lacks v²; neither affects the conclusion.

### E-02: TR-invariant tip gives no spin current

**Claim (verbatim).** "they cannot generate a magnetic component when the facet–apex system preserves time-reversal symmetry." (p. 4; Eqs. 29–44)

**Internal evidence.** The conclusion is the standard Kramers result; the notation of Eqs. 41–44 is loose. The argument applies to linear, equilibrium response of the tip.

**Literature.** A 2025 preprint on Bi4Br4 tips reads bias-reversing contrast as helical tunnelling [C-012], without this objection being addressed there as far as read.

**Alternatives.** Finite-bias current-induced spin accumulation: by the reviewer's estimate, 100 pA spread over a ~250 nm circumference gives below 10⁻⁶ spins per nm² (calculation, v = 10⁴–10⁵ m/s).

**Standard practice.** Standard.

**Strongest reading.** As claimed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 34-44
- **Summary:** For a single apex Kramers doublet in equilibrium, time reversal forces a spin-independent spectral function; nonequilibrium polarization at picoampere currents is neglected and should be very small.

### E-03: weak-tunnelling conductance

**Check.** 60 pA / 30 mV = 2×10⁻⁹ Ω⁻¹, about 5×10⁻⁵ e²/h: deep in weak tunnelling.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 21
- **Summary:** 60 pA / 30 mV = 2×10⁻⁹ Ω⁻¹, about 5×10⁻⁵ e²/h: deep in weak tunnelling.

### E-04: Bloch wall for lambda > 1

**Check.** Substitution confirms tanh(x/√λ) ± i√(1−1/λ) sech(x/√λ) solves the field equations, and the Ising wall is unstable for λ > 1. It is a phenomenological model, not derived for SmB6.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 54-56
- **Summary:** Substitution confirms tanh(x/√λ) ± i√(1−1/λ) sech(x/√λ) solves the field equations, and the Ising wall is unstable for λ > 1. It is a phenomenological model, not derived for SmB6.

### E-05: anomalous term symmetry

**Check.** The momentum-independent iΔτ_y term is odd under both time reversal and inversion, and even under their product.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. 57-61
- **Summary:** The momentum-independent iΔτ_y term is odd under both time reversal and inversion, and even under their product.

### E-06: axion term fixes orbital plus spin magnetization

**Claim (verbatim).** "The axion term constrains their sum, while their relative weights depend on the microscopic electronic structure." (p. 3; p. 28)

**Internal evidence.** Gordon decomposition splits the Dirac current of a relativistic continuum model; in a solid the physical spin and g-factor differ from the model pseudospin.

**Literature.** [25] derives θ from orbital motion of electrons [C-011].

**Alternatives.** A spin contribution that is non-universal, or absent.

**Standard practice.** A microscopic spin-response calculation.

**Strongest reading.** θ fixes the topological orbital-coupling response (modulo surface conditions).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 27; C-011
- **Would settle it:** Calculate the spin magnetoelectric coefficient of a SmB6 surface model.
- **Summary:** The quantized θ arises from orbital coupling; a spin (Zeeman) magnetoelectric part is not fixed by it, and no argument shows it is.

### E-07: field induces magnetization in an extended region

**Claim (verbatim).** "The magnetoelectric response is therefore generated in an extended near-surface region of the SmB6 apex, involving many atoms within the screening and surface-state penetration length." (p. 13)

**Internal evidence.** Thomas–Fermi screening in a conductor is set by carrier density, not by the surface-state decay length; with a metallic surface layer the interior field is strongly reduced (unverified judgement). The estimate (B-06) does not include any reduction.

**Literature.** [9] gives a surface-state depth of about 32 nm from spin pumping in films [C-015].

**Alternatives.** Response only from the apex cluster.

**Standard practice.** A screening calculation.

**Strongest reading.** Some field enters a conducting surface over its screening length.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 13; paper: p. 9; C-015
- **Would settle it:** Quantify the screened field and integrate θ-response over it.
- **Summary:** No screening length or interior field is estimated; the surface-state depth (~32 nm) is not how far an electric field penetrates a metallic surface, and Eq. 3 uses the vacuum field.

### E-08: Dirac points buried

**Claim (verbatim).** "angle-resolved photoemission shows that the extrapolated Dirac points of the three SmB6 surface cones are buried in the valence or conduction bands [32, 33]." (p. 13)

**Internal evidence.** Used to argue the surface stays metallic when time reversal is broken.

**Literature.** [32] speaks of an apparent absence of a clear Dirac point [C-007]; [33] of a band disappearing before a Dirac point, and gives linearly extrapolated crossing points of two pockets (α, γ) at 65 and 23 meV below E_F [C-008]. Preprints read.

**Alternatives.** None.

**Standard practice.** Cite work that extrapolates the Dirac points.

**Strongest reading.** Dirac points are not directly observed; for two pockets they extrapolate to below E_F.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-007; C-008
- **Would settle it:** Cite an extrapolation for all three cones relative to the gap edges.
- **Summary:** One preprint extrapolates two Dirac points to 23 and 65 meV below E_F, the other reports no clear Dirac point; buried points for all three cones are not shown.

### E-09: axionic behaviour detected by Hall currents

**Claim (verbatim).** "Axionic behavior has been detected in several insulating systems through Hall currents associated with an electric-field-induced orbital magnetization" (p. 13)

**Internal evidence.** Background.

**Literature.** [17] reports a zero Hall plateau (abstract read) [C-009]; [18] nonlocal hinge transport [C-010].

**Alternatives.** None.

**Standard practice.** Cite magneto-optical or magnetization measurements if meant.

**Strongest reading.** Axion-insulator candidates have been identified by transport.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; C-010
- **Would settle it:** Reword to "transport signatures of axion-insulator states".
- **Summary:** The sources report transport signatures of an axion-insulator state (zero Hall plateau, nonlocal edge conduction), not a measured field-induced magnetization.

## Group E summary

- Verdicts: 5 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
