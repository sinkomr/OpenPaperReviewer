# Group D: Gate control, latching and slew rate

**Shared on-state curves (used by D-01, D-03, D-07, D-12 and group E).** Figs. 2a (CG = 0, 2, 4, 6, 8 V), 2f (dIAK/dt = 1e-3 to 1e-1 uA/s) and the first five curves of Fig. 3a (21, 40, 60, 80, 100 C, stated to be at CG = +2 V) were digitized at nine currents from 0.06 to 0.45 uA. The five high-current branches coincide pairwise: 19.1, 15.8, 10.8, 7.5 and 5.5 V at 0.45 uA, with mean absolute differences of 0.03-0.07 V and a maximum of 0.3 V, about the reading precision of the raster panels (one pixel is 0.10-0.14 V; Fig. 3a is vector-drawn). The curvature near the knee matches too. The forward branches and breakover voltages differ between the panels (for the first curve 53.5, 57.5 and 61 V). Three independent experiments, changing gate voltage, slew rate and temperature, would not be expected to give the same five curves. At least two of the three sets of labels therefore do not describe the on-state data plotted; which set, if any, does cannot be told from the paper.

### D-01: gate lowers breakover voltage

**Claim (verbatim).** "Increasing CG (i) lowers the snapback voltage (VBO)" (p. 6)

**Internal evidence.** Fig. 2a: VBO about 53.5, 46, 36.5, 28.5, 23.5 V for CG = 0 to 8 V. Across devices, medians 68 V at CG = 0 (Fig. 2d) and 27, 22, 17, 12 V at CG = 2 to 8 V (Fig. 2e). The statistics carry the trend independently of Fig. 2a. They disagree with Fig. 3e, where the room-temperature median at CG = +2 V is 57 V, and the pulsed curves of Fig. 2c show only a small fall (about 18.9, 18.2 and 17.4 V for CG = 0, 1, 2 V).

**Literature.** Gate triggering is how thyristors work; no source is needed for the observation.

**Alternatives.** Order of measurement (drift or trap charging while CG is stepped) is not excluded. CG is a direct contact to p2, so a positive voltage forward-biases J3 and injects current; the gate current is not reported (P-23).

**Standard practice.** Gate current, randomised or repeated gate order.

**Strongest reading.** Across devices, breakover voltage is lower at higher CG.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2d; Fig. 2e; Fig. 2a
- **Summary:** Cross-device statistics show VBO falling with gate voltage, though absolute values differ between figures.

### D-02: snapback current unaffected

**Check.** In Fig. 2a all five curves turn back near 25 nA; on a 0-0.5 uA axis a change of a few nA would not be visible. The other panels turn back at other currents (about 10 nA in 2f, 0.1 nA in 2c), which the paper does not discuss.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Summary:** Within the one gate series the turn-back current does not visibly move.

### D-03: gate lowers holding voltage

**Claim (verbatim).** "decreases the holding voltage (VH)" (p. 6)

**Internal evidence.** The only evidence is the on-state branches of Fig. 2a. The same five branches appear as a slew-rate series in Fig. 2f and a temperature series in Fig. 3a (see the head of this file). No VH statistics at CG > 0 exist.

In addition, at CG = 8 V the on-state anode voltage (5.5 V) is below the gate voltage, with both referred to the cathode (schematic Fig. 1c). Current flowing from anode through p2 to cathode would then require a large voltage drop inside the gate contact; the gate current and the gate connection during these sweeps need to be stated.

**Literature.** None.

**Alternatives.** The series may be a slew-rate or temperature series carrying a gate label.

**Standard practice.** Independent data per condition (P-16).

**Strongest reading.** Nothing can be attributed to CG with confidence.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; Fig. 2f; Fig. 3a
- **Would settle it:** the raw sweep files for Figs. 2a, 2f and 3a with timestamps and settings.
- **Summary:** The curves offered for gate dependence also appear under two other variables.

### D-04: latching after gate removal

**Claim (verbatim).** "The device remains ON even after removing the CG, establishing successful latching." (p. 7)

**Internal evidence.** In Fig. 2c the curves for CG = 0, 1 and 2 V nearly coincide. Read from the figure, breakover is about 18.9, 18.2 and 17.4 V, and the branches otherwise agree to within about 0.2 V. CG = 0 is the case with no gate pulse, and it switches on and stays on just the same. The IAK pulse (4-8 ms) overlaps the CG pulse (4-6 ms) and the current is forced throughout the reading window, so a device that is on in that window is held on by the source. The inset gives a 0.2 uA current pulse, 100 times the largest current plotted (2 nA).

**Literature.** Not needed.

**Alternatives.** The voltage in the window is that of the self-triggered I-V at the sourced current. The 1.5 V shift in breakover may be a real gate effect or sweep-to-sweep change; no repeats are shown.

**Standard practice.** At a bias where the device blocks, apply a gate pulse, remove it, and show that the device stays on under a fixed voltage and load; then show turn-off below IH (P-22, P-23).

**Strongest reading.** A gate pulse of up to 2 V shifts the breakover of the pulsed-scheme curve by about 1.5 V; below the turn-back current all three follow the same blocking branch.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2c and inset; p. 7
- **Would settle it:** voltage-biased gate-pulse transients, with and without the pulse, from the same blocking point.
- **Summary:** The ungated curve also switches on, and current is forced while reading, so gate latching is not shown.

### D-05: VH independent of CG after trigger removal

**Check.** Fig. 2c shows the same ON voltage (about 4 V, within 0.2 V) for CG = 0, 1, 2 V, read after CG is off. That the voltage does not depend on a pulse that has ended is shown. That the device was gate-triggered is not (D-04).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Would settle it:** as for D-04.
- **Summary:** Identical curves are shown; the triggered and latched framing is not.

