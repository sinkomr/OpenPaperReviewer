# Group D: Gate control, latching and dynamics

### D-01: Effect of CG on V_BO, snapback current and V_H

**Check (corrected 2026-12-23).** V_BO: Fig. 2e shows medians of about 27, 22, 17 and 12 V for CG = 2–8 V (about 15 devices per box), so the fall of V_BO with CG is shown. Snapback current: Fig. 2a shows an unchanged low-current plateau (about 0.02 µA) in the device shown. V_H: the only evidence is the ON branches of Fig. 2a. Read from the figure at 0.20 µA they are at 19.4, 15.9, 11.0, 7.8 and 5.8 V for CG = 0, 2, 4, 6 and 8 V. The five ON branches of Fig. 2f, labelled as five sweep rates, are at 19.3, 16.0, 11.1, 7.8 and 5.9 V, and those of Fig. 3a, labelled RT, 40, 60, 80 and 100 °C at CG = +2 V, are at 19.3, 16.0, 11.1, 7.8 and 5.8 V. From 0.05 to 0.48 µA the three sets agree within 0.18 V (one pixel is 0.10 V in Fig. 2a and 0.14 V in Fig. 2f). The breakover points differ between the panels (first curve about 54, 58 and 61 V). The labels also conflict: the 19 V branch is CG = 0 V in Fig. 2a and CG = +2 V at room temperature in Fig. 3a. The paper does not say that a curve is shown more than once. These branches therefore do not establish a dependence of V_H on CG. How the coincidence arose cannot be told from the figures, and this review draws no conclusion about it.

Two further caveats: the same CG = 2 V gives a V_BO median of about 27 V in Fig. 2e and about 57 V at 21 °C in Fig. 3e (see E-01), and the gate current I_G is not reported, so "gate voltage" may be base-current injection through a metal contact on WSe2 rather than field control.

**Strongest reading.** V_BO falls with CG across devices, and the snapback current is unchanged in the device shown. The fall of V_H with CG is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2e; Fig. 2f and 3a (coinciding ON branches)
- **Would settle it:** The raw sweeps behind Figs. 2a, 2f and 3a with device, date, CG, sweep rate and temperature, and V_H against CG for several devices.
- **Summary:** V_BO falls with CG across devices; the V_H trend rests on Fig. 2a, whose ON branches coincide with those of Figs. 2f and 3a.

### D-02: Independence of snapback current confirms space-charge modulation

**Check.** The only evidence is the flat plateau in Fig. 2a. Independence of the snapback current from CG is compatible with a threshold current set by the J2 region, but it equally follows if the gate contact carries current to a different node or if the plateau is the leakage floor of the instrument at the nA–0.02 µA level. "Confirms" is not shown; no gate-current or alternative test is given.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6–7; Fig. 2a
- **Would settle it:** Gate current and a calculation of the J2 space-charge collapse condition.
- **Summary:** The flat plateau is compatible with, but does not confirm, the proposed mechanism.

### D-03: Latching after gate removal

**Claim (verbatim).** "The device remains ON even after removing the CG, establishing successful latching." (p. 7; "electrical latching", Abstract p. 1)

**Internal evidence.** Fig. 2c (400 dpi): the inset shows a 2 V CG pulse from 4 to 6 ms, an I_AK pulse 4–8 ms (marked 0.2 µA) and a measurement window at 6.2–7.8 ms, after the gate pulse. The plotted I–V (axis 0–2 nA) for CG = 0, 1 and 2 V lie on top of one another: breakover near 18 V and the same ON branch (about 4 V) for all three. The CG = 0 V curve, which received no gate pulse, also switches ON, so the figure does not show a gate pulse turning the device ON or the state persisting because of it. It is also at odds with Fig. 2a and 2e, where 2 V lowers V_BO from about 68 V to about 27 V. The inset gives I_AK = 0.2 µA while the plot is in nA. Fig. 2h gives I_L = 5 nA and I_H = 3.2 nA for one device, and Fig. 2i shows a hysteresis loop with the ON state held while CG = 8 V is applied (D-05).

**Authors' reply considered (Phase 7).** The Fig. 2c caption states its purpose: "Here, the holding voltage (VH) is invariant with CG voltage." The overlap of the three curves is therefore what the authors intend to show (V_H independent of CG after the gate pulse). That answers why the curves coincide but not the objection: the CG = 0 V trace, which carries no gate pulse, also switches ON and holds, so the figure shows no gate-triggered difference, and V_H invariance does not demonstrate latching by the gate.

**Literature.** For a current-driven device, ON persistence while I > I_H is a property of any S-type switching device, including thermal ones (Ridley, C-007, not opened).

**Alternatives.** Self-triggered switching of the current-driven device, independent of the gate pulse.

**Standard practice.** Compare CG = 0 (no pulse) with a pulse, at the same I_AK, so the difference is the gate (P-7, P-24).

