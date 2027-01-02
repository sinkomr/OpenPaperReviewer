# Group F: Electromechanical function

### F-01: Self-powered sensor and harvester

**Claim (verbatim).** "the living fungal phase enables the material to operate as an active sensing and triboelectric energy harvesting medium" (Abstract)

**Internal evidence.** Living gamma gives pulses to about 420 mV; killed gamma is flat (Fig. S3o); conductive silicone gives about 6 V (Fig. S3m), about 14 times more.

**Literature.** Not needed.

**Alternatives.** Galvanic offset at copper pins in wet inoculum, switched by contact resistance.

**Standard practice.** P-23.

**Strongest reading.** The living lattice produces a voltage that follows cyclic loading.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l; paper: Fig. S3o
- **Would settle it:** As for F-02.
- **Summary:** A load-synchronous voltage is seen with living inoculum and not with killed; that it is triboelectric harvesting is not established (F-02).

### F-02: TENG-dominant mechanism

**Claim (verbatim).** "the results support a TENG-dominant mechanism in which the TPU–PLA pair generates triboelectric charge" (p.17)

**Internal evidence.** Headline: no; the abstract statement it serves is F-01. Calculation 1. Eq. (41) gives V = R I; a linear source with passive impedance has I(2R) <= I(R), so V(20M)/V(10M) <= 2. Fig. 4n: 292/62 = 4.7 (+/- 0.5). This holds for any linear source, so it questions the sweep, not triboelectricity in particular. Calculation 2. Eq. (43), A = 409 mm^2, t/eps = 0.268 mm: C = 14 pF closed, 1.8 pF open; at 0.5 Hz the impedance is 24 to 180 Gohm, against a 20 Mohm optimum. Calculation 3. Fig. 4l,o show plateaus of about 0.5 s at peak compression, where displacement current is near zero. An unreported parasitic capacitance of several nF could explain 2 and 3, not 1. The silicone control's trace (Fig. S3m) is also one-signed.

**Literature.** A TENG of TPU/PLA and carbon-fibre-filled TPU/PLA films has its matched load at 30 Mohm [C-003], so megaohm optima occur in other devices.

**Alternatives.** Contact-switched electrochemical offset at the pins (untested; the flat killed control, Fig. S3o, counts against a purely chemical offset); parasitic capacitance; filtering.

**Standard practice.** Show current, raw traces and the filter (P-9, P-23).

**Strongest reading.** The architecture with a conductive silicone filler gives a load-synchronous signal (Fig. S3m), and the killed device gives none; the origin of the living signal is open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l; paper: Fig. 4n; paper: Eqs. (41), (43); paper: Fig. S3m; C-003
- **Would settle it:** Short-circuit current, frequency dependence, static-hold decay and lead reversal on raw traces.
- **Summary:** The load sweep (4.7-fold voltage rise from 10 to 20 Mohm) and plateaus do not follow from the paper's own model, and the controls do not identify the living device's source.

### F-03: Voltage growth

**Claim (verbatim).** "Voltage increased from approximately 10 to 428 mV" (Abstract (listing) / Discussion p.18)

**Internal evidence.** p.13 gives approximately 420 mV and "42-fold"; p.18 gives 428. The filter behind "filtered peak-to-peak voltage" is not described. One specimen.

**Literature.** None.

**Alternatives.** Origin is treated in F-02.

**Standard practice.** P-9.

**Strongest reading.** The recorded amplitude of this specimen grew about 40-fold.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4l; paper: Fig. 4n
- **Summary:** Fig. 4l shows growth from near noise to about 420 mV; 428 mV appears as the highest-load value in Fig. 4n.

### F-04: Maximum power

**Claim (verbatim).** "the apparent peak-to-peak output power reached a maximum of 4.26 nW at 20 MΩ, corresponding to a load voltage of 292 mV" (p.13)

**Internal evidence.** 0.292^2/2e7 = 4.26e-9 W. For pulses of roughly half duty the average is of order half or less. The load curve itself is anomalous (F-02).

