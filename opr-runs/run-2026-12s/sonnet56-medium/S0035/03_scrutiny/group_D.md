# Group D: Gate control, latching and dynamics

### D-01: Control-gate voltage lowers V_BO

**Claim (verbatim).** "Increasing CG (i) lowers the snapback voltage (VBO)" (p.6, Figs. 2a, 2e)

**Internal evidence.** Fig. 2a falls monotonically from about 53 V to 23 V for CG 0-8 V; Fig. 2e medians fall from about 27 to 12 V with overlapping spreads. Fig. 2i, at CG = 8 V, reaches 50 V, which disagrees with Fig. 2e (at most about 23 V) and is not explained.

**Strongest reading.** Positive CG lowers V_BO in the devices plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2a, 2e
- **Summary:** Trend shown in curves and statistics.

### D-02: Snapback current fixed, holding voltage falls

**Claim (verbatim).** "(ii) leaves the snapback current unaffected, and (iii) decreases the holding voltage (VH)." (p.6, Fig. 2a)

**Internal evidence.** Fig. 2a shows turn-over at about 25 nA for all CG and vertical branches from about 19 V down to 5.5 V. Data for one device only.

**Strongest reading.** Holds for the device in Fig. 2a.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Shown for one device.

### D-03: Gate raises n-p-n gain

**Claim (verbatim).** "Increasing CG enhances the current gain of the equivalent n-p-n transistor segment." (p.6)

**Internal evidence.** No gain or gate current is measured. CG is a direct metal contact; 0-8 V on p2 would forward bias J3 and drive current that adds to the cathode current, lowering the anode voltage needed for any current-triggered effect.

**Alternatives.** Extra injected current or a shifted potential divider along the lateral chain.

**Standard practice.** Report I_G with each curve. (P-4)

**Strongest reading.** CG changes turn-over; how is not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2b
- **Would settle it:** I_G and I_K recorded alongside I_A.
- **Summary:** No gain or gate-current data.

### D-04: Latching after the gate pulse

**Claim (verbatim).** "The device remains ON even after removing the CG, establishing successful latching." (p.7; Fig. 2c; Abstract)

**Internal evidence.** Fig. 2c shows I-V curves for CG pulses of 0, 1 and 2 V that nearly coincide, including the 0 V case with no gate trigger; no V(t) or I(t) record shows the state before, during and after a pulse. Anode current flows for the whole window (4-8 ms), so staying on needs no gate memory. The curve is at about 0.1 nA turn-over while the pulse diagram shows 0.2 uA. Charging even 1 pF to 18 V at 0.1 nA takes 0.18 s, far longer than a 4 ms pulse, so how these curves were acquired with this timing is unclear.

**Authors' reply.** Fig. 2c is read after the gate pulse ends (window 6-8 ms) and the on-state voltage does not depend on CG; Fig. 2i shows the on state kept at low current. The first also holds with no gate pulse, and the second has the gate still applied.

**Alternatives.** The on state is simply the current-driven state above turn-over.

**Standard practice.** Trigger at a bias where the off state is stable and show the on state persisting after the gate pulse (P-10). (P-6, P-10)

**Strongest reading.** Not shown.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2c, p.7
- **Would settle it:** V(t) at fixed supply and load resistor, before, during and after a gate pulse, with a no-pulse control.
- **Summary:** No measurement shows a gate-set state persisting.

### D-05: Bistability and hysteresis

**Claim (verbatim).** "The dual (forward and then reverse)-sweep I-V hysteresis curves (Fig. 2i) further show that under CG>0V, as long as a positive gate voltage is applied, a reduction in the IAK below the holding current prevents the device from returning" (p.7, Fig. 2i; Abstract)

**Internal evidence.** Fig. 2i (CG = 8 V) is a dual sweep. One path rises to about 50 V at 10 nA, then snaps back to about 2 V as the current rises to 0.5 uA. A separate near-vertical path at about 1-2 V runs from the maximum current down to about 1 nA. Read as the reverse sweep (the text says forward then reverse; the plot labels neither), the device stays at low voltage well below the current at which it switched on. That is hysteresis, as the sentence says. It is one gate voltage and one plot: no CG = 0 dual sweep, repeat, retention time or voltage-biased jump is shown.

