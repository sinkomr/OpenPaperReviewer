# Group D: Strain model, magnetic field and strain values

### D-01: Resolving HH/LH splitting and field dependence; good agreement with the strain model

**Claim (verbatim).** "we resolve the heavy-hole and light-hole splitting and the magnetic field dependancy of the transitions, and achieve good agreement with the established strain model." (p. 1)

**Internal evidence.** Fig. 3a shows a main peak and a shoulder, Fig. 3b a shifted profile at 342 mT, and Fig. 3c a smooth map in which the field dependence appears as a gradual drift of the intensity centre from about 150 to about 180 µeV; the six individual transitions are not resolved at any field (component widths of 19 and 50 µeV against splittings of tens of µeV). The model (Fig. 3d) is a fit with six strain components, two linewidths and an amplitude ratio free, and the line weights (1/3, 2/3, 1) set "empirically" and said to be consistent with earlier work. No residuals, goodness-of-fit or parameter uncertainties are given, and Fig. 3c is not plotted on the same colour scale as 3d. Fig. 3c has a lock-in phase map with horizontal streaks, and Fig. 3d is a smooth model map, so the agreement is shown by eye only.

**Literature.** The same model, with the same weights, is used in Refs 12, 13, 17 [C-001, C-002, C-003].

**Alternatives.** A broad asymmetric line with any smoothly varying width would also be fitted by this number of parameters.

**Standard practice.** Fit residuals and parameter uncertainties; ideally a test that the model can be rejected (P-2, P-3, P-19).

**Strongest reading.** The zero-field profile and its change at 342 mT are described by the model with a plausible strain; HH and LH contributions are inferred from the fit, not resolved.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** B-01
- **Basis:** paper: Fig. 3 (p. 4); C-003
- **Would settle it:** fit residuals with uncertainties on the strain components and widths, and spectra at fields of several hundred mT up to 1 T where lines separate.
- **Summary:** The model reproduces the profile change by eye, but the transitions are inferred from fits, not resolved, and no fit statistics are given.

### D-02: Diagonal strain components "well constrained"

**Claim (verbatim).** "The diagonal components are well constrained in all samples (assuming the zero-field energy shifts are solely due to strain)" (p. 4)

**Internal evidence.** (1) The model's strain-to-shift conversion, recomputed from the paper's fixed values (SI p. 7: a − Ξd = −3.2 eV, Ξu = 17.41 eV): for equal diagonal strains the transition shift is (a − Ξd)·Tr(ε) − Ξu·ε = [−3.2 × 3 − 17.41] eV × ε = −27.0 eV × ε. This gives +165 µeV for ε = −6.1×10^-6 (A), +1688 µeV for −6.25×10^-5 (B) and +2701 µeV for −1.0×10^-4 (C), matching the read peak positions (165, 1700, 2700 µeV). The fits therefore only invert the peak position with this coefficient: there is one fitted number per sample and no test of it. (2) The coefficient, per unit trace, is Ξd + Ξu/3 − a → 3.2 + 5.80 = 9.0 eV (9.003 eV). Ref 17's own value for it is 1.39 ± 0.03 eV (P) [C-003, Table II, opened]: a factor 6.5. Ref 17's re-analysis of Lo et al. gives 2.0 eV with Ξu = 15.5 eV, which implies Ξd − a = 2.0 − 15.5/3 = −3.2 eV, i.e. a − Ξd = +3.2 eV, the opposite sign to the paper's printed value (and Ref 17's own numbers give Ξd − a = 1.39 − 5.80 = −4.4 eV). Taking Ref 17's sign for a − Ξd with Ξu = 17.41 eV the coefficient would be 2.6 eV (3.5 times smaller than the paper's) and with Ref 17's measured value 1.39 eV (6.5 times smaller), so the strain needed for 1.7 meV in B would be 2.2×10^-4 to 4.1×10^-4 per axis (1700 µeV / (3 × 2.6 eV) and / (3 × 1.39 eV)), i.e. 3.5–6.5 times the reported 6.25×10^-5 (calculation). The sign of the strain is a separate point and rests on Ref 17's equations, not on the sign of a − Ξd: Ref 17 Eq. (1) adds an electron and a hole term, Eq. (6) gives the electron shift (Ξd + Ξu/3)·Tr ε and Eq. (9) the hole shift −a·Tr ε, so the D0 → D0X shift for isotropic strain is +(Ξd + Ξu/3 − a)·Tr ε with a positive coefficient (1.39 eV): tensile strain gives a blue shift and compressive strain a red shift. The paper's fits (reverse-engineered above) correspond to a shift of −(Ξd + Ξu/3 − a)·Tr ε, a blue shift for ε < 0, which it calls compressive. That coefficient stays positive for either sign of a − Ξd (|3.2| < Ξu/3 = 5.8 eV), so with Ref 17's convention the blue shifts of B and C would need tensile, not compressive, strain; the paper's S2 and S5 are the same Hamiltonians as Ref 17's, so either the overall sign of the strain or of the shift is reversed in the paper's implementation, or its convention differs in a way that the SI does not state (Ref 12's supplement was not read; Medium confidence). (3) For A (natural Si) the zero is the 28Si line while bulk natural Si already lies ≈100 µeV above it in the paper's own Fig. 2a (isotope shift plus electrode strain), so attributing the full 165 µeV to strain overstates the strain of A by about a factor 2.5; the paper's parenthesis states the assumption but the data in Fig. 2a contradict it for A. (4) No uncertainties are given. (5) Equal diagonal components is an assumption, not a fit result: a thin film on an oxide has biaxial rather than isotropic strain, and the data (a single position) cannot separate the components.

