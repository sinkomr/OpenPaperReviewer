# Phase 3: Group C, Critical analysis, MnBi2Te4 and method

### C-01: Mean-field Arrott slopes

**Claim (verbatim).** "the isotherms for MnBi2 Te4 and MnBi4 Te7 exhibit positive slopes at high fields, suggesting a second-order magnetic transition." (Sec. 3.2)

**Internal evidence.** Figs. S2(a) and S3(a) are not in the paper or the arXiv listing.

**Literature.** Neutron order-parameter data show continuous onset at TN [C-001, C-002].

**Alternatives.** Not assessable.

**Standard practice.** Show the plots.

**Strongest reading.** None from the material supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2
- **Would settle it:** Figs. S2 and S3.
- **Summary:** The cited Arrott plots are in supplementary figures that were not supplied.

### C-02: Predefined classes inadequate

**Claim (verbatim).** "The inadequacy of predefined universality classes motivates a model-independent determination of critical exponents." (Sec. 3.2)

**Internal evidence.** In Fig. 3(a) the 3D Ising and XY curves stay within a few percent of 1 over 21-29 K, and the exponents finally adopted are close to 3D Ising. For MnBi4Te7, Fig. 5(a) shows departures of several percent, with tricritical closest to 1.

**Literature.** Not applicable.

**Alternatives.** The authors may mean that no class gives exact parallelism.

**Standard practice.** A quantitative goodness measure for each class.

**Strongest reading.** No listed class fits MnBi4Te7 exactly; 3D Ising is nearly adequate for MnBi2Te4 by the paper's own metric.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** Residuals per model.
- **Summary:** Fig. 3(a) shows 3D Ising and 3D XY normalized slopes staying close to 1.

### C-03: Self-consistent iteration is robust

**Claim (verbatim).** "This self-consistent method yielded stable values of β and γ, independent of the initial guess, confirming the robustness of the obtained exponents." (Sec. 3.2)

**Internal evidence.** No table of iterations, initial guesses, field window or temperature window is given.

**Literature.** Pramanik and Banerjee apply modified Arrott and Kouvel-Fisher analysis with a critical isotherm to a ferromagnet (abstract) [C-015].

**Alternatives.** Convergence can depend on the chosen high-field window, which is unstated.

**Standard practice.** Report windows and show convergence from several starts.

**Strongest reading.** An iterative procedure was described.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2
- **Would settle it:** Iteration table with fit windows.
- **Summary:** No iterations, starting values or fit windows are shown.

### C-04: Final MAPs validate exponents

**Claim (verbatim).** "The final MAPs, shown in Fig.3(b, c) and Fig.5(b), display a series of nearly parallel straight lines in the critical region, thereby validating the reliability of the extracted critical parameters" (Sec. 3.2; Fig. 3(c))

**Internal evidence.** Fig. 3(c) runs to M^(1/beta) = 30x10^3, so with beta = 0.32 M = 30000^0.32 = 27 emu/g; Fig. 2(b) never exceeds 9.4. Its lowest-field point of the top line, x = 20x10^3, y = 18x10^3, gives H/M = 20000^1.207 = 1.6x10^5 Oe g/emu and M = 18000^0.32 = 23 emu/g, so H = 3.6x10^6 Oe (360 T); the limit was 7 T. On the larger scale of Fig. 2(a) (B-05) the value of M alone could be reached, but the field of the point could not: H/M = 1.6x10^5 also exceeds every ratio on the isotherms of Fig. 2(b). The isotherms are also evenly spaced points on exactly parallel lines. Fig. 5(b), for MnBi4Te7, passes the same check (top value 2x10^3 matches M near 8 emu/g).

**Literature.** Not applicable.

**Alternatives.** A different unit convention for M or H could rescale an axis; the labels state emu/g and Oe.

**Standard practice.** MAP points that can be traced to the isotherms (P-13).

**Strongest reading.** A figure with parallel lines is shown; it does not correspond to the plotted magnetization data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3(c), Fig. 2(b)
- **Would settle it:** The data file behind Fig. 3(c), or a replot from Fig. 2(b).
- **Summary:** Fig. 3(c) axis values correspond to magnetizations and fields far outside the measured data.

### C-05: MnBi2Te4 exponent values

