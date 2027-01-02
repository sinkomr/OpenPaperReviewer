# Phase 3: Group D

### D-01: Fits reproduce the traces

**Check.** The red curves and data points of Fig. 2c,f are vector objects. The data minus the plotted red curve has rms/std of 0.14 (M) and 0.09 (V_ME). Refitting the data points with Eqs. 6–7 returns Table I for V_ME (157.08 T, 0.88π, T_D 8.8 K) and comes close for M (159.4 T, 0.54π, T_D 15.9 K; the red curve itself gives 159.2 T, 0.51π). Each fitted F is within 0.3 T of its FFT value. The Dingle temperatures differ by a factor 1.9 on one crystal at 3 K (P-16), which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f; Table I
- **Summary:** Each trace is reproduced by its own fit.

### D-02: Fitted phases and uncertainties

**Claim (verbatim).** "the phases in the oscillatory magnetization and ME voltage are 𝜑M = 0.49𝜋 and 𝜑V = 0.88𝜋" (Sec. III, p. 5; Table I)

**Internal evidence.** Refitting the digitised data points with the paper's Eqs. 6–7 reproduces 0.88π (V_ME); for M it gives 159.4 T and 0.54π against 159.10(9) T and 0.49(2)π, a difference larger than the quoted errors. The quoted ±0.02π and ±0.01π have no stated origin (P-12). At the window centre (1/B ≈ 0.095 T⁻¹) φ moves by 0.19π per tesla of F, so ±0.01–0.02π corresponds to about ±0.1 T, while the two probes disagree by 2.05 T. Changing only the fit window (F, T_D, φ free) gives φ_M = 0.54π (0.0735–0.125), 0.43π (0.0735–0.100), 0.95π (0.090–0.125, noisy) and φ_V = 0.87, 0.92, 0.72π.

**Literature.** None cited.

**Alternatives.** Window dependence may come from noise, background subtraction or a model mismatch; the paper shows no test (P-11, P-15).

**Standard practice.** Phase fits are normally reported with window and background sensitivity and the F–φ correlation.

**Strongest reading.** The quoted values are close to the best fits of Eqs. 6–7 to the plotted traces.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2c,f; Table I
- **Would settle it:** A covariance matrix and a window and background scan.
- **Summary:** Values nearly reproduce, but quoted uncertainties are far smaller than the sensitivity to window and frequency.

### D-03: Observed π/2 shift

**Claim (verbatim).** "We observe an approximately 𝜋/2 relative phase shift between the two oscillatory responses, consistent with the Maxwell relation" (Abstract)

**Internal evidence.** The number is φ_V − φ_M = 0.88π − 0.49π = 0.39π from two fits with different F (159.10 and 157.05 T). In Eqs. 6–7 the phase of V_ME minus that of M at field B is −(0.39π + 2π × 2.05 T / B), that is −(0.39 + 4.10 T/B)π: 0.39π is the value extrapolated to 1/B = 0. In the data the maxima of Fig. 2c and 2f (vector coordinates) are offset by −0.71π at 12.7 T, −0.82π at 10.3 T and −1.07π at 8.2 T: nearer antiphase than quadrature over much of the window (figure in the synthesis). Forcing one common F and refitting gives Δφ = 0.72π (157.05 T), 0.73π (158 T), 0.74π (159.1 T). At 157.05 T the cost is small (M rms/std 0.18 to 0.21, V_ME unchanged at 0.09); at 159.1 T the V_ME residual doubles (0.09 to 0.19).

**Literature.** The Maxwell relation predicts π/2 (A-02); it does not support the measurement.

**Alternatives.** What the 2.05 T means decides the answer. A multiplicative difference in F leaves each φ unchanged and keeps 0.39π (0.34π with the refitted M phase): a field-scale error between the magnets, or a real shift of F in the ME sample strained by its epoxy bond to PMN-PT (Methods, p. 2). A scale error is not favoured by Fig. 3c, where S_xx in the ME cryostat gives 159.3 T at 0°, but the paper tests neither. An additive field offset of 0.065–0.09 T in either channel (sweep lag or remanence) gives about 0.54–0.58π. No field error, one common period: 0.72–0.74π. Misalignment does not explain the difference (E-03). Nothing in the paper selects among these.

**Standard practice.** A phase comparison needs one field scale, verified by equal frequencies, and a phase-calibrated detection chain (P-14, P-18, P-20). The paper has neither.

