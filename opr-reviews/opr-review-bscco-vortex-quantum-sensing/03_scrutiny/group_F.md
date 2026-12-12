# Group F: Joint fit, parameters and phase diagram

Re-read before judging: Sec. VI (pp. 4-5); Methods V, VII-X, XIII; Tables I, II, IV; Figs. 3d, 4c, 5b (viewed); Ext. Data Fig. 9.

### F-01: Joint 22-parameter fit with reduced χ² = 1.18

**Claim (verbatim).** "Combining all the noise data above, we fit the entire temperature and magnetic field dependence of Γ1 and Γ2 to a single model with unconstrained parameters containing three mechanisms ... The model captures all of the salient features in temperature and field dependence, with good quantitative agreement (reduced 𝜒2 = 1.18)" (Sec. VI, p. 4)

**Internal evidence.** The curves in Figs. 3c,d and 4c follow the data at all fields (D-10). The goodness-of-fit number cannot be reproduced from the paper: with N = 353 points and 22 parameters (Methods X), ν = 331, and reduced χ² = 1.18 implies χ² ≈ 391; Table IV gives the minimized objective of the same fit as J = 231.7, which would be 231.7/331 = 0.70. Methods X also says "all Γ2 differences are weighted equally", i.e. not by their error bars, so a χ² is not defined for the 168 Γ2 points without a stated noise scale. Γ0/2π and Umin have no uncertainty (Table II); the main text calls the same quantity "Γ0 = 1.6 × 10⁹ Hz", leaving a factor 2π ambiguous. Parameter correlations are not reported (P-35); residuals are not shown (P-37). λ0 = 200 nm, d_f = 500 nm, z0 = 100 nm, Tc and α are held fixed with no sensitivity analysis (P-39), although z0 and d_f enter every amplitude. Different components use different stiffness temperature scales (λ diverging at Tm0 = 94.06 K in the hopping and jitter parts; bare stiffness vanishing at TMF = 114 K in the supercurrent part).

**Literature.** Not applicable; this is an internal fitting claim.

**Alternatives.** With 22 free parameters, separate amplitude scales per band (D-05) and an imposed cutoff at T* (D-09), good visual agreement is expected for a broad class of models; the fit quality does not by itself discriminate between them.

**Standard practice.** P-34 to P-40: weights matched to the noise in each data set, residuals across the range, correlation matrix, sensitivity to fixed parameters, uncertainties for every parameter.

**Strongest reading.** A 22-parameter, three-mechanism model reproduces the main temperature and field features of Γ1 and Γ2; its quantitative goodness of fit is not established, because the quoted reduced χ² is inconsistent with the paper's own objective value and undefined for the unweighted Γ2 half.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. VI; Methods X; Table II; Table IV
- **Would settle it:** Refit with Γ2 weighted by its error bars, report χ² separately for Γ1 and Γ2 with ν, show normalized residuals, the parameter correlation matrix, and the change in parameters when λ0, d_f and z0 are varied within their uncertainties.

### F-02: Parameters mostly determined by different parts of the data

**Claim (verbatim).** "Each mechanism shows up in different temperature and frequency ranges; as a result, the 22 free parameters of the model are mostly determined by different parts of the data." (Sec. VI, p. 4)

**Internal evidence.** Methods X gives one example (Γ0 is fixed by Γ2, its product with the Γ1 scale by Γ1). No correlation matrix or profile likelihood is shown. Several parameters are shared across mechanisms by construction: Tm0 sets the hopping barrier, λ(T) and T*(B); B0 enters both the jitter cutoff and T*; the cage stiffness enters hopping and jitter. These couplings make the claim plausible for some parameters and doubtful for others; it is not tested.

**Strongest reading.** Plausible but untested.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods VII, VIII, X
- **Would settle it:** The 22×22 correlation matrix at the minimum.

### F-03: Hop distance comparable to STM defect spacing

**Claim (verbatim).** "The inferred average hop distance 𝑑 = 6.18 ± 0.15 nm is comparable to the spacing of defects imaged using scanning tunneling microscopy of BSCCO [53], consistent with vortices hopping between nearby pinning sites." (Sec. VI, p. 4)

**Internal evidence.** d enters the hopping amplitude (Eq. S16, ∝ d²) and the cage energy (Eq. S11, ∝ d²), and so is correlated with the amplitude scales C1 and C2 and with U0; no correlation is reported. ±0.15 nm is conditional on the fixed z0, d_f and λ0.

**Literature.** [53] could be reached only as an abstract [C-008], which describes mapping "two types of interstitial oxygen dopants and vacancies at the apical oxygen site" and gives no spacing. Which defect type, and what spacing, the paper means is not stated.

**Strongest reading.** The fit gives d ≈ 6 nm; the comparison with STM defect spacings could not be checked.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table II; C-008
- **Would settle it:** The defect type and areal density from [53] (full text), converted to a mean spacing, and the d-C1-C2 correlations from the fit.

### F-04: Attempt rate not measured before; consistent with theory

**Claim (verbatim).** "To the best of our knowledge, the fitted hop attempt rate Γ0 = 1.6 × 10⁹ Hz has not been measured before, but its value is consistent with theoretical predictions [7]." (Sec. VI, p. 4)

**Internal evidence.** Table II lists Γ0/2π = 1.6 × 10⁹ Hz with no uncertainty; the main text drops the 2π, so the rate is either 1.6 × 10⁹ s⁻¹ or 1.0 × 10¹⁰ s⁻¹. Methods VII says only "Γ0 ≲10¹⁰ Hz".

