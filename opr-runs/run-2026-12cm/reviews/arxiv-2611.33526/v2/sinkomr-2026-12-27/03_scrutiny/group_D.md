# Group D: collapse, prediction and Herschel-Bulkley

Method for numbers marked "from the figure": markers and drawn lines of Fig. 4A were read from the vector drawing; each marker series was matched to the line of the same colour. The ratio data/line needs no model. A reconstruction of Eqs. 1-4 with the "used" parameters, fitting one ϕ per line, reproduces the drawn lines to within 0.08 dex for ηf = 1 mPa s (better still for 0.5 mPa s); with 0.1 Pa s it cannot. So ηf is of the order of the aqueous phase's viscosity.

### D-01: collapse of pressure-imposed data

**Check.** Figs. 3A and S4A show the three pressure series on one line, 1.3 Δϕ^-2.3. Δϕ uses ϕ'J fitted per pressure, so this restates B-02 in another variable.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The three ramps fall on one power law once ϕ'J is taken per pressure.

### D-02: predictive, parameter-free description

**Claim (verbatim).** "The resulting constitutive relations provide a predictive, parameter-free description of emulsion rheology across Newtonian, yielding, and shear-thinning regimes." (Abstract)

**Internal evidence.** The relations contain eight fitted parameters. The main text says they predict the ϕ-imposed curves "without any free adjustable parameters" (p. 5), but SI.6 says the values were varied within their uncertainties and that this "was sufficient to obtain excellent agreement" (p. 17). The table shows β, B, D, γ and ϕJ each moved by about one standard uncertainty (β 2.30 to 2.37, B 1.29 to 0.9, D 2.99 to 2.47, γ 0.99 to 0.95, ϕJ 0.74 to 0.73), A 0.61 to 0.68, α 0.43 to 0.45. The ϕ of each predicted curve is not tabulated, and ηf is not stated. The Fig. 4 caption does say "All parameters are fixed (within uncertainties)", which the main text's "without any free adjustable parameters" and the abstract do not carry over. From the figure: above ϕ ≈ 0.76 the data/line median is 0.97 to 1.07 per curve; for the seven curves below ϕJ it is 0.63 to 0.83. How much the adjustment itself matters cannot be settled: a reconstruction with the unadjusted values depends strongly on the ϕ and ηf that have to be inferred.

**Literature.** Comparable pressure-imposed frameworks exist for soft spheres [C-003], [C-004].

**Alternatives.** Agreement aided by the parameter adjustment and by using yield stresses from the same curves in Fig. 2B.

**Standard practice.** Fix all parameters from the fit set, state ϕ for each curve, and quote residuals (P-2, P-5).

**Strongest reading.** With parameters fitted to pressure-imposed data and then adjusted within about one uncertainty, Eqs. 1-4 describe the jammed ϕ-imposed curves to about 25% and the dilute ones to within about a factor of 2.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 5, 17, Fig. 4A, parameter table
- **Would settle it:** Fig. 4A redrawn with unadjusted parameters and measured ϕ, with residuals.
- **Summary:** Parameters were adjusted within uncertainties; dilute median stresses are 63-83% of predicted.

### D-03: accuracy down to ϕ = 0.40

**Claim (verbatim).** "although these flow rules are established in the dense regime ϕ > ϕJ , they accurately reproduce the rheology down to ϕ = 0.40, deep in the dilute Newtonian regime" (p. 5)

**Internal evidence.** From the figure, data/line median and 5th percentile for the seven curves below ϕJ, lowest ϕ first: 0.63/0.49, 0.76/0.63, 0.79/0.47, 0.70/0.50, 0.83/0.70, 0.82/0.45, 0.77/0.53. The first curve above, near ϕJ, gives 0.82. The log axes spanning four to seven decades make offsets of this size hard to see. Low-stress circles also scatter by a factor of several (P-14).

**Literature.** Not needed.

**Alternatives.** Torque resolution at low stress; error in ϕ. Both would be reasons to quote an uncertainty, not to call the agreement accurate.

**Standard practice.** Residual plot (P-12).

**Strongest reading.** The lines give the Newtonian viscosity's order of magnitude and trend with ϕ; measured stresses are typically 20 to 40% lower, up to about a factor of 2.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4A
- **Would settle it:** tabulated data, ϕ and predictions.
- **Summary:** Dilute data lie systematically below the predicted lines.

### D-04: collapse of all data

**Claim (verbatim).** "When expressed in terms of the distance to this jamming point, all rheological data – spanning both Π- and ϕ-imposed measurements – collapse onto a single power-law divergence, akin to granular suspensions." (Abstract)

