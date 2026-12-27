# Phase 3: Group C

### C-01: Transport exchange-bias shift

**Claim (verbatim).** "The field shift indicated by the blue curve corresponds to the exchange bias field determined from transport measurements [22] at a temperature of 10 K." (Sec. II, p. 8; Fig. 3(b))

**Internal evidence.** Branch peaks read at about -180 and +120 Oe (centre -30 ± 15 Oe); the branches cross, and their half-height midpoints average, near -60 Oe, where the blue line is drawn. The method is not stated.

**Alternatives.** Asymmetric tails of the two branches.

**Standard practice.** P-9.

**Strongest reading.** The transport loop is shifted toward negative field, by roughly 30 to 60 Oe.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b)
- **Would settle it:** The stated estimator with uncertainty.
- **Summary:** A negative shift is visible, but its size depends on the estimator: peak positions give about -30 Oe against the marked -60 Oe.

### C-02: Ohmic contacts

**Check.** The inset shows linear V-I for two contacts, with slopes labelled in the hundreds to about 1.2 kΩ. This supports ohmic behaviour over 0-0.15 mA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(b) inset
- **Summary:** Voltage is linear in current up to about 0.15 mA.

### C-03: No oscillation at 10 K

**Claim (verbatim).** "At 10 K, the exchange coupling is sufficiently strong that no self-oscillation effects are observed. Even at the maximum applied DC current (see the inset of Fig. 2(b)), no resistance changes attributable to the magnetic spin Hall effect (MSHE) are detected." (Sec. II, p. 8; Fig. 3(c))

**Internal evidence.** Fig. 3(c) spans 8 Ω; the 300 K modulation in Fig. 6(a-c) is about 0.14 Ω peak to peak (rms 0.05 Ω by digitisation), under 2% of that axis and smaller than the plot markers. 'The inset of Fig. 2(b)' is a dM/dH curve, not a current sweep; if the Fig. 3(b) inset is meant, it is a voltage-current check up to about 0.15 mA, not an oscillation measurement. The oscillation-relevant data at 10 K are at 0.1 mA only.

**Alternatives.** A modulation of the same size could be present and unresolved. The paper does not say whether this is the device of Fig. 6.

**Standard practice.** P-3, P-13: a null needs the same scale, device and current as the positive case.

**Strongest reading.** At 0.1 mA and 10 K, no modulation larger than a few tenths of an ohm is visible.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(c), Fig. 6
- **Would settle it:** Fig. 3(c) data with the linear background removed, on a 0.2 Ω scale, from the device of Fig. 6.
- **Summary:** No modulation is visible, but the plot scale could hide one of the 300 K size, and no current series was measured.

### C-04: AMR amplitudes of the two bilayers

**Claim (verbatim).** "the AMR amplitude at the IrMn3/Pt interface, ΔRIrMn3/Pt = R(π/2) – R(0) = 6.59 Ω is much smaller than that at the IrMn3/Py interface, ΔRIrMn3/Py = R(π/2) – R(0) = 0.0039 Ω" (Sec. II, p. 9; Fig. 3(d,f))

**Internal evidence.** Fig. 3(d), IrMn3/Py: 374.0 to 380.6 Ω, ΔR = 6.6 Ω. Fig. 3(f), IrMn3/Pt: about 319.3855 to 319.3895 Ω, ΔR = 0.004 Ω. The text gives 6.59 Ω to Pt and calls it 'much smaller' than 0.0039 Ω. Ratio 6.59/0.0039 = 1690 = 1.69e5 %, consistent with the figures once swapped.

**Alternatives.** A transposition of labels.

**Standard practice.** P-9.

**Strongest reading.** The Py device has an AMR about 1700 times that of the Pt device.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), Fig. 3(f)
- **Would settle it:** Correct the labels.
- **Summary:** The two values are swapped: Py is about 6.6 Ω and Pt about 0.004 Ω in Fig. 3.

### C-05: Origin of the Pt-sample field dependence

**Claim (verbatim).** "In contrast, the AMR observed in Fig. 3(e) originates from the rotation of antiferromagnetic spins at the surface of IrMn3 [42]." (Sec. II, p. 9; Fig. 3(e))

**Internal evidence.** In Fig. 3(e) the resistance falls about 0.09 Ω from 0 to 70 kOe, identically for [001], [011] and [010]. The angular variation at 70 kOe (Fig. 3(f)) is 0.004 Ω, more than 20 times smaller. The signal in Fig. 3(e) is therefore isotropic magnetoresistance, not AMR.

**Literature.** High-field linear negative magnetoresistance is established in ferromagnets [C-006]; reference [42] is by its abstract a review of antiferromagnet spintronics [C-026]; its full text was not read.

**Alternatives.** Ordinary or quantum-interference magnetoresistance in Pt or IrMn3, spin Hall magnetoresistance, temperature drift. Nothing in the paper excludes these.

**Standard practice.** P-3, P-15.

**Strongest reading.** The Pt bilayer has a small isotropic negative magnetoresistance and a much smaller angular term.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(e); C-006
- **Would settle it:** Angular scans in three planes and single-layer Pt and IrMn3 references.
- **Summary:** The Fig. 3(e) curves coincide for all three field directions, so they show no anisotropy to attribute to rotating surface spins.