### D-06: latching current above holding current

**Claim (verbatim).** "the latching current exceeds the holding current, consistent with conventional thyristors" (p. 7)

**Internal evidence.** Fig. 2h is one current sweep with two horizontal lines drawn at 3.2 and 5 nA on the monotonic on-branch. No gate is applied or removed and no descending sweep is shown, so neither current has been measured by its definition, which the paper itself gives on p. 7. The inset, labelled "Holding current", is a rising sweep to 3.5 nA.

**Literature.** None.

**Alternatives.** Any two points on an on-branch can be so labelled.

**Standard practice.** Latching: minimum current at which the device stays on after the trigger is removed. Holding: current at which it turns off on the way down (P-22).

**Strongest reading.** Not established.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2h; p. 7
- **Would settle it:** gate-removal and descending-sweep measurements.
- **Summary:** IL and IH are marked on a single rising sweep, not measured.

### D-07: hysteresis and bistability

**Claim (verbatim).** See registry: under CG > 0, reducing IAK below holding current does not restore blocking (pp. 7-8).

**Internal evidence.** The Fig. 2i inset shows a loop at CG = 8 V: a low branch out to 50 V near 10 nA, snapback to about 2 V, and a near-vertical return at 1-2 V down to about 1 nA. So the return path differs from the forward path, for one sweep. VBO here is about 50 V, against 23.5 V at CG = 8 V in Fig. 2a and 7-23 V in Fig. 2e (P-13). No CG = 0 dual sweep is shown, so the role of the gate is not tested.

**Literature.** None.

**Alternatives.** Slow trap charge or persistent conductivity gives the same hysteresis; no rate dependence or repeat cycle is shown.

**Standard practice.** Repeated loops, both gate states, and a hold-time test (P-22).

**Strongest reading.** One current sweep at CG = 8 V is hysteretic.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2i; Fig. 2e
- **Would settle it:** repeated dual sweeps at CG = 0 and CG > 0 with retention times.
- **Summary:** One hysteresis loop is shown; its cause and the role of the gate are not tested.

### D-08: VBO falls with faster current ramp

**Check.** The claim's "decreasing dt" means a shorter step time, so a higher dI/dt. Fig. 2g shows medians of about 55, 41, 33, 25 and 18.5 V for dI/dt from 1e-3 to 1e-1 uA/s, about ten points each, and the forward branches of Fig. 2f follow. The gate voltage for Fig. 2g and the meaning of "0.01s to 1s in steps of 0.5s" are unclear. The direction is established as measured; its explanation is not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2g; Fig. 2f
- **Summary:** Device statistics show VBO falling as the current ramp speeds up.

### D-09: low ramp rate minimizes voltage drop

**Claim (verbatim).** "A lower dI/dt minimizes voltage drop, thereby reducing device heating and improving long-term stability (Fig. 2f)." (p. 7)

**Internal evidence.** Fig. 2f shows the opposite: the lowest rate, 1e-3 uA/s, has the highest ON voltage (19.1 V against 5.5 V at 1e-1) and the highest delta-V (about 25 V in the inset). The sentence before it on p. 7 says a higher rate leads to smaller delta-V and VH. No heating or lifetime measurement is shown.

**Literature.** Not needed.

**Alternatives.** None.

**Standard practice.** Not applicable.

**Strongest reading.** A lower rate gives a larger voltage.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2f and inset
- **Would settle it:** correction of the sentence, or a stability measurement.
- **Summary:** The cited figure shows the largest voltage drop at the lowest ramp rate.

### D-10: negative gate raises VBO and VH

**Check.** No data at CG < 0 are shown, although p. 7 also appeals to "enhanced photocurrent localized at J2 under CG<0V", which is not shown either.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; p. 12
- **Would settle it:** the negative-gate I-V and photocurrent maps.
- **Summary:** No negative-gate data are shown.

### D-11: gate current injection

**Check.** No measurement with an injected IG is shown.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7; p. 12
- **Would settle it:** I-V for a series of IG values.
- **Summary:** No gate-current data are shown.

### D-12: VH falls with faster ramp

**Check.** The evidence is the on-state branches of Fig. 2f, which coincide with those of Figs. 2a and 3a (head of this file). The inset delta-V (25.5, 19.5, 12, 9, 5.5 V) also does not equal breakover minus the 0.45 uA voltage of the main panel (about 38, 27, 23, 20, 16 V); no definition is given that would reconcile them. Subtracting the inset values from the Fig. 2g medians would give a VH that falls with ramp rate (about 30, 22, 21, 16, 13 V), but the inset does not say which devices or definition it uses and the paper reports no VH for Fig. 2g, so this does not establish the claim.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2f; Fig. 2a; Fig. 3a
- **Would settle it:** the raw sweeps and the definition of delta-V.
- **Summary:** The curves offered for slew-rate dependence of VH appear under two other variables.

### D-13: gate raises n-p-n gain

**Check.** No gain or base current is measured; Fig. 2b is a schematic. Gate current is not reported, and at CG = 8 V the on-state voltage lies below CG (D-03), which the simple picture does not cover.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 7; Fig. 2b
- **Would settle it:** three-terminal measurement of collector and base currents on an n-p-n segment.
- **Summary:** The gain mechanism is described, not measured.

## Group D summary

- Verdicts: 3 Supported, 2 Partially Supported, 5 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: D-04
- Registry changes made in this phase: the slew-rate claim split into D-08 (VBO) and D-12 (VH); D-13 added for the gain interpretation; D-07 marked headline (the abstract's "bistability")
