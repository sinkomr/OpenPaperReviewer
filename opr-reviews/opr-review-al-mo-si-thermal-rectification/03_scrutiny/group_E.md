# Group E: Thermoelectric response

Re-read before judging: p. 10 (method), pp. 22-24 (Fig. 7 and text). Data points read from Fig. 7: (0, 590), (14, 320), (25.5, 170), (31.5, 120), (36.5, 100), (40, 100) in (°C, μV).

### E-01: Linear fit, slope -12.4 μV/K

**Check.** A least-squares line through the six points read from Fig. 7 gives slope -12.4 μV/K, intercept 538 μV and R² = 0.938, reproducing the printed fit; the standard error of the slope is ≈ 1.6 μV/K (not stated in the paper, P-20). The claim is the fit and the label "apparent", which hold.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Intercept is a small constant offset

**Claim (verbatim).** "The nonzero intercept at ΔT=0 is attributed to a small constant offset in the measurement system, lead-related thermoelectric offset, or baseline voltage in the wiring, rather than to an intrinsic Seebeck response of the heterostructure." (p. 23)

**Internal evidence.** The intercept (538 μV) and the measured value at ΔT = 0 (~590 μV) are larger than the whole change of ΔV across the data (~490 μV); the offset is not small relative to the signal. The points fall off non-linearly (a steep drop to ΔT ≈ 25 °C, then near-flat), which is also what a drifting offset sampled during a transient would give. No measurement isolates the offset: no ΔV recorded with ΔT = 0 after equilibration, no reversal of the gradient, no comparison with a reference specimen. The sign convention of ΔV is not stated, and the voltage and temperatures are measured on the Cu plates, not on the specimen.

**Literature.** Differential Seebeck measurements require voltage and temperature at the same points, and offset voltages are a known error source handled by design [C-006]. [17] is cited for the method but could not be opened (C-007).

**Alternatives.** Time-varying thermocouple-type EMFs in the leads and plates; a junction photo- or thermo-voltage that is not proportional to ΔT.

**Standard practice.** P-24: show the offset at ΔT = 0, use the gradient-reversal or quasi-static method, and measure V and T at the same points.

**Strongest reading.** ΔV contains a large unexplained component; whether it is constant is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 7; p. 23; C-006
- **Would settle it:** ΔV recorded at ΔT = 0 before and after heating, and ΔV vs ΔT for both gradient directions.

### E-03: Effective Seebeck coefficient ~ -12 μV/K

**Claim (verbatim).** "The heterostructure also exhibited a negative effective Seebeck coefficient of ~-12 μV/K" (Abstract)

**Internal evidence.** E-01 reproduces the fit. With an offset larger than the signal (E-02), visible non-linearity, six points, no sign convention and T and V taken at the plates, the slope is a property of the whole plate-contact-specimen circuit at the time of measurement. "Effective" signals that it is not a material coefficient; the abstract attaches it to the heterostructure.

**Strongest reading.** The plate-to-plate open-circuit voltage falls by ~490 μV as the plate ΔT rises to ~40 °C; a linear fit gives -12.4 ± 1.6 μV/K.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-02
- **Basis:** paper: Fig. 7; p. 23
- **Would settle it:** a Seebeck measurement with thermocouples and voltage leads on the specimen faces, with offset and reversal checks.

### E-04: Consistent with heavily doped n-type Si

**Claim (verbatim).** "consistent with a heavily doped n-type-Si-based thermoelectric response." (Abstract; similar wording p. 23 and Conclusions)

**Internal evidence.** The doping is not measured (A-02). The paper's own forward RA/L (95 Ω m, B-02) would correspond to nearly undoped Si if read as a Si resistivity. The sign depends on the unstated ΔV convention; with the voltmeter's positive lead on the cold (Al) plate, as the bias wiring suggests, a negative slope is what electrons diffusing to the cold side give.

**Literature.** In a compilation for n-type (phosphorus-doped) Si single crystals at 300 K, measured total Seebeck magnitudes are ≈ 1250 μV/K at 1.6 × 10¹⁷ cm⁻³ and ≈ 680 μV/K at 7 × 10¹⁸ cm⁻³, earlier measurements plotted with them fall to ≈ 400 μV/K near 2 × 10¹⁹ cm⁻³, and the calculated curve reaches ≈ 200 μV/K at 10²⁰ cm⁻³ (C-001, Fig. 4, magnitudes read from the plot). -12 μV/K is roughly 15 to 100 times smaller than these. [25], cited for the sign, concerns lightly doped n-Si nanowire arrays and reports S enhanced up to ~3× over bulk Si (abstract only, C-008). So the magnitude is not that of n-Si. It would be consistent only if the Si carried a few per cent of the plate ΔT, which is in fact what the contact-dominated ΔT implies (F-01), but then the number is not a Seebeck coefficient of the heterostructure and the paper does not make that argument.

**Alternatives.** Offsets (E-02); contacts and leads.

**Strongest reading.** A negative slope is consistent with electron-dominated thermopower if the sign convention is as assumed; the magnitude cannot be compared with n-Si, and "heavily doped" is not shown. The claim holds only in this narrower form (sign only).

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-03
- **Basis:** paper: Fig. 7; Table 1; C-001; C-008
- **Would settle it:** the doping level of the Si and a specimen-face Seebeck measurement to compare with published n-Si values.

### E-05: Flattening means approach to a steady state

**Claim (verbatim).** "the scatter and partial flattening of the response at larger temperature differences indicated that the system was approaching a steady-state plateau under conditions where both the Seebeck response and ΔT vary only weakly." (p. 23)

**Internal evidence.** Fig. 7 plots ΔV against ΔT, not against time; reaching a steady state would cluster points at one ΔT, not flatten ΔV vs ΔT. Flattening of ΔV at changing ΔT means the slope changes, i.e. the response is not linear, which undercuts a single Seebeck coefficient.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7
- **Would settle it:** ΔV and ΔT plotted against time for the same run.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Phase 7 change: E-04 moved from Unsupported to Partially Supported (see 07_verification.md, correction 6)
- Claims that other groups depend on: E-03 (F-04)
- Registry changes made in this phase: none
