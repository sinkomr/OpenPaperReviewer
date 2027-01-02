# Phase 3: group D, Bias dependence

### D-01: Common field window

**Check.** Fig. 4a uses one field window with 18.22, 9.11 and 6.00 GHz drive.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4a
- **Summary:** Panels and caption agree.

### D-02: Similar trend peaking at the orbital onsets

**Claim (verbatim).** "The bias-dependent amplitudes of all three harmonics exhibit a similar trend, with the strongest signals for both antisymmetric [Fig. 4(b)] and symmetric [Fig. 4(c)] lineshape components occurring at the onset of the SOMO and SUMO energy levels" (p. 4)

**Internal evidence.** 1f and 2f share the broad pattern. 3f data stop at ±300 mV and are near zero on the positive side, so nothing is shown for 3f at SUMO. ΔIa peaks at -250 (1f) and -200 mV (2f), and 2f ΔIs is largest in magnitude at -350 and -100 mV; Fig. 1e (a different setpoint) shows little conductance there.

**Literature.** [C-001] shows the 1f bias dependence with sign changes near -350 and 650 mV.

**Alternatives.** Tip height changing with bias (D-03).

**Standard practice.** Compare over a common bias range with dI/dV at the same setpoint. (P-8, P-12)

**Strongest reading.** 1f and 2f follow qualitatively similar, shifted bias dependences; 3f is consistent with that at low negative bias.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b,c; paper: Fig. 1e
- **Would settle it:** 3f data over ±750 mV and dI/dV at the Fig. 4 setpoint.
- **Summary:** 3f was not measured near SUMO, and 2f/3f maxima sit at low bias inside the gap.

### D-03: Cause of the shift to lower bias

**Claim (verbatim).** "The observed shift of the higher-harmonic amplitudes toward lower absolute bias arises from the retraction of the tip at higher bias" (p. 4)

**Internal evidence.** No tip height against bias, no constant-height bias series and no calculation are shown.

**Literature.** [C-001] reports retraction at higher bias in the same system, for 1f.

**Alternatives.** Different intrinsic bias dependence of the harmonics; different rf amplitude at the three drive frequencies (P-11).

**Standard practice.** Plot z(Vdc) and show that the measured 2f(Vrf) law predicts the shift. (P-5, P-12)

**Strongest reading.** Retraction occurs and plausibly contributes. The two-torque reading of 2f rests on the ΔIs sign reversal (p. 4), which does not depend on this explanation.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 4, no tip-height data
- **Would settle it:** A bias series at constant height, or z(Vdc) combined with the measured drive dependence.
- **Summary:** Stated as fact with no height data or constant-height test.

### D-04: Sign reversal of the symmetric component

**Check.** ΔIs crosses zero near -300 mV (1f), -220 mV (2f) and about -200 mV (3f, scattered points).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c
- **Summary:** All three change sign between about -300 and -200 mV.

### D-05: Sign reversal marks field-like to damping-like crossover

**Claim (verbatim).** "This behavior is a hallmark of the transition from a field-driven ESR in the Coulomb blockade regime at low |Vdc |, to a damping-like spin torque-driven ESR in the sequential tunneling regime" (p. 4)

**Internal evidence.** Applies the cited 1f assignment.

**Literature.** [C-001] associates the symmetric lineshape on tunneling into SOMO/SUMO with spin-transfer-torque driving.

**Alternatives.** Rectification offsets were addressed in [C-001].

**Standard practice.** Adequate for 1f; transfer to harmonics is judged under D-06. (P-12)

**Strongest reading.** The claim as written, for 1f.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** The cited study of this system interprets the 1f sign change this way.

### D-06: All harmonics driven by both torques

**Claim (verbatim).** "Bias-dependent ESR signals indicate that both first- and higher-harmonic responses are driven by field-like and damping-like spin torques due to modulated electron hopping rates." (p. 5, summary)

**Internal evidence.** 1f and 2f both change the sign of ΔIs with bias. The 3f ΔIs also changes sign (D-04), but from scattered points; 3f stops at ±300 mV, and the paper's modulated-hopping model gives no 3f (p. 5). 'Similar dependence, therefore same mechanism' relies on the untested shift explanation (D-03).

**Literature.** [C-001] supports the two-torque reading for 1f.

**Alternatives.** A drive harmonic exciting linear ESR would also inherit both torques, so this does not locate where the harmonic is made.

**Standard practice.** Lineshape decomposition with a model fit for each harmonic. (P-6, P-10, P-12)

**Strongest reading.** The 2f lineshapes are consistent with both torques acting, as for 1f.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,c; C-001
- **Would settle it:** 3f over the full bias range and the drive-harmonic control.
- **Summary:** Reasonable for 1f and 2f by analogy; for 3f it rests on scattered points and a mechanism the model does not give.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
