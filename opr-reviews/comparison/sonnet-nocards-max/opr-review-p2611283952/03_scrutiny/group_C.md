# Phase 3, Group C: Static magnetic order from resonant X-ray diffraction

Passages re-read before judging: Sec. IV.A.1 (pp. 3-5), Sec. V (p. 9), Table I, Fig. 1(g), Fig. 2(a, b) and insets, SM Fig. 4. Benchmarks opened for this group: [25], [24], [18], [17], and outside the paper's list Campostrini et al. (C-012, C-013), Taroni et al. (C-014) and Pelissetto and Vicari (C-015). Statistical comparisons below are "my recomputation under stated assumptions": z = |fit - reference| / (quoted uncertainty), with the reference exponents 2D Ising 0.125, 2D XY finite-size 0.231 (3 pi^2/128, C-014), 3D Ising 0.3265 (C-015), 3D XY 0.3486 (C-012), 3D Heisenberg 0.3689 (C-013), mean field 0.5.

### C-01: three-dimensional order collapses above T3D = 226 K

**Check.** The inset of Fig. 2(a) shows the (3 2 -4) intensity falling to near zero at 226 K, and SM Fig. 4(b) shows the raw rocking curves from 100 K to 227 K. The temperature agrees with the published 3D ordering temperature of undoped crystals (224-228.5 K; C-001, C-002, C-003). The data stop at 227 K, so the statement that the (3 2 -4) reflection vanishes above T3D is inferred from the approach to zero, not observed at higher temperatures.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-02: (1 2 0) component persists to about 240 K

**Claim (verbatim).** "In contrast, a robust component of the (1 2 0) reflection persists up to ∼ 240 K [14, 24]." (Sec. IV.A.1, p. 3; Fig. 2(a))

**Internal evidence.** Fig. 2(a): the points from 230 K to 243 K lie at about 0.03-0.11 of the 110 K value, the last four near 0.03-0.05, not zero; Fig. 2(b): the narrow component's width stays flat to 240 K. The component is weak but present in the plotted data.

**Literature.** [14] (C-016) is a derivation of the exchange Hamiltonian and says nothing about a component persisting above TN. [24] (C-002) reports two-dimensional diffuse scattering in the paramagnetic phase (correlation length about 140 lattice constants at 244 K) in a crystal with TN = 228.5 K: short-range correlations, not a Bragg-like component.

**Alternatives.** A minority population with a higher local TN (defects, strain; compare the sharp extrinsic component in [25], C-001) would persist longer; nothing in the paper excludes it.

**Standard practice.** Raw curves with uncertainties near and above T3D, and a repeat on a second crystal (P-3, P-21).

**Strongest reading.** A weak narrow component, about 3-11 percent of its low-temperature intensity, remains to 240-243 K.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 3; Fig. 2(a, b); C-002; C-016
- **Would settle it:** Raw rocking curves between 226 K and 243 K with fitted areas and uncertainties, repeated on a second crystal.

### C-03: long-range in-plane order below TN, then 3D order below T3D

**Claim (verbatim).** "Below TN ≈ 240 K, the system establishes long-range in-plane antiferromagnetic (AFM) order, while weak interlayer coupling drives a subsequent bulk 3D AFM order below T3D ≈ 225 K." (Introduction, p. 2; Sec. IV.A.1)

**Internal evidence.** Fig. 2(a, b) shows a weak narrow component to 243 K and a broad one vanishing near 226 K. The narrow width (0.05-0.08 degrees, about 200 nm by my conversion at Q = 2.56 per Angstrom) is constant, but nothing shows that the component is in-plane long-range order of the bulk rather than of part of the sample: no L scan, no volume fraction, no second crystal.

**Literature.** [25] (C-001) found a sharp component just above TN and attributed it to defects; [24] (C-002) found only short-range 2D correlations above TN. The established picture puts long-range order at 224-228.5 K (C-001, C-002, C-003).

**Alternatives.** A defect- or strain-related fraction with higher TN and narrow mosaic; an inhomogeneous TN across the crystal; a surface layer.

**Standard practice.** An L scan and an estimate of the fraction of the sample involved, repeated on another crystal (P-7, P-13).

**Strongest reading.** A weak narrow magnetic component persists above T3D to about 243 K while the broad component vanishes near 226 K; its identification as bulk in-plane long-range order is an inference.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Introduction, p. 2; Sec. IV.A.1; Fig. 2(a, b); Table I; C-001; C-002
- **Would settle it:** An L scan and a volume (depth) estimate for the narrow component, and a second crystal, to show it is bulk in-plane long-range order.

### C-04: Eq. 3 decouples 2D-like and 3D-like correlations

