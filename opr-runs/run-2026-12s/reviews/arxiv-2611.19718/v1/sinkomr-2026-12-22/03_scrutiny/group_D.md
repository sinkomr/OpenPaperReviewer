# Group D

### D-01: Steep fall and saturation

**Check.** Fig. 4b: 187 → 176 µA from 1.6 to 10 K, then a fall to 18 µA at 50 K. Fig. 5 at 35 K gives a different IC (E-03), which does not alter the shape of the series measured in one way.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 4b.

### D-02: Linear extrapolation to 53 K

**Check.** A least-squares fit of the Fig. 4b points from 20 to 50 K gives −3.9 µA/K and a zero at 52.5 K; residuals up to 8 µA show slight upward curvature. It agrees with the zero-resistance temperature of Fig. 3b.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed; the comparison is with the zero-resistance point.

### D-03: Steeper than Ambegaokar–Baratoff, SNS-like

**Claim (verbatim).** "The measured falloff is far steeper than Eq. (2) for any choice of that temperature, and it resembles instead the proximity behavior of an SNS weak link." (III-B)

**Internal evidence.** IC(35 K)/IC(1.6 K) = 0.34; Eq. (2) with a gap closing near 52–89 K stays well above that. The SNS resemblance is asserted: no SNS form is fitted.

**Literature.** Eq. (2) is the standard result [C-009]. [C-006] fits He-FIB YBCO IC(T), including low-temperature saturation, with a diffusive SNS model. [C-005] uses a (1−(T/Tc)^2)^2 form for its SNS device.

**Alternatives.** d-wave tunnelling and thermal fluctuations also change IC(T); not discussed.

**Standard practice.** P-19.

**Strongest reading.** IC falls faster than the s-wave Ambegaokar–Baratoff form.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; C-006; C-009
- **Would settle it:** Fit a de Gennes or Usadel SNS form to Fig. 4b.
- **Summary:** The contrast with Eq. (2) holds; SNS-likeness is not tested.

### D-04: Barrier at the MIT with hopping

**Claim (verbatim).** "We attribute this behavior to a barrier at the metal insulator transition, where hopping conduction through localized states is active at finite temperature and freezes out on cooling." (Abstract; III-B; IV)

**Internal evidence.** The support is the plateau (B-02; Fig. 3b has no upturn, and the rise is only in IV-derived R), a sheet-resistance estimate with an assumed length (D-05), the shape of IC(T) and a 16% rise in a fitted R (D-06). No hopping law, activation energy or dose series is shown. The estimate has one junction.

**Literature.** [C-007] is a theory of localized states, not a measurement on this system. [C-006] accounts for a steep fall and saturation of IC with a diffusive SNS model without hopping. [C-004] attributes saturation in similar junctions to a narrower, more resistive barrier.

**Alternatives.** (a) A diffusive SNS link whose coherence length exceeds L at low T saturates without any change of transport mechanism. (b) A nanoscale-inhomogeneous barrier with parallel metallic channels. (c) Thermal fluctuations at high T. None is excluded. Variable-range hopping needs many localized sites along the path, which is hard to have across a barrier of about 1 nm.

**Standard practice.** P-7, P-19, P-20.

**Defence check.** The authors can reply that this is offered as an attribution: the few-ohm R is within a factor of two of 10 kΩ/sq if the barrier is under 3 nm [C-005], R rises on cooling (Fig. 4b), IC saturates and the IV is not hysteretic. These are compatible with the picture, but none separates it from a diffusive SNS link, and no narrower statement about hopping or the transition is established.

**Strongest reading.** IC saturates at low T in a few-ohm barrier; the mechanism is a hypothesis.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 3b, 4b; III-B; C-006
- **Would settle it:** R(T) of the barrier below TC with IC suppressed, on a dose and length series, tested against exp[(T0/T)^(1/3 or 1/4)] and against Usadel SNS fits.
- **Summary:** No measurement separates hopping at the MIT from an ordinary SNS link.

### D-05: Sheet-resistance placement

**Claim (verbatim).** "The barrier is about 1 nm long along the current and 4 µm wide, or 2.5 × 10−4 squares, which puts the transition at a few ohms. That is where these junctions sit." (III-B)

**Internal evidence.** Arithmetic: 1 nm/4 µm = 2.5×10^-4 squares, and 10 kΩ × that = 2.5 Ω. The length is assumed. 5 Ω corresponds to 20 kΩ/sq at L = 1 nm, 6.7 kΩ/sq at 3 nm and 1.3 kΩ/sq at 15 nm, so the side of the transition changes with L.

**Literature.** The abstract of [C-001] does not give 10 kΩ/sq (full text not read); [C-008] abstract does not either. [C-005] quotes a barrier width below 3 nm; [C-006] estimates about 15 nm for its devices.

**Standard practice.** P-20.

**Strongest reading.** The barrier is within an order of magnitude of the 2D criterion if L is 1–15 nm.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: III-B; C-005; C-006
- **Would settle it:** Barrier length from microscopy or ion-damage simulation for this dose and film.
- **Summary:** The conclusion rests on an unmeasured length.

### D-06: R rise as hopping signature

**Claim (verbatim).** "The weak increase of R on cooling in Fig. 4(b), from about 4.3 Ω at 50 K to 5 Ω at 1.6 K, is the expected signature of the hopping channel freezing out." (III-B)

**Internal evidence.** The 4.3 → 5 Ω rise is in an R that the stated fit does not reproduce (C-01); 1–2 mV slopes also rise, 4.35 → 5.9 Ω. A parallel hopping channel that closes on cooling would give such a rise and a low-temperature saturation, so the shape is compatible with the picture. It does not single it out: no hopping law is fitted and no alternative is tested.

**Literature.** [C-007] does not concern this system.

**Alternatives.** Gap-like or interface structure in the IV, a change in RSJ curvature as IC grows, or heating.

**Standard practice.** P-19.

**Strongest reading.** R determined from the IV rises modestly on cooling to about 15 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b
- **Would settle it:** Barrier R(T) measured independently of IC, fitted with hopping and other forms.
- **Summary:** A modest rise in a model-dependent R is compatible with hopping but does not identify it.

### D-07: Hopping shunt and lack of hysteresis

**Claim (verbatim).** "The hopping channel also shunts the junction internally, which is why the IV characteristics are not hysteretic." (III-B)

**Internal evidence.** Asserted. No capacitance or βC is given.

**Literature.** [C-003] finds non-hysteretic devices on MgO and LSAT with βC about 0.8 (C about 0.15 pF), and a hysteretic one on SrTiO3 with βC 2.8, without invoking hopping.

**Alternatives.** Small capacitance: βC = 2πIC R²C/Φ0 is 0.14 for C = 10 fF and about 2 for 0.15 pF; heating also affects it. C is unknown.

**Strongest reading.** The IV series is shown without a stated sweep direction.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: III-B; C-003
- **Would settle it:** Up and down sweeps and a capacitance estimate.
- **Summary:** Non-hysteresis does not require an internal hopping shunt.

## Group D summary

- Verdicts: 2 Supported, 1 Partially Supported, 4 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-04, D-05
- Registry changes made in this phase: none
