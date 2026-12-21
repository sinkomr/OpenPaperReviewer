# Group D: Gate control, sweep rate, latching and statistics

### D-01: The gate lowers the breakover voltage

**Claim (verbatim).** "Increasing CG (i) lowers the snapback voltage (VBO), …" (pp. 5 to 6; Fig. 2a, 2e)

**Internal evidence.** In Fig. 2a the breakover point moves from 53.8 V at CG = 0 V to 46.0, 36.3, 28.3 and 24.5 V at 2, 4, 6 and 8 V (± 0.5 V), monotonically. Fig. 2e gives medians of 27, 22, 17 and 12 V for CG = 2 to 8 V over about 15 points each, and Fig. 2d a median of 68 V at CG = 0 V over about 20. The medians fall monotonically. The ranges overlap strongly (11 to 60 V at 2 V against 7 to 23 V at 8 V), and the paper does not say whether the same devices were followed across gate voltages, so the per-device effect is carried by Fig. 2a. One panel disagrees: Fig. 2i, labelled CG = 8 V, breaks over near 50 V (D-09).

**Literature.** A positive gate lowering the breakover voltage is the ordinary behaviour of a gated four-layer device; no source is needed for the observation.

**Alternatives.** The gate electrode contacts the p2 band directly, so it injects current and also shifts the potential of the channel next to J2. Either would lower the voltage at which any breakdown at J2 occurs, whether or not the device regenerates. The observation stands either way.

**Standard practice.** The number of devices and whether points are devices or sweeps are not stated (P-20); the gate current was not reported.

**Strongest reading.** The claim as written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2d, 2e
- **Summary:** Breakover falls monotonically with gate voltage in Fig. 2a (53.8 to 24.5 V) and in the medians of Fig. 2d and 2e (68 to 12 V).

### D-02: The snapback current is unaffected by the gate

**Check.** In Fig. 2a the five breakover points lie at 0.022 to 0.030 µA; four are within 0.022 to 0.025 µA and the CG = 8 V point is at 0.030 µA. Within about a third, the current at snapback does not change while the voltage halves. One device is shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The snapback current in Fig. 2a stays at 0.022 to 0.030 µA across gate voltages of 0 to 8 V.

### D-03: The gate lowers the holding voltage

**Claim (verbatim).** "… and (iii) decreases the holding voltage (VH)." (p. 6; Fig. 2a)

**Internal evidence.** As labelled, Fig. 2a shows the conducting branch at 19.1, 15.8, 10.8, 7.5 and 5.6 V for CG = 0 to 8 V. The same five branches appear in two other panels under different labels. Measured at 0.45 µA: Fig. 2f (sweep rate 1E-3 to 1E-1 µA/s) has them at 19.05, 15.7, 10.8, 7.4 and 5.5 V, and Fig. 3a (temperature RT to 100 °C at CG = +2 V) at 19.2, 15.9, 10.9, 7.6 and 5.6 V. The agreement holds along the branch: at 0.10 µA the values are 19.8, 16.5, 11.7, 8.4, 6.4 V in Fig. 2a, 19.7, 16.5, 11.6, 8.3, 6.3 V in Fig. 2f and 19.9, 16.6, 11.7, 8.4, 6.4 V in Fig. 3a. The reading uncertainty is 0.1 to 0.2 V. The blocking branches and breakover points of the three panels differ. The labels also conflict: the curve at 19.2 V in Fig. 3a is labelled CG = +2 V at room temperature, while Fig. 2a puts CG = 2 V at 15.8 V.

**Literature.** Not applicable.

**Alternatives.** Three different control variables would have to give the same five on-state voltages to within 0.2 V, in devices whose holding voltages otherwise scatter from 17 to 28 V (Fig. 2d). The paper does not say that a panel is replotted from another.

**Standard practice.** Panels presented as separate measurements should show separate data (P-19).

**Strongest reading.** One set of five conducting branches exists; the figures do not establish which variable produced it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2f, Fig. 3a, Fig. 2d
- **Would settle it:** The source data file for each curve of Fig. 2a, 2f and 3a, with device, gate voltage, sweep rate and temperature recorded.
- **Summary:** The five conducting branches of Fig. 2a coincide within 0.2 V with those of Fig. 2f and Fig. 3a, which are labelled as other experiments.