### C-06: Proximity ferromagnetism in Pt

**Claim (verbatim).** "The AMR behavior shown in Fig. 3(f) is attributed to magnetic moments at the IrMn3/Pt interface, where platinum behaves as a nearly ferromagnetic material due to the Stoner criterion [43]." (Sec. II, p. 9; Fig. 3(f))

**Internal evidence.** Only a 0.004 Ω angular resistance variation is shown.

**Literature.** Reference [43] by its abstract concerns domain structure in wedged permalloy/FeMn bilayers and does not mention Pt [C-009].

**Alternatives.** Spin Hall magnetoresistance from Pt on a magnetically ordered layer gives a two-fold angular signal without any induced Pt moment (recollection).

**Standard practice.** P-3, P-12.

**Strongest reading.** The Pt bilayer shows a weak two-fold angular magnetoresistance.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-009; paper: Fig. 3(f)
- **Would settle it:** XMCD at the Pt edge.
- **Summary:** No measurement of a Pt moment is shown, and the cited paper is on permalloy/FeMn bilayers.

### C-07: NMSHE contributes but gives no instability at 10 K

**Claim (verbatim).** "These results indicate that the NMSHE contributes to the AMR signal but does not induce instability at this temperature." (Sec. II, p. 9)

**Internal evidence.** No thickness series, reference layer or angular decomposition is given.

**Alternatives.** The sources listed under C-05.

**Standard practice.** P-3, P-15.

**Strongest reading.** No modulation is visible in Fig. 3(e) at 0.1 mA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-05
- **Basis:** paper: Fig. 3(e,f)
- **Would settle it:** Thickness series and three-plane angular magnetoresistance.
- **Summary:** No measurement isolates a non-magnetic spin Hall contribution from the other magnetoresistance sources.

### C-08: Fig. 4(a,b) described as temperature dependence

**Claim (verbatim).** "Figs. 4(a) and 4(b) present transport measurements performed after a 70 kOe field-cooling process, showing the temperature dependence of the coercivity and exchange bias field, respectively. These results are consistent with the hysteresis-loop measurements shown in Fig. 2(c)." (Sec. II, p. 10; Fig. 4(a,b))

**Internal evidence.** Each panel shows one sharp peak at zero field over ±1000 Oe. Fig. 2(c) implies coercive fields of about 50 to 70 Oe at 75 K, which should split the peaks of the two sweeps; no splitting is resolved. They are not temperature dependences.

**Alternatives.** Point spacing too coarse to resolve a shift.

**Standard practice.** P-9.

**Strongest reading.** R(H) has a narrow low-field peak at 75 and 300 K.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,b), Fig. 2(c)
- **Would settle it:** Low-field sweeps with finer steps.
- **Summary:** Figs. 4(a,b) are two single-temperature R(H) traces in which no bias shift or coercive splitting can be read.

### C-09: Threshold precursor at 300 K

**Claim (verbatim).** "However, at T=300 K a weak non-linear behavior appears (indicated by the orange arrow in Fig. 4(e)), suggesting that the MSHE is approaching the threshold required to induce oscillations in the AMR." (Sec. II, p. 10; Fig. 4(e))

**Internal evidence.** The arrow points at the low-field switching region of the [001] trace. No current series exists, and the current here (0.05 mA) is a single value.

**Alternatives.** Magnetisation reversal and anisotropic rotation at low field, which also appear at 75 K in Fig. 4(c).

**Standard practice.** P-13, P-17.

**Strongest reading.** The 300 K [001] trace has structure at low field.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(e)
- **Would settle it:** A current series on one device across the claimed threshold.
- **Summary:** A feature at low field in one trace is not evidence of an approach to an oscillation threshold.

### C-10: Field-dependent offsets as precursor

**Claim (verbatim).** "In contrast, at T=300 K, distinct shifts in the resistance amplitude as a function of the applied field angle and magnetic field strength are observed (Fig. 4(f)). This behavior provides further evidence that the AMR approaches an intrinsec oscillatory regime at high temperatures or DC current." (Sec. II, p. 10; Fig. 4(f))

**Internal evidence.** Fig. 4(e) slope is about -0.05 Ω/kOe (-4 Ω from 0 to 85 kOe). From 30 to 70 kOe that predicts -2.0 Ω, and from 70 to 85 kOe -0.7 Ω; Fig. 4(f) shows offsets of about -2.2 and -0.6 Ω (±0.3 Ω). The two-fold amplitude is the same at all fields.

**Literature.** Linear negative high-field magnetoresistance from suppression of electron-magnon scattering is reported for Fe, Co and Ni films, with values quoted at 300 K [C-006]. That it grows with temperature is expected of this mechanism (my recollection; not stated in the abstract).

**Alternatives.** Magnon magnetoresistance in permalloy, which could explain both the slope and its increase from 75 to 300 K.

**Standard practice.** P-17.

**Strongest reading.** Permalloy/IrMn3 has a negative linear magnetoresistance, larger at 300 K, plus AMR.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4(e,f); C-006
- **Would settle it:** Subtract the linear background and show any remaining field-dependent term.
- **Summary:** The offsets between 30, 70 and 85 kOe equal the linear magnetoresistance already visible in Fig. 4(e).

## Group C summary

- Verdicts: 1 Supported, 2 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