**Internal evidence.** For ϕ-imposed runs only τ, γ̇ and ϕ are measured. Π and Δϕ are computed from τ with the model (SI.5B: "Δϕ can be reconstructed numerically"). Both axes of Fig. 4B therefore depend on the model and on τ: y = τ/(µ(Δϕ) ηf γ̇). The collapse is a re-expression of the Fig. 4A comparison, on axes spanning about eight decades, not a second test. Systematic offsets are visible for the densest curves and follow from D-03 for dilute ones. "No detectable asymmetry" is not quantified.

**Literature.** Not needed.

**Alternatives.** Agreement in Fig. 4B could be read as a second test; its misfit is the Fig. 4A misfit in other variables.

**Standard practice.** Measure Π during ϕ-imposed runs or label the collapse as model-based (P-5, P-7).

**Strongest reading.** Pressure-imposed data collapse directly (D-01); ϕ-imposed data are compatible with the same law once Π is inferred from the model.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: SI.5B, Fig. 4B
- **Would settle it:** direct particle-pressure readings at fixed ϕ.
- **Summary:** For ϕ-imposed data the collapse variables are computed from the model being tested.

### D-05: Herschel-Bulkley law for Π

**Claim (verbatim).** "summing the yield and shear-thinning asymptotic contributions shows that the osmotic pressure Π obeys the Herschel–Bulkley (HB) law" (p. 5)

**Internal evidence.** Eq. 7 is the sum of two limits, not a solution of Eqs. 1-4. Solving Π/E exactly from Eqs. 2 and 4 (with A, α, β from the table) and comparing, Eq. 7 lies below the solution by up to about 35% near X = 10; the companion Cross form (Eq. S28) lies above by up to about 55%. No ϕ-imposed measurement of Π exists, and the pressure-imposed data cover 25 to 75 Pa.

**Literature.** An approximate HB-type branch for soft spheres is described in [C-003]. [C-004] finds that simple scaling forms can only be approximate.

**Alternatives.** The blue line may look exact on a log-log plot spanning many decades.

**Standard practice.** Show Eq. 7 against the exact solution and state the error (P-6).

**Strongest reading.** The model implies a yield pressure plus a power law asymptotically, and Eq. 7 interpolates between them to within about 35%.

**Reply weighed.** The paper says Eq. 7 comes from summing the two asymptotes (p. 5) and HB laws are empirical forms anyway. It does not state the error, and calls the collapse of Π exact (SI.7); the HB meaning of the two parameters survives, so the claim is narrowed to "approximately obeys".

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs. 2, 4, 7, SI.5C
- **Would settle it:** measured Π against γ̇ at fixed ϕ.
- **Summary:** HB form is an interpolation of model limits, not an exact or directly measured law.

### D-06: HB exponent from the scaling exponents

**Check.** From B^(1/β) J^(1/β) = A (Π/E)^α with J = ηf γ̇/Π: Π ∝ γ̇^(1/(αβ+1)) = γ̇^(1/(0.43 × 2.3 + 1)) = γ̇^0.50. This is an asymptotic property of the model.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The algebra gives the stated exponent.

### D-07: exponents reported elsewhere

**Check.** [C-003] states a shear-thinning exponent of 0.3; the exponents reported in [C-004] give 1.33/(1.33 + 2.55) = 0.34.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The cited works give exponents in or near the quoted range.

### D-08: no simple scaling for shear stress

**Check.** τ = µ(Δϕ) Π with µ = µc + DΔϕ^γ is not a pure power law (SI.7), and the Fig. 4C inset shows the poorer collapse. [C-004] reaches a similar conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the form of µ.

### D-09: closeness to elastoplastic exponents as explanation

**Claim (verbatim).** "The proximity of these exponents, despite the distinct physical regimes they correspond to, may explain why a single effective exponent – as in Eq. 1 – provides an adequate description of µ(J)" (p. 6)

**Internal evidence.** nτ = 1/(0.43 × 1.4 + 1) = 0.62 uses a freely refitted β' and applies at large γ̇; the compared values apply near yield. No test links them. SI.7 states β' ≈ β − γ = 1.4, while 2.30 − 0.99 = 1.31.

**Literature.** The elastoplastic values were not checked.

**Alternatives.** Numerical coincidence.

**Standard practice.** A stated mechanism and test.

**Strongest reading.** Two exponents from different regimes are numerically close.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, SI.7
- **Would settle it:** measurements resolving τ − τy near yield.
- **Summary:** Numerical closeness alone does not explain the exponent in Eq. 1.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