### D-04: Constant snapback current confirms space-charge modulation

**Claim (verbatim).** "The observed independence of the snapback current with applied CG confirms the space-charge-modulation-induced snapback, wherein a threshold current density is required to collapse the J2 space-charge region, an intrinsic device property independent of CG." (p. 7)

**Internal evidence.** The observation is D-02. It is informative: snapback happens at a fixed current and not at a fixed power (1.26 µW at CG = 0 V against 0.74 µW at 8 V), and at about a microwatt, where the temperature rise is of order 0.01 K for a thermal resistance of 10^3 to 10^4 K/W estimated from 285 nm of oxide under the channel. Self-heating is therefore not the trigger in these devices. No current density is computed (the channel width is not given), and no measurement shows the space-charge region collapsing.

**Literature.** None cited.

**Alternatives.** Any current-triggered instability gives a fixed threshold current, among them the turn-on of a single three-layer segment and trap filling. The invariance does not single out one.

**Standard practice.** "Confirms" needs a test that the alternatives fail (P-8).

**Strongest reading.** Snapback is triggered at a threshold current that the gate does not change, and it is not thermal.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, p. 7
- **Would settle it:** The threshold current against channel width, and a potential map of J2 just below and above snapback.
- **Summary:** A gate-independent threshold current is shown and excludes self-heating, but it does not single out space-charge modulation at J2.

### D-05: VH is independent of the gate pulse once it is removed

**Claim (verbatim).** "In contrast, in a gate-triggered latched thyristor, VH remains independent of the CG once the trigger is removed, due to the restored band-bending at J3 (Fig. 2c)." (p. 7; Fig. 2c)

**Internal evidence.** In Fig. 2c the traces for gate pulses of 0, 1 and 2 V coincide on the conducting branch at 3.7 ± 0.2 V, so the observation holds. The breakover points are also nearly the same (18.7, 18.0 and 17.5 V). The cause given, restored band bending at J3, is not measured. Whether the device was "gate-triggered" and "latched" is the subject of D-06. The current axis is labelled nA while the timing inset labels the current pulse in µA.

**Literature.** Not applicable.

**Alternatives.** The simplest reading is that a gate pulse that has ended leaves no trace on a measurement made afterwards.

**Standard practice.** The time-resolved voltage during and after the pulse would show what the gate did (P-10).

**Strongest reading.** After the gate pulse ends, the I-V curve is the same as with no pulse.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** Voltage waveforms across the device during and after the gate pulse at several anode currents.
- **Summary:** The post-pulse conducting branch is the same for all gate pulses, as stated; the cause and the latched state are not shown.

### D-06: The device latches

**Claim (verbatim).** "The device remains ON even after removing the CG, establishing successful latching." (p. 7; Abstract 3, 6)

**Internal evidence.** The paper defines the test itself: raise the anode current until the device turns on, remove the gate, and see that it stays on (p. 7). Two panels are offered. In Fig. 2c the gate pulse (4 to 6 ms) ends before the measurement window (about 6.2 to 7.8 ms). The trace for a 0 V pulse, that is no gate pulse, is the same as for 1 V and 2 V: the same blocking branch, breakover within 1.2 V (18.7, 18.0, 17.5 V) and the same conducting branch. At no anode current does the measured state differ between pulse and no pulse, so the panel shows no current at which the gate turned the device on and it then stayed on. Fig. 2h is a single trace with two levels marked on it (D-07). No voltage or current against time is shown for any device. All curves are taken with a current source; on an S-shaped curve each forced current has one voltage, so the device being "on" above the snapback current follows from the forced current, with or without a gate.

**Literature.** Thyristors are devices that "can be switched between two different conductance states" [C-004]; latching is that switching persisting after the trigger. The test is the paper's own.

**Alternatives.** That the gate pulse has no lasting effect explains Fig. 2c fully.

