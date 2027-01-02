# Group A: samples, method and calibration

### A-01: parts-per-million resonator technique

**Check.** Figs. 2 and 3 resolve kHz shifts on 3.5 GHz, about 1 ppm. The paper does not give L_K or λ(0) of any sample, so the corresponding fractional change in λ cannot be computed; the frequency resolution is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** kHz-level frequency shifts on GHz resonators are visible in the data.

### A-02: L_K proportional to λ²

**Check.** Standard local London result; holds for film thickness and current distribution as assumed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Textbook local-limit proportionality.

### A-03: prefactor of Eq. 1

**Claim (verbatim).** "LK = µ0 l λ2 /(2wt)" (p.2, Eq. 1)

**Internal evidence.** Asserted. Reviewer derivation from the London equation, E = ∂(µ0 λ² j_s)/∂t: the voltage is V = lE = µ0 λ² (l/wt) dI/dt, so L_K = µ0 λ² l/(wt) for a uniform current. The paper's own constitutive relation, j_s = p_s/(µ0 e λ²) (p.4), with dp_s/dt = eE, gives the same. Eq. 1 is smaller by 2. The right axis of Fig. 2C (74 nm² per fH) equals 2wt/(µ0 l) for device KI23, so the factor is carried into the plotted δλ².

**Literature.** The method paper [C-005] writes the electromagnetic energy as the volume integral of j·A, without the factor one half, before equating it to L_K I²/2 (its Eq. 21); this is the likely place the 2 enters.

**Alternatives.** A convention with n_s counting pairs changes the symbols but not µ0 λ² l/(wt).

**Standard practice.** P-13, P-15.

**Strongest reading.** L_K ∝ λ², with absolute δλ² values on Figs. 2C and 3G too large by a factor of 2. Exponents are unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 1, p.4 constitutive relation, Fig. 2C
- **Would settle it:** a statement of the derivation, or corrected axes.
- **Summary:** The London equation gives µ0λ²l/(wt), twice Eq. 1.

### A-04: five samples in the bulk thickness range

**Check.** Table I lists five devices of 82–289 nm. That these are bulk-like is the usual expectation; no Tc is reported for any of them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Table I matches the text.

### A-05: probe power low enough to avoid nonlinearity

**Claim (verbatim).** "The data are taken at 0.2 fW at the resonator input — a low power corresponding to as few as 40 photons — to mitigate nonlinear effect." (p.3)

**Internal evidence.** The power is low, but the paper's own power sweeps still move the frequency there. Read from Fig. 7A (if its power axis is also at the resonator input), KI18 shifts by about 1 ppm (3 kHz, about twice the error) between 0.13 and 0.25 fW, and by 1.3 ppm more by 0.5 fW. KI18 is one of the temperature-sweep devices. For KI23, the device of Fig. 2, the lowest plotted power is 1.3 fW (0.2 ppm), so the effect at 0.2 fW is probably below one error bar. The current at 0.2 fW is not pinned down: 40 photons with E = L0 I²/2 gives 0.26 µA, while the Fig. 7 calibration for KI23 gives about 0.05 µA.

**Literature.** In the nodal picture a Doppler energy from the probe changes the low-temperature law [C-001].

**Alternatives.** The shift at fixed power may add only a temperature-independent offset; nothing shows this, and Fig. 3G curves change shape with T.

**Standard practice.** A temperature sweep repeated at two or more powers (P-7). None is shown.

**Strongest reading.** The low probe power reduces nonlinearity; it is not shown to remove it from the temperature data.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.3, Fig. 7A
- **Would settle it:** δλ²(T) at several probe powers, including one ten times lower.
- **Summary:** The low power mitigates but is not shown to remove nonlinearity; Fig. 7A shows some devices still power-dependent near 0.2 fW.

### A-06: thermalisation to 9 mK

**Claim (verbatim).** "Efficient thermalization is evident from the consistent temperature-dependent changes observed in the kinetic inductance even down to 9 mK" (p.6)

**Internal evidence.** In Fig. 2 the shift changes monotonically from −1 kHz at 9 mK to −4 kHz at 19 mK, with error bars of ±0.75 kHz. A constant below 20 mK gives χ² = 17 for 10 degrees of freedom. The tunnel-junction thermometry mentioned is not shown.

**Alternatives.** Electrons warmer than the fridge would flatten the curve; the lowest few points could hide this within their errors.

**Standard practice.** An independent electron thermometer (P-18).

**Strongest reading.** The sample responds to temperature down to roughly 12 mK.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2A, Methods p.6
- **Would settle it:** noise or tunnel-junction thermometry in the same cooldown.
- **Summary:** The response is resolved to about 12 mK, not clearly to 9 mK.

### A-07: aluminium control saturates

**Check.** The plotted Al points, read from the vector graphics, are flat within about 1 kHz from 19 to 200 mK and then follow the drawn BCS curve.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Al data are flat at low T and follow the BCS curve.

### A-08: sheet resistance matches DC transport

**Check.** The DC measurement is not shown, so the agreement cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Would settle it:** the DC value with its uncertainty.
- **Summary:** DC data are not given.

### A-09: current formula valid for all coupling regimes

**Claim (verbatim).** "This result is valid for all coupling regimes: under-coupled, critically coupled, and over-coupled, as long as the resonator is driven on resonance and remains in the linear regime." (p.8)

**Check.** Eq. 7 puts the on-resonance dip at 2Q_l/Q_c, so ω/Q_c is the coupling rate into each direction of the feedline. With that definition, input-output theory gives Eq. 10 and Eq. 11 for any coupling ratio. A separate point, outside this claim: Eq. 13 sets the energy to L0 I²/2, while the equivalent L0 = 2.8 nH of a quarter-wave resonator goes with the energy π² L0 I²/32 for the peak antinode current, so quoted currents may be low by a factor of about 1.27. Exponents are unaffected. Whether the fitting software uses the same Q_c definition as Eq. 7 was not checked.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Eq. 11 follows for any coupling ratio with Q_c as Eq. 7 defines it.

## Group A summary

- Verdicts: 5 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none directly
- Registry changes made in this phase: none
