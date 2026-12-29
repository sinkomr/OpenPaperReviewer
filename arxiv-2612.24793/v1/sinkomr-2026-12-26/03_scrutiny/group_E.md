# Scrutiny, group E: Constitutive model

### E-01: Bulk-to-shear ratio

**Check.** K/G = 2(1+ν)/(3(1−2ν)) = 2.17 at ν = 0.3; β = 2.1 corresponds to ν = 0.295. The difference is well inside the scatter of Fig. 9a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Sec. 4.3
- **Summary:** Recomputed K/G is 2.17 for nu = 0.3.

### E-02: Equilibrium branch is soft

**Check.** Relaxed stresses at 10⁻⁶ s⁻¹ are about 10 kPa against 80-160 kPa in ramp tests at 28 °C (Fig. 13a), so the time-dependent part dominates the plateau.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 13a; Fig. 3a
- **Summary:** The relaxed stress is far below the ramp-test stresses.

### E-03: Equilibrium branch agrees with relaxation data

**Claim (verbatim).** "Overall, the model agrees well with the experimental data, except that the predicted onset strain for densification is slightly lower than that observed experimentally." (Sec. 4.3, p. 20)

**Internal evidence.** Fig. 13b: agreement within a few kPa up to about 0.65. At 0.83 the measured relaxed stress is about 70 kPa and the model about 210 kPa (curve read from the figure's vector path), a factor of about three; the curve leaves the 350 kPa axis near 0.85. The text calls the onset 'slightly' lower.

**Literature.** Not applicable.

**Alternatives.** J_min or the densification parameters, fitted on faster tests, are wrong for the relaxed state.

**Standard practice.** A held-out comparison is a good practice (P-11) and is used here; its stated result should match it.

**Strongest reading.** Agreement in the initial and plateau range; poor in densification.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 13b
- **Would settle it:** Residuals of model against relaxed stress across the full strain range.
- **Summary:** At 0.83 strain the model exceeds the relaxed data about threefold.

### E-04: Choice of reference temperature

**Claim (verbatim).** "The reference temperature is chosen as T ref = 0 ◦ C because a pronounced increase in stress is observed around this temperature" (Sec. 4.3, p. 21)

**Internal evidence.** Fig. 7 plateau at 10⁻¹ s⁻¹: the fractional rise per °C, Δln σ/ΔT, is about 0.047 from 50 to 28 °C, 0.033 from 28 to 0 °C and 0.013 from 0 to −20 °C. In absolute terms the 28→0 °C step is largest (about 6 kPa/°C against 3-4), and tension (Fig. 8) also jumps between 28 and 0 °C, but that step spans 28 °C and cannot place a feature at its cold end. The next step, 0→−20 °C, is the weakest.

**Literature.** The paper takes the transition form from Srivastava et al. (2010), a theory for amorphous polymers across their glass transition (abstract) [C-004]; the paper's DMA places the apparent Tg at 45-70 °C (A-07).

**Alternatives.** A smooth increase on cooling explains all four points.

**Standard practice.** A transition temperature needs sampling around it (P-12).

**Strongest reading.** The stress rises strongly between 28 and 0 °C. Sec. 4.1.3 calls T_ref a calibrated centre, not a measured transition temperature, and the conclusions claim no transition at 0 °C.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Fig. A.16
- **Would settle it:** Compression tests at several temperatures between -20 and 28 °C.
- **Summary:** Stress rises strongly between 28 and 0 °C, but no data there locate the change at 0 °C.

### E-05: Tanh form captures a glass-like transition

**Claim (verbatim).** "The hyperbolic tangent function captures the transition of the shear modulus from the rubbery phase to the glassy phase as the temperature decreases" (Sec. 4.1.3, p. 16)

**Internal evidence.** Recomputed from Eqs. 4.5 and 4.22 with Tables 2 and 3: replacing Δ_eq = 2.03 °C or Δ_neq = 0.08 °C by 6 °C changes G_eq and m at −20, 0, 28 and 50 °C by less than 0.1 %. The widths, and the step drawn between −20 and 28 °C in Fig. A.16a,d, are therefore not determined by the data. The 'glassy' and 'rubbery' values are 60.6 and 37.1 kPa, a factor of 1.6, while the DMA modulus spans 0.07 to over 10 MPa.

**Literature.** The paper takes the form from Srivastava et al. (2010), a theory for amorphous polymers across their glass transition (abstract) [C-004].

**Alternatives.** A linear or smooth exponential G_eq(T) through the same four points.

**Standard practice.** Parameter identifiability is normally shown (P-6, P-12).

**Strongest reading.** An empirical interpolation reproducing four fitted values. Sec. 4.1.3 separates this form from a DMA glass transition, and the abstract and conclusions claim no glass-like transition, so a caveat suffices.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 2; Fig. A.16
- **Would settle it:** Moduli at temperatures within a few degrees of the proposed transition.
- **Summary:** Transition widths are unconstrained by four temperatures and the step is only 1.6-fold.

### E-06: Back stress captures unloading

**Claim (verbatim).** "Furthermore, unloading behavior was described through the incorporation of a back-stress contribution to the non-equilibrium response." (Abstract)

**Internal evidence.** Read from the vector paths of Fig. 14: at 28 °C the measured stress reaches zero near 0.6 at all rates; the model reaches zero at about 0.78 and 0.73 for 1 and 10⁻¹ s⁻¹, but 0.64 for 10⁻² s⁻¹. At 50 °C the 1 and 10⁻¹ s⁻¹ model curves end at about 0.79 and 0.72 against 0.48 and 0.37 measured; at 10⁻² s⁻¹ both reach about 0.2. At 0 and −20 °C model and data end within about 0.07. Sec. 6 concedes that sharp unloading transitions need improvement, not this offset. No fit without the back-stress spring is shown.

**Literature.** Tao et al. (2026) reproduce loading-unloading hysteresis of open-cell foams with Maxwell-type branches and no back stress [C-001].

**Alternatives.** Additional Maxwell branches might do as well or better.

**Standard practice.** The value of an added element is shown by comparison with and without it (P-11).

**Strongest reading.** The model with back stress gives the qualitative unloading shape and matches the cold and slowest-rate conditions.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 14
- **Would settle it:** Loop-energy and residual-strain errors for each condition, with and without the back-stress spring.
- **Summary:** Unloading is matched when cold or slow; at 28 and 50 °C and faster rates the zero-stress strain is off by 0.13 to 0.35.

### E-07: Good agreement across conditions

**Claim (verbatim).** "The proposed model showed good agreement with experimental results under uniaxial compression across a wide range of temperatures and strain rates." (Abstract)

**Internal evidence.** All twelve curves in Fig. 14 were used for calibration (Sec. 4.3: moduli and m are fitted at every temperature, then smoothed). Read from Fig. 14: at 28 °C, 1 s⁻¹ the plateau is about 155 kPa measured and 130 kPa modelled at 0.3 strain (−15 %), and 173 against 108 kPa at the 0.1-strain peak; at 50 °C, 10⁻² s⁻¹ at 0.85 strain the data are about 240 kPa and the model about 440 kPa; at −20 °C the model is high by about 15 to 35 % at peak strain. The smoothed functions miss the per-temperature values of Fig. A.16 by up to about 40 % (G_neq and G_back at 50 °C). No error measure is reported.

**Literature.** Landauer et al. (2019) and Tao et al. (2026) validate their models on separate inhomogeneous experiments [C-002] [C-001].

**Alternatives.** A model with four fitted quantities per temperature can follow the curves without predicting.

**Standard practice.** Calibration and validation data are normally separated (P-11).

**Strongest reading.** The paper itself calls these curves model fits (Sec. 5, Fig. 14 caption). The calibrated model reproduces the overall shape and ordering of the twelve compression curves it was fitted to.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 14; Sec. 4.3
- **Would settle it:** Prediction of a temperature and a strain history that were not used in calibration, with error metrics.
- **Summary:** In-sample agreement, with errors of about 15 % to 90 % in loading in places.

### E-08: Three regimes captured accurately

**Claim (verbatim).** "The model accurately captures the three distinct regimes of the stress–strain curves and also effectively addresses the temperature-dependence of the strain-rate sensitivity." (Sec. 6, p. 24)

**Internal evidence.** The model shows initial rise, plateau and densification, and its rate spread narrows in the cold as measured. The paper itself reports a too-gradual transition and a missing stress peak (Sec. 5). Beyond that, 50 °C densification is overpredicted by up to a factor of about two.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** 'Accurately' needs a number (P-5).

**Strongest reading.** The model reproduces the three-regime shape and the temperature trend of rate sensitivity, with quantitative errors of tens of percent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 14
- **Would settle it:** Per-regime error metrics for each condition.
- **Summary:** Plateau and ordering are captured; the transition and warm densification are not accurate.

### E-09: Energy dissipation preserved

**Claim (verbatim).** "this discrepancy in the transition region does not significantly impact the total energy dissipation predicted by the model, and as a result, the model still captures the material’s energy dissipation reasonably well" (Sec. 5, p. 22)

**Internal evidence.** No integral is given. By eye from Fig. 14b, at 28 °C, 1 s⁻¹ the model loading curve lies below the data in the plateau and its unloading curve reaches zero later, both of which shrink the loop.

**Literature.** Not applicable.

**Alternatives.** Errors of opposite sign could cancel in some conditions.

**Standard practice.** Loop areas are a one-line integration (P-6).

**Strongest reading.** Not established either way. The abstract and Sec. 6 draw no conclusion about dissipated energy, so those stand.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 5; Fig. 14
- **Would settle it:** Table of measured and modelled loading-unloading loop areas for all twelve conditions.
- **Summary:** No dissipated energies are reported, and several loops visibly differ.

### E-10: Lateral response trend

**Claim (verbatim).** "The model captures the decreasing trend in effective Poisson’s ratio with increasing axial strain observed in the experimental data." (Sec. 5, p. 22)

**Internal evidence.** Fig. 15: model and data start near 0.3 (model peaks near 0.4 at 0 and −20 °C); near 0.55 the model is about 0.14-0.22 against about 0.07 measured, and at peak strain about 0.2-0.3 against 0.05. The paper states the waviness and the densification upturn (Sec. 5), hence Minor.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Stated limitation.

**Strongest reading.** Both fall from 0.3 to lower values on average up to about 0.3 strain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 15
- **Would settle it:** Fitting the lateral response jointly, with residuals reported.
- **Summary:** Model is non-monotonic and 2-4 times too high in places.

### E-11: Applicability to a broad class

**Claim (verbatim).** "These results suggest that the model can be applicable to a broad class of open-cell polymer foams undergoing compression-dominated finite deformations." (Abstract)

**Internal evidence.** A single foam was tested. The statement is hedged ('suggest', 'can be').

**Literature.** Related model families were applied to other foams by Landauer et al. (2019) and Tao et al. (2026), isothermally [C-002] [C-001]; that supports the base form, not the temperature extension.

**Alternatives.** A sufficiently flexible fit works for any one material.

**Standard practice.** Generality needs more than one material (P-2).

**Strongest reading.** The model form can be calibrated to this foam in compression.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; Sec. 2.1; Sec. 4.3
- **Would settle it:** Calibration and held-out prediction on a second open-cell foam of different density or chemistry.
- **Summary:** One foam, fitted not predicted; transfer to other foams is untested.

## Group E summary

- Verdicts: 2 Supported, 7 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-07
- Registry changes made in this phase: none
