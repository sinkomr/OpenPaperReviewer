# Group C: Thermal parameters

### C-01: Intrinsic relaxation time 19.5 ns

**Claim (verbatim).** "time-resolved two-pulse thermometry gives an intrinsic relaxation time of 19.5 ns." (Abstract; p. 12)

**Internal evidence.** Fig. 4(b): at 110 mK Ib50 moves by about 0.025 µA between 12 and 100 ns, several times the point scatter of about 0.003 µA, and the fit gives 19.5 ± 5.9 ns. The rise at 12 ns is about 150 mK on a 110 mK base (C-02). Calculation (assumption: signal proportional to Te² − T0², Eq. (1) cooling, start 260 mK): a true linear τ of 19.5 ns would be fitted as about 13–14 ns, so the small-signal τ could be larger than 19.5 ns by up to about 1.5 times (about 1.1 times if the signal were linear in Te). The weak measured τ(T) (Fig. 4(c)) suggests the nonlinearity may be milder than Eq. (1) implies. Also, at large Δt Ib50 levels at 2.49 µA, whereas Figs. 2 and 3 put a single 26.8 meV pulse near 2.55 µA; two independent pulses account for only part of this, and the paper does not discuss it.

**Literature.** Two-probe thermometry with Josephson junctions is established [C-021].

**Alternatives.** Residual heating of substrate or resonator, or slow recovery of the bias line, could add to the decay. Temperature dependence at 280 and 460 mK argues for a thermal origin but does not fix its value.

**Standard practice.** P-6, P-18: fit range sensitivity should be shown.

**Strongest reading.** Heat left by a pulse decays on a timescale of order 20 ns at 110 mK.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b), p. 12
- **Would settle it:** A two-pulse run at much smaller pulse energy, or a fit of the full nonlinear Eq. (1) to Ib50(Δt).
- **Summary:** The data give an effective decay time of about 20 ns (±30%); the fit window is not in the linear regime, so it is not shown to be the intrinsic small-signal τ.

### C-02: Linearisation justifies the fit range

**Claim (verbatim).** "We restrict the fit to Δt ≥ 12 ns, where the simulated temperature rise is about 150 mK, comparable to T0 = 110 mK, so that the electron–phonon cooling dynamics can be approximately linearized" (p. 12)

**Internal evidence.** With Ce ∝ T (p. 7) and Gth = 3ΣATe², the relaxation rate Gth/Ce scales as Te: at 260 mK it is 260/110 = 2.4 times its 110 mK value (about 1.8 times as an average rate in Te²). A rise larger than T0 itself is not a small signal. A simulated fit over the paper's window returns about 13–14 ns for a small-signal τ of 19.5 ns (assumption: signal ∝ Te² − T0², the residual heat).

**Literature.** Not applicable.

**Alternatives.** If the observable weights late delays, the bias is smaller than estimated; the paper shows no test.

**Standard practice.** P-18.

**Strongest reading.** The dynamics become nearly linear at later delays, and the bias is comparable to the stated ±30% interval. The measured τ falls only from 19.5 to 13.8 ns between 110 and 280 mK (Fig. 4(c)), which may indicate milder nonlinearity.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 12, Eq. (1)
- **Would settle it:** Show the fitted τth against the lower cut in Δt, or fit the nonlinear equation.
- **Summary:** A 150 mK rise on a 110 mK base is not a small signal: under Eq. (1) the relaxation rate there is about 2.4 times its base value.

### C-03: Cubic cooling law and Σ = 1.03

**Claim (verbatim).** "Independent bolometric measurements show that a cubic temperature dependence provides a significantly better description of the cooling power than a quartic dependence with Σ = 1.03 (±0.02) W m-2 K-3" (p. 8)

**Internal evidence.** Fig. 4(c) shows numerical derivatives of P against 3ΣATe². The trend is close to Te², but the points lie above the curve by about 20% at 440 mK, outside their bars. ±0.02 is a fit error; area and power calibration are not included.

**Literature.** A cubic law in graphene junctions is reported by others [C-003] [C-004] [C-005], with Σ from about 2 to about 10 W m⁻² K⁻³ in [14] and [38].

