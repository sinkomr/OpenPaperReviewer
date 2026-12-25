# Scrutiny, group C: Critical behaviour and modelling

### C-01: 2D model with two BKT transitions

**Internal evidence.** No 2D simulation is shown in the review.

**Literature.** The cited source [37] is C-001. It says the nature of the two low-temperature transitions in its 2D model 'may only be elucidated through comprehensive finite-size scaling analysis, which deserves a separate study'. The BKT route is a result for the short-range J1-J2 model, as C-003 states it and as a 2023 Monte Carlo study of that model reports [C-013]; C-003 also contrasts its histograms with the J1-J2 model where this review says '2D model'.

**Alternatives.** The review may have carried the J1-J2 result over to the HoAgGe model, which has J1 to J4 and dipolar terms.

**Standard practice.** A statement about a specific model needs the calculation for that model.

**Strongest reading.** The J1-J2 model orders through two BKT transitions; this is not shown for the HoAgGe 2D model by the cited work.

**Severity.** Minor: the conclusions (3D XY, Secs. 2.3 and 4) rest on the quasi-2D simulation of Fig. 5, not on the 2D result, and stand after the attribution is corrected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-001; C-003; C-013; paper: Sec. 2.3
- **Would settle it:** A finite-size scaling analysis of the 2D HoAgGe model, or the correct reference.
- **Summary:** The cited study says the nature of the transitions in its 2D model was left for separate study.

### C-02: Size of the interlayer coupling

**Internal evidence.** The argument uses only that the interlayer distance lies between the first and second intralayer distances.

**Literature.** No source is given for the estimate.

**Alternatives.** RKKY exchange oscillates in sign and depends on the Fermi surface, so |Jc| need not be ordered by distance.

**Standard practice.** A density-functional or fitted value with uncertainty.

**Strongest reading.** Jc may be comparable to the intralayer couplings.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3
- **Would settle it:** A fit or first-principles value of Jc.
- **Summary:** A distance ordering does not fix the size of an oscillatory RKKY coupling.

### C-03: Simulation agrees with experiment

**Internal evidence.** Simulated peaks sit near 18 K and 6.5 K (Fig. 5e); experiment has T2 = 11.6 K and T1 about 7 K. Ratio for T2: 17.8/11.6 = 1.53. Simulated entropy near the peak is about 0.48 kB per spin against 1.248R measured at T2, a ratio of 2.6. The simulated peak is about 0.6 (kB per spin, 5 J/mol/K) against about 13 J/mol/K measured. Fig. 5e labels C in J/mol/K, but its values integrate to S = ln 2 = 0.69 only if C is in kB per spin.

**Literature.** C-003, the source of the simulation, says the two features 'qualitatively agree' with experiment and gives T2 = 17.8 K.

**Alternatives.** An Ising model cannot carry the entropy of the low CEF levels, which Sec. 4 acknowledges.

**Standard practice.** Comparison on common axes, with units (P-4).

**Strongest reading.** The model reproduces a sharp size-dependent upper anomaly and a broad size-independent lower one, in the right order.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 3c, 5e; C-003
- **Would settle it:** Overlay simulated and measured C and S in the same units.
- **Summary:** Agreement is qualitative: T2 differs by a factor 1.5 and the entropy by more than a factor 2.

### C-04: T2 is in the 3D XY class

**Internal evidence.** No collapse plot is in the review. The collapse uses fixed exponents alpha = -0.02 and nu = 0.67, so it tests consistency, not the values. Hyperscaling gives alpha = 2 - 3 nu = -0.01; current estimates are alpha = -0.0151(3), nu = 0.6717(1) [C-010]. Experimental support is one exponent (C-05).

**Literature.** C-003 reports a 'reasonable data collapse close to T2' for its model, and says critical exponents are difficult to obtain from fits below T2. C-001 had read beta = 0.321(3) as 3D Ising.

**Alternatives.** 3D Ising or a crossover would also give size-dependent peaks; no alternative exponent set is shown to fail.

**Standard practice.** Show the collapse, fit exponents freely, and compare rival classes (P-7, P-8).

**Strongest reading.** A single transition in a quasi-2D model that is consistent with 3D XY, and an experimental exponent compatible with it in a narrow window.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 2.3; C-001; C-003; C-010
- **Would settle it:** Free-exponent finite-size scaling, plus an order-parameter fit reported against window and Tc.
- **Summary:** A model result consistent with 3D XY; the collapse is not shown and the measured exponent depends on the fit window.

### C-05: Measured exponent beta

**Internal evidence.** Fig. 6a shows the fit over about 10.5 to 11.6 K. The window, Tc and point count are not stated in the review.

**Literature.** C-003: data between 9 and 11.6 K give beta = 0.321(3); C-001 reported 0.321(3) as 3D Ising. Calculation: (0.342 - 0.321)/sqrt(0.005^2 + 0.003^2) = 3.6 standard errors between the two; 0.321(3) is (0.3486 - 0.321)/0.003 = 9 standard errors below 3D XY.

**Alternatives.** Window choice, Tc value, and corrections to scaling. C-003 suggests the dangerously irrelevant anisotropy.

**Standard practice.** Report the exponent against fit window (P-7, C-PROCESSING 3).

**Strongest reading.** Near T2 the data are compatible with 3D XY; the exponent is not robust to the window and does not by itself select the class.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 6a; C-001; C-003
- **Would settle it:** Higher-resolution order-parameter data closer to T2 with a stated window scan.
- **Summary:** The wider window gives 0.321(3), which the review omits.

### C-06: T1 is a crossover

**Check.** Fig. 5e shows no size dependence of the low anomaly for L = 6 to 30, and the measured Cmag has no sharp peak at T1 (Fig. 3c). C-003 gives the symmetry argument. This rests on the model.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; C-003
- **Summary:** The lower specific-heat feature does not grow with system size in the model.

## Group C summary

- Verdicts: 1 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
