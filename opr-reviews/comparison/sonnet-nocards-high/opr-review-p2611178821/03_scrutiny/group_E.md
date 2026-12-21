# Phase 3: Scrutiny, group E: Large-bias convergence (Fig. 3e)

### E-01: Large-bias dV/dI of 0.62 RQ

**Check.** Fig. 3e shows (dV/dI)/Rc = 1.00 at Idc = 200 nA from 60 mK to about 5 K for both B = 0 and 1 T, then a rise above 6 K; Figs. 3a-d show the high-bias dV/dI at 3.9-4.0 kOhm for all fields. The value is the same as the normal-state resistance in Figs. 1a and 2a (C-05). The observation is clean; its meaning is judged in E-02.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-02: Same critical regime at large bias

**Claim (verbatim).** "Both the superconductor and the bosonic insulator could be driven into the same critical quantum fluctuation regime dynamically under a large bias." (Abstract; Sec. II.C p. 7)

**Internal evidence.** The common value is dV/dI of about 4 kOhm at 200 nA, equal to Rc and to the normal-state resistance at 3-7 K (Figs. 1a, 2a). At 200 nA and about 4 kOhm the dissipated power is I^2 R = (2 x 10^-7 A)^2 x 4 x 10^3 Ohm = 1.6 x 10^-10 W (0.16 nW; recomputed). The electron temperature at this bias is not measured. The dV/dI is flat in temperature (60 mK to 5 K) at this bias, so a state whose resistance equals the normal-state resistance is reached for any temperature. 'Critical quantum fluctuation regime' is not defined by an observable beyond that equality.

**Literature.** [C-001] (opened) argues that a bias-induced change of dR/dT sign in a twisted trilayer device is 'intrinsic', ruling out Joule heating, because the crossing currents are temperature independent; no such test is offered here. [C-003] associates a resistance equal to the normal-state value with the non-bosonic, weak-disorder limit.

**Alternatives.** Joule heating or bias-driven breakdown of both states to the normal metal, in which dV/dI is the normal-state resistance. A quantum-critical regime would show the resistance equal to Rc only at the critical field and temperature scaling there, whereas the observed value is the same at all fields and temperatures.

**Standard practice.** Large-bias saturation is accompanied by an electron-temperature estimate or a test that the saturation is not a heating effect (P-27).

**Strongest reading.** At large dc bias both branches go to a common, temperature-independent dV/dI equal to Rc and to the normal-state resistance; that this is a 'critical quantum fluctuation regime' is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** E-01
- **Basis:** paper: Fig. 1a, 2a, 3e (same 4 kOhm level); C-001
- **Would settle it:** An electron-temperature measurement at 200 nA, and dV/dI versus bias at the critical field showing a scaling form distinct from the normal state.

### E-03: Shared paired degrees of freedom

**Check.** Two states that both reach the normal-state resistance under large bias also share the normal electrons; equality of a resistance does not identify paired carriers. The resistance at large bias contains no pair-specific signature (no 2e charge, no Josephson or Andreev feature is resolved in the main text). Alternatives in E-02 (heating or breakdown to the normal metal) are not excluded.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3e; no pair-specific signature at large bias
- **Would settle it:** A measurement of the effective charge (shot noise) at large bias in both states.

## Group E summary

- Verdicts: 1 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