**Alternatives.** Resonant or contact-interface cooling gives other temperature laws [C-006].

**Standard practice.** P-2, P-16.

**Strongest reading.** The derivative data are roughly quadratic in Te over 120–480 mK.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 8, Fig. 4(c)
- **Would settle it:** SI Fig. S3 with P(Te) data, both fits and residuals.
- **Summary:** The bolometric data and the cubic-versus-quartic comparison are in SI Fig. S3, which was not supplied.

### C-04: τth falls with temperature

**Check.** Fig. 4(c): 19.5, 14.2, 13.8, 12 and 9.4 ns. The trend is monotonic and the end values differ by more than their bars. The fall (2.1×) is weaker than the 4.2× that Ce ∝ T with Gth ∝ T² would give.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c)
- **Summary:** τ falls from 19.5 to 9.4 ns between 110 and 460 mK, though the individual error bars overlap.

### C-05: Ce linear in temperature

**Claim (verbatim).** "Ce increases linearly with Te, following the theoretically expected form for graphene" (p. 13)

**Internal evidence.** Refit of values read from Fig. 4(d), whose bars are 95% intervals (σ = bar/1.96): a line through the origin gives χ² ≈ 24 for 4 degrees of freedom; a free power law gives p = 1.55 ± 0.12 (1σ), χ² ≈ 1.4. Three of five points miss the line by more than their bars. Ce at each point uses the fitted 3ΣATe², so it assumes the cubic law.

**Literature.** Linear Ce is the degenerate Dirac-gas expectation [C-014].

**Alternatives.** A temperature-dependent bias in τth (C-02) would distort the trend.

**Standard practice.** P-15.

**Strongest reading.** Ce rises with Te; a T-dependent bias in τth could hide a linear law.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Smaller error bars on τth, and Ce computed with the locally differentiated Gth.
- **Summary:** Ce rises with Te, but a proportional law fits poorly against the paper's own 95% bars (χ² ≈ 24, 4 d.o.f.); the points give an exponent near 1.5.

### C-06: Ce 12.4 times the estimate

**Claim (verbatim).** "Pulse-width-dependent calorimetry and bolometric thermometry show that the electronic heat capacity is 12.4 times and the electron–phonon coupling is approximately 50 times larger than ideal estimates." (Abstract (heat-capacity half); p. 13)

**Internal evidence.** I reproduced Ce = Gthτth from Fig. 4(c) with A ≈ 2.1 µm² inferred from the Gth curve (112, 243, 513, 779, 944 kB). α scales as 1/(A n^1/2); neither A nor n is stated, so α cannot be checked from the paper (my inference: n ≈ 1.3×10¹² cm⁻² if α = 12.4). Point by point, α ≈ 8.7 (110 mK), 10.9, 15.6, 17.9, 17.5 (460 mK). The pulse-width fit gives 8.9.

**Literature.** At 15–100 K, Aamir et al. report graphene Ce matching theory [C-020], a different regime.

**Alternatives.** Heat capacity of contact-doped regions or graphene under the metal (raised by the paper), a larger active area than assumed, absorbed power counted wrongly (cancels only partly, since theory Ce does not scale with power), and fit bias in τth.

**Standard practice.** A tier-3 departure needs a density dependence or a second independent method (P-8). Fig. 3(c) is a second route but uses the same Σ.

**Strongest reading.** The effective heat capacity of this device's thermal system is several to ten or more times the free-electron estimate for the graphene channel.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(d), p. 13
- **Would settle it:** Stated A, n and vF with uncertainties, gate-voltage dependence of Ce (∝ n^1/2 expected), and a linear-regime τth.
- **Summary:** Ce appears roughly an order of magnitude above the free-Dirac value; 12.4 ± 1.8 omits area, density, calibration and fit-window errors, and the points span about 9–18.

### C-07: Pulse-width fit corroborates the enhancement

**Claim (verbatim).** "This enhancement is corroborated by the Ep–tp fitting in Fig. 3(c), which independently yields α = 8.9 and Σ=1.03 W m−2 K−3" (p. 13)

**Internal evidence.** Σ = 1.03 is identical to the bolometric value to three digits, and p. 10 says the simulation is run 'with' it. α = 8.9 carries no uncertainty and differs from 12.4 by 28%.