**Claim (verbatim).** "Fitting the (1 2 0) integrated intensity profile (Fig. 2(a)) via Eq. 3 accurately decouples the quasi-2D-like and 3D-like magnetic correlations of the bulk system [25], yielding TN ≈ 240 K and T3D ≈ 225 K." (Sec. IV.A.1, p. 4; Eq. 3; Table I)

**Internal evidence.** Eq. 3 has seven free parameters (C, A, TN, beta1, B, T3D, beta2) for the roughly 19 points of Fig. 2(a), and the curve passes through them. Table I gives T3D = 225 +/- 0.03 K here and 227 +/- 0.03 K from the (3 2 -4) fit: 47 quoted standard errors apart, and the quoted 0.03 K is far below the 2-5 K point spacing. No correlation matrix or chi-squared is given. The widths of Pk1 and Pk2 were obtained from two-peak fits (Fig. 2(b)), so their integrated areas exist but are not plotted; they would test the decomposition directly.

**Literature.** [25] (C-001) fits the order parameter with a single power law and treats the sharp component separately; it does not use a sum of two power laws.

**Alternatives.** A sum of two power laws with free exponents and onset temperatures can follow any smooth two-step curve, including a rounded transition from a spread of TN.

**Standard practice.** Separate areas from the peak fits, parameter correlations, and a fit-window test (P-3, P-10, P-20, P-22).

**Strongest reading.** A two-term power law describes the intensity, with a 3D-like term vanishing near 225 K and a weak tail to about 244 K; it is not shown to separate 2D from 3D correlations.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Eq. 3; Table I; Fig. 2(a); C-001
- **Would settle it:** Plot the integrated areas of Pk1 and Pk2 from the two-peak fits separately and fit each with one power law; report the parameter correlation matrix.

### C-05: (3 2 -4) exponent consistent with the 3D XY class

**Claim (verbatim).** "The temperature-dependent (3 2 4̄) integrated intensity (Fig. 2(a)-inset) yields a critical exponent consistent with the 3D XY universality class." (Sec. IV.A.1, p. 4; Fig. 2(a) inset; Table I (0.334 ± 0.007))

**Internal evidence.** Table I: 0.334 +/- 0.007 with T3D = 227 +/- 0.03 K, from about 11 points between 100 K and 226 K (Fig. 2(a) inset), some of which lie near 10 percent off the curve (for example near 150 K), which makes a 2 percent exponent error hard to credit. The window reaches T/T3D = 0.44, far outside the critical region. Against 3D XY 0.3486(1) the difference is 2.1 sigma; against 3D Ising 1.1 sigma; against 3D Heisenberg 5.0 sigma.

**Literature.** For the same order parameter the opened studies report 0.195(4) (RXD, C-001), 0.18(1) (neutron, C-003) and 0.18(2) (neutron, C-004): the paper's value is 17 and 12.6 combined standard errors above the first two, and the paper does not mention this. Pelissetto and Vicari (C-015) stress that corrections to scaling must be considered in analysing experimental data.

**Alternatives.** Over a window to 0.44 T3D an order parameter that saturates at low temperature gives an inflated effective exponent.

**Standard practice.** Fit close to T3D with and without correction terms, state the window, give systematic uncertainty (P-3, P-22, P-23).

**Strongest reading.** 0.334 +/- 0.007 is within about 2 sigma of 3D XY and 3D Ising; the data do not select the class and disagree with published exponents for this order.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Table I; Fig. 2(a) inset; C-001; C-003; C-004; C-012; C-013; C-015
- **Would settle it:** Fit the (3 2 -4) intensity over a reduced-temperature window close to T3D with and without a correction-to-scaling term, and compare with the published 0.18-0.195 for this order parameter.

### C-06: beta2 within the 3D XY and 3D Heisenberg limits

**Claim (verbatim).** "The critical exponent β2 extracted from this analysis falls within the standard limits of 3D XY (β ≈ 0.345), and 3D Heisenberg (β ≈ 0.365) behaviors, essentially confirming 3D criticality [30, 32]." (Sec. IV.A.1, p. 4; Table I (β2 = 0.36 ± 0.08))

**Internal evidence.** Table I: beta2 = 0.36 +/- 0.08. By my recomputation it differs from 3D XY by 0.1 sigma, 3D Heisenberg 0.1, 3D Ising 0.4, 2D XY 1.6 and mean field 1.8 sigma, and from the narrow component's beta1 by only 1.1 sigma. It cannot confirm a dimensionality.

**Literature.** [30] (a textbook) was not opened; [32] (Vale et al. on Sr3Ir2O7, a different compound) was not opened. The standard values 0.3486 (C-012) and 0.3689 (C-013) are close to the paper's 0.345 and 0.365.

