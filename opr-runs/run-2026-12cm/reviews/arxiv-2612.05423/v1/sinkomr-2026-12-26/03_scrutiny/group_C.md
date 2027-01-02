# Group C: Model, fitting and validation

### C-01: Which parameters set the peak

**Claim (verbatim).** "the potential peak at the illuminated position — is almost exclusively dependent on the values of the recombination factor C and the hole mobility µh" (p. 8)

**Internal evidence.** No sensitivity plot is in the main text. With D = µh kT/q = 2.0×10^-12 cm^2/s and lifetime 1/(Cn) = 3.4×10^-4 s at n = 2×10^20 cm^-3, the hole diffusion length is sqrt(Dτ) = 0.26 nm (3.7 nm at n = 10^18, 120 nm at 10^15). Drift in about 10^4 V/cm gives µEτ < 0.01 nm at the peak. Within the peak, holes recombine where generated.

**Literature.** None cited for this statement.

**Alternatives.** If the SI model has other recombination or a different C, the lengths differ; wings at low density retain some µh sensitivity.

**Standard practice.** A sensitivity or covariance analysis in the main text is expected for a two-parameter fit (P-17).

**Strongest reading.** The simulated profile depends on C; its dependence on µh near the fitted value is not shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** Low
- **Basis:** paper: p. 8
- **Would settle it:** Simulated profiles with µh multiplied by 0.01 and 100 at fixed C.
- **Summary:** The sensitivity study is in the SI, and a transport-length estimate suggests the peak core should barely depend on the fitted hole mobility.

### C-02: Fitted µh and C

**Claim (verbatim).** "This procedure ultimately yields values of µh = 7.69 · 10−11 cm2 V−1 s−1 and C = 1.45 · 10−17 cm3 s−1" (p. 8)

**Internal evidence.** Fig. 2a: simulated peak 1.07 V against 0.92 V measured; width at 0.57 V 1.1 µm against 1.7 µm. By the paper's own description (p. 8), smaller µh narrows the peak and smaller C raises it, so a larger µh and C would be expected to reduce both residuals; why the optimum is here is not shown. In steady state dominated by local recombination n = sqrt(G/C), so C is tied to the absorbed flux G, which is a fixed input whose value and error are only in the SI. Vbi (assumed) also shifts them (p. 9). Three digits are quoted with no uncertainty.

**Literature.** Lifetimes of about 1 ns were reported for CdS nanowires by the cited work [C-002]; here C implies about 0.3 ms at the spot.

**Alternatives.** Missing electrostatic environment (P-16), trap recombination, or an error in G could each move C and µh by orders of magnitude.

**Standard practice.** Uncertainties, correlation and residuals are needed (P-3, P-17).

**Strongest reading.** Within this model and objective, a small C and µh give a profile of roughly the right size.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, pp. 8-9; C-002
- **Would settle it:** Covariance of µh, C and G, and residuals of the fit.
- **Summary:** The values come with no uncertainty from a fit that visibly misses peak width and height, and depend on unstated photon flux.

### C-03: Profile agreement

**Claim (verbatim).** "The dashed line in Figure 2a represents the corresponding surface-potential profiles, revealing good agreement with the experimental data." (p. 8; Fig. 2a)

**Internal evidence.** From Fig. 2a (±0.05 µm, ±0.03 V): width at 0.57 V is 1.1 µm simulated, 1.7 µm measured; peak 1.07 against 0.92 V; the measured flat top is not reproduced. The data are the ones being fitted, so agreement is not a test.

**Literature.** None needed.

**Alternatives.** Probe averaging could broaden and lower the measured peak (P-15); it is documented for lift-mode amplitude-modulated KPFM [C-013] and should be weaker for the heterodyne mode used here. Either way no instrument response is applied or discussed.

**Standard practice.** Residuals and an instrument response would be shown.

**Strongest reading.** Qualitative agreement: a central peak on a flat baseline with edge upturns.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; C-013
- **Would settle it:** Residual plot and a fit including the KPFM transfer function.
- **Summary:** Baseline and overall shape agree, but the simulated peak is about 35% narrower and 0.15 V taller than measured.

### C-04: Ohmic contact needed for I-V

**Check.** Only the flat-band fit is shown. The profile fit uses Vbi = 0.25 V (p. 8); the reconciliation is in the SI.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** SI Fig. S5 with the contact models compared on both data sets.
- **Summary:** The exclusivity rests on SI simulations, and it sits against the built-in potential used for the profile fit.

### C-05: Interface states resolve the contradiction

**Check.** Interface states are textbook physics (ref. 26, not opened [C-012]), but no density or energy is given in the main text.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9; C-012
- **Would settle it:** The interface-state parameters and one model fitting both data sets.
- **Summary:** The resolution is an assumption whose implementation is only in the SI.

### C-06: Fitted µe and Nd,eff

**Claim (verbatim).** "The optimization procedure yields values of µe = 22.8 cm2 V−1 s−1 and Nd,eff = 9.66 · 1012 cm−3 ." (p. 9)

