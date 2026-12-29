# Phase 3: group D, Conversion and decomposition

### D-01: Nonlinearity in αxy

**Claim (verbatim).** "A low-field nonlinearity is also present in the transverse thermoelectric conductivity αxy ." (Abstract; Fig. 6(d))

**Internal evidence.** Recomputed from Figs. 2-4 at 4 T. At 75 K: σxx ≈ 7.1e5 S/m, Sxy ≈ 0.40 µV/K gives 0.29 A m⁻¹ K⁻¹; the σxy·Sxx term is 0.003. At 5 K: σxx·Sxy ≈ 2.4e6 × 8.4e-9 = 0.020, σxy·Sxx ≈ 5.2e4 × 7.0e-8 = 0.0036, difference 0.017, as quoted. The sum would be 0.024, so the relative sign matters at 5 K; the paper writes only α = σS.

**Literature.** Standard conversion.

**Alternatives.** Sharp low-field structure in σxx also enters α.

**Standard practice.** The components, sign convention and the assumption Syy = Sxx should be written out (P-2).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6(d), Figs. 2(c,d), 4
- **Summary:** Recomputed values agree.

### D-02: αxy is not an independent test

**Claim (verbatim).** "Thus, the low-field nonlinearity persists after the longitudinal thermopower and Hall conductivity are included in the tensor conversion." (Results, p. 3)

**Internal evidence.** The statement is true. At 50 and 75 K the σxy·Sxx term is about 1-2% of σxx·Sxy (50 K at 4 T: 0.004 against 0.21 A m⁻¹ K⁻¹; 75 K: 0.003 against 0.29), so αxy is Sxy multiplied by σxx and keeps its shape almost by construction. At 5 K the Hall term is about 20%.

**Literature.** Not applicable.

**Alternatives.** Any cause of nonlinear Sxy gives nonlinear αxy here.

**Standard practice.** A test should discriminate between explanations (P-7).

**Strongest reading.** The nonlinearity is not produced by the σxy·Sxx mixing term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2(c,d), 6(d)
- **Would settle it:** State the size of each term.
- **Summary:** True, but at 50-75 K the Hall term is only about 1-2% of αxy, so this is not an independent test.

### D-03: Saturating term in the fit

**Claim (verbatim).** "Sxy shows a nonlinear field dependence that remains observable up to 100 K, and contains a rapidly saturating component in a phenomenological fit." (Abstract; Fig. 7)

**Internal evidence.** Fig. 7 shows Eq. (1) with a tanh term that saturates below about 1 T following the data. A refit of the curves extracted from the vector figure reproduces this, with B0 rising from about 0.21 T (5 K) to 0.49 T (100 K).

**Literature.** The same form was used by Liang et al. [C-003] and Wang et al. [C-004].

**Alternatives.** The component belongs to the chosen form; see D-04.

**Standard practice.** Parameters should be listed (P-21).

**Strongest reading.** A fit with Eq. (1) contains a rapidly saturating term.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-003; C-004
- **Summary:** As a statement about this fit, it holds.

### D-04: Decomposition is not unique

**Claim (verbatim).** "The empirical decomposition further resolves a saturating Nernst component with a well-defined amplitude and characteristic field" (Results, p. 4; in shorter form in the Conclusion)

**Internal evidence.** No values or uncertainties of B0, µ or SN are given. The curves of Fig. 7(a-e) were extracted from the PDF vector paths and refitted (Topic 4 of 05_methods.md). A sum of two ordinary terms, A1 µ1B/(1+(µ1B)²) + A2 µ2B/(1+(µ2B)²), with the same four free parameters and no anomalous term, gives rms residuals of 0.56%, 0.41% and 0.30% of the maximum at 50, 75 and 100 K, against 0.54%, 0.56% and 0.36% for Eq. (1). At 5 and 10 K Eq. (1) is better (1.4% and 0.65% against 1.9% and 1.4%), and an arctan step in place of tanh is better still (1.1% and 0.47%) with a different amplitude.

**Literature.** Liang et al. [C-003] adopt the form as "an empirical approach" and say the separation has not been solved in theory. EuTi3Bi4 is a multiband metal with high- and low-mobility carriers [C-001].

**Alternatives.** Multicarrier ordinary Nernst response; its size scales with mobility over Fermi energy [C-007].

**Standard practice.** Compare competing forms and tie µ to transport data (P-10, P-20).

**Strongest reading.** Eq. (1) is one adequate description of Sxy. The data do not single out a saturating component, or its amplitude, at 50-100 K.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; C-001; C-003; C-007
- **Would settle it:** A simultaneous multicarrier fit of σxx, σxy, αxx and αxy at each temperature, showing what is left over with its uncertainty.
- **Summary:** A two-carrier ordinary form with no saturating term fits 50-100 K as well or better; B0 is never reported.

### D-05: Extracted amplitudes

**Claim (verbatim).** "increases from approximately 0.006 µV/K at 5 K to 0.13 µV/K at 50 K and 0.26 µV/K at 100 K." (Results, p. 3 (amplitude of the tanh term))

**Internal evidence.** A least-squares refit of Eq. (1) gives 0.0046, 0.12 and 0.27 µV/K, so 5-25% from the quoted values. With an arctan step the 100 K value is 0.45 µV/K (a worse fit, 0.57% against 0.36%), and at 10 K arctan fits better with 0.027 against 0.017.

**Literature.** Not applicable.

**Alternatives.** See D-04.

**Standard practice.** Uncertainties including model choice (P-4).

**Strongest reading.** Values of the tanh amplitude in the fit used, to about two tens of percent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Would settle it:** Fit parameters with uncertainties and the fitting constraints.
- **Summary:** Values belong to one functional form and carry no uncertainty.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-04
- Registry changes made in this phase: none