**Standard practice.** Hold the anode at a fixed voltage below breakover through a load, apply one gate pulse, and record the current before, during and after it; then reduce the current until the device turns off (P-25, P-10).

**Strongest reading.** After a gate pulse ends, the device follows the same curve as with no pulse. A latched state set by the gate is not shown in any narrower form; the S-shaped curve itself is B-01.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c and inset, Fig. 2h, p. 7
- **Would settle it:** A time trace at fixed anode voltage and load: off before a single gate pulse, on after it, and off again only when the current is brought below a holding value.
- **Summary:** The pulsed-gate traces with and without a gate pulse coincide, and no time trace shows a gate pulse turning the device on and the state persisting.

### D-07: The latching current exceeds the holding current

**Claim (verbatim).** "As shown in Fig. 2h, the latching current exceeds the holding current, consistent with conventional thyristors." (p. 7; Fig. 2h)

**Internal evidence.** Fig. 2h shows one trace: the blocking branch to 4.9 V at 2.5 nA, then the conducting branch at 1.55 V up to 10 nA. Two horizontal lines are drawn on it, "IL =5nA" and "IH=3.2nA". The text describes two different procedures, one with a gate pulse and increasing current and one with decreasing current, but the panel shows neither a downward sweep nor any gate signal, and the gate condition is not given. 3.2 nA is where the trace reaches the foot of the conducting branch, which is a usable reading of the holding point of a current-forced curve; 5 nA is a point further up the same branch with no visible feature, and the pulsed-gate panel (Fig. 2c) is another device, with its branch at 3.7 V and an axis ending at 2 nA. The two values therefore come from marks on one trace, and the larger has no measurement behind it in the figures.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Separate measurements for the two currents, each repeated, with the criterion stated (P-2, P-25).

**Strongest reading.** In this device the conducting branch begins near 3.2 nA.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-06
- **Basis:** paper: Fig. 2h, p. 7
- **Would settle it:** The downward current sweep and the gate-removal trace on which the two currents were read.
- **Summary:** Both currents are marks on a single trace; the gate-removal and downward-sweep measurements described in the text are not shown.

### D-08: Bistability

**Claim (verbatim).** "The device exhibits canonical thyristor behavior, including sharp snapback switching and bistability, triggered by electrical gating, thermal excitation, and optical illumination." (Conclusion, p. 10; Abstract 3, 6)

**Internal evidence.** The measured curves are S-shaped: between the holding and breakover voltages (5 to 184 V in Fig. 1d) the same voltage occurs on the blocking branch and on the conducting branch. Under voltage bias such a characteristic has two candidate states, so the curves imply the possibility of bistability, and they do so for gate, temperature and light settings alike. What is not shown is the device sitting in either state at one fixed bias, a transition between them caused by a trigger, the stability of each state in time, or a repeated cycle. Gate, heat and light are shown to move the breakover point of a current sweep; none is shown triggering a transition at fixed bias. The panel offered for hysteresis shows one trace (D-09), and the latching test shows no effect of the gate (D-06).

**Literature.** Bistable resistance is the defining property of a thyristor [C-004].

**Alternatives.** A current-controlled negative-resistance element that oscillates or drifts under voltage bias would give the same swept curve without two stable states.

**Standard practice.** A voltage-sourced measurement with a load line crossing both branches, and the state read before and after a trigger (P-25, P-13).

**Strongest reading.** The device has an S-shaped current-controlled characteristic with two branches over a common voltage range, whose breakover point shifts with gate voltage, temperature and light.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 1d, 2a, 2c, 2i, 3a, 4b
- **Would settle it:** Both states held at one supply voltage and load, with switching between them by a gate pulse and by a light pulse, over repeated cycles.
- **Summary:** S-shaped curves with two branches at the same voltage are shown; two stable states at fixed bias and triggered switching between them are not.

### D-09: Dual-sweep hysteresis at positive gate voltage

**Claim (verbatim).** "The dual (forward and then reverse)-sweep I-V hysteresis curves (Fig. 2i) further show that under CG>0V, as long as a positive gate voltage is applied, a reduction in the IAK below the holding current prevents the device from returning to its non-conducting or blocking state." (p. 7; Fig. 2i)

