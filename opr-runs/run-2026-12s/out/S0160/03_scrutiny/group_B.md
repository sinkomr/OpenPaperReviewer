## Group B: Current switching and field-free behaviour

### B-01: field-free switching of the Fe3GaTe2 bit

**Claim (verbatim).** "we demonstrate a room-temperature, field-free … spin-orbit torque … logic device utilizing a van der Waals magnet Fe3GaTe2 bit" (Abstract)

**Internal evidence.** Fig. 1g shows zero-field current loops in both asymmetric geometries with opposite polarity and none in the symmetric one. Against the 0.1 Ω scale bar the loop heights are about 0.08-0.17 (±0.02) Ω, while the field loop step in Fig. 1f is about 3.8 Ω: the current toggles about 2-5 % of the anomalous Hall signal. Figs. 3a-c are "normalized" and do not show this. The text does not state the fraction.

**Literature.** Yun et al. report a switching ratio of about 45 % for field-free switching of Fe3GaTe2 with Pt and call it partial [C-001].

**Alternatives.** Switching of a small domain region, for example where current density or nucleation is favourable, with the rest of the magnet unchanged.

**Standard practice.** P-15: the switched fraction should be reported. The claim needs it.

**Strongest reading.** A reproducible, geometry-dependent, zero-field partial reversal of a few percent of the Hall signal at room temperature.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 1f, 1g; C-001
- **Would settle it:** Unnormalized current loops on the same ohm axis as the field loop, plus Kerr images after pulses.
- **Summary:** Field-free switching is seen but only a few percent of the Hall signal; the bit is not reversed.

### B-02: geometry dependence

**Check.** Fig. 1g: no loop at 0 mT in the symmetric geometry; loops of opposite sense at 0 mT in the left and right crosses, vanishing near +1 and -1 mT. Both asymmetric currents run along +y (Fig. 1c,d), so a uniform stray field would give the same polarity in both; the opposite polarity argues against it. Amplitude is treated under B-01.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1c,d,g
- **Summary:** Opposite zero-field polarity in the two crosses is shown.

### B-03: switching current at 200 μs

**Check.** Fig. 1h points are about 2.5-3.7 mA with no clear trend. With the stated 37.6 % Pt fraction, 2 μm width and 4 nm Pt, J = 0.376 x 3.0 mA / 8.0e-11 cm2 = 1.41e7 A/cm2, not 1.3e7 (8 % high; 1.3e7 would be 2.8 mA).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1h; p. 4
- **Would settle it:** State the current used for 1.3e7.
- **Summary:** Current is as plotted; the quoted density does not quite follow from it.

### B-04: toy model of the three geometries

**Claim (verbatim).** "The distinct current switching characteristics in the three geometries can be phenomenologically understood by the toy model" (p. 3; Fig. 1i)

**Internal evidence.** Fig. 1i tilts M by HL and projects the transverse damping-like field on z, with cancellation of Heff at HL = ±1 mT. Order of magnitude: B_DL = ħ ξ J/(2 e Ms t) with assumed ξ = 0.15, J = 1.4e11 A/m2, the paper's Ms = 2e5 A/m and t = 37 nm gives 0.9 mT. Hysteretic loops still exist at HL = 200 mT, so the anisotropy field is at least about 200 mT and the tilt at 1 mT is sinθ ≲ 0.005. The z projection is then about 0.005 mT, two orders below the 0.9 mT it has to cancel; even ξ = 0.8 gives about 0.03 mT.

**Literature.** No source given for the model.

**Alternatives.** Domain-wall motion or nucleation whose chirality responds to small in-plane fields (weak intralayer DMI), which the toy model does not contain.

**Standard practice.** P-6: a quantitative model or macrospin estimate.

**Strongest reading.** The sketch gives the sense of polarity at large HL. The paper calls it phenomenological and says a more rigorous micromagnetic theory is beyond its scope (p. 3), and no headline rests on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 1g-i; p. 3
- **Would settle it:** A domain-wall or micromagnetic model that reproduces the ±1 mT cancellation with measured Ms, Hk and ξ.
- **Summary:** Within the sketched macrospin picture the ±1 mT cancellation is too large by about two orders of magnitude.

### B-05: SOT dominance despite heating

**Check.** Rests on Supplementary Sec. 3 (temperature estimate and Tc), not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** Supplementary Sec. 3; device temperature during a 200 μs, 3 mA pulse from Rxx.
- **Summary:** Heating analysis not available.

## Group B summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