**Literature.** Ref 17 [C-003] (Table II, full text); Ref 12 [C-001] (main text only; supplement not seen).

**Alternatives.** Isotope shift, electrode strain, doping, damage or electric fields contribute to the zero-field offset (the paper lists damage and impurities on p. 3).

**Standard practice.** Report the fit uncertainties, give the sign convention and the combination Ξd + Ξu/3 − a explicitly, and calibrate against the natural/28Si offset (P-4, P-20, P-23).

**Strongest reading.** The fits show that an isotropic strain of order 10^-5 (A) to 10^-4 (B, C) in the paper's model reproduces the peak positions; the absolute values, their sign and their precision depend on an unchecked sign and magnitude of the hydrostatic deformation potential and, for A, on the isotope offset, so "well constrained" is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI p. 7 (parameters), Fig. 2a, Fig. 4; C-003
- **Would settle it:** the strain components with fit uncertainties using Ref 17's deformation potentials with an explicit sign convention, and a natural-Si reference measured with the same electrodes and zero.
- **Summary:** The strain values only convert peak position with a coefficient about 3.5–6.5 times larger than Ref 17's, with possibly the wrong sign, and for A they absorb the isotope shift.

### D-03: Compressive strain largest in C, relaxed in suspended B

**Claim (verbatim).** "The compressive strain is largest in sample C, where the device layer remains attached to the buried oxide, and is partially relaxed in the suspended device layer of sample B." (p. 4)

**Internal evidence.** The statement follows directly from the peak shifts (2.7 versus 1.7 meV), which are measured; the hydrostatic-strain labels come from D-02. The ordering of the shifts is firm (the peaks are separated by ≫ the reading uncertainty). Yet C and B differ also in doping (10^18 versus 10^17 cm^-3) and implant dose, and the shift is a total offset whose strain part cannot be isolated from damage or doping effects, which the paper itself lists as possible contributors (p. 3). The sign ("compressive") rests on the conversion in D-02. The paper itself notes "the extracted hydrostatic component depends on the assumed deformation potentials", while claiming the comparison between samples is unaffected.

**Literature.** As D-02 [C-003]. Ref 13's simulation expects strain in suspended parts to be flat [C-002].

**Alternatives.** Dose-dependent damage, which would also increase with the implanted concentration.

**Standard practice.** A series with varied implant dose at fixed geometry (P-7).