**Claim (verbatim).** "This analysis yields the critical exponents β ≈ 0.319 and γ ≈ 1.221, together with a consistent transition temperature Tc ≈ 24.25 K." (Sec. 3.3; Fig. 3)

**Internal evidence.** Fig. 3(b) gives Ms = 3.2 emu/g at 21 K (axis unit printed as T), but the isotherms of Fig. 2(b) go to zero as H goes to 0 apart from a step of about 0.3 emu/g. Fig. 3(b) has inverse susceptibility falling to zero at 24.4 K, while M at low field in Fig. 2(a) stays finite at the cusp. The exponent fits themselves are mutually self-consistent.

**Literature.** MnBi2Te4 is an A-type antiferromagnet [C-001, C-002], whose uniform susceptibility stays finite at TN [C-005].

**Alternatives.** The Ms and chi0 points may come from high-field extrapolation of the canted phase, which is not a zero-field order parameter. Data for a ferromagnetic impurity would give a much smaller Ms.

**Standard practice.** Order-parameter exponents from neutron intensity; uniform magnetization gives them only for a ferromagnet (P-21).

**Strongest reading.** The numbers describe an extrapolation of high-field magnetization, not the critical exponents of the antiferromagnetic transition.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b); C-001; C-005
- **Would settle it:** Neutron or other staggered-order measurement, or a stated justification and fit windows for applying the MAP method.
- **Summary:** They require a spontaneous magnetization and a diverging susceptibility that the paper's own antiferromagnetic data do not show.

### C-06: Kouvel-Fisher agrees with MAP

**Claim (verbatim).** "The KF plots [Fig.3(d) and S4(c)] are in good agreement with the MAP results." (Sec. 3.2)

**Internal evidence.** Fig. 3(b) gamma = 1.228(3), 3(c) 1.207(7), 3(d) 1.221(4); the 3(c) and 3(d) values differ by 0.014, about 1.7 combined sigma, and 3(b) and 3(c) by 0.021, about 2.8. The caption assigns 0.319 and 1.221 to 3(c), whose label reads 0.320 and 1.207. S4(c) is missing.

**Literature.** Not applicable.

**Alternatives.** Errors may be fit errors only.

**Standard practice.** Agreement judged against total uncertainties.

**Strongest reading.** Agreement to about 2% for MnBi2Te4 between the shown panels.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(b-d)
- **Would settle it:** Full uncertainties and S4(c).
- **Summary:** Values are close, but gamma differs between panels by more than the quoted errors.

### C-07: Critical isotherm and Widom check

**Claim (verbatim).** "The critical isotherm at TC , plotted on a log–log scale follows the relation M ∝ H 1/δ , (8) from which we obtain δ." (Sec. 3.2)

**Internal evidence.** Sections 3.2 and 3.3 introduce delta and Eq. (9) but report no value. From beta and gamma, Eq. (9) would give 4.83.

**Literature.** A critical-isotherm exponent is the usual third check [C-010, C-015].

**Alternatives.** It may sit in the missing supplement, but the text does not say so.

**Standard practice.** Report delta with its fit and compare with 1 + gamma/beta.

**Strongest reading.** None.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. 3.2-3.3
- **Would settle it:** The critical isotherm and delta for both compounds.
- **Summary:** No delta value, critical-isotherm plot or Widom comparison appears.

### C-08: MnBi2Te4 scaling collapse

**Claim (verbatim).** "we plot M |ε|−β as a function of H|ε|−(β+γ) for MnBi2 Te4 and MnBi4 Te7 , respectively." (Sec. 3.2; Fig. 4(b) panel)

**Internal evidence.** Eliminating epsilon, M = y (H/x)^p with p = beta/(beta+gamma) = 0.207. The last point (x = 69x10^5 Oe, y = 168) requires M = 6.4 H^0.207, which is 43 emu/g at 1 T and 65 at 7 T. The measured M(H)/H^0.207 never exceeds about 0.93. No choice of Tc changes this. The caption also swaps panels (a) and (b).

**Literature.** Not applicable.

**Alternatives.** A power-of-ten axis error is possible; none tried on x alone restores agreement.

**Standard practice.** Scaled axes reproducible from the raw isotherms.

**Strongest reading.** Two branches are drawn; their values are not those of the data.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(b), Fig. 2(b)
- **Would settle it:** Replot from Fig. 2(b) with stated Tc and exponents.
- **Summary:** The plotted collapse axes cannot be obtained from the measured magnetization.