**Literature.** TENG merit is assessed with average output power [C-004].

**Alternatives.** Not applicable.

**Standard practice.** P-23.

**Strongest reading.** As worded on p.13, an apparent peak-to-peak figure of 4.26 nW at 20 Mohm. The abstract drops "apparent"; p.13 also says the power is low and meant for sensing, not supply, so no conclusion changes.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.13; paper: Fig. 4n; C-004
- **Would settle it:** Average power from v^2/R over cycles (a reporting caveat).
- **Summary:** 292 mV into 20 Mohm gives the stated apparent 4.26 nW; time-averaged power, which would be lower, is not reported.

### F-05: Current and power track state

**Claim (verbatim).** "Under cyclic loading, voltage, current, and power evolved concurrently with biological growth, damage, and recovery" (Abstract (PDF))

**Internal evidence.** p.19 says short-circuit current was recorded; no figure or value shows it. Healing was done on beta, which has no electrical readout. The listing abstract says only that "electrical output" evolved with growth, damage and recovery, naming no current or power.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** P-13.

**Strongest reading.** Voltage amplitude changed with growth, fatigue cycling and a notch.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract; paper: Figs. 4, 5; paper: p.19
- **Would settle it:** Current and power at each growth day and through damage and healing on the sensing lattice.
- **Summary:** Voltage evolution with growth and damage is shown; no current data appear, power is given only at Day 30, and no electrical data follow healing.

### F-06: Silicone control shows origin

**Claim (verbatim).** "the measured signal originates from the designed triboelectric mechanism rather than solely from spontaneous fungal electrical activity" (p.12)

**Internal evidence.** The substitute changes electrode conductivity, dielectric and amplitude (about 6 V).

**Literature.** None.

**Alternatives.** Living-device signal from pins in wet nutrient.

**Standard practice.** The informative control removes the claimed source and keeps the fungus (P-6).

**Strongest reading.** The architecture with a conductive filler is a working TENG.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-02
- **Basis:** paper: p.12; paper: Fig. S3m
- **Would settle it:** A living device without PLA (TPU-TPU) and one without motion at the interface.
- **Summary:** The nonliving conductive-silicone device shows the structure can generate a signal; it does not identify the source in the living device.

### F-07: Force sensing

**Claim (verbatim).** "A linear approximation over this range gives a sensitivity of approximately 1.95 mV N-1." (p.13)

**Internal evidence.** Fig. 4l shows peak fluctuations of tens of mV, about 10 % of range, against an almost exact line.

**Literature.** None.

**Alternatives.** Averaged or interpolated points.

**Standard practice.** P-19.

**Strongest reading.** Voltage rose with force during loading of this specimen.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.13; paper: Fig. 4m
- **Would settle it:** The extraction procedure and repeated calibration cycles.
- **Summary:** 420 mV / 215 N = 1.95, but how the nine points were obtained is not stated and R^2 = 0.9998 is far tighter than the traces fluctuate.

### F-08: Model agreement

**Claim (verbatim).** "The model shows reasonable agreement with the measured response, with an experimental peak voltage of approximately 420 mV and a predicted peak voltage of approximately 342 mV." (p.14)

**Internal evidence.** Calculation: delta_max = 1.0 x 5 mm / 3 = 1.667 mm; (1.667/0.7)^3 = 13.5; alpha = 13.5/14.5 = 0.931; V = 20 mV + 400 mV x 0.931 = 392 mV, less a few mV of drift. The plotted model trough is also below the stated 20 mV baseline.

**Literature.** None.

**Alternatives.** Different fitted values than printed.

**Standard practice.** P-4.

**Strongest reading.** A fitted activation curve follows the pulse envelope.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.14; paper: pp.23-24; paper: Fig. 4o
- **Would settle it:** The exact parameters used for the curve, and a prediction with no term fitted to the data.
- **Summary:** The stated parameters give about 390 mV, not 342, and the amplitude is a fitted term, so agreement is largely built in.

## Group F summary

- Verdicts: 2 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: F-01
- Registry changes made in this phase: none
