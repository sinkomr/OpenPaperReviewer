# Phase 3: Group A

### A-01: In phase or antiphase

**Check.** Rederived from Ω = A cos(2πF/B − Φ): M = −A(2πF/B²) sin x and ε = A(2πF/B)(∂lnF/∂σ) sin x, so the relative sign is that of ∂lnF/∂σ. Matches Eqs. 1–2 (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1, 2, 12
- **Summary:** Follows from the stated thermodynamic potential.

### A-02: Quadrature predicted by theory

**Claim (verbatim).** "Equations (1) and (3) predict a relative phase shift of ±𝜋/2 between the magnetostrictive coefficient and magnetization." (Sec. I, p. 2)

**Internal evidence.** Rederivation: dε/dB = −A(2πF)²/B³ (∂lnF/∂σ) sin(x + π/2), and the Maxwell relation ∂ε/∂B = ∂M/∂σ gives the same leading term. Relative to M the phase is ±π/2. Corrections from the field dependence of the amplitude are of order B/(2πF), about 0.004π here (D-04).

**Literature.** Standard LK thermodynamics; the ZrSiS preprint of ref. [15] states the same π/2 term [C-004].

**Alternatives.** A stress dependence of the amplitude adds a phase of order (B/2πF)(∂lnA/∂lnF), small unless that derivative is of order tens.

**Standard practice.** Derivation shown (P-4).

**Strongest reading.** The prediction holds as written for the leading term.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1–4, 12; C-004
- **Summary:** Quadrature follows from the Maxwell relation and the LK form.

### A-03: Amplitude gain factors

**Check.** Dividing Eq. 3 by Eq. 1 gives (2πF/B)∂lnF/∂σ and by Eq. 2 gives 2πF/B². The stated factors are right apart from the stress derivative, which carries units.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. 1–3
- **Summary:** Factors follow from differentiation.

### A-04: Numerical differentiation

**Claim (verbatim).** "This sensitivity cannot be reproduced simply by numerically differentiating a less-sensitive magnetostriction trace." (Sec. I, p. 2)

**Internal evidence.** Asserted; no comparison of a differentiated magnetostriction trace with the ME signal, and no magnetostriction data on this crystal.

**Literature.** None cited for the statement.

**Alternatives.** Differentiating a trace whose noise is below the oscillation amplitude recovers the derivative; differentiation amplifies high-frequency noise but does not erase information.

**Standard practice.** Would need both traces and a noise comparison.

**Strongest reading.** When the oscillation is below the noise floor of a dc strain measurement, differentiating it cannot recover it; modulation with lock-in detection improves signal to noise.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. I, p. 2
- **Would settle it:** A noise-floor comparison on one sample.
- **Summary:** True as a noise argument, not as a general statement; no comparison shown.

### A-05: ZrSiS comparison

**Check.** The preprint of ref. [15] reports the lowest onset field and the most frequencies in the composite ME signal among five probes on one ZrSiS crystal [C-004]. Published version not opened.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-004
- **Summary:** The cited study reports both statements.

### A-06: V_ME preserves frequency and phase

**Claim (verbatim).** "𝑉ME closely tracks (𝜕𝜖 𝑖 /𝜕𝐵)ac and therefore preserves its frequency and phase in quantum oscillations." (Sec. II, p. 2)

**Internal evidence.** Eq. 5 is asserted. No lock-in reference phase, ac frequency, quadrature (Y) channel, control sample or comparison with a dilatometer is given (P-18, P-19). Eq. 5 also omits the ac field amplitude and the plate thickness, so its two sides do not have the same units. The one available internal test of "frequency" is against M on the same crystal: 157.05 T against 159.10 T (Table I).

**Literature.** The method paper of ref. [15] writes Vx, its real part, as a stress-derivative signal under clamping and argues, but does not calibrate, its phase [C-004].

**Alternatives.** Phase of the 1 Oe drive coil, lock-in or preamplifier phase, eddy-current pickup in a metallic sample, field-sweep lag from the lock-in time constant (an additive field offset shifts both fitted F and φ), and strain from bonding shifting F. None is excluded by data shown.

**Standard practice.** A phase calibration normally shows the reference phase, the Y channel, and independence of ac frequency and sweep direction (P-7, P-13, P-20). The claim needs at least the sweep-direction and Y-channel checks.

**Strongest reading.** V_ME shows quantum oscillations with a clear single period near 157 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2, Eq. 5; Table I; C-004
- **Would settle it:** V_ME recorded on up and down sweeps at two ac frequencies with both lock-in channels, plus a reference sample of known phase.
- **Summary:** Phase and frequency fidelity of the ME chain is asserted, not tested, and the headline phase depends on it.

### A-07: Sign calibration

**Check.** "Calibrated beforehand" with no data, reference sample or procedure (P-13). The sign decides whether the shift is +π/2 or −π/2.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. II, p. 2
- **Would settle it:** The calibration trace on a sample of known magnetostriction sign.
- **Summary:** No calibration data are shown.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-06
- Registry changes made in this phase: none
