# Scrutiny, group B: Static strain and susceptibility

### B-01: Depth-uniform strain

**Claim (verbatim).** "The doubly-clamped geometry of our devices also produces a strain profile that is uniform across different SiV implantation depths" (p. 3)

**Internal evidence.** Axial tension in a doubly clamped string is uniform through the thickness. This does not hold for the dynamic flexural strain ε_d = −z0 u'' (SI H), which is linear in depth.

**Literature.** Standard elasticity.

**Alternatives.** vdW deflection bends the beams in-plane near clamps and junctions, giving a static gradient across the width that the paper does not discuss.

**Standard practice.** No finite-element static map of the measured device is shown.

**Strongest reading.** Static tensile strain is independent of depth.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3
- **Summary:** True for the static axial tension, which is the context of the sentence.

### B-02: Frequency as direct stress measure

**Claim (verbatim).** "the measured mechanical resonance frequency f = (1/2L)√σ/ρ provides a direct measure of their tensile stress σ" (p. 3)

**Internal evidence.** For a clamped string the fundamental frequency exceeds the string value by about 2ℓ/L, with ℓ = h/√(12ε): about 8 % at 70 MPa and 3 % at 395 MPa, hence σ overestimated by about 15 % and 7 %. The paper states a 2-3 % Duffing shift for driven data. Neither correction nor an uncertainty on σ is given.

**Literature.** The boundary-layer length λl with λ² = h²/(12 ε l²) is given in Ref. [8] [C-004].

**Alternatives.** The segmented vdW geometry adds further departures from a uniform string.

**Standard practice.** An FEM or clamped-beam dispersion fit is usual (P-16).

**Strongest reading.** The frequency gives the mean stress to roughly 10 %, far better than needed to see a factor-of-3 effect.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3; C-004
- **Would settle it:** Fit of measured frequencies with the clamped-beam or FEM dispersion, with σ uncertainty.
- **Summary:** A direct estimate, but clamp bending and drive stiffening shift it by several to about 15 %.

### B-03: Local stress calibration

**Claim (verbatim).** "allowing us to accurately retrieve the real static stress at each SiV location even under non-uniform beam geometries" (Fig. D.1 caption, p. 8)

**Internal evidence.** SI D derives relative factors β_i from the SiV response itself and anchors the scale with the frequency through a Rayleigh quotient. The formula is correct for a series string. No α_i or β_i values, residuals or uncertainties are given, and the same PL data then enter the susceptibility fit.

**Literature.** No external check cited.

**Alternatives.** Spot-to-spot differences in emitter orientation or frame convention would be absorbed into β_i.

**Standard practice.** A calibration that enters a headline number should be reported (P-3).

**Strongest reading.** A relative correction for local cross-section was applied; its accuracy is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI D
- **Would settle it:** Table of β_i with uncertainties, and the fitted factor with β_i fixed to 1.
- **Summary:** The scheme is reasonable but its factors and uncertainties are not reported.

### B-04: Deviation from literature parameters

**Claim (verbatim).** "Mapping the calibrated strain at the SiV locations with their photoluminescence (PL) spectra reveals a clear stress-dependent relationship (Fig. 2b) that deviates significantly from predictions based on previously reported strain susceptibility parameters [10]" (p. 3; Fig. 2b)

**Internal evidence.** In Fig. 2b (left) the bold axial C line reaches about 738.4 nm at 4.8e-4 strain, where there is little intensity; measured lines stay below about 737.8 nm.

**Literature.** Ref. [10] values are d_gs = 1.3 and d_es = 1.8 PHz/strain and t∥,u − t∥,g = −1.7 PHz/strain [C-001].

**Alternatives.** A different frame or sign convention changes the predictions (P-13); the mean shift that dominates this line depends mainly on t∥, which limits that freedom.

**Standard practice.** Residuals and goodness of fit are not given.

**Strongest reading.** With the paper's implementation of Ref. [10], the literature parameters over-predict the observed shifts.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; C-001
- **Summary:** The literature axial line leaves the measured intensity at high strain.

### B-05: Rescaling factor 0.356

**Claim (verbatim).** "indicating an orbital strain response approximately threefold lower (a factor of 0.356) than previously reported" (p. 3)

**Internal evidence.** Fig. 2b supports a markedly smaller response than the left-hand lines. The fit objective, weighting, residuals and uncertainty of 0.356 are not given. One factor multiplies all eight susceptibilities although Ref. [10] notes larger errors on f and t⊥. SI H states that improper frame pairing can change the ground-state susceptibility by a factor of three, comparable to the factor claimed, and that a flipped sign of f was used.

**Literature.** Ref. [10] warns that FEM strain and depth limit its values [C-001]. Chin et al. report a transposition of two strain components in one set of expressions there [C-005].