**Internal evidence.** Fig. 2i shows one line in one colour: a low-current branch out to about 50 V near 10 nA and a return to about 2 V followed by a rise to 0.5 µA. That is the S-shaped curve of a single upward current sweep. No second trace, arrow or marker distinguishes a reverse sweep, and no part of the plot shows the device staying on below a holding current. The breakover is near 50 V at CG = 8 V, whereas Fig. 2a gives 24.5 V and Fig. 2e a range of 7 to 23 V at the same gate voltage.

**Literature.** Not applicable.

**Alternatives.** If a reverse sweep retraced the forward one exactly, it would be hidden; that would mean no hysteresis in current.

**Standard practice.** Forward and reverse sweeps drawn distinguishably, with the sweep direction marked (P-18).

**Strongest reading.** At CG = 8 V one device shows the S-shaped curve with breakover near 50 V.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i, Fig. 2a, Fig. 2e
- **Would settle it:** The forward and reverse sweeps plotted in different colours with the current steps marked.
- **Summary:** The panel shows a single S-shaped trace with no distinguishable reverse sweep, and its 50 V breakover disagrees with Fig. 2a and 2e at the same gate voltage.

### D-10: Faster sweeps lower the breakover voltage

**Claim (verbatim).** "With the decreasing dt, the VBO decreases due to faster carrier injection." (Fig. 2g caption; p. 7)

**Internal evidence.** Fig. 2f shows breakover at 57.6, 42.6, 33.3, 27.5 and about 22 V for 1E-3 to 1E-1 µA/s, and Fig. 2g medians of 55, 41, 32, 25 and 18 V over about 10 points each, with adjacent boxes that barely overlap. The trend is clear and has statistics. The step times are described as "0.01s to 1s in steps of 0.5s", which is not possible as written. The cause is judged in D-12. This verdict is for the observation.

**Literature.** Reference 36 reports sweep-rate-dependent breakdown in TMD transistors with the opposite sign, attributed to defect states [C-001].

**Alternatives.** A slow process in the sample (trap charging, adsorbates) that raises the breakover voltage the longer the bias is applied. See D-12.

**Standard practice.** The order of the sweeps and a repeat of the first rate at the end (P-30).

**Strongest reading.** The claim as written, as an observation.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f, 2g
- **Summary:** Breakover falls from about 55 V to 18 V as the sweep rate rises a hundredfold, in a representative device and in the statistics.

### D-11: Faster sweeps lower ΔV and the holding voltage

**Claim (verbatim).** "Consequently, a higher IAK injection rate accelerates the collapse of J2, and reduces the series resistance in the ON state, leading to smaller ΔV (inset Fig. 2f) and VH." (p. 7; Fig. 2f)

**Internal evidence.** As labelled, Fig. 2f shows the conducting branch at 19.05, 15.7, 10.8, 7.4 and 5.5 V (at 0.45 µA) for increasing sweep rate, and the inset ΔV falling from about 25 to 5.5 V. The fall of ΔV is carried mainly by the breakover voltage, which drops from 57.6 to about 22 V and has its own statistics (D-10). The inset is close to the main panel when the on-state voltage is read at the foot of the branch (0.028 µA, the reading at which Fig. 3d agrees with Fig. 3a, E-03): breakover minus that voltage is 31.9, 20.1, 13.1, 10.8 and 6.9 V, against 25, 19.5, 12, 9 and 5.5 V in the inset (error bars about ± 1 to 3.5 V). The difference is 0.6 to 1.8 V for four rates and 6.9 V at the lowest. The definition of ΔV is not stated. The five conducting branches are those of Fig. 2a and Fig. 3a within 0.2 V (see D-03), so this panel does not show on its own that the sweep rate sets the holding voltage. A "series resistance" is not what the branch shows: it is vertical (D-03, C-09).

**Literature.** Not applicable.

**Alternatives.** As for D-03.

**Standard practice.** Separate data for separate measurements (P-19); the definition of ΔV (P-2).

