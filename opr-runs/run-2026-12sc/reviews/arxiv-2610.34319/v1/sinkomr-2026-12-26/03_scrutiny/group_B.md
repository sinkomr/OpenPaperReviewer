# Phase 3: Group B, Current-voltage analysis

### B-01: transport described by AH theory

**Claim (verbatim).** "Its transport properties are well described by the Ambegaokar-Halperin theory of phase fluctuations" (Abstract)

**Internal evidence.** Fig. 2(b) fits follow the data below about 0.2 to 1 mV (the upper limit rising with temperature), while the curves run to 75 mV; at several temperatures the data leave the fit just above the fitted window, and at 0.45 K the fit departs from the points in the foot. R(T) is not fitted. γ and I_c are both free at each temperature. Read from Fig. 2(c), γ = 140, 70, 42 at 0.45, 0.9, 1.5 K, so γT = 63 K at all three (E_J/k_B = 31.5 K); the paper does not say whether this was imposed.

**Literature.** The AH result is for one overdamped junction with thermal noise [26, not opened]. Klemencic et al. analyse phase slips in BDD microbridges [C-009].

**Alternatives.** Flux creep in a 3D granular film, a spread of junction critical currents, or self-heating (50 ms pulses) can also round the foot of an I-V curve; no pulse-width or power-law test is shown.

**Standard practice.** A junction count, fit windows, parameter covariance and a pulse-width test (P-4, P-10).

**Strongest reading.** The low-voltage rounding of the I-V curves can be parametrized by the AH form.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a-c); paper: p. 5
- **Would settle it:** Fit R(T) and I-V with one network model with a stated junction count and fixed relation between γ and I_c.
- **Summary:** Only the low-voltage part of I-V is fitted, with two free parameters per temperature.

### B-02: rounding as thermal phase slips

**Claim (verbatim).** "This rounding off, caused by thermally activated phase slips is characteristic of a Josephson junction" (p. 4)

**Internal evidence.** Rounding followed by an abrupt jump is seen at low T.

**Literature.** Phase slips were reported in granular BDD microbridges [C-009].

**Alternatives.** Critical-current distribution, flux creep, heating.

**Standard practice.** No discriminating test.

**Strongest reading.** The rounding is compatible with thermally activated phase slips in weak links.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(a,b); C-009
- **Would settle it:** Show the foot is unchanged with pulse width and compare with a power-law (flux-creep) form.
- **Summary:** Consistent with phase slips; other causes of rounding are not excluded.

### B-03: coupling energy from AH fit

**Claim (verbatim).** "From γ we obtain EJ/kB ~ 31 K at 450 mK, which is an effective value" (p. 5)

**Internal evidence.** γ ≈ 140 at 0.45 K gives E_J/k_B = γT/2 = 31.5 K. With I_c = 1.55 mA, the single-junction relation γ = ħI_c0/(e k_B T) implies I_c0 = γ e k_B T/ħ = 140 × 1.60×10⁻¹⁹ C × 1.38×10⁻²³ J/K × 0.45 K / 1.055×10⁻³⁴ J s = 1.3 µA, hence N = I_c/I_c0 ≈ 1200 parallel channels. N is not stated or checked against the geometry.

**Literature.** Standard relation, as the paper writes it (γ = 2E_J/k_BT).

**Alternatives.** γ lowered by a spread of critical currents rather than temperature.

**Standard practice.** Uncertainty and covariance with I_c.

**Strongest reading.** An effective fit value of order 30 K for the links probed near the voltage onset.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(c)
- **Would settle it:** State N, the fit window and the uncertainty on γ.
- **Summary:** Arithmetic is right; the value is model-dependent and has no uncertainty.

### B-04: why 31 K does not give the bulk stiffness

**Claim (verbatim).** "γ extracted from the AH fit will be strongly dominated by the links with largest Josephson coupling energies. The actual value of Js is in fact much smaller" (p. 5)

**Internal evidence.** No calculation. The two numbers are E_J ≈ 31 K (I-V) and J_s ≈ 0.5 K (fit of n_s), a ratio of about 60.

**Literature.** No source cited.

**Alternatives.** The disagreement may instead mean that J_s = 0.5 K is not the junction energy (D-03). With the grain size as cutoff, λ(0) gives 4 to 16 K, within a factor of 2 to 8 of 31 K.

**Standard practice.** A transport current and a small AC field both sample the connected backbone; a distribution large enough to give a factor of 60 needs to be shown (P-5).

**Strongest reading.** Links probed by I-V can be stronger than the average link.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 5
- **Would settle it:** A network simulation with the measured grain sizes reproducing both the I-V curves and λ(0).
- **Summary:** The factor of 60 is explained by assertion; macroscopic stiffness is also set by percolating strong paths.

## Group B summary

- Verdicts: 0 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-03
- Registry changes made in this phase: none