### C-09: Second-order in both compounds

**Claim (verbatim).** "This excellent scaling behavior provides compelling evidence that the magnetic phase transition in both samples around the transition temperature is of second order" (Sec. 3.2)

**Internal evidence.** The MnBi2Te4 collapse has inconsistent axes (C-08); the MnBi4Te7 collapse uses different exponents on each side, which lowers its discriminating power.

**Literature.** Neutron intensity grows continuously below TN in both compounds [C-001, C-002].

**Alternatives.** Scaled curves can look collapsed on compressed linear axes for a range of exponents.

**Standard practice.** Residuals against exponent choice.

**Strongest reading.** The zero-field transitions are continuous, on external evidence.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4, Fig. 6; C-001; C-002
- **Would settle it:** Quantified collapse quality.
- **Summary:** Continuity at TN agrees with neutron work, but the collapse shown is not compelling evidence.

### C-10: Easy-axis anisotropy

**Claim (verbatim).** "close to those expected for the three-dimensional Ising universality class, indicating strong easy-axis anisotropy in MnBi2 Te4 ." (Sec. 3.3)

**Internal evidence.** Fig. 2(b, c) shows easy-axis behaviour. A spin-flop rather than spin-flip implies anisotropy weaker than the interlayer exchange.

**Literature.** Moments along c and a spin-flop are reported [C-001].

**Alternatives.** Not needed for the easy-axis part.

**Standard practice.** Anisotropy constant from H parallel and perpendicular saturation fields.

**Strongest reading.** MnBi2Te4 is an easy-axis antiferromagnet.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b, c); C-001
- **Would settle it:** Anisotropy field from M(H) to saturation.
- **Summary:** Easy-axis order is established; these exponents do not measure its strength.

### C-11: MnBi2Te4 3D Ising criticality

**Claim (verbatim).** "MnBi2 Te4 exhibits robust three-dimensional Ising-like critical behavior" (Abstract)

**Internal evidence.** The support is C-05, C-04 and C-08, none of which stands.

**Literature.** Neutron order-parameter fits give beta = 0.32(1) for 4.5-21 K [C-002] and 0.35(2) [C-001], and a later analysis uses 0.326 below 20 K and 0.367 above [C-003]. So 3D-like behaviour is plausible, but it is their evidence, not this paper's, and the window nearest TN favoured Heisenberg there.

**Alternatives.** Exponents near 3D values can arise from an extrapolation procedure with unstated windows.

**Standard practice.** Staggered-order exponents over a stated asymptotic window (P-21, P-22).

**Strongest reading.** The paper does not establish a universality class for MnBi2Te4; the literature suggests 3D-like order-parameter behaviour.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a), Fig. 2(b), Fig. 3(c); C-001; C-005
- **Would settle it:** An order-parameter or staggered-susceptibility measurement close to TN with stated windows.
- **Summary:** The analysis uses uniform magnetization of an antiferromagnet, and its figures do not match the data.

### C-12: MnBi2Te4 phase diagram

**Claim (verbatim).** "Combining these results with field-dependent magnetization measurements allows the construction of the magnetic phase diagram of MnBi2 Te4 , Fig. 4(c)." (Sec. 3.3; Fig. 4(c))

**Internal evidence.** Fig. 4(c) puts zero-field TN near 25.1 K against 24.1 and 24.25 K elsewhere, draws a "Tc" line from 3.4 to 7 T between forced-FM and paramagnetic states, where a field-polarized ferromagnet has no sharp transition, and marks a critical end point at 22.5 K, 2.44 T that the text never mentions. How each point was extracted is not stated.

**Literature.** The spin-flop near 3.5 T agrees with [C-001]; a tricritical point near 21 K, 2.8 T was reported in a preprint [C-011].

**Alternatives.** The "Tc" line may be a crossover from Arrott extrapolation.

**Standard practice.** Define each boundary criterion.

**Strongest reading.** AFM, canted and polarized regions in roughly the reported places.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(c); C-001; C-011
- **Would settle it:** Extraction criteria for each line.
- **Summary:** The main regions match known behaviour, but TN, the Tc line and the critical end point are unexplained.

## Group C summary

- Verdicts: 0 Supported, 4 Partially Supported, 3 Unsupported, 4 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05, C-11
- Registry changes made in this phase: none