**Strongest reading.** ΔV falls as the sweep rate rises, chiefly because the breakover voltage falls. That the holding voltage falls with sweep rate, and that a series resistance is reduced, are not established by this panel.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2f and inset, Fig. 2g, Fig. 2a, Fig. 3a
- **Would settle it:** The source data for each curve of Fig. 2f and the definition of ΔV used in the inset.
- **Summary:** ΔV falls with sweep rate because breakover falls; the holding-voltage trend is not established, since the conducting branches of Fig. 2f coincide with those of Fig. 2a and 3a.

### D-12: The depletion region cannot keep up with fast sweeps

**Claim (verbatim).** "When dIAK/dt increases rapidly, the depletion region width at junction J2 fails to maintain its steady state value with time, causing transient narrowing." (p. 7)

**Internal evidence.** No time-resolved measurement is given. The rates are 0.001 to 0.1 µA/s, with steps lasting 0.01 to 1 s. A depletion region adjusts in the time it takes majority carriers to redistribute. For a sheet over 285 nm of oxide this is of order R·C·L², with C = 3.9 ε0 / 285 nm = 1.2 × 10^-4 F/m² and L about 3 µm; to reach even 10 ms the sheet resistance would have to be about 9 × 10^12 Ω per square. The whole device in its blocking state measures about 3 × 10^10 Ω or less (Fig. 3c: 51 V over 1.9 nA as printed). On that estimate the junction follows the bias about three hundred times faster than the shortest step (9 × 10^12 against 3 × 10^10 Ω). The relative permittivity of the oxide is a textbook value not re-checked in this run.

**Literature.** Slow, sweep-rate-dependent shifts in TMD devices are attributed to defect states in reference 36 [C-001].

**Alternatives.** Charge trapping at the oxide interface or adsorbates in air, which act on a time scale of seconds and would make the breakover voltage depend on how long the bias has been applied. The paper does not test for this (P-30).

**Standard practice.** A time scale should be estimated for a proposed dynamic mechanism (P-8).

**Strongest reading.** Some process with a time constant of 0.01 to 1 s affects breakover.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7, Fig. 2f, Fig. 3c; C-001
- **Would settle it:** Breakover voltage against hold time at fixed bias, in air and in vacuum.
- **Summary:** No time-resolved data are given, and an order-of-magnitude estimate puts the junction's response far faster than the 0.01 to 1 s steps.

### D-13: A lower sweep rate minimizes the voltage drop

**Claim (verbatim).** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)." (p. 7)

**Internal evidence.** The panel cited shows the opposite. In the inset of Fig. 2f, ΔV is largest (about 25 V) at the lowest rate and smallest (about 5.5 V) at the highest; the conducting-branch voltage is likewise highest (19 V) at the lowest rate. The preceding sentence of the text says the same: a higher rate leads "to smaller ΔV". No heating or stability measurement is reported.

**Literature.** Not applicable.

**Alternatives.** The sentence may intend "higher"; as written it contradicts its own figure.

**Standard practice.** Not applicable.

**Strongest reading.** None: the cited panel shows the reverse.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f inset, p. 7
- **Would settle it:** Correcting the sentence, and a heating or stability measurement if one is claimed.
- **Summary:** The inset of Fig. 2f shows the largest voltage drop at the lowest sweep rate, the opposite of the sentence.

### D-14: Device-to-device statistics at CG = 0 V

**Check.** Fig. 2d shows about 20 points for each of VBO (45 to 86 V, median 68), VH (17 to 28 V, median 23) and ΔV (19 to 66 V, median 46). The spread is plausible for hand-made devices. The number of devices is not stated anywhere, and the paper does not say whether a point is a device or a sweep (P-20). The medians agree with one another: 68 - 23 = 45 against the plotted 46, within reading error.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d
- **Would settle it:** The number of devices, and the per-device values in a table.
- **Summary:** The spread is shown, but how many devices there are and whether a point is a device or a sweep is not stated.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 6 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06, D-08
- Registry changes made in this phase: none
- Changed in Phase 7: D-11 from Unsupported to Partially Supported (the inset of Fig. 2f is close to the main panel when the on-state voltage is read at the foot of the branch); the factor in D-12 corrected from a thousand to about three hundred.