**Alternatives.** Convention choice; static stress scale (B-02, about 10 %); emitter mix per spot. SI H says the conventions used were screened against Ref. [10]'s Fig. 2; that comparison is not shown.

**Standard practice.** An uncertainty budget and the factor under each admissible convention would be expected.

**Strongest reading.** The observed static tuning is roughly a factor of 2-4 weaker than the paper's implementation of the literature model predicts.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 3, SI H; C-001; C-005
- **Would settle it:** Publish the fit (code, residuals, uncertainty) and repeat it under each self-consistent convention.
- **Summary:** A lower response is supported; the value 0.356 has no uncertainty, fit description or convention test.

### B-06: Independent check 0.370

**Claim (verbatim).** "The analysis yields susceptibility parameters approximately 0.37 times smaller than those compared to [10], in close agreement with the measurement results presented here" (p. 3; SI E)

**Internal evidence.** Recomputed with the SI E model (isotropic bulk, 400 000 random directions, spin-orbit-split ground states, α = 0.68 MHz/K taken as Γ/2π, d = 1.3, f = −0.25 PHz/strain): s = 0.479, 0.440, 0.367 for Δ_GS = 46, 50, 60 GHz. The paper's 0.370 follows for Δ_GS ≈ 59.5 GHz. SI E states neither Δ_GS nor d and f, and s scales as 1/Δ_GS.

**Literature.** The preprint of Ref. [18] says the compared emitters have Δ_GS ~60 GHz, which reproduces 0.370; its Fig. 3c puts the longest-lived bulk emitter (34 ns), whose slope is used, near 51.5 GHz, which gives about 0.43. Bulk T1 values there span about 19-34 ns, so the slope is emitter-dependent; using the longest-lived one biases s low [C-003]. The published version was not read.

**Alternatives.** The check shares the Ref. [10] Hamiltonian form and assumes one factor for d and f; isotropic averaging removes the frame-orientation dependence.

**Standard practice.** Inputs and an uncertainty are needed.

**Strongest reading.** Orbital relaxation independently points to a susceptibility roughly 2-3 times below Ref. [10]; it agrees with 0.356 to within tens of per cent, not to the few per cent the two quoted numbers suggest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: SI E; C-001; C-003
- **Would settle it:** State Δ_GS, d and f used in SI E and propagate the spread in Δ_GS and T1.
- **Summary:** Reproduces 0.370 for Δ_GS ≈ 60 GHz; 0.43 for the emitter's plotted splitting. A reduced value stands, with larger uncertainty than implied.

### B-07: Greatly improved accuracy

**Claim (verbatim).** "provide a SiV-strain sensitivity with greatly improved accuracy over previous literature values" (Abstract)

**Internal evidence.** No uncertainty is given for the new or the literature values, so the improvement cannot be compared. The geometric argument (simple string, depth-independent static strain) is sound.

**Literature.** Ref. [10] lists its own error sources without error bars [C-001].

**Alternatives.** A convention error would be a systematic that the better geometry does not remove.

**Standard practice.** An uncertainty budget is the minimum for an accuracy claim (P-3).

**Strongest reading.** The method removes some systematics of cantilever measurements and gives a revised estimate about one third of the literature value.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, Fig. 2b
- **Would settle it:** An uncertainty budget covering stress calibration, local factors, fit and convention.
- **Summary:** A revised estimate with fewer geometric unknowns; improved accuracy is not quantified.

### B-08: Overestimated couplings and cooperativity

**Claim (verbatim).** "all spin-phonon coupling rates predicted from earlier work [10] are overestimated by almost a factor of 3, and cooperativity C by nearly an order of magnitude" (p. 5, discussion)

**Internal evidence.** g ∝ s gives the factor 2.8. C = 4g²/γΓ: for orbital states whose γ is phonon-limited, γ ∝ s² through the paper's own SI E model, so g²/γ is unchanged. Only orbital rates were measured; spin rates were not.

**Literature.** Single-phonon relaxation proportional to the squared susceptibility is standard [C-001].

**Alternatives.** Where γ is taken from experiment rather than computed from the susceptibility, as SI I does for the spin (T2 = 1 ms from Ref. [27]), the factor of 8 applies.

**Standard practice.** Not applicable.

**Strongest reading.** Strain-derived coupling rates scale by s if the revision holds; the effect on C depends on what limits γ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 5, SI E
- **Would settle it:** State which linewidth enters C and how it depends on the susceptibility.
- **Summary:** Couplings scale down; C falls eight-fold only where γ is fixed independently, not for a phonon-limited orbital linewidth.

## Group B summary

- Verdicts: 2 Supported, 6 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-02, B-05
- Registry changes made in this phase: none
