# Group A: Architecture and circuit model

### A-01: Readout memory can exceed detector recovery

**Check.** R_L C_tot for a microfarad-to-nanofarad coupling capacitor is tens of ns to microseconds against tau_e of a few to 10 ns; Kerman et al. describe the same AC-coupling effect [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from RC time constants and is documented in the cited literature.

### A-02: Small C gives a bipolar pulse

**Claim (verbatim).** "the MCR architecture reshapes the conventional quasi-unipolar readout pulse into a bipolar response with a pronounced negative-area component" (Abstract; Figs. 2c, 3a)

**Internal evidence.** Fig. 3a shows it directly: peak about 73 mV, then -16 mV. Any AC-coupled output has zero net area; what the small capacitor changes is how quickly the compensating lobe arrives. With the matched branch the output is v = R_L sT/(1+sT) applied to the detector current change, T = R_L C_tot (derivation in Methods, Topic 1). For T = 5 ns and tau_e = 10 ns that gives an undershoot of 12.5% of the peak about 14 ns after the step, which matches Fig. 2c. The measured undershoot is about 22% of the peak, about 8 ns after it (Fig. 3a); the values used in that measurement are not stated, and a finite rise time or a smaller C_tot would change both numbers.

**Literature.** High-pass shortening of SNSPD pulses, with undershoot placed inside the recovery time, was already practised [C-003].

**Alternatives.** Reflections or amplifier high-pass could add undershoot; the conventional trace through the same chain shows none, which rules this out as the main cause.

**Standard practice.** P-13: circuit values for the measured traces are missing.

**Strongest reading.** The measured MCR pulse is bipolar, as claimed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2c, 3a
- **Summary:** Seen directly in simulation and measurement; the measured values used are not stated.

### A-03: Critical capacitance

**Check.** Series RLC: zeta = 1 at C = 4 L_k/R_L^2 = 4 x 500e-9 H / (50 ohm)^2 = 8.0e-10 F. Note that without the RL branch the bias current overshoots at any finite C (charge balance forces its time integral to zero), not only below this value; Fig. 2b shows overshoot at 1 nF.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed: 0.8 nF for 500 nH and 50 ohm.

### A-04: Matched RL rule

**Claim (verbatim).** "the RL parameters can be designed (R_RL = R_L and L_RL = C_tot R_L^2) to achieve monotonic bias-current recovery without overshoot." (Sec. 4; Eqs. (2)-(3))

**Internal evidence.** With L = R^2 C the load (R + 1/sC) in parallel with (R + sL) equals R at every frequency (derivation in Methods, Topic 1). The detector therefore sees a resistor R, and I(t) = I_b (1 - exp(-tR/L_k)) as in Eq. (3). Fig. 2d agrees. The stated values 250 nH (100 pF) and 86 nH (33 pF, 51 ohm) follow from L = R^2 C.

**Literature.** This is the classic constant-resistance form of a two-branch network; the paper does not name it.

**Alternatives.** Not applicable: algebraic result.

**Standard practice.** P-10 complies. The ideal result assumes an amplifier input of exactly R at all frequencies and a parasitic-free inductor.

**Strongest reading.** As written, for ideal elements.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (2)-(3), Fig. 2d
- **Summary:** Exact for ideal elements: the load is a frequency-independent resistance.

### A-05: Simulated amplitude maintained

**Check.** Fig. 2c shows comparable peaks for the ideal near-step edge. With a finite rise time the 5 ns high-pass would lower the peak (see B-02); the claim is about the simulation shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Holds for the ideal simulated edge.

## Group A summary

- Verdicts: 5 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-04
- Registry changes made in this phase: none