**Internal evidence.** Dark ohmic estimate with ideal contacts: I = q Nd µe (V/L) πr² = 1.6×10^-19 C × 9.66×10^12 cm^-3 × 22.8 cm^2/Vs × 3.3×10^3 V/cm × 9.1×10^-12 cm^2 = 1.1 pA, against < 0.2 pA measured (p. 6). The same product sets the -2 V illuminated current (dark source-side segment, about 3 pA). So the fitted set cannot describe both unless illumination changes Nd or the contacts block in the dark. No uncertainty is given; only one I-V is fitted.

**Literature.** Not checked against literature.

**Alternatives.** Photo-induced trap filling (photodoping) could raise Nd under light; then Nd,eff is not a dark device property. Gating by the ITO layer could suppress current at one polarity but would add electrons at the other.

**Standard practice.** The dark state should be simulated and compared (P-18).

**Strongest reading.** An effective µe·Nd product for the illuminated device.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 9; Fig. 3
- **Would settle it:** Simulated dark I-V with these parameters.
- **Summary:** These values reproduce the illuminated I-V but imply about 1 pA dark current at 2 V, five times the stated 0.2 pA limit.

### C-07: I-V agreement

**Check.** At +0.5 V: measured about 2.7 pA, simulated 1.6 pA; at +1 V about 5 and 4 pA; negative branch agrees. The data were used for the fit.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; Fig. 3
- **Would settle it:** A residual plot.
- **Summary:** Endpoints agree, but at small positive bias the simulation is about 40% below the data.

### C-08: Repeat fit changes little

**Check.** Initial values and runs are in the SI (Table S2).

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 9
- **Would settle it:** The iteration log or model files.
- **Summary:** A computational result reported without output or code; it shows weak coupling between the two steps only.

### C-09: Uniqueness from moving away from start

**Claim (verbatim).** "This is verified by the fact that three of the four parameters obtained through iteration strongly differ from their initial values." (p. 9)

**Internal evidence.** The paper also reports that Nd,eff is not unique from the I-V alone (p. 10), excluding the alternative by the profile. No result from different starting points is given in the main text.

**Literature.** None.

**Alternatives.** A single local optimum or a flat valley in parameter space would equally move far from the start.

**Standard practice.** Multiple dispersed starts, profile likelihoods or a covariance matrix (P-17).

**Strongest reading.** The optimizer moved away from its initial guess.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9
- **Would settle it:** Fits from widely separated initial values converging to one solution, with a parameter correlation matrix.
- **Summary:** A fit ending far from its starting point says nothing about whether other minima or degenerate solutions exist.

### C-10: Alternative doping excluded

**Check.** It is a negative statement about simulations not presented.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** The best high-Nd fit overlaid on Fig. 2a.
- **Summary:** No simulation of the rejected high-doping alternative is shown.

### C-11: Vbi affects µh and C only

**Check.** Depends on SI Table S3.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10
- **Would settle it:** SI Table S3.
- **Summary:** The table that quantifies the impact was not supplied.

### C-12: Dark 2 V simulation

**Claim (verbatim).** "The dashed black line in Figure 2b gives the simulation results for +2 V bias without illumination, revealing good congruence to the measurement." (p. 10; Fig. 2b)

**Internal evidence.** At x = 4 µm measured 0.82 V, simulated 0.55 V (about 0.3 V apart near 4.2 µm); the simulated profile is clearly convex where the data are nearly linear.

**Literature.** None.

**Alternatives.** Omitted back-electrode electrostatics (P-16) is one possible cause of the shape error.

**Standard practice.** Residuals should be reported.

**Strongest reading.** The simulation gives the right end potentials and a monotonic drop.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; Fig. 2b
- **Would settle it:** Residuals, and the model run with and without the ITO layer.
- **Summary:** End values match, but the simulation departs by up to about 0.3 V, about a seventh of the applied voltage, over the drain half.

### C-13: Illuminated 2 V simulation

**Claim (verbatim).** "Again, an excellent agreement with the measurements can be seen." (p. 10; Fig. 2b (red))

**Internal evidence.** At x = 2 µm measured 0.81 V, simulated 0.60 V (up to 0.23 V apart near 1.8 µm). The text says a diminished voltage "has been taken into account" without giving it, so one parameter was set for this curve. Peak position and height near the drain do agree.

**Literature.** None.

**Alternatives.** The reduced voltage absorbs contact drops; it is not predicted by the model.

**Standard practice.** An independent test fixes all inputs beforehand (P-18).

**Strongest reading.** Near-drain peak is reproduced.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 10; Fig. 2b (red)
- **Would settle it:** Stating the voltage used, how it was obtained, and whether Fig. 3 used it too.
- **Summary:** The peak matches, but mid-wire the curves differ by up to about 0.23 V, and the applied voltage was lowered by an unstated amount.

## Group C summary

- Verdicts: 0 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 6 Cannot Evaluate
- Claims that other groups depend on: C-02, C-06, C-09, C-12, C-13
- Registry changes made in this phase: none