**Strongest reading.** The ON state persists, for at least the 1.6 ms window, while the anode current is held above I_H (hysteresis, bistability); that a gate pulse triggers and latches it is not distinguished from self-triggering in Fig. 2c.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2c (CG = 0, 1, 2 V overlap), Fig. 2a, 2e, 2h
- **Would settle it:** The same pulsed sequence at I_AK below the self-trigger level, with and without the gate pulse, and the retention time after the pulse.
- **Summary:** Hysteretic persistence is shown; Fig. 2c's three CG curves coincide, so gate-triggered latching is not shown.

### D-04: I_L above I_H

**Check.** Fig. 2h gives I_L = 5 nA and I_H = 3.2 nA (one device, V_BO of about 5 V, V_H of about 1.6 V, read at 300 dpi) with no uncertainty; the current step used (Methods: about 99 nA) is larger than the difference, so the pulsed method must differ from the DC sweeps described. For one device the ordering is shown, which is the claim.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2h
- **Summary:** I_L = 5 nA exceeds I_H = 3.2 nA in the device shown.

### D-05: Hysteresis with CG applied

**Check.** Fig. 2i (CG = 8 V): the forward and reverse branches differ, with a spike to 0.5 µA at about 2 V and a loop in the log inset between about 1 and 2×10^-8 A out to 50 V; the text's statement that the ON state is held while the gate is applied is consistent with the figure. This is gate-assisted holding, not latching (D-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i
- **Summary:** The loop at CG = 8 V shows the ON state held on the reverse sweep.

### D-06: V_BO and V_H fall with dI/dt

**Check (corrected 2026-12-23).** V_BO: Fig. 2g shows medians of about 55, 41, 32, 25 and 18 V for 1e-3 to 1e-1 µA/s (about 10 devices per box), so the fall of V_BO is shown. V_H: the evidence is the ON branches of Fig. 2f, which run from about 19 V to about 5.6 V. They coincide within 0.18 V, from 0.05 to 0.48 µA, with the five ON branches of Fig. 2a (labelled as gate voltages) and with five of the eight in Fig. 3a (labelled as temperatures); the values are in D-01. They therefore do not establish a dependence of V_H on the sweep rate. The ΔV inset follows V_BO as well as V_H and does not separate them. The caption says "dt sec varying from 0.01s to 1s in steps of 0.5s" and the axis spans two decades: with the Methods current step (about 99 nA) dt = 0.01 s gives about 10 µA/s and 1e-3 µA/s needs about 99 s (calculation), so the stated settings and the axis do not match.

**Strongest reading.** V_BO falls with dI/dt across devices. The fall of V_H is not established.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f, 2g; Fig. 2a and 3a (coinciding ON branches)
- **Would settle it:** The raw sweeps behind Figs. 2a, 2f and 3a, and V_H against dI/dt for several devices.
- **Summary:** V_BO falls with dI/dt across devices; the V_H trend rests on Fig. 2f, whose ON branches coincide with those of Figs. 2a and 3a.

### D-07: Transient narrowing of J2 explains the dI/dt dependence

**Check.** No measurement addresses the J2 width during the sweep. The paper's own ref. 36 (C-001) finds, for MoS2 FETs, that breakover falls at the slower slew rate and attributes it to mid-gap states, so charge trapping is an ordinary alternative; here V_BO is higher at the slower rate (Fig. 2g), a different sign in a different drive mode. Heating or trap charging during the slower sweep are not excluded. The depletion-narrowing account is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7; C-001
- **Would settle it:** Sweeps at fixed dI/dt with different waiting times, or pulsed I–V, to separate trapping and heating from J2 dynamics.
- **Summary:** The depletion-narrowing mechanism is hypothesised, with trapping and heating not excluded.

### D-08: Lower dI/dt minimizes the voltage drop

**Check.** The text says that a higher injection rate gives smaller ΔV and V_H, and then that "A lower dI/dt minimizes voltage drop". Fig. 2f's inset shows ΔV of about 25 V at 1e-3 µA/s falling to about 5 V at 1e-1 µA/s, so the lower rate gives the larger ΔV. The sentence contradicts the figure unless "voltage drop" means something else; no long-term stability data are shown.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7 vs Fig. 2f inset and caption ("with increasing dt, ΔV increases")
- **Summary:** Fig. 2f's inset shows ΔV larger at lower dI/dt; the text says the opposite and gives no stability data.

### D-09: Negative CG raises V_BO and V_H

**Check.** No CG < 0 data are shown anywhere in the paper, nor a CG < 0 photocurrent map.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; no CG < 0 data
- **Would settle it:** I–V and photocurrent at CG < 0.
- **Summary:** A negative-gate effect is stated with no data.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01 (G-06), D-03 (G-03)
- Registry changes made in this phase: none
