# Group E: Superconductivity

### E-01: Vanishing R∥ and R⊥

**Check.** R⊥ falls from about 1.7 kΩ to zero and R∥ to within a ±3 Ω floor (Fig. M8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Main text p. 4, Figs. 3b,d, M8
- **Summary:** Shown in line cuts and temperature traces.

### E-02: Attribution to superconductivity

**Claim (verbatim).** "We therefore attribute it to a superconducting phase, in which dissipationless bulk transport effectively shorts the Hall voltage across the sample." (Main text p. 5)

**Internal evidence.** Zero R∥ and R⊥ below a temperature, a critical current of about 40 nA with a positive dV/dI peak (Fig. 4b) and a steep power-law V(I) (Fig. S3) together are what a transport identification normally offers. The normal-state R∥ is only 30–60 Ω, so R⊥ carries much of the weight.

**Literature.** The same kind of evidence is used for superconductivity in related rhombohedral graphene [C-004].

**Alternatives.** A quantum Hall state would keep R⊥ finite. A shorted or disconnected voltage probe could give zeros, but the zeros follow n, D, B, T and current (Figs. 3, 4). Contact-permutation checks are not shown.

**Standard practice.** Meissner or Josephson evidence is not usual in gated flakes; a second contact configuration or device would be (P-15, P-11). A size check: B up to 3 T implies ξ ≤ √(Φ0/2πBc2) ≈ 10 nm (Φ0 = h/2e), below the CDW period of about 16 nm implied by nCDW = 0.43 × 10¹² cm⁻²; the paper does not discuss this. Items: P-15, P-7.

**Strongest reading.** A superconducting state is well indicated by transport.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Main text p. 5
- **Summary:** Several transport signatures agree; no thermodynamic or phase-sensitive probe.

### E-03: BKT description

**Claim (verbatim).** "This behavior defines the BKT transition temperature TBKT , which is in excellent agreement with the superconducting transition inferred from the R∥ –T traces in Fig. 3d" (Main text p. 7, Fig. S3)

**Internal evidence.** β exceeds 3 and tends to 1 as stated, but crosses the BKT value 3 at about 0.27 K (β∥) and 0.36 K (β⊥), read at 300 dpi (±0.05 K); the caption's 'near T ∼ 0.5 K' is closer to where β leaves 1. Fig. S3 is at n = 0.77, D = 1005, 2 T, while Fig. 3d is at n = 0.80, D = 1000, 2.5 T. No T_BKT value or fit range is stated.

**Alternatives.** A steep V(I) can also come from current heating.

**Strongest reading.** V(I) becomes steeply non-linear below a few tenths of a kelvin.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3d,e; paper: Fig. 3d
- **Would settle it:** State T_BKT from β = 3 with fit ranges, and compare with R(T) at the same point; add the Halperin–Nelson fit of R(T).
- **Summary:** β behaves as for BKT, but T_BKT is about 0.3 K and the comparison is at another point.

### E-04: Critical current

**Check.** The dV∥/dI peaks sit at about ±40–45 nA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Main text p. 6, Fig. 4b
- **Summary:** Matches the figure.

### E-05: Field-stabilized superconductor deep in the quantum Hall regime

**Claim (verbatim).** "We also find a nearby superconducting phase stabilized by perpendicular magnetic fields and persists deep within the quantum Hall regime." (Abstract)

**Internal evidence.** A zero-resistance pocket at 1–3 T inside the n–D outline of regime II is shown, and at a fixed point superconductivity is absent at 0 and 0.18 T and present from 0.45 to 3 T (Fig. M7c). Tc is zero at 4 T (Fig. M7d). Zero resistance is reached to 2.5 T; the 3 T trace only turns down (Fig. M7c). The orange point of Fig. S4b (D ≈ 1015 mV/nm) is likewise resistive only very near zero field. These fixed-point data are what the claim states. Open, but not part of the claim: the pocket moves to higher n with B (Fig. 3a, S4b), at D = 1015 mV/nm it extends down to fields below 0.5 T (Fig. S2b), and zero-field superconductor SC iii lies just at lower density (Fig. 1d). The superconducting state itself shows no quantum Hall feature; at n ≈ 0.8 and 2–3 T, ν ≈ 11–17.

**Literature.** The earlier preprint (C-001) reports the same field-stabilized phase from the same group of measurements and states it persists beyond 4 T, so it is not independent support. A related pentalayer observation exists [C-006].

**Alternatives.** A zero-field superconductor whose density window shifts with B at fixed D would look field-induced at a fixed (n, D).

**Standard practice.** Follow the phase continuously in (n, D, B) (P-5). Items: P-5, P-15.

**Strongest reading.** As written: at fixed points resistive at B = 0, a finite field produces superconductivity that persists to about 2.5–3 T beside re-entrant quantum Hall states. Whether it connects in (n, D, B) to a zero-field phase is a note for the authors.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. M7c,d; paper: Fig. S4b; paper: Fig. 3b; C-001
- **Would settle it:** n–D maps at B = 0.1, 0.25, 0.5 and 0.75 T, to say whether the pocket connects to a zero-field phase.
- **Summary:** Field-induced at fixed points and persisting to about 3 T; continuity with a zero-field phase elsewhere in (n, D) is not excluded.

### E-06: Absent in regime II at zero field, stabilized by field

**Claim (verbatim).** "The superconducting phase is absent within regime II at zero field but becomes stabilized by a finite perpendicular field." (Methods p. 20, Figs. 1d, M7c)

**Internal evidence.** Fig. 1d shows no zero-resistance region inside the zero-field outline of regime II, and Fig. M7c is resistive at 0 T at one point. Fig. S4b shows the same at a second point. The outline moves with field (Fig. 3a), and Fig. S2b shows zero resistance at low but finite field at D = 1015 mV/nm; neither contradicts the sentence, which concerns zero field.

**Alternatives.** Shift of a neighbouring zero-field phase (SC iii) with field.

**Strongest reading.** At B = 0 the area later occupied by the pocket in Fig. 3a is resistive in Fig. 1d.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d; paper: Fig. M7c; paper: Fig. S4b
- **Would settle it:** As for E-05.
- **Summary:** No zero-resistance region inside the zero-field outline, and fixed points resistive at 0 T superconduct at finite field.

### E-07: Superconducting and re-entrant states side by side

**Check.** Both pockets appear at 1, 2 T and higher in Fig. 3a; 'coexist' here means adjacent in n–D over a common field range, as the next sentence says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 20, Figs. 3a, S2
- **Summary:** Adjacent pockets are visible over a range of B.

### E-08: Unconventional order parameter from persistence beyond 3 T

**Claim (verbatim).** "The persistence of a robust superconducting phase beyond B⊥ = 3 T suggests that the order-parameter structure may be unconventional in nature." (Methods p. 20, Fig. M7d)

**Internal evidence.** Fig. M7d has Tc ≈ 0.45 K at 3 T with a bar reaching zero and Tc = 0 at 4 T; no robust phase beyond 3 T is shown at this point. Persistence in perpendicular field reflects orbital depairing and coherence length, not by itself pairing symmetry.

**Alternatives.** Short coherence length or LL-degeneracy effects.

**Strongest reading.** Superconductivity reaches about 3 T.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 20, Fig. M7d
- **Would settle it:** Hc2(T) with the measured phase boundary above 3 T.
- **Summary:** Nothing above 3 T is shown to be superconducting here.

### E-09: Tc falls with field

**Check.** Tc falls from about 0.75 K at 0.2 T to 0.45 K at 3 T, with bars of about ±0.2 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Methods p. 19, Fig. M7d
- **Summary:** The overall trend is visible despite large bars.

### E-10: Field-driven transition as quantum melting

**Claim (verbatim).** "This observation indicates that the field-driven transition is first order in nature, consistent with a quantum melting transition of the CDW order." (Methods p. 21, Fig. M9b)

**Internal evidence.** A loop between forward and reverse field sweeps near 0.3 T is shown at one point, without sweep rate or repeat.

**Literature.** R6G and related quarter metals show orbital-magnetic hysteresis, including in superconducting states [C-003, C-004].

**Alternatives.** Switching of valley-polarized (orbital magnetic) domains; magnet hysteresis.

**Strongest reading.** The transition near 0.3 T is hysteretic.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Methods p. 21, Fig. M9b
- **Would settle it:** Sweep-rate dependence, anomalous Hall loops at the same point above Tc.
- **Summary:** Magnetic-domain and sweep-rate explanations are not excluded.

### E-11: A more robust superconductor in regime I

**Claim (verbatim).** "A similar, but more robust, superconducting phase is observed in regime I, appearing as a zero-resistance state adjacent to the CDW order" (Main text p. 7, Figs. 4d, S13, S14)

**Internal evidence.** A zero-resistance state next to the resistive region is shown. 'More robust' is not defined: the field and temperature ranges shown for regime I (to about 1 T) are not larger than for regime II (to 3 T).

**Strongest reading.** A zero-resistance state sits beside the regime I resistive region.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Main text p. 7, Figs. 4d, S13, S14
- **Would settle it:** Tc, Ic and Hc2 for both pockets side by side.
- **Summary:** The phase is shown; that it is more robust is not.

## Group E summary

- Verdicts: 5 Supported, 4 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
