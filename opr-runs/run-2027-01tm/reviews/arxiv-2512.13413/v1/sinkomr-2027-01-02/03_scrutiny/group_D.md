# Scrutiny, group D: Quantitative comparison

### D-01: Data fitted by R0 + F·B − C·B²

**Claim (verbatim).** "The data shown in Fig. 5b exhibit a clear NMR whose non-oscillatory part of can be fitted using the quantum geometric expression given in Eq. (6)" (Sec. 4, p.15)

**Internal evidence.** In Fig. 5b all lines descend to R ≈ 0 near 28 T and stop there. At Vtg = −4 V, R0 ≈ 6.9 kΩ and C ≈ 9 Ω/T² (Fig. 5e) give 6900 − 9×28² ≈ −160 Ω at 28 T and −2.3 kΩ at 32 T; the measured value is 8.4 kΩ. The paper states that the resistance turns positive toward the quantum limit (p.6), and below about 18 T the parabola follows the data. No fit window is given. The legend covers −4 to +1 V although the caption says −4 to +4 V.

**Literature.** None needed.

**Alternatives.** Not applicable.

**Standard practice.** State the fit window; show the whole curve and residuals (P-12).

**Strongest reading.** The non-oscillatory part of the low-density data is quadratic from about 3 to 18 T.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b,e
- **Would settle it:** Stated fit windows, parameters and residuals.
- **Summary:** A quadratic follows the background below the turnover, about 3 to 18 T at low density; the window is not stated and the drawn lines run on to zero near 28 T.

### D-02: Excellent agreement with the model

**Claim (verbatim).** "the excellent agreement between our experimental data and our theoretical model of a novel, quantum-geometric-induced Drift-Zeeman interaction" (Sec. 5, p.18)

**Internal evidence.** No value of βg or C is predicted from E, γ, τg or ⟨gzz⟩. The lines in Fig. 5b are parabolas with free R0, F, C, valid only below the turnover (D-01). The angular, voltage and temperature curves have free amplitudes (D-04 to D-06). Fig. S1 shows large residuals near θ = 0 and 180°. The curves in Fig. 5c-f do follow their points over most of the range, which shows that the chosen forms can describe them, not that the model's size or mechanism is right.

**Literature.** None needed.

**Alternatives.** Smooth fits of this kind are obtained from interaction corrections too [C-002].

**Standard practice.** Compare an a priori prediction with its uncertainty to data (P-6, P-12).

**Strongest reading.** Quadratic fits over a limited window give curvatures that vary smoothly with angle, gate and temperature.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 5b; paper: Fig. 5e; paper: SI Sec. 4
- **Would settle it:** A parameter-free or independently constrained prediction of C.
- **Summary:** The model's magnitude is never computed; agreement rests on curves with free amplitudes and limited windows, which do not test the Drift-Zeeman mechanism.

### D-03: Antisymmetric term is an artefact

**Claim (verbatim).** "Equation (6) predicts that F = 0, so any observed anti-symmetric component is entirely due to experimental procedures, such as, for example, sample alignment." (Sec. 4, p.15)

**Internal evidence.** SI Sec. 4 fits A0 + F0|B| − C0B² over 1-8 T. The measured curves are symmetric in ±B (Figs. 3a, S2), so a term linear in |B| is even and part of the magnetoresistance, not an antisymmetric artefact. It is not small: for θ = 0, C ≈ 2.7 Ω/T² gives −170 Ω from 0 to 8 T, while Fig. S1(p) shows the fit falling by roughly 100 Ω, so F·B is of order +50 to +100 Ω (rough reading). F values are not reported. Exclusion windows on A0, C0 and F0 remove data sets by fit outcome, and how many is not said (P-5).

**Literature.** None needed.

**Alternatives.** A |B|-linear or low-field cusp term (weak antilocalization) is physical.

**Standard practice.** Symmetrize in B, fit the even part, report all terms and exclusions.

**Strongest reading.** C is one of two comparable even terms in a three-parameter fit.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI Sec. 4; paper: Sec. 4; paper: Fig. 3a
- **Would settle it:** Report F, C, their covariance, the exclusions, and C from a fit without F.
- **Summary:** The fitted term is F0|B|, which is even in B, so it is not antisymmetric and cannot be removed on that ground.

### D-04: Spin-orbit anisotropy from C(θ)

**Claim (verbatim).** "direct measure of the anisotropic spin-orbit interaction, λz /λ⊥ ≈ 1.4, and agrees well with previous experimental results" (Sec. 4, p.15-16)

**Internal evidence.** Cz/C⊥ ≈ 7.5 is raised to the 1/6 power. This holds only if C-02 and C-03 do. The 1/6 power compresses any ratio toward 1, so agreement with 1.4-1.8 is weak evidence. An orbital effect with a longitudinal remainder gives the same C(θ). C⊥ comes from a fit with a large F term (D-03). C(θ = 0) is 2.7 here but C(φ = 0) is 6.0 in Fig. 5d, at nominally the same orientation; the two scans differ in R (1.75 and 3.5 kΩ), which is not stated.