**Strongest reading.** The shift is larger in C than in B; whether this is a strain difference or a doping difference, and whether the strain is compressive or tensile, is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-02
- **Basis:** paper: Fig. 4, SI p. 7; C-003
- **Would settle it:** a suspended and a non-suspended sample at the same dose (separating geometry from doping) and a consistent deformation-potential set.
- **Summary:** C is shifted more than B, but the sign, the attribution to strain relaxation and the confounded doping are not established.

### D-04: Limits on linewidth and off-diagonal strain for B and C

**Claim (verbatim).** "For sample B, the lower limit of the linewidth is 140 µeV and the upper limit to the off-diagonal components is 8 × 10−6 , and for sample C they are 120 µeV and 6 × 10−6 , respectively." (SI, p. 8)

**Internal evidence.** The SI explains clearly why the two are degenerate in a fit to a single peak and that only a bound can be given; this honest statement is the right form. What the bound rests on: a Lorentzian per transition with fixed empirical weights, the B spectrum after notch filtering (F-01), and equations S5 whose ordered-pair sum (i≠j) gives, for ε12 = ε13 = ε23 = 2.5×10^-6, an HH–LH splitting of 88 µeV (my calculation: eigenvalues ±44.2 µeV with d = −5.1 eV), whereas Fig. 3c shows ≈43 µeV (zero-field lines at ≈147 and ≈190 µeV, re-read at 300 dpi); the fit matches only if the sum is over i<j (44 µeV). The i<j form is also the normalisation of Ref 17's Eq. (10), where a single shear component ε_c splits the doublets by 2|d·ε_c| [C-003]. Eq. S5 as printed is therefore a factor 2 too large (a typographical error if the code used the standard form), which would move the shear bound the same way if the fit used it. No uncertainty is attached to 140 and 120 µeV and the text does not say whether they are FWHM or HWHM; the observed envelope is 2–3 times wider (C-02).

**Literature.** As D-02.

**Alternatives.** none specific.

**Standard practice.** Bounds with the assumptions listed and a confidence level (P-3, P-10).

**Strongest reading.** For the model used and the data as filtered, the component width is at least ≈140 µeV (B) and ≈120 µeV (C) and the shear is small (≲10^-5), with the Eq. S5 factor of 2 and the filter as caveats.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Blocked by:** F-01
- **Basis:** paper: SI p. 8, Eq. S5 (p. 7), Fig. 3c; C-003
- **Would settle it:** the same bounds from unfiltered data, with the sum convention of Eq. S5 fixed and an uncertainty from the fit.
- **Summary:** The bounds are correctly framed as bounds but depend on the filter and on an Eq. S5 factor of 2 that is ambiguous as printed.

### D-05: No visible field dependence in B and C

**Claim (verbatim).** "we do not observe a clear change in the magnetic field data. This is consistent with our model as the transitions shift by less than the observed linewidth over the accessible field range" (p. 3)

**Check.** With the SI g-factors, the donor-electron Zeeman splitting at 257 mT is g μB B = 1.9985 × 57.9 µeV/T × 0.257 T ≈ 30 µeV, and the hole term μB(g1 J + g2 J³)·B for B ∥ [100] (recomputed: levels ±29.9 and ±6.4 µeV at 257 mT, ±19.9 and ±4.3 µeV at 171 mT) is about 30 µeV at most, so the extreme line combinations (hole ±29.9 with the initial electron level ∓14.9) are about 90 µeV apart at 257 mT and about 60 µeV at 171 mT (the earlier figure of ≲ 60 µeV at 257 mT was too small), against an envelope of ≈240–390 µeV and a component width of 120–140 µeV. The spread is below the width, so the statement holds, but it is not negligible against the 120 µeV component of C. Fig. 4b,d show no visible change, as predicted. The observation is true; as a consequence the field data cannot be used to identify the line in B and C (B-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Zeeman shifts of a few tens of µeV are below the width, so no change is expected or seen.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02 (D-03), D-04 (E-01)
- Registry changes made in this phase: none
