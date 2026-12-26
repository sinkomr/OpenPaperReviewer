# Group G scrutiny

### G-01: ancilla use

**Claim (verbatim).** "…where the engineered gain can suppress ancilla decay errors from propagating into the logical qubit" (p.6)

**Internal evidence.** SI VI simulations show backaction falling with κgain/χ (Figs. S11a-S13a). They use κgain up to 25χ with χ/2π = 1 MHz, far above the measured 165 kHz, which SI p.39 says. Dephasing and thermal excitation are left out (p.43).

**Literature.** Biased ancillae for fault-tolerant syndrome extraction are proposed in [C-008].

**Alternatives.** At the achieved rate the suppression would be small.

**Standard practice.** P-12.

**Strongest reading.** In a loss-only model the gain suppresses propagation once κgain is much larger than χ.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. S11-S13, p.39, p.43
- **Would settle it:** Give backaction at the measured parameters including dephasing and thermal excitation.
- **Summary:** Shown only in idealized simulation at much higher gain than achieved.

### G-02: doubled interaction reduces decoherence impact

**Claim (verbatim).** "…a two-fold increase in the interaction strength … reducing the impact of decoherence during error-correction protocols." (p.6)

**Internal evidence.** Doubling the rate halves the exposure time. Table I: echo time falls 2.1-fold and Ramsey time 14-fold, so error per operation from dephasing does not improve; loss errors are suppressed only if κgain exceeds the interaction rate.

**Literature.** Not needed.

**Alternatives.** Echoed schemes would at best break even on dephasing.

**Standard practice.** P-12.

**Strongest reading.** The gate is twice as fast, and loss errors can be corrected given enough gain.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Table I, p.6
- **Would settle it:** An error budget per operation using measured values.
- **Summary:** The speed gain is offset by shorter coherence.

### G-03: no no-go theorem for multilevel bias-preserving CX

**Claim (verbatim).** "no such no-go theorem exists for multi-level systems like the one we use here. Such a gate could therefore be enabled via an additional transmon level" (p.6)

**Internal evidence.** No construction or simulation of such a gate is given.

**Literature.** The cited work proves the no-go for two-level systems and says the analysis should extend to qudits with a finite number of levels, though the bias could be approximately preserved as the dimension grows [C-005].

**Alternatives.** An approximately bias-preserving gate may exist.

**Standard practice.** P-12.

**Strongest reading.** No proof for finite multilevel systems is given in that source; an approximate gate is not ruled out.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-005; paper: p.6
- **Would settle it:** An explicit gate on the multilevel transmon with its bias computed.
- **Summary:** Absence of a proof does not enable the gate, and the cited source expects the no-go to extend.

### G-04: predicted exponential suppression

**Check.** The preprint derives exponential bit-flip suppression with n and phase-flip rates growing linearly [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The source says what is cited.

### G-05: three repetitions show an ancilla advantage

**Claim (verbatim).** "this repetition scheme reduces both B3 and E3 below the values of a single stabilizer measurement with an undriven ancilla transmon, which demonstrates a clear advantage of the gain-stabilized ancilla." (p.39)

**Internal evidence.** The comparison is three gain-engineered measurements against one undriven measurement. In Fig. S12b E3 is about 0.001 % at κgain = 0, already far below the undriven 0.089 %. Reviewer calculation with Eq. (S98) and Fig. S11b: undriven E = 0.089 % gives E3 = 0.00024 %; gain-engineered E = 0.092 % at κgain = 25χ gives 0.00025 %. So with equal repetitions the infidelity is no better. The backaction advantage at κgain ≫ χ is real in the model, since an undriven ancilla repeated three times would not reduce its single-shot backaction.

**Literature.** Framework from [C-008].

**Alternatives.** The E3 advantage is due to majority voting.

**Standard practice.** P-28: equal resources are needed.

**Strongest reading.** The gain reduces backaction when κgain ≫ χ; it does not improve infidelity over an undriven ancilla with the same repetitions.

**Defence (Phase 7).** The authors can reply that the metrics are lower as written, that p.39 ties the advantage to κgain ≫ χ, and that backaction, the propagation of ancilla errors, is what the gain is for. Figs. S11a, S12a and S13a bear this out, so the advantage and the main-text use (p.6) stand. What needs correcting is that the E3 comparison is not evidence for the gain. Severity lowered from Major to Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S11b, S12b, Eq. (S98)
- **Would settle it:** Add the three-repetition undriven ancilla to Figs. S12 and S13.
- **Summary:** The backaction advantage stands; the infidelity advantage over an undriven ancilla comes from repetition, not from the gain.

### G-06: gain is the mechanism of all improvements

**Claim (verbatim).** "The common mechanism behind all three improvements is the suppression of ancilla loss errors by the engineered gain…" (p.43)

**Internal evidence.** Binomial and cat backaction fall with κgain. But E3 is below the single-shot undriven value without gain (G-05). For GKP, Fig. S14b shows ΔVp/Vp0 = −50.7 % at κgain = 0 and −50.05 % at large κgain: the Vp reduction is slightly smaller with gain. The Vx increase does fall, from about 2 % to 0.01 %. No undriven GKP reference is plotted.

**Literature.** Framework from [C-008].

**Alternatives.** Repetition explains the E3 result.

**Standard practice.** P-28.

**Strongest reading.** The gain suppresses backaction (B, Vx). It lowers E3 about fourfold against the same ancilla without gain (Fig. S12b), but the advantage in E3 over the undriven ancilla and the reduction of Vp do not come from it.

**Defence (Phase 7).** p.43 names suppression of propagating loss errors as the mechanism, and that is what Figs. S11a-S13a and S14a show. p.43 also says E3 is below the undriven value over the whole simulated range, so a reader can see that this does not depend on the gain. The conclusion that the gain protects the logical qubit stands; the word "all" needs correcting. Severity lowered from Major to Minor.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. S12b, S14b
- **Would settle it:** Show each metric with and without gain at equal resources.
- **Summary:** Backaction suppression is due to the gain; the E3 advantage over the undriven ancilla and the Vp reduction are not.

### G-07: why E stays above the undriven value

**Claim (verbatim).** "E stays above it because of the reduced Ramsey coherence time T2gf of the gain-engineered transmon." (p.43)

**Internal evidence.** The simulated model has loss and gain only (Eqs. S88-S89); no dephasing. SI VI.B.1 (p.38) says the twice-faster decay is compensated by the twice-faster measurement and that the excess comes from leakage to e, 'not because it dephases the ancilla'.

**Literature.** Not needed.

**Alternatives.** Leakage, as p.38 states.

**Standard practice.** P-3.

**Strongest reading.** E stays slightly above the undriven value, because of leakage.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. (S88)-(S89), p.38
- **Would settle it:** Correct the sentence.
- **Summary:** The model and the paper's own analysis give leakage as the cause.

### G-08: path to a building block

**Claim (verbatim).** "Our results open a path towards using this system as a simple building-block for hardware-efficient quantum error detection and correction schemes." (Abstract)

**Internal evidence.** The device results (Table I, Fig. 4) and the backaction simulations (Figs. S11a-S13a) show a starting point. The useful regime κgain ≫ χ is not reached, which the paper states (p.39, p.43).

**Literature.** Related uses of biased ancillae are proposed in [C-008].

**Alternatives.** Not applicable.

**Standard practice.** P-12.

**Strongest reading.** The claim as a forward-looking statement.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Table I, SI VI
- **Summary:** A stated direction, supported by the device data and backaction simulations.

## Group G summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
