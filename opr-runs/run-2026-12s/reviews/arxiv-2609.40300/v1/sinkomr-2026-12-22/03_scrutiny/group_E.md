# Phase 3: Group E, Conduction, impedance and pulses

### E-01: Log-log slopes

**Check.** Fig. 5a shows slope 1 below the SET voltage. The negative-bias HRS fit is m = 1.15, where the text says m = 1. Ref. [54] is cited for the method; only its abstract was read, and it concerns a halide-perovskite memory [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Summary:** The fitted lines follow the low-voltage data with slope one.

### E-02: SCLC filament

**Claim (verbatim).** "the observed SCLC-like conduction after the SET point in the LRS suggests that the filament is not perfectly metallic and may be influenced by surrounding trap-rich regions" (2.3, p.11-12)

**Internal evidence.** Region 2 (m = 2.15) is the forward sweep just after the jump; the return branch over 0.025-1.2 V has m = 1 and higher current. A static trap-filled SCLC law would be the same both ways. The m = 2.15 segment is more likely the SET transition still progressing.

**Literature.** A power-law slope alone does not identify SCLC (reviewer's judgement). The abstract of [54] does not mention the analysis [C-005].

**Alternatives.** Continued filament growth, self-heating, series resistance.

**Standard practice.** Thickness and temperature dependence before assigning SCLC (P-5).

**Severity note.** The paper words this as 'suggests' and 'may be' (p.11-12), and neither the abstract nor the Conclusion uses the SCLC assignment; the mechanism conclusion (C-08) stands or falls without it.

**Strongest reading.** Current rises superlinearly while the state is still changing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5a
- **Would settle it:** Repeat the sweep in the set state without further SET, at several temperatures.
- **Summary:** The m = 2.15 branch is history dependent: the return sweep over the same voltages is ohmic.

### E-03: Thin-film slope after rupture

**Check.** Fig. S6 was not supplied.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: 2.3 (Fig. S6 not supplied)
- **Would settle it:** Fig. S6.
- **Summary:** Evidence only in missing Fig. S6.

### E-04: Inductive loop with bias

**Check.** Fig. 5c shows fourth-quadrant arcs at 0.3 and 0.5 V. At 0.2 V no crossing is visible in the plotted range, though Fig. 5d shows negative capacitance there. The 0.3 V curve has a gap at low frequency. Axis tick labels (1k repeated between 900 and 2k) are misformatted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5c, 5d
- **Summary:** Loops appear at 0.3 and 0.5 V, and low-frequency capacitance is negative from 0.2 V.

### E-05: NC from coupled dynamics

**Claim (verbatim).** "reveals pronounced negative capacitance (inductive) behaviour at low bias voltages, arising from coupled electronic-ionic dynamics" (Abstract; 2.3 p.12)

**Internal evidence.** NC appears from 0.2 V; V_SET is about 0.13 V in Fig. 5a and 0.18-0.21 V in Fig. 2. A DC bias of 0.3-0.5 V therefore drives the SET process during a low-frequency sweep. Arc sizes (about 1.7 kohm at 0.3 V) lie between LRS (about 12 ohm) and HRS (about 20 kohm), consistent with a partly formed, evolving state. The authors could reply that these values show the device never SET during the sweep; the paper records no state or DC current that would show it. No stationarity or Kramers-Kronig test, amplitude, area or sweep order is given.

**Literature.** EIS assumes a system that does not change during the measurement [C-007]. The NC interpretation is carried over from halide perovskite solar cells [C-001].

**Alternatives.** Drift from filament growth or heating produces low-frequency inductive features.

**Standard practice.** Bias below V_SET or demonstrated stationarity, Kramers-Kronig residuals, DC current before and after (P-15).

**Strongest reading.** Apparent negative capacitance appears when the bias reaches the switching range.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 5a, 5c, 5d; C-007
- **Would settle it:** Kramers-Kronig residuals and forward/backward frequency sweeps with the DC current logged.
- **Summary:** Negative capacitance is measured, but the bias where it appears is at or above V_SET, so the state may change during the sweep.

### E-06: Low transition voltage meaning

**Claim (verbatim).** "the exceptionally low transition voltage (Vt) observed here (Vt > 0.1 V) indicates a high NC response arising from coupled electronic-ionic dynamics" (2.3, p.12)

**Internal evidence.** 'Vt > 0.1 V' is a lower bound; 'exceptionally low' needs an upper bound (the data place the onset between 0.1 and 0.2 V) and a benchmark. Sulfur defects and recombination are named but neither measured nor computed.

**Literature.** [20] reports NC after a specific bias in Sb-based perovskite-inspired solar cells and ties it to recombination and ion mobility (abstract) [C-001]; it does not measure AgBiS2.

**Alternatives.** The onset coincides with V_SET (E-05).

**Standard practice.** Compare against other materials under equal conditions (P-5).

**Severity note.** The Conclusion's 'pronounced apparent negative capacitance' rests on Fig. 5c,d (p.13), assessed under E-05, not on this comparison of transition voltages.

**Strongest reading.** NC sets in between 0.1 and 0.2 V bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5d; C-001
- **Would settle it:** A recombination-independent test, for example NC onset versus illumination and thickness.
- **Summary:** Vt is only bounded from below, no comparison is made, and the named defect causes are not tested.

### E-07: Cumulative pulse response

**Check.** Fig. 5e,f show a monotonic increase. Pulse width, period and read condition are not stated, and the response is measured at the write voltage.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5e,f
- **Summary:** The current envelope rises from about 1.8 to 9 mA over the train.

### E-08: Synaptic emulation

**Claim (verbatim).** "pulse measurements demonstrate gradual conductance modulation under pulse trains, emulating synaptic responses relevant for neuromorphic computing" (Abstract; 2.3 p.13)

**Internal evidence.** 200 mV is comparable to or above V_SET (about 0.10-0.21 V), so the train is probably an incremental SET: current rises from about 1.8 mA (about 110 ohm) to about 9 mA (about 22 ohm). Only potentiation is shown; no depression, relaxation after pulses, paired-pulse or repeatability. The link to negative capacitance is asserted.

**Literature.** A related halide-framework memristor study reports potentiation and paired-pulse facilitation with decay [C-002], a fuller set of tests.

**Alternatives.** Joule heating or continuous drift would also raise current monotonically.

**Standard practice.** LTP and LTD, retention of levels, cycle repeatability (P-7).

**Strongest reading.** Current accumulates under repeated 200 mV pulses in one device.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 5e,f; C-002
- **Would settle it:** Potentiation and depression cycles with read pulses below V_SET.
- **Summary:** One potentiation train at 200 mV, at or above V_SET; no depression, decay or pulse-timing dependence.

## Group E summary

- Verdicts: 3 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-08
- Registry changes made in this phase: none