**Literature.** Not applicable.

**Alternatives.** α and Σ could be correlated in the Ep–tp fit (intercept and slope), which the paper does not report.

**Standard practice.** P-11.

**Strongest reading.** A second analysis also finds Ce several times to ten times the estimate.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: pp. 10, 13
- **Would settle it:** A joint fit with α and Σ both free and their uncertainties.
- **Summary:** The pulse-width data give α = 8.9 against 12.4 and use the same Σ, so they are a partial, not independent, check.

### C-08: Which measurement gave 12.4

**Claim (verbatim).** "Pulse-width-dependent calorimetry and bolometric thermometry show that the electronic heat capacity is 12.4 times" (Abstract)

**Internal evidence.** p. 13: α = 12.4 from Ce = Gthτth; the Ep–tp fit yields α = 8.9.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-9.

**Strongest reading.** Two-pulse and bolometric thermometry give 12.4.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Abstract, pp. 10, 13
- **Would settle it:** Rewrite the abstract sentence.
- **Summary:** The 12.4 comes from two-pulse τth times bolometric Gth; the pulse-width data gave 8.9.

### C-09: Σ is 50 times the Viljas–Heikkilä value

**Claim (verbatim).** "we extract an electron–phonon coupling constant Σ = 1.03 (±0.02) W m-2 K-3, roughly 50 times the theoretically predicted value20 of 0.021 W m-2 K-3." (pp. 12–13)

**Internal evidence.** Eq. (1) and Σ = 1.03 W m⁻² K⁻³ are a cubic law. Ratio of the two cooling powers, 1.03(T³−T0³)/[0.021(T⁴−T0⁴)]: about 230 at 190 mK, 110 at 460 mK. Ratio of conductances 3×1.03T²/(4×0.021T³) = 36.8 K/T: about 330 at 110 mK and 80 at 460 mK. The ratio is 50 only near 1 K.

**Literature.** Viljas and Heikkilä give δ = 4 for low-temperature acoustic phonons in monolayer graphene [C-001]; Fong and Schwab state the same clean-limit T⁴ law [C-002]. My estimate of that T⁴ coefficient at n ≈ 1.3×10¹² cm⁻², D = 10–18 eV, is 0.016–0.053 W m⁻² K⁻⁴, which brackets 0.021. Disorder-assisted cooling gives T³ [C-007] [C-008]; [14] quotes 0.0086 W m⁻² K⁻³ for that estimate in its device [C-003].

**Alternatives.** 0.021 might come from a disorder-assisted T³ estimate not described in the main text; the ratio would then be dimensionally sound but [20] the wrong source, and not an "ideal" (clean) estimate as the abstract says.

**Standard practice.** P-16.

**Strongest reading.** The measured cooling exceeds the clean-limit estimate by about two orders of magnitude over 0.1–0.5 K.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: pp. 8, 12–13; C-001
- **Would settle it:** Compare cooling power at stated temperatures, or compare with a disorder-assisted T³ estimate using the measured mean free path.
- **Summary:** The 0.021 is the coefficient of a T⁴ law (W m⁻² K⁻⁴); it cannot be divided into a T³ coefficient, and the true power ratio is temperature dependent.

### C-10: Coupling far above ideal (abstract)

**Claim (verbatim).** "the electron–phonon coupling is approximately 50 times larger than ideal estimates." (Abstract)

**Internal evidence.** See C-09. The direction of the claim holds.

**Literature.** [C-001] for the T⁴ law.

**Alternatives.** A wrong area or power scale would change the size but not by two orders of magnitude.

**Standard practice.** P-16.

**Strongest reading.** Electron cooling is much stronger than the clean-graphene estimate, by about 10² at the operating temperatures.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 13; C-001
- **Would settle it:** State the excess as a cooling-power ratio at a given temperature.
- **Summary:** Cooling does far exceed the ideal estimate, but the factor of 50 is not a valid ratio; over the measured range it is a conductance ratio of roughly 330 to 80 from 110 to 460 mK.

## Group C summary

- Verdicts: 1 Supported, 5 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-03, C-06
- Registry changes made in this phase: none