**Literature.** None needed.

**Alternatives.** Slow relaxation (trap charge or heating; the turn-over depends strongly on ramp rate, D-07) can also open a loop between up and down sweeps.

**Standard practice.** Labelled up and down sweeps at several gate voltages and rates; a voltage sweep through a series resistor. (P-10)

**Strongest reading.** At CG = 8 V one current-sourced dual sweep shows hysteresis with the on state kept at low current; stable bistability in general is not established.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i, p.7, Methods p.12
- **Would settle it:** Labelled up and down sweeps at several gate voltages and ramp rates, and a loaded voltage sweep.
- **Summary:** Hysteresis shown once, at CG = 8 V; retention and rate independence untested.

### D-06: Latching current exceeds holding current

**Claim (verbatim).** "As shown in Fig. 2h, the latching current exceeds the holding current, consistent with conventional thyristors." (p.7, Fig. 2h)

**Internal evidence.** I_L = 5 nA and I_H = 3.2 nA are horizontal lines drawn on one rising curve. No pulse test gives I_L and no falling-current sweep gives I_H.

**Standard practice.** Pulse-and-release for I_L; down-sweep for I_H. (P-2, P-10)

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h
- **Would settle it:** Separate latching and holding measurements.
- **Summary:** Neither current is measured by its definition.

### D-07: V_BO and V_H fall with current ramp rate

**Claim (verbatim).** "The dependence of the DC I-V characteristics on the current slew rate (dIAK/dt) of the 2D thyristor reveals that both VBO and VH decrease with increasing dIAK/dt (Fig. 2f)." (p.7, Figs. 2f, 2g)

**Internal evidence.** Fig. 2f curves and Fig. 2g medians (about 55 to 19 V over 1e-3 to 0.1 uA/s) agree. The Fig. 2g caption's 'dt ... from 0.01s to 1s in steps of 0.5s' does not match five rates.

**Strongest reading.** Both fall with ramp rate.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2f, 2g
- **Summary:** Curves and statistics agree.

### D-08: Ramp-rate effect from depletion-width transient

**Claim (verbatim).** "When dIAK/dt increases rapidly, the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing." (p.7)

**Internal evidence.** The ramps take seconds to minutes (0.5 uA at 1e-3 to 0.1 uA/s is 500 s to 5 s). No time constant of the depletion region is given; carrier transit and dielectric relaxation in a micrometre junction are expected to be far faster, unless traps or heating set the time scale.

**Alternatives.** Slow trap charging, self-heating, stress history.

**Standard practice.** Time-resolved step response; repeat in random rate order. (P-4, P-13)

**Strongest reading.** A slow process affects turn-over.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Figs. 2f, 2g
- **Would settle it:** Transient V(t) after a current step, with its temperature dependence.
- **Summary:** Time scale points elsewhere; nothing tests it.

### D-09: Low ramp rate reduces voltage drop and heating

**Claim (verbatim).** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)." (p.7)

**Internal evidence.** Fig. 2f inset shows the drop rising as the rate falls (about 6 V at 0.1 uA/s, 25 V at 1e-3 uA/s), and Fig. 2g shows higher V_BO at low rate. No stability data exist.

**Strongest reading.** The opposite trend is shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f inset
- **Would settle it:** Correct the sentence or show the data meant.
- **Summary:** The paper's own inset shows the opposite.

### D-10: Negative gate raises V_BO and photocurrent

**Claim (verbatim).** "Conversely, applying negative gate voltage (CG<0V) widens the depletion region at J2 and increases the potential barrier at J2 and J3, thereby raising VBO and VH." (p.7)

**Internal evidence.** No curve at CG < 0, nor the gate-current injection or the enhanced photocurrent mentioned beside it, is shown.

**Standard practice.** Show the curves. (P-7)

**Strongest reading.** Cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.7
- **Would settle it:** I-V and photocurrent maps at negative CG.
- **Summary:** No data shown.

## Group D summary

- Verdicts: 3 Supported, 1 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
