# Phase 3: Group B, Third-harmonic observation and comparisons

### B-01: Third-harmonic signal is observed

**Claim (verbatim).** "We report the observation of substantial third-order nonlinear transport in a trilayer 1T′-MoTe2 superconductor within its percolative transition regime" (abstract, p.1)

**Internal evidence.** V3ω reaches about 180 µV at 5 µA (Figs. 1(d), 2(a)), against a first harmonic of about 1.5 mV (Fig. 1(c)), and it falls with temperature and field. Fig. 1(d) is reproduced within about 15% from the first harmonic of Fig. 1(c) alone (figures/harmonic_consistency.png), so the signal is real and tied to the nonlinear I–V.

**Literature.** A third harmonic from nonlinear superconducting transport was proposed as a probe long ago [C-002].

**Alternatives.** Lock-in or contact artefacts are unlikely to account for a signal that agrees with the 1f curve. That agreement does not identify the cause of the nonlinearity (see F-02).

**Standard practice.** A linear reference resistor to show the 3f floor of the setup (P-4) would be good to have, not essential.

**Strongest reading.** A large third-harmonic voltage is measured in the resistive transition of one device.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1(c),(d), 2(a)
- **Summary:** A large third-harmonic voltage appears where the resistance depends on current.

### B-02: Probe misalignment estimate

**Claim (verbatim).** "probe misalignment effect is estimated to be 6% from the ratio of longitudinal to transverse voltages" (results, p.2)

**Internal evidence.** From the vector paths of Fig. 1(c), V⊥/V∥ = 1.08 at 0.5 µA, 0.74 at 1 µA, 0.31 at 2 µA, 0.17 at 3 µA, 0.097 at 5 µA and 0.057 at 10 µA. A 6% figure is what the data give at the highest currents, not below them. Fig. 1(d) corrects V⊥3ω with this single factor. The V⊥3ω maximum near 7.5 µA lies where the first-harmonic ratio is about 0.065, so it is little affected; below about 5 µA the correction is uncertain.

**Literature.** Not applicable.

**Alternatives.** A current path that redistributes as superconducting regions switch would give a current-dependent mixing ratio and an apparent transverse third harmonic without any intrinsic Hall response.

**Standard practice.** Mixing should be evaluated at each current, temperature and field.

**Strongest reading.** At high current, far into the resistive state, the geometric mixing is about 6%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1(c)
- **Would settle it:** Current-dependent mixing subtraction, or field-antisymmetrized and reciprocal-contact measurements.
- **Summary:** The 6% figure holds at the highest currents only; the transverse-to-longitudinal first-harmonic ratio runs from about 100% to 6% with current.

### B-03: Comparison of longitudinal response

**Claim (verbatim).** "The longitudinal nonlinear response is substantially larger than in WTe2 [19] and CoNb3S6 [31]" (results, p.2)

**Internal evidence.** No metric is named. The present peak is about 0.18 mV at 5 µA.

**Literature.** Mi et al. report a peak V3ω of 0.92 mV at 1.74 mA in a bulk CoNb3S6 flake [C-001], larger in volts; per I³ the present device is far larger. Ye et al. say their longitudinal third harmonic is small beside the Hall one and may be thermal [C-008].

**Alternatives.** Raw voltages and V/I³ scale with geometry, resistance and current density, so a difference need not reflect a material property.

**Standard practice.** A geometry-normalized susceptibility, such as E3ω/E³.

**Strongest reading.** Per cubed current (about 1.4×10¹² against 1.7×10⁵ V/A³), this device gives a much larger V3ω than the CoNb3S6 flake; no such comparison with WTe2 was made.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.2; C-001; C-008
- **Would settle it:** A table with the normalized quantity, geometry and values for each material.
- **Summary:** True per cubed current against CoNb3S6; the paper names no metric, raw voltage is larger in CoNb3S6, and WTe2 is not compared.

### B-04: Comparison of Hall response

**Claim (verbatim).** "the nonlinear Hall response is comparable to that in quantum Hall systems attributed to strong e–e interactions [33], and greatly exceeds values in other well-studied materials [16, 19, 20]" (results, p.2)

**Internal evidence.** No numbers or normalization are given. V⊥3ω (up to about 29 µV) is corrected with one mixing factor that Fig. 1(c) shows is wrong at low current (B-02).

**Literature.** The quantum Hall source, read at abstract level, reports a cubic Hall plateau in graphene attributed to e–e interaction; no values were available to compare [C-009].

**Alternatives.** Mixing of V3ω∥ through an inhomogeneous current path.

**Standard practice.** Normalized susceptibility and symmetry checks.

**Strongest reading.** A transverse third harmonic a few times smaller than the longitudinal one is measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** B-02
- **Basis:** paper: p.2, Fig. 1(c),(d)
- **Would settle it:** Values in a common normalized unit, after a current-dependent mixing subtraction.
- **Summary:** No values are given, and the Hall signal is not separated from longitudinal mixing.

### B-05: Interaction-driven enhancement

**Claim (verbatim).** "These results indicate a pronounced enhancement of nonlinear transport driven by strong e–e interactions" (results, p.2)

**Internal evidence.** Nothing in the paper varies or measures interaction strength.

**Literature.** Superconducting nonlinear I–V arises from several mechanisms, including inhomogeneity [C-004].

**Alternatives.** Critical-current breakdown of percolative paths, vortex motion, self-heating.

**Standard practice.** A tested mechanism, not a magnitude comparison.

**Strongest reading.** The nonlinearity is large and occurs in the superconducting transition.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-04
- **Basis:** paper: p.2, Fig. 1(c),(d)
- **Would settle it:** A measurement that changes interaction strength with the I–V shape held fixed.
- **Summary:** A size comparison cannot identify electron–electron interaction as the cause.

### B-06: Hall signals track superconductivity

**Claim (verbatim).** "Third-order Hall responses were also characterized as functions of excitation current, temperature, and magnetic field (see Fig. S10 of [42]). These signals also exhibit a clear correspondence with the onset of percolative superconductivity" (p.5)

**Internal evidence.** Only Fig. 1(d) shows a transverse signal, at one temperature.

**Literature.** Not applicable.

**Alternatives.** Longitudinal mixing (B-02).

**Standard practice.** Show the data.

**Strongest reading.** A transverse third harmonic exists at base temperature.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.5; ref. [42]
- **Would settle it:** Fig. S10.
- **Summary:** The data are only in the supplement.

### B-07: Low-current limit

**Claim (verbatim).** "the cubic scaling does not extend to zero current because both the first- and third-order longitudinal voltage signals become extremely weak at base temperature under very small excitation currents (I <∼ 1µA), where the sample is considered to be deep in the SC state" (results, p.2)

**Internal evidence.** Fig. 1(c) gives V∥ = 54 µV at 1 µA (54 Ω, far above the 2 Ω residual value) and Figs. 1(d), 3(c) give V3ω = 12–14 µV. Signals of this size are clearly resolved in the plots; Fig. 2(a) gives only about 3 µV there. A third-order expansion should become exact as I→0, so weakness alone does not explain a breakdown there.

**Literature.** Not applicable.

**Alternatives.** No true low-current perturbative regime may exist: the nonlinearity may be a threshold (critical current) effect.

**Standard practice.** State the noise floor and show the data.

**Strongest reading.** Both signals decrease toward zero current.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 1(c),(d), 3(c)
- **Would settle it:** Low-current 1f and 3f data with noise floor, on log–log axes.
- **Summary:** At 1 µA the resistance is 54 Ω and V3ω/V1ω about 0.2, well above the residual value.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 3 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-02, B-03, B-04
- Registry changes made in this phase: none
