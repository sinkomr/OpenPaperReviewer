# Group D: Two-channel model

### D-01: Angle-dependent transmission

**Claim (verbatim).** "Within the BTK formalism[26], where the interface is approximated by a delta-function potential with the barrier strength given by the dimensionless parameter Z, … τ (θ) =" (p. 7, Eq. (2))

**Check.** Eq. (2) gives τ = 4cos²θ/(4cos²θ + Z²). For the BTK Z used in the fits the transmission is cos²θ/(cos²θ + Z²) [C-008, Eq. (22)]. At θ = 0, Z = 0.58: 0.92 from Eq. (2), 0.75 = 1/(1+Z²) from BTK. Eq. (2) is the BTK form with Z halved. The printed fits are one-dimensional BTK and do not use it.

The factor of four in Eq. (2) would fit a convention with a barrier parameter twice as large (as in tunnelling theory such as [29], not opened), but the text attaches Eq. (2) to the BTK Z.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (2); C-008
- **Would settle it:** Correct Eq. (2) or define Z differently for it.
- **Summary:** Eq. (2) is inconsistent with the BTK Z used elsewhere.

### D-02: AEC set by the projected gap

**Claim (verbatim).** "For small bias |eV | ≪ ⟨∆⟩⊥ and small Γ, the AEC is determined by this projected scale." (p. 7, Eqs. (4), (5), (10))

**Calculation (this review).** In BTK at |eV| ≪ Δ and Γ → 0 the normalised conductance is 2(1+Z²)/(1+2Z²)², which contains no Δ. Numerically, at Z = 0.58 and 0.05 K, gaps of 0.13, 0.23 and 0.475 meV give zero-bias values of 0.957, 0.956 and 0.955.

**Strongest reply.** At the experiment's finite Γ and T a smaller gap does give lower peaks: with Γ = 0.08 meV at 0.47 K the peak is 1.43, 1.22 and 1.11 for 0.475, 0.23 and 0.13 meV. So the qualitative expectation survives, but not the stated limit (small bias, small Γ). The fits (Figs. 3, 4) do not use Eqs. (5) or (10), so no reported number or conclusion changes.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (3)-(5), (10); C-008
- **Would settle it:** Replace Eqs. (5) and (10) with a calculated angle-averaged spectrum.
- **Summary:** At low bias the BTK conductance does not depend on the gap size; peak heights fall with the gap only through finite Γ and T.

### D-03: Projected nodal gap is reduced

**Check.** The weighted average of a function bounded by 1 and below 1 somewhere of finite weight is below 1.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (6), (7)
- **Summary:** Follows from the definition.

### D-04: Surface and bulk amplitudes equal

**Claim (verbatim).** "Considering that the two gaps exist close to each other in real space and are bound to proximity be coupled, |g| = 1 must imply ∆b,0 = ∆s ." (p. 8)

**Check.** Proximity coupling does not require equal gap amplitudes on the two sides. No derivation or source is given. The fits treat the two gaps as free, so no number depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8
- **Would settle it:** Derive it or drop it.
- **Summary:** Asserted without derivation.

### D-05: Doppler shift negligible below Hen

**Claim (verbatim).** "In the range H ≤ Hen , the magnetic field is much smaller than the depairing field and hence the maximum Doppler shift of quasiparticle energies [30, 31] δEmax ≪ ∆s" (p. 10)

**Check.** No depairing field, penetration depth or estimate is given. With bulk Hc2 ≈ 1.5 kG and Hc1 ≈ 0.17 kG [C-002], 0.35 kG is not obviously far below a depairing scale. The flat region is observed regardless (C-01).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10; C-002
- **Would settle it:** Give λ and the estimate of δE/Δ.
- **Summary:** No number supports 'much smaller'.

### D-06: Nodal Meissner softening lowers the surface barrier

**Claim (verbatim).** "A known consequence of this is pre-softening of the Meissner electrodynamics which results in lowering the Bean-Livingston barrier and thus reducing the vortex entry field" (p. 10)

**Literature.** [33] reports the nonlinear Meissner effect in λ(H) of nodal superconductors and measures first-flux-penetration fields; the preprint contains no statement that nodes lower the Bean-Livingston barrier or the entry field [C-009]. [31] is a study of segmented Fermi surfaces and was not opened.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** C-009
- **Would settle it:** A calculation, or a source that shows the barrier reduction and its size.
- **Summary:** The effect on the surface barrier is not in the source opened.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