**Literature.** [7] reached only as an abstract [C-014], which gives no attempt frequency; the consistency could not be checked. The novelty statement is hedged and not contradicted by the sources read; [C-011] extracted pinning energies from flux noise, which requires an assumed attempt frequency, but did not fit one from the abstract's account.

**Strongest reading.** The fit returns an attempt rate of order 10⁹-10¹⁰ s⁻¹ without an uncertainty; the theoretical comparison is not shown.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table II; Methods VII; C-014
- **Would settle it:** Γ0 with its uncertainty and unit convention, and the theoretical value it is compared with.

### F-05: B0 agrees with Hall-sensor melting data

**Claim (verbatim).** "the field scale of melting 𝐵0 = 1044 ± 21 G finds excellent agreement with Hall sensor measurements [8]" (Sec. VI, pp. 4-5)

**Internal evidence.** B0 = 1044 ± 21 G (Table II) and 1.04 ± 0.02 kG (Fig. 3d caption) agree with each other. B0 is fitted from five T* points with α fixed (D-06).

**Literature.** [8] could not be opened (publisher page blocked; no open copy found; abstract not available in the indexes tried) [C-001]. Whether [8] reports B0 ≈ 1 kG for this functional form, and for a sample of what Tc, is not checked.

**Strongest reading.** The fit gives B0 ≈ 1.04 kG; agreement with [8] is not verified here.

- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Table II; Fig. 3d caption; C-001
- **Would settle it:** The melting-line fit parameters (B0, α, Tm0) reported in [8], quoted with their sample Tc.

### F-06: Barrier energies broadly consistent with transport

**Claim (verbatim).** "transport measurements under field report pinning barrier energy scales that are broadly consistent with our values of 𝑈0 = 624 ± 51 K and the slightly higher free vortex pinning barrier scale 𝑈0SC = 944 ± 53 K [13]" (Sec. VI, p. 5)

**Internal evidence.** U0 = 624 ± 51 K (Table II); Ext. Data Fig. 9b labels the same barrier "U0 = 614 K" (P-3).

**Literature.** [13] reached only as an abstract [C-007], which gives no values. The paper's own source for the U(T) form, [61], reports for BSCCO films in fields from 0.01 T that R ≈ Rn exp{−A(1−T/Tc)/kBT√H} with "A is 1740 K" or "890 K" [C-010]; at 0.01 T (100 G, within the range used here) that is a barrier of 8,900-17,400 K at T ≪ Tc, 14-28 times U0. Low-field flux noise in BSCCO gives individual pinning energies "near 0.2 eV" [C-011], ≈ 2,300 K (0.2 eV / 8.617 × 10⁻⁵ eV K⁻¹), about 3.7 times U0. Transport barriers describe collective creep, so they need not equal a single-hop barrier; but then "broadly consistent" is not a test.

**Alternatives.** The barrier is correlated with Γ0 in an Arrhenius fit (U = kBT ln(Γ0/f)); a different Γ0 convention (F-04) shifts U0.

**Strongest reading.** The fitted single-hop barrier (≈600-950 K) is several times below flux-noise pinning energies and one to two orders below low-field transport barriers in BSCCO; "broad consistency" with transport is not shown.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table II; Ext. Data Fig. 9b; C-010; C-011; C-007
- **Would settle it:** Quote the specific transport values compared (field, sample, definition of U0) and explain the relation between collective-creep and single-hop barriers.

### F-07: Field-temperature phase diagram

**Claim (verbatim).** "These spatially resolved, multimodal observations enable us to draw a field-temperature phase diagram [Fig. 5b] that shows boundaries between the vortex solid phase, the vortex liquid phase, and the superconducting transition." (Sec. VI, p. 5)

**Internal evidence.** Fig. 5b: the solid-liquid line rests on five measured T* points and a two-parameter fit (D-06, D-08). The upper boundary, Tc(B), rests on two measurements, the "end of microwave-drive screening" at 0 and 90.9 G (Table I), joined by a line (Methods XIII gives it as 96.75 K − 0.0248 K G⁻¹ × B). The supercurrent-noise line is a crossover where 1/τSC = ω, which the paper correctly does not call a phase boundary. All temperatures carry the thermometry caveat of A-03.

**Literature.** The vortex-liquid to normal boundary in BSCCO at ~100 G is a crossover, not a sharp transition (cf. [C-002] on 3D-xy behaviour near Tc and [C-003]); "end of screening" is one operational definition.

**Alternatives.** The end-of-screening temperature depends on microwave drive and frequency; it may not coincide with the thermodynamic Tc(B).

**Standard practice.** A phase boundary drawn across a field range is normally measured at more than two fields, with its definition (P-28, P-29, P-33).

**Strongest reading.** A solid-liquid boundary measured over 13-129 G in one sample, with an upper screening boundary from two fields and a noise-defined crossover line between them.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5b and caption; Table I; Methods XIII; C-002
- **Would settle it:** Measure the end of screening (and its midpoint) at each of the six fields used, with drive-power independence shown.

## Group F summary

- Verdicts: 0 Supported, 3 Partially Supported, 2 Unsupported, 0 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: F-01 (G-01, G-02)
- Registry changes made in this phase: F-05 headline flag set to no (a parameter comparison not in the abstract or the stated conclusions; changed in the registry)
