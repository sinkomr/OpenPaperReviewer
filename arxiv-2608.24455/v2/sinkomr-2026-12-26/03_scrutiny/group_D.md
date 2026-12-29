# Group D: Modelling and interpretation of optimum voltage

### D-01: Ideal BCS estimate fails

**Check.** 2(Δ − 0.66 k_B T)/e with Δ = 1.24 meV gives 2.41 mV at 0.6 K and 2.09 mV at 3.44 K; the data are 0.98–1.40 mV. The formula is the standard one [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3; C-001
- **Summary:** Recomputed; the factor of about two is far outside the scatter.

### D-02: No calculated cooling below about 2.5 K

**Check.** I re-evaluated Eqs. (2), (S3), (S4) with the Table S1 parameters, series-current voltage division and T_N = T_S = T_bath. Net cooling power first becomes positive between 2.4 and 2.5 K (−0.002 nW at 2.4 K, +0.016 nW at 2.5 K, 0.73 nW at 3.44 K).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Eq. S4
- **Summary:** Independently reproduced.

### D-03: Calculation reproduces the voltage scale

**Claim (verbatim).** "Calculations using tunnel junction parameters independently extracted from current–voltage characteristics reproduce the measured voltage scale for optimum cooling." (Abstract)

**Internal evidence.** I re-evaluated Eqs. (2), (S3), (S4) with Table S1, series-current voltage division and T_N = T_S = T_bath. The calculated optimum is 0.92 mV at 2.5 K, 1.33 mV at 3.0 K and 1.37 mV at 3.44 K, in line with the plotted curve. Data over 2.5–3.44 K average 1.23 ± 0.07 mV (10 points), so above about 2.7 K the two agree to roughly 0.15 mV. At the other 19 bath temperatures there is no calculated optimum. Lowering both γ by a common factor gives about 1.8 mV (factor 0.5, 2.5 K) and 2.1 mV (0.2, 1.5 K). Lowering only one junction's γ behaves differently: with the other kept at its fitted value, γ about 0.006–0.013 gives net cooling at 1.5 K with an optimum of 1.06–1.27 mV. The voltage match therefore does not single out the fitted values. The lowered values contradict the IV fits, and their cooling power was not compared with any heat load.

**Literature.** Subgap states are known to cause net heating and to limit SINIS cooling [C-001].

**Alternatives.** Unequal junctions, overheated leads, quasiparticle backflow or a non-Dynes density of states could all affect the optimum. None is tested.

**Standard practice.** Agreement in one derived voltage is a weak test when the same parameters get the sign of the cooling wrong (P-18, P-9).

**Strongest reading.** With the IV-fitted parameters, the calculated optimum is near the measured 1.2–1.3 mV where it exists (above about 2.7 K). At lower temperature, including the 1.5 K fit temperature, those parameters give no cooling. The abstract states neither limit; p. 6 and the summary do.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3, Table S1; C-001
- **Would settle it:** One parameter set (or an extended model with stated non-equilibrium or overheating terms) that reproduces T_N(V), including sign and size of cooling, at several temperatures.
- **Summary:** The match holds only where the fitted model cools (about 2.5 K and above) and does not by itself validate the fitted parameters.

### D-04: Weak temperature dependence reproduced

**Check.** The calculated curve rises from 0.97 to 1.33 mV between 2.5 and 3.4 K (+37 %), while the data there are flat (linear slope −0.06 mV/K, scatter 0.07 mV). The weak dependence is matched above about 2.8 K only; the steep part near onset is not in the data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Would settle it:** Plot residuals against temperature.
- **Summary:** Matches above about 2.8 K, not near the onset.

### D-05: Low V_Opt attributed to subgap broadening

**Claim (verbatim).** "The low VOpt therefore does not imply an anomalously small superconducting energy gap. Instead, it is consistent with the strong subgap broadening evident in the individual-junction IV characteristics." (pp. 7)

**Internal evidence.** The IVs give Δ = 1.15–1.24 meV and large subgap current (γ = 0.075 and 0.16), so the first sentence holds. With these values the model has a low optimum only above about 2.5 K; at 1.26 mV and 1.5 K it gives about 0.9 nW of net heating while about 0.12 K of cooling is measured. Lowering only one junction's γ behaves differently: with the other kept at its fitted value, γ about 0.006–0.013 gives net cooling at 1.5 K with an optimum of 1.06–1.27 mV. So unequal subgap broadening is a plausible route to a low optimum, though not with the fitted pair at that temperature.

**Literature.** Dynes-like subgap states produce dissipative heating that dominates at low temperature [C-001].

**Alternatives.** Overheated electrodes, a proximity-modified gap or junction inhomogeneity are not tested (P-16, P-17).

**Standard practice.** An explanation of V_Opt should agree with the cooling at the same bias (P-18).

**Strongest reading.** The gap is not anomalously small, and the low V_Opt is numerically consistent with the fitted broadening above about 2.7 K. The paper states next to this sentence that the agreement is incomplete and that the fitted set gives no cooling below 2.5 K (p. 6, Fig. 3 caption), and it words the link as consistency only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2a, 3, Table S1, p. 6
- **Would settle it:** As for D-03.
- **Summary:** The gap statement holds; the fitted broadening matches the voltage only where the model cools, a limit the paper states.

### D-06: Agreement shows the parameters capture the voltage scale

**Claim (verbatim).** "Agreement in VOpt therefore shows that the density-of-states parameters capture the voltage scale of the tunneling process" (p. 6)

**Internal evidence.** The sentence goes on to say that no complete description of the cooling power is established. The inference that the density-of-states parameters capture the voltage scale rests on the Fig. 3 match, which exists for 10 of 29 temperatures. It is weakly diagnostic: lowering both γ together moves the calculated optimum to about 2 mV, but lowering only one of them, to about 0.006–0.013, leaves it at 1.06–1.27 mV (1.5 K).

**Literature.** None beyond D-03.

**Alternatives.** Parameter sets far from the fitted one give a similar voltage, and these also cool where the fitted set heats.

**Standard practice.** A parameter test should use an observable the fit did not use and that the model gets right in sign (P-18).

**Strongest reading.** The calculated optimum is numerically close to the data above 2.7 K. It does not show that the fitted parameters set the measured voltage.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3, p. 6, Table S1
- **Would settle it:** As for D-03.
- **Summary:** Closeness in V_Opt does not test the fitted values: the fitted set has the cooling sign wrong, and very different sets give similar voltages.

### D-07: Temperature dependence of fit parameters as origin

**Check.** I re-evaluated Eqs. (2), (S3), (S4) with the Table S1 parameters, series-current voltage division and T_N = T_S = T_bath. The parameters were fitted at 1.5 K, and at 1.5 K the model already predicts net heating at every bias (about 0.9 nW at 1.26 mV) while 0.12 K of cooling is measured. Temperature dependence of the parameters therefore cannot explain the failure at 1.5 K; it could only add to it at other temperatures. The paper words this as one possibility.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. S3, S4, Fig. 2a
- **Would settle it:** Say that the model fails at 1.5 K, where no extrapolation is involved.
- **Summary:** Cannot account for the discrepancy at the fit temperature itself.

### D-08: Non-equilibrium as alternative

**Check.** A hedged alternative; non-equilibrium quasiparticles in the superconductor are a recognised limit on SINIS cooling [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** A reasonable, clearly hedged possibility.

### D-09: Large γ as effective description

**Check.** Julin and Maasilta found excess subgap current in Al–AlOx–Nb junctions that Dynes broadening, overheating, pair breaking and higher-order processes did not explain [C-006]. That supports reading γ as effective, as the paper words it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** C-006
- **Summary:** The cited observation supports the cautious reading.

## Group D summary

- Verdicts: 4 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-03
- Registry changes made in this phase: none
