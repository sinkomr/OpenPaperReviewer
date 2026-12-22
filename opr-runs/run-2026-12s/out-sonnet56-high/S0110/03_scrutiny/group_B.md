# Group B: I-V response in the closed-cycle refrigerator

### B-01: Hysteresis below T_c

**Claim (verbatim).** "Below Tc, the I-V characteristics show pronounced hysteresis" (§3.1)

**Internal evidence.** Figs. 1b, 1c and 4a: switching out of the zero-voltage state at about ±12 mA (4.5 K), return at about ∓2 mA. Seen at 4 and 4.5 K at all fields shown.

**Literature.** Hysteresis of this kind is well established in superconducting microbridges and weak links [C-003][C-002].

**Alternatives.** A plotting or sequencing error could mimic it; its systematic field dependence argues against that.

**Standard practice.** Sweep rate and delay should be stated (P-6). Not needed for the observation.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Large switching and retrapping separation is plainly visible in Figs. 1b, 1c and 4a.

### B-02: Different switching currents for the two polarities

**Claim (verbatim).** "In particular, the switching currents differ between the two current polarities, resulting in a pronounced diode-like, nonreciprocal transport response." (§3.1)

**Internal evidence.** The figures show the opposite. The switching current of a polarity is the current of that sign at which the film leaves zero voltage as |I| grows. In Fig. 4a the upward sweep leaves zero at +12.3 mA and the downward sweep at −12.2 mA (traced from the embedded bitmap; drawing width about ±0.3 mA, current step 1 mA). Return to zero is at −2 mA and +2 mA. The two traces are point reflections of each other: V_down(I) = −V_up(−I). Fig. 1b shows the same (±12 mA).

The abstract's definition, "direction-dependent critical currents", therefore gives, with η = (I_s+ − |I_s−|)/(I_s+ + |I_s−|):

η = (12.3 − 12.2)/(12.3 + 12.2) = 0.004, with about ±0.04 for one current step (1/(2 × 12)).

**Reply the paper allows.** Below Eq. 1 the paper calls both transitions "switching currents", and within one up-sweep they do differ (−2 mA and +12 mA). The down-sweep gives +2 and −12 mA, so the difference follows sweep direction, not current polarity. The hedge in §3.2.4 (not "direct evidence that the intrinsic critical current differs") does not remove the statement that the switching currents differ between polarities.

What differs between the two traces at a given current (for example +8 mA: 0 V going up, about 0.06 V going down) is the sweep history, which is hysteresis.

**Literature.** The diode efficiency is defined from the two superconducting-to-normal critical currents I_c+ and I_c− of opposite direction; the retrapping currents are a separate, much smaller pair, commonly attributed to self-heating [C-001].

**Alternatives.** Comparing a switching current of one polarity with a retrapping current near the other produces an apparent "diode" from any hysteretic superconductor. This accounts for the whole effect reported.

**Standard practice.** Report I_c+ and I_c− from sweeps of each polarity starting at zero, with field reversal (P-12). Not done, but the existing sweeps already contain both values and they agree.

**Strongest reading.** The I-V curve is hysteretic. No polarity dependence of the switching current is resolved.

- **Headline:** yes
- **Verdict:** Contradicted
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Figs. 1b and 4a; C-001
- **Would settle it:** A table of I_s+, |I_s−|, I_r+, |I_r−| from the raw files, with repeats.
- **Summary:** Positive and negative switching currents are equal (±12 mA); the apparent asymmetry is up-sweep versus down-sweep hysteresis.

### B-03: Field-dependent nonreciprocity

**Claim (verbatim).** "The I+ and I- branches remain distinct over the measured magnetic-field range, with the polarity asymmetry persisting and evolving with field, indicating a field-dependent nonreciprocal transport response." (Fig. 1 caption)

**Internal evidence.** In Fig. 1c the zero-voltage edges are symmetric at every field shown: about ±17 mA at 0 T, ±15 at 0.1 T, ±14 at 0.3 T, ±13 at 0.4 T, ±12 at 0.5 T (±0.5 mA; 0.2 T is hidden under other traces). The up and down traces differ because of hysteresis; no polarity asymmetry evolves. Only one field sign is shown.

**Literature.** A field-induced diode effect is normally shown by I_c+ ≠ |I_c−| with a sign change on reversing the field [C-001].

**Alternatives.** Hysteresis alone.

**Standard practice.** ±B data and η(B) (P-5, P-12).

**Strongest reading.** Both switching currents fall together with field.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-02
- **Basis:** paper: Fig. 1c; C-001
- **Would settle it:** I_c±(B) for both field signs.
- **Summary:** At every field in Fig. 1c the two switching currents have equal magnitude.

### B-04: I_c falls with field

**Check.** Fig. 1c shows the switching current falling from about 17 mA at 0 T to 12 mA at 0.5 T at 4 K. The text calls it J_C although no current density is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Monotonic fall of the switching current in Fig. 1c.

### B-05: Fig. 2b described as showing two branches

**Claim (verbatim).** "Representative I-V characteristic measured at T = 4.5 K, exhibiting distinct I+ and I- branches and pronounced polarity asymmetry." (Fig. 2b caption)

**Internal evidence.** Fig. 2b has a single trace, labelled "I+ (forward)". There is no I- branch. Its zero-voltage range, −2 to +12 mA, is off-centre because a single hysteretic sweep starts from the resistive state and ends in it.

**Literature.** Not needed.

**Alternatives.** An up-sweep of a symmetric hysteretic curve looks exactly like this.

**Standard practice.** Caption matching the panel (P-9).

**Strongest reading.** One hysteretic up-sweep.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b
- **Would settle it:** Plot both sweeps.
- **Summary:** The panel contains one branch only.

### B-06: Stated sweep protocol

**Claim (verbatim).** "The I-V characteristics were measured by sweeping the current from +20 mA to −20 mA with a step size of 1 mA while recording the corresponding voltage." (§2)

**Internal evidence.** Figs. 4a–c fit ±20 mA with both directions. Fig. 1c extends to about ±25 mA. Fig. 4d covers ±4 mA with a smooth curve, which 1 mA steps (nine points) would not give. Upward sweeps are not mentioned. Dwell time, delay, start state and order are not given.

**Literature.** Not needed.

**Alternatives.** Different protocols for different figures, unreported.

**Standard practice.** Protocol per figure; it controls a hysteretic measurement (P-3, P-9).

**Strongest reading.** It describes Figs. 4a–c.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2; Figs. 1c, 4d
- **Would settle it:** Per-figure sweep parameters.
- **Summary:** Figs. 1c and 4d do not follow the stated range or step.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
