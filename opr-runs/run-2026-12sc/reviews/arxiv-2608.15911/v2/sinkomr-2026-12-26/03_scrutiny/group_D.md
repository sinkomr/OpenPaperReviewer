# Phase 3: Group D, Electrothermal relation and dynamic model

### D-01: The relation fits its 18 low-voltage points

**Claim (verbatim).** "Both are described by a single effective electrothermal relation, Rsw = C (Ph h + Vnode2 /Rsw )a , where h is the recorded heater state, spanning a 690-fold resistance range." (Abstract; §5.5, Fig. 10; §9)

**Internal evidence.** C = 0.1773, a = 3, P_h = 2.20 W reproduce n = 1.5 and R(0) = 1.89 Ω. a is set by the h = 0 slope, C by its prefactor and P_h by the h = 1 level, as §5.5 largely says, so unification adds no constraint. The h = 1 points (≤ 0.35 V) barely move in W. The lowest point (0.0029 Ω), which sets the 690-fold span, is one segment. Solving the relation at 2.974 V, h = 1, gives 7.2 Ω against 3.64 Ω measured; at 2.926 V, h = 0, 3.25 against 2.47 Ω. At 3.95 V, h = 1, it gives 9.7 Ω against about 11 Ω. §7.1 reports only that the predicted ratio is about two rather than 1.5.

**Literature.** The linear-cooling, power-law-R form is a phenomenological ansatz; none is cited for it.

**Alternatives.** Any pair of a constant and a power law can be written this way with three constants.

**Standard practice.** A unifying law is normally tested where it was not fitted (P-25); the one such point pair in the paper does not agree.

**Defence.** §5.5, §7.1 and §8 say the relation is phenomenological, checked only on its own fitting data and not interpolated between 0.5 and 3.9 V. The abstract and §9 carry none of this, and §9 says it described 'the measured steady resistances', which the 3.64 Ω point at 2.97 V is not.

**Strongest reading.** A three-parameter parametrisation of the fitted data: heater on below about 0.35 V, and heater off as a restatement of the power law.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: §5.5; Fig. 10; §7.1; §8
- **Would settle it:** Predict, with C, a and P_h fixed, steady points at intermediate voltages 0.5-4 V with the heater on and off.
- **Summary:** The relation fits its 18 low-voltage points, but has as many parameters as the two separate laws and misses the heater-on value at 2.97 V by a factor of about two.

### D-02: Fig. 12 shows the two-regime model following the jumps

**Claim (verbatim).** "RMSE decreased from 1.449 to 0.154 A, a factor of 9.4." (Abstract; §5.6, Fig. 12 and table)

**Internal evidence.** 1.449/0.154 = 9.4. Fig. 12 shows the model tracking four heater transitions. Coefficients came from other sessions.

**Literature.** Not applicable.

**Alternatives.** Agreement follows largely from the measured h = 1 and h = 0 resistances at about 0.45 V.

**Standard practice.** §5.6 and §8 state that this is not a held-out test; the abstract does not.

**Strongest reading.** On one 464 s window, previously examined, the fixed two-regime pair reproduces the supply current with 0.154 A RMSE.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12; §5.6
- **Summary:** Fig. 12 shows the two-regime model following the jumps; the plateau had been used in choosing the model, which the paper states.

### D-03: Current jumps of about 2 A at nearly constant voltage cannot

**Claim (verbatim).** "This improvement required explicit representation of heater state." (Abstract; §5.6)

**Internal evidence.** In Fig. 12 V_node stays near 0.45 V while the current steps at each heater transition, so a resistance depending on V alone cannot produce the steps.

**Literature.** Not applicable.

**Alternatives.** A hidden history state triggered by heating would serve the same role as h.

**Standard practice.** The two h-free baselines are weak (the fitted n = 0.99 law is a constant current), but the argument does not rest on them.

**Strongest reading.** A memoryless model needs the heater state as input.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 12; §5.6
- **Summary:** Current jumps of about 2 A at nearly constant voltage cannot come from any single-valued R(V).

### D-04: n = 2a/(1+a) follows from the h = 0 limit and gives 1.50.

**Check.** R = C (V²/R)^a gives R = C^(1/(1+a)) V^(2a/(1+a)) = 0.649 V^1.5. The paper says this is internal consistency, not validation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: §5.5
- **Summary:** n = 2a/(1+a) follows from the h = 0 limit and gives 1.50.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