**Standard practice.** To separate classes at the 0.02 level an uncertainty well below 0.02 is needed (P-3, P-19).

**Strongest reading.** beta2 is compatible with the 3D values, and with several other classes.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.A.1, p. 4; Table I; C-012; C-013
- **Would settle it:** A beta2 with an uncertainty below about 0.02, for example from a joint fit with the (3 2 -4) data.

### C-07: the narrow (1 2 0) component has beta1 of about 0.25

**Claim (verbatim).** "Remarkably, the (1 2 0) component (orange dashed fit in Fig 2(a)) that persists above T3D is well described by an exponent of β1 ≈ 0.25." (Sec. IV.A.1, p. 4; Table I (β1 = 0.25 ± 0.06, TN = 244 ± 0.8 K))

**Internal evidence.** Table I: 0.25 +/- 0.06 with TN = 244 +/- 0.8 K. The orange curve in Fig. 2(a) is smooth, 0.33 at 110 K and 0.15 at 220 K, and the exponent is fixed mainly by about eight points of 0.03-0.11 relative intensity above 226 K together with the extrapolation under the 3D term. The quoted uncertainty is statistical; the reference background (B-04), TN, T3D and the window all enter. Against 2D XY (0.231) the difference is 0.3 sigma, 2D Ising 2.1, 3D Ising 1.3, 3D XY 1.6, 3D Heisenberg 2.0, mean field 4.2.

**Literature.** None cited for the value.

**Alternatives.** An inhomogeneous TN (a spread of local transition temperatures) rounds the transition and produces a tail with a small apparent exponent.

**Standard practice.** Refit with TN fixed at several values, other backgrounds and windows (P-3, P-10, P-19, P-20, P-22).

**Strongest reading.** beta1 = 0.25 +/- 0.06 (statistical) describes the tail; the systematic range is unknown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Table I; Fig. 2(a); C-012; C-014
- **Would settle it:** Refit the tail with TN fixed at several values and with other backgrounds and windows, reporting the full range of beta1.

### C-08: beta1 is close to the 2D XY value (0.26)

**Claim (verbatim).** "This value is close to the 2D XY (β ≈ 0.26) universality class [24, 30, 33]." (Sec. IV.A.1, p. 4)

**Internal evidence.** The comparison is to a stated 2D XY value of 0.26 and to the fitted 0.25 +/- 0.06. The commonly quoted finite-size 2D XY exponent is 3 pi^2/128 = 0.23 (C-014), 0.3 sigma from the fit. The fit is also close to its neighbours (C-07).

**Literature.** [24] (C-002) reports no critical exponent for the order parameter; it describes isotropic 2D Heisenberg correlations. [30] and [33] were not opened. Taroni et al. (C-014) give 0.23 for weak h4 and 0.125-0.23 for stronger h4.

**Strongest reading.** beta1 is close to the 2D XY finite-size value, as it is to nearby classes; [24] is not a source for an exponent.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV.A.1, p. 4; Table I; C-002; C-014
- **Would settle it:** A statement of where [24] gives a 2D XY exponent, or a citation to a source that does, and the finite-size value used.

### C-09: 2D XY-like behaviour near TN, d = 2 with easy-plane anisotropy

**Claim (verbatim).** "Near TN ≈ 240 K, the observed 2D XY -like behavior indicates that the effective dimensionality of magnetic interactions is predominantly two-dimensional (d = 2), with pseudospins exhibiting easy-plane anisotropy (XY ) within the IrO2 layers." (Sec. IV.A.1, p. 4 (abstract: "the characteristic 2D XY -like critical behavior of the underlying antiferromagnetic order"))

**Internal evidence.** The only evidence is beta1 = 0.25 +/- 0.06 (C-07) for the weak narrow tail. That matches 2D XY(h4) (0.3 sigma from 0.231), but also 2D Ising (2.1), 3D Ising (1.3), 3D XY (1.6) and 3D Heisenberg (2.0); only mean field (4.2) is excluded at more than 3 sigma. An exponent does not give d = 2 or an easy-plane anisotropy. The narrow component keeps a constant width up to 240 K (Fig. 2(b)), unlike critical scattering, which broadens toward and above a transition.

**Literature.** [25] (C-001) report beta = 0.195(4) for the order parameter as a whole (in the 2D XY h4 range) and attribute a sharp component above TN to defects; [24] (C-002) describe isotropic 2D Heisenberg correlations and give no exponent. Taroni et al. (C-014): weak h4 gives about 0.23, stronger h4 gives values from 0.125 to 0.23, so the h4 window spans Ising to XY.