**Literature.** The 1.6 value from ref. [40] could not be checked [C-015].

**Alternatives.** As in B-03.

**Standard practice.** Uncertainty on the ratio (P-2).

**Strongest reading.** C is anisotropic in the y-z plane by a factor of several.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02, C-03
- **Basis:** paper: Fig. 5c,d; C-015
- **Would settle it:** An independent λz/λ⊥ with uncertainties and an established C(λ) relation.
- **Summary:** The conversion assumes C ∝ λ⁶ from an unestablished derivation, and no uncertainty is given.

### D-05: V^-5/2 scaling

**Claim (verbatim).** "we obtain the scaling C (θ = 0) ∝ V −5/2 for the voltage dependence of the symmetric component" (Sec. 4, p.17)

**Internal evidence.** SI Eq. (63) gives gzz ∝ 1/k², so its Fermi-surface average scales as 1/kF² ∝ 1/n, not 1/√n; with the paper's other scalings C ∝ n^-3. Vtg runs from −4 to +1 V, so C ∝ Vtg^-5/2 is undefined; the plotted curve implies an offset of about −5.3 V (reviewer's estimate from two points) that is not stated. C is not plotted against measured density. Hall density from −2 to +1 V rises about 1.6-1.7 times (Fig. 2b) while C falls fivefold (3.5 → 0.7): n^-5/2 gives 3-4 times and n^-3 4-5 times, so these readings cannot fix the exponent. The three points off the curve are set aside (D-07).

**Literature.** The authors' earlier preprint predicts a V^-5/2 law for a different, nonreciprocal coefficient [C-010].

**Alternatives.** Other decreasing functions with a free offset.

**Standard practice.** Plot against measured density on log axes (P-12).

**Strongest reading.** C decreases with gate voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e; paper: SI Sec. 3.2; paper: SI Eq. (63)
- **Would settle it:** C against Hall density with a fitted exponent and uncertainty.
- **Summary:** The exponent rests on a wrong average of the metric, and V in the plot is a top-gate voltage that is negative over most of the range.

### D-06: Dimensional crossover in C(T)

**Claim (verbatim).** "The temperature dependence of C in Eq. (7) is characteristic of a disordered metal undergoing dimensional crossover, 2D → 3D" (Sec. 4, p.17)

**Internal evidence.** Lφ ≈ 500 nm at T < 1 K and Vbg = 30 V, with Lφ ∝ T^-1/2 (p.17), extrapolates to about 40-70 nm at 54 K and more than 55 nm at the last fitted point (about 28 K), above d = 10-20 nm. The fit is at Vbg = 18 V, where Lφ is not given and may be shorter; a crossover would need it several times shorter. The formula has about three independent parameters after redundancy, none reported, for six points. The 2D term is written as δσ = −σWL ln(T/T0), a conductivity falling with T, which is the antilocalization sign for positive σWL although it is called weak localization.

**Literature.** The 500 nm value is attributed to ref. [29] at a different back-gate voltage.

**Alternatives.** Interaction correction in 2D alone, thermal damping of oscillations.

**Standard practice.** Measure Lφ at the fitted gate voltage; report parameters (P-2).

**Strongest reading.** C falls monotonically with T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 4; paper: Fig. 5f
- **Would settle it:** Fitted parameters and Lφ(T) from low-field data at the same gate voltage.
- **Summary:** No Lφ at the fitted gate voltage shows it falling below the film thickness, and a free multi-parameter form through six points does not identify a crossover.

### D-07: Hole accumulation at low Vtg

**Claim (verbatim).** "hole accumulation at the top surface occurs compromising the direct comparison between theory and experiment." (Sec. 4, p.17)

**Internal evidence.** Fig. 2b Hall curves at −4 to −3 V are electron-like and no two-carrier analysis is given. The label is attached to the three points that miss the curve.

**Literature.** None cited for this.

**Alternatives.** The scaling law is wrong (D-05).

**Standard practice.** State exclusion criteria (P-8).

**Strongest reading.** Holes could accumulate at negative top gate.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b; paper: Fig. 5e
- **Would settle it:** Two-carrier Hall analysis at Vtg = −4 to −3 V.
- **Summary:** No measurement of holes at these gate voltages is shown.

### D-08: DFT anisotropy

**Claim (verbatim).** "the extraction of the ratio λz /λ⊥ ≈ 1.8." (Fig. 6 caption, p.21)

**Internal evidence.** The caption states poor agreement along kx from trigonal warping; no uncertainty on the ratio is given.

**Literature.** Not checked against an independent DFT value.

**Alternatives.** A different fit window changes λ⊥.

**Standard practice.** Quote fit window and uncertainty (P-2).

**Strongest reading.** λz/λ⊥ of order 1.5-2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Fig. 6d,e
- **Would settle it:** Fit with warping terms over a stated k window.
- **Summary:** The fit along kz is good, but the stated poor fit along kx leaves λ⊥, and so the ratio, uncertain.

## Group D summary

- Verdicts: 0 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