**Strongest reading.** The two independent fits have zero-inverse-field intercepts differing by 0.39π; the data are compatible with quadrature only under particular, untested assumptions about a field error, and the spread across these assumptions is about 0.35–0.75π.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Table I; Fig. 2c,f; Eqs. 6–7
- **Would settle it:** Measure M and dε/dB against one calibrated field sensor (or in one magnet) so both give the same F, then fit with a shared F.
- **Summary:** 0.39π is an extrapolation across a 2 T frequency mismatch; measured waveforms differ by 0.7–1.07π in the window.

### D-04: Slowly varying terms explain the deficit

**Claim (verbatim).** "Their difference, 0.39𝜋, is reasonably close to the expected quadrature shift of 𝜋/2 … given … slowly varying terms neglected in the leading-phase approximation." (Sec. III, p. 5)

**Internal evidence.** No estimate is given. From Eqs. 12–13: M = −∂(A cos x)/∂B and ∂ε/∂B = ∂[G sin x]/∂B with G = 2πA(∂F/∂σ)/B. With k = 2πF/B², the extra phases are δ_M ≈ A′/(Ak) and δ_V ≈ G′/(Gk), so δ_V − δ_M ≈ −(1/B)/k = −B/(2πF). For F = 158 T this is −0.0026π at 8 T to −0.0045π at 14 T, against a deficit of 0.11π (P-4). The window itself does not bias a correct model.

**Literature.** Same LK form as the paper cites.

**Alternatives.** A stress dependence of A would add (B/2πF)(∂lnA/∂lnF); reaching 0.11π at 10 T needs ∂lnA/∂lnF of about 35, for which nothing is offered. The paper's appendix (p. 7) counts ∂A_r/∂σ_i among the neglected slowly varying terms, and no data in the paper fix its size, so this route is not excluded, only unshown. A stress-dependent Φ_r would matter only through the same amplitude and would need near-cancellation against the F term.

**Standard practice.** An estimate of the neglected terms takes a few lines.

**Strongest reading.** The neglected field-derivative terms cancel almost completely in the difference; only an unusually strong, unmeasured stress dependence of the amplitude could supply 0.11π.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs. 12–13, Sec. III p. 5
- **Would settle it:** An explicit estimate including any stress dependence of the amplitude.
- **Summary:** Field-derivative terms give about 0.004π; only an unmeasured, unusually large stress dependence of the amplitude could give 0.11π.

### D-05: A ±π/2 correction is needed

**Claim (verbatim).** "a ±𝜋/2 correction, with its sign fixed by the stress derivative of extremal Fermi surface, must be applied before the cyclotron-orbit phase is inferred from the ac magnetostrictive coefficient." (Sec. III, p. 5)

**Internal evidence.** Follows from Eq. 3 (A-02), not from the fits. The paper does not say which sign its data give: with its V_ME sign convention the fitted 0.39π is nearer +π/2, which in Eqs. 2–3 implies ∂lnF/∂σ < 0 (derivation from M = C_M sin(x − φ_M) with C > 0).

**Literature.** Ref. [7] supports the warning that spin-factor signs can add π [C-008].

**Alternatives.** The overall sign also depends on the electronic chain (A-07).

**Standard practice.** Sound as a theoretical prescription (P-17).

**Strongest reading.** When the leading LK form applies, a ±π/2 shift must be included.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eq. 3; C-008
- **Summary:** A theoretical prescription that follows from the Maxwell relation.

### D-06: Consistency with AHE and ANE

**Claim (verbatim).** "The Dirac-derived Fermi surface of YbMnBi2 is nevertheless consistent with the anomalous Hall and anomalous Nernst responses reported previously" (Sec. III, p. 5)

**Internal evidence.** No calculation or quantitative link is given. The DFT shown is the uncanted state with all bands doubly degenerate (p. 3).

**Literature.** Ref. [20] states that σ_AHE is zero if the canting angle is zero [C-001]; ref. [36] reports anomalous Hall and Nernst coefficients in YbMnBi2 [C-010].

**Alternatives.** The anomalous responses may come from a canted state or surfaces, not from the computed Fermi surface.

**Standard practice.** A Berry-curvature calculation for the state shown would test it (P-8).

**Strongest reading.** The material has Dirac-derived bands and has reported anomalous responses.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III p. 3; C-001
- **Would settle it:** State which magnetic state is meant and compute its anomalous conductivity.
- **Summary:** "Consistent with" is untested, and the computed uncanted state cannot itself give the Hall response.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-02, D-03
- Registry changes made in this phase: D-04 quotation trimmed to the slowly-varying-terms attribution (window sensitivity is judged under D-02)