**Alternatives.** (1) A defect- or strain-related minority population with a higher TN, as [25] proposed for a similar sharp feature. (2) A spread of TN, which rounds the transition and lowers the apparent exponent. (3) The pairing of a constant-width sharp peak with a broad component whose width grows on warming (Fig. 2(b)) is the two-component critical scattering described in [25]: a sharp central peak, believed extrinsic, and a broad intrinsic one. The paper does not discuss any of these.

**Standard practice.** An L scan, a fit near TN with corrections to scaling, areas from the two-peak fits, and a second crystal (P-7, P-19, P-22, P-23, P-25).

**Strongest reading.** A weak narrow (1 2 0) component with intensity exponent 2 beta1 = 0.50 +/- 0.12 persists to about 243 K. It fits 2D XY(h4) without excluding neighbouring classes, and its identity as intrinsic 2D critical order, as opposed to a defect-related fraction, is not shown.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Table I; Fig. 2(a, b); C-001; C-002; C-014
- **Would settle it:** An L scan showing rod-like scattering for the narrow component, plus a critical scaling analysis of that component alone (areas from two-peak fits), repeated on a second crystal.

### C-10: crossover temperature T2D-3D of about 210 K

**Claim (verbatim).** "Our analysis identifies a crossover temperature (T2D−3D ≈ 210 K), below which enhanced interlayer magnetic coupling favors predominantly 3D correlations [14, 24]." (Sec. IV.A.1, p. 4; Table I)

**Internal evidence.** The 210 K comes from Fig. 2(b), where the Pk2 width is fitted by an exponential below and a power law above; between 200 K (about 0.35 degrees) and 210 K (about 0.68 degrees) there are no data and the width nearly doubles, so the crossover is where two chosen forms meet. Table I gives no uncertainty or method. The Fig. 3 caption calls the same 210 K "T3D", while the text puts 3D order at 225-227 K.

**Literature.** [14] (C-016) is theory; [24] (C-002) reports no crossover at 210 K.

**Standard practice.** A stated, reproducible definition with an uncertainty (P-3, P-4).

**Strongest reading.** The Pk2 width changes character between 205 K and 210 K; the physical meaning is not established.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV.A.1, p. 4; Fig. 2(b); Table I
- **Would settle it:** State how T2D-3D was determined and give its uncertainty; show the Pk2 width on a finer grid across 200-215 K.

### C-11: narrow component width nearly temperature independent

**Check.** Fig. 2(b): Pk1 stays near 0.05-0.08 degrees from 110 K to 240 K, within the scatter; no error bars are drawn on the width points. As a description of the figure this holds. Its consequence is that the component does not broaden toward its own TN, as critical diffuse scattering would (used under C-09).

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### C-12: nu of about 0.69 lies between 3D XY and 3D Heisenberg

**Claim (verbatim).** "The power-law critical exponent ν ≈ 0.69, extracted from the temperature-dependent FWHM of the fluctuating magnetic domains near the critical temperature TN (Fig. 2(b)), lies between the theoretical 3D XY (ν ≈ 0.67) and 3D Heisenberg (ν ≈ 0.71) values." (Sec. V, p. 9; Fig. 2(b))

**Internal evidence.** Fig. 2(b) draws a power law with "nu = 0.691" through about eight Pk2 points above 210 K, with no function, fitted range or uncertainty. The width grows toward TN, whereas an inverse width (correlation length) should grow as a transition is approached: the static correlation lengths in the Pk2 inset fall on warming (about 370 to 100 nm along one direction). Points at 230-237 K are labelled Pk2, though the text says Pk2 disappears above 225 K. The arithmetic (0.67 < 0.69 < 0.71) holds, but 0.04 cannot be resolved without an uncertainty.

**Literature.** The related sentence cites [19] (C-010), which concerns the distribution of order-parameter fluctuations in a 2D XY system, not rocking-curve widths.

**Alternatives.** A broad component whose width grows on warming above a transition is ordinary critical diffuse scattering (see C-09).

**Standard practice.** State the form, range and uncertainty (P-3, P-4, P-10, P-19, P-22).

**Strongest reading.** A power law of exponent 0.69 can be drawn through the Pk2 widths; it is not shown to be nu.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. V, p. 9; Fig. 2(b); C-010
- **Would settle it:** State the fitting function and range, give the uncertainty on nu, and show that the width of a Bragg peak in the ordered phase is expected to follow the correlation-length exponent.

### C-13: meaning given to the intermediate nu

**Check.** The sentence is an assertion: no independent measure of effective anisotropy or dimensionality is offered, and the exponent it interprets is itself not established (C-12). An exponent between two values 0.04 apart cannot identify an evolving anisotropy.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium

## Group C summary

- Verdicts: 2 Supported, 9 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-07, C-09, C-10
- Registry changes made in this phase: none

