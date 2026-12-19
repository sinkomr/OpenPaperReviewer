# Group E: Alternative explanations tested in the supplement

### E-01: Thermalization negligible

**Claim (verbatim).** "thermalization effects were evaluated and found to be negligible compared to the imposed quench rates (Supplementary Sec. S6 and Fig. S7)" (p. 5)

**Internal evidence.** Suppl. S6 models a first-order lag dTs/dt = −k(Ts − Tb) and estimates k from internal conduction, k = 2κc Aab/(Cp Lc), as about 1000 min^-1 for κc ≈ 7 W m^-1 K^-1, Aab ≈ 300 mm², Lc ≈ 1 mm; the lag matters only for k ≲ 1 min^-1. Recomputing with a molar volume of 3.7 × 10^-5 m³/mol for hexagonal ErMnO3 (cell volume from a = 6.12 Å, c = 11.4 Å, six formula units; this is my estimate, not a number in the paper) gives a volumetric heat capacity of 4.2 × 10^6 J m^-3 K^-1 and k = 2κ/(C Lc²) ≈ 3.3 s^-1, about 200 min^-1: lower than 1000 by a factor of 5, still more than two orders above 1 min^-1. Three points weaken the argument: the pellets are 10 mm in diameter (about 79 mm²), not 300 mm²; κc is taken from 0-300 K data and extrapolated to 1430-1750 K; and the lag that matters is between furnace and sample, and in the thermocouple position, neither of which is described. For a linear ramp a first-order lag shifts the sample temperature by R/k but not its rate after a time 1/k, so internal conduction cannot explain a rate-dependent exponent.

**Literature.** [41-43] for κc and Cp were not opened.

**Alternatives.** Furnace-sample coupling at 1430 K; thermal gradients inside the pellet (the 10^1 K/min case).

**Standard practice.** A thermocouple on or in the sample and a statement of where Tc is crossed (P-5).

**Strongest reading.** Lag from internal conduction is negligible by two orders of magnitude; furnace-to-sample coupling and thermocouple placement are not addressed.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Suppl. S6, pp. 16-17; Fig. S7
- **Would settle it:** the thermocouple position and a measured sample-to-furnace lag.
- **Summary:** internal-conduction lag is negligible; the furnace coupling is not treated.

### E-02: Fit of n against inverse stripe period

**Claim (verbatim).** "with a fit of a power law (Fig. S6b) yielding an exponent of 2.16 ± 0.34, confirming n ∝ ξ −2" (Suppl. S5, p. 16)

**Internal evidence.** Fig. S6b has three points (not four): x ≈ 1.0, 1.45, 1.8 µm^-1 with horizontal error bars of about ±0.5, and the y values and bars of Fig. 3e. The nominal log-log slope of the three points is 1.9. If the printed bars are 1σ, a Monte Carlo of the three points gives a slope of 0.6 (16th to 84th percentile −0.4 to 1.9), nowhere near ±0.34; the quoted uncertainty is small only if the bars are standard deviations of many profiles and the points are far better known than plotted, which is not stated. Both n and 1/period rise monotonically with R, so three monotonic points give a power law whatever the underlying relation. The length plotted is the stripe period, 0.55-1 µm, which is much smaller than the grain size, so it is not a grain-truncated length. It follows from the data that if n ∝ ξ^-2 then ξ ∝ R^-0.13 in the stripe period against the bulk 0.287, a restatement of the slope of n(R).

**Literature.** None needed.

**Alternatives.** A common dependence of both quantities on R by any mechanism.

**Standard practice.** Fit with the errors in both variables and report the covariance (P-3, P-21).

**Strongest reading.** n and the inverse stripe period increase together over three rates; the exponent is not determined to ±0.34 by the plotted points.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S6b, p. 15; Fig. S5
- **Would settle it:** the fit with the errors in both variables, and more cooling rates.
- **Summary:** three points with ±50% x-errors cannot fix the exponent to ±0.34.

### E-03: Reduction of µ attributed primarily to finite size

**Claim (verbatim).** "we can conclude that the observed reduction in µ primarily arises from finite-size scaling, while strain effects resulting in a dimensionality reduction may play a secondary role" (Suppl. S5, p. 16)

**Internal evidence.** Suppl. S5 proposes that for a strain-induced second length ξ2 truncated at L, n ∝ (ξ1 L)^-1, so that d falls from 2 to 1 and µ from 0.573 to 0.287 (ν d/(1 + zν) with d = 1). That prediction, 0.29, lies within the measured 0.24 ± 0.18 (three points) or 0.13 ± 0.09 (four) as well as the EFS prediction does. The paper's discriminating test is E-02, which does not fix the exponent. The conclusion also needs the data to be in the saturating regime, whereas the stripe period (0.55-1 µm) and the vortex spacing (3-5 µm) are both well below ⟨L⟩ = 14.9 µm.

**Literature.** [25] attributes the pattern in these polycrystals to strain-driven vortex/anti-vortex unfolding and annihilation, including at grain boundaries [C-003]; [31] reports annihilation at slow cooling [C-002]. Neither is excluded here.

**Alternatives.** Dimensional reduction (above), strain-driven annihilation, rate-dependent stoichiometry (A-02), sample variation.

**Standard practice.** An alternative that predicts the same exponent is tested by a measurement that separates them (P-8, P-26), such as varying ⟨L⟩.

**Strongest reading.** Both finite-size truncation and strain-induced dimensional reduction predict a weak exponent of 0.25-0.29 that the data cannot separate; which dominates is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Suppl. S5, pp. 15-16; Fig. S6; C-002; C-003
- **Would settle it:** the vortex density versus cooling rate for polycrystals with different mean grain sizes, where the two explanations predict different shifts.
- **Summary:** dimensional reduction gives 0.29, equally consistent with the data.

## Group E summary

- Verdicts: 0 Supported, 1 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-03
- Registry changes made in this phase: none
