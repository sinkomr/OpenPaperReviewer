# Group C: Temperature dependence of transport and coercivity (3 µm bar, x = 0.051)

### C-01: Rxx decreases with temperature

**Claim (verbatim).** "One finds that Rxx decreases with increasing temperature" (Sec. III A, p. 5; Fig. 4a, 4d)

**Check.** Fig. 4d: Rxx(0) ≈ 19.5 kΩ at 1.6 K falling to ≈ 17.4 kΩ at 13.8 K (−11 %, reading uncertainty ±0.05 kΩ); the same device in Fig. S2c. The decrease holds at all seven temperatures. No error bars are drawn, but the trend is far larger than the reading uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 4d shows a monotonic 11 % decrease between 1.6 and 13.8 K.

### C-02: "Semiconducting behaviour"

**Claim (verbatim).** "The decreasing trend implicates semiconducting behaviour." (Fig. 4 caption, p. 5)

**Check.** As a description (dR/dT < 0) this holds. The label should not be read as a gap: the seven points of Fig. 4d are linear in ln T (R = 20.02 − 0.985 ln T kΩ, rms residual 0.018 kΩ, R² = 0.9994), while a straight line in T leaves an rms residual of 0.18 kΩ and an Arrhenius fit gives an activation energy of ≈ 0.2 K (0.02 meV), some four orders of magnitude below the bulk gap of (Bi,Sb)2Te3, which is of order 0.1–0.3 eV (the gap value is recalled, not checked in this run; the fits are calculations on points read to ±0.05 kΩ). The consequence for the Fermi-level claim is discussed in G-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** dR/dT < 0 as a description; the label carries no gap information.

### C-03: Bc vanishes "between 8 and 10 K"

**Claim (verbatim).** "Between 8 and 10 K Bc vanishes" (Sec. III A, p. 5; Fig. 4e)

**Check.** Fig. 4e has points at 1.6, 2.6, 5.2, 7.3, 10.3, 12.2 and 13.8 K with Bc ≈ 125, 80, 25, ≈ 7, 0, 0, 0 mT (±3 mT). The data therefore bracket the vanishing between 7.3 K (non-zero) and 10.3 K, not 8 and 10 K. How Bc is set to zero when the loop closes (zero-crossing of Rxy is ill-defined for a closed loop, P-11) is not described.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4e
- **Would settle it:** Finer temperature steps between 6 and 11 K and the Bc definition.
- **Summary:** The data place the vanishing between 7.3 and 10.3 K, wider than quoted.

### C-04: Bc vanishing "marks the transition"

**Claim (verbatim).** "which marks the transition from the ferromagnetic to the paramagnetic state, assuming that Rxy is proportional to the magnetization M of the sample" (Sec. III A, p. 5)

**Internal evidence.** The next sentences of the paper say that coercivity is governed by domain-wall pinning, anisotropy and thermal activation, citing [29]–[31], and that "Bc vanishing can not be directly associated with the transition from ferromagnetic to paramagnetic behaviour in the magnetization M". Rxy in a disordered magnetic conductor is also not proportional to M in general (it depends on Rxx), which the assumption in the claim does not take up. No magnetisation measurement or Curie temperature is given.

**Alternatives.** Thermally activated switching (superparamagnetic blocking) closes a loop at a temperature below the Curie temperature.

**Standard practice.** Tc from Arrott plots or AHE extrapolation (P-26).

**Strongest reading.** The Rxy hysteresis closes between 7.3 and 10.3 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III A p. 5 (the paper's own caveat)
- **Would settle it:** M(T) and Arrott plots, or the AHE magnitude extrapolated to zero.
- **Summary:** The paper itself says Bc → 0 cannot be identified with the transition.

### C-05: Transition "observed and discussed"

**Claim (verbatim).** "the transition from ferromagnetic to paramagnetic behaviour in Rxy with increasing temperature is observed and discussed with respect to the difference between coercivity in a Hall measurement and general ferromagnetic order" (Conclusion, pp. 8–9)

**Internal evidence.** Fig. 4b–e and Fig. S2c show the hysteresis in Rxx and Rxy shrinking with T and the loop closing by 10.3 K, and the text weighs coercivity against order (p. 5). The claim says "behaviour in Rxy", and that it is "observed and discussed", which is what the paper does; it does not claim to have determined Tc.

**Literature.** [29]–[31] (permanent-magnet literature) are used for the general point that coercivity is not the order parameter; I did not open them, which does not affect this narrow statement.

**Alternatives.** See C-04, C-06; the claim as worded already contains them.

**Standard practice.** Transport-only identification of a magnetic transition is acceptable if labelled as such (P-26).

**Strongest reading.** Loss of Rxy hysteresis with temperature is observed and its relation to magnetic order is discussed, with explicit caveats; no transition temperature is established.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b–e; Sec. III A p. 5
- **Summary:** The observation and the caveated discussion are both in the paper; no Tc is claimed.

### C-06: "Paramagnetic" above 10 K

**Claim (verbatim).** "Above 10 K the sample is behaving paramagnetic in Rxy , which is apparent from the non-linearity at low magnetic fields in Fig. 4(c)." (Sec. III A, p. 5; Fig. 4c)

**Internal evidence.** In Fig. 4c at 13.8 K the Hall curve still rises steeply and saturates by ≈ 0.3 T at ≈ 130 Ω, about 55 % of the 1.5 K amplitude (230 Ω); the ordinary Hall slope is added on top. A nonlinear, saturating Rxy(B) with no resolvable hysteresis is expected for a paramagnet with a large susceptibility, but also for a ferromagnet with hysteresis narrower than the field step, or for superparamagnetic clusters. The field step and sweep rate are not given.

**Alternatives.** Short-range or cluster order above Tc; closed loops because of thermally activated switching (see C-04).

**Standard practice.** Distinguishing paramagnetism requires M(B,T) or Curie-Weiss behaviour of the AHE (P-26).

**Strongest reading.** No hysteresis is resolved above ≈ 10 K and the AHE persists as a nonlinear, saturating response; its magnetic nature is not identified.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Would settle it:** The AHE amplitude vs T against a Curie-Weiss form, or SQUID M(T).
- **Summary:** Loss of hysteresis is shown; calling the state paramagnetic is not tested.

### C-07: The Rxx(T) behaviour in the literature, with EF in the gap [28]

**Claim (verbatim).** "Such a temperature dependence has been previously reported for strongly disordered CBST films, where the Fermi energy is located within the bulk band gap [28]." (Sec. III A, p. 5)

**Internal evidence.** The sentence is the only support offered for reading Fig. 4d as an EF-in-gap indicator.

**Literature.** [28] Guo et al., RSC Adv. 11, 13964 (2021) (C-005): the publisher host was blocked, so only the record and a landing-page summary were reached; the summary says the study concerns negative magnetoresistance in sputtered Cr-doped (Bi1−xSb x)2Te3 films, largest when the Fermi level is gated near the charge neutral point, attributed to charge puddles from composition fluctuations. Whether [28] reports an Rxx(T) of this type, and what criterion it uses to place EF in the gap, was not checked. If it does, the cited films are sputtered, a different system.

**Alternatives.** See G-01.

**Standard practice.** A citation for a diagnostic should give the criterion used there (P-24, P-25).

**Strongest reading.** Not determinable.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. III A p. 5; C-005
- **Would settle it:** The Rxx(T) data and EF argument of [28].
- **Summary:** [28] could not be read beyond its summary page.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-01, C-02, C-03, C-07 (G-01)
- Registry changes made in this phase: none
