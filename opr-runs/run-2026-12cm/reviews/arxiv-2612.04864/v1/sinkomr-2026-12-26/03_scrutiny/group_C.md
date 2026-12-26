# Phase 3: Group C, Hysteresis loops and retained voltage

### C-01: open loops with about +-3 V at zero current

**Claim (verbatim).** "Above ∼4.5 GPa, robust, reproducible current–voltage loops remain open: under microampere drive, the zero-current voltage reaches approximately ±3 V, its sign set by the preceding current." (Abstract; Fig 3b)

**Internal evidence.** Fig 3b (6 GPa, 30 K): crossings at +3.0 and -3.0 +- 0.2 V. Fig 3a and S7: 2.2-2.7 V at 5-6 uA. Fig 5b shows loops at 4.5 GPa. The voltage is read during a continuous sweep, so it is a lag (C-05). The data come from one sample as far as the paper says (P-10).

**Literature.** Non-zero-crossing loops are well documented and have capacitive, polarization and emf origins [C-010, C-011]; the observation is not unusual in form, its origin is the question (D group).

**Alternatives.** Instrumental origins bear on where the loop comes from, not on whether it is recorded; see D-02, D-03.

**Standard practice.** Reproducibility within one loading is shown; across loadings and crystals it is not (F-04).

**Strongest reading.** As written, for the sample and set-up measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig 3b shows +3.0 and -3.0 V at the zero crossings of a 1 Hz, 10 uA sweep, and Figs S2a and S7 show open loops at 5.7 GPa.

### C-02: sweeps of both signs settle onto one loop; ten cycles overlap

**Check.** Fig 3b overlays the two starting directions; Fig S2a shows the 30 K repeats on top of each other. This is repeatability within one run, not replication on another sample.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Forward and reverse starts overlay, and the ten 30 K cycles of Fig S2a overlap.

### C-03: loops depend on frequency and collapse at high frequency

**Claim (verbatim).** "the loop area is ≈12 µW at 0.37 Hz, ≈18 µW at 6.1 Hz and only ≈1.5 µW at 97.6 Hz (Fig. 3d). The hysteresis therefore reflects a finite relaxation time" (Results, p4)

**Internal evidence.** Areas in Fig 3d agree with an estimate from the plotted widths (about 12, 20 and 2 uW). Figs 5c and S2b show the same maximum at about 1-3 Hz.

**Literature.** Not applicable.

**Alternatives.** The timescale could be electrical (RC) as well as internal to a state variable; a finite timescale is all that is claimed.

**Standard practice.** Adequate.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loop area is non-monotonic in frequency in three independent displays, so a finite timescale is involved.

### C-04: loop amplitude maximum near the anomaly and gradual current scale

**Claim (verbatim).** "The continuous loop morphology and microampere current scale distinguish this behavior from threshold switching associated with filament formation or ionic migration" (Results, p4-5)

**Internal evidence.** Figs 3, S2a and S7 show smooth loops. The steps in Fig S4 are amplifier saturation, as its caption says.

**Literature.** Threshold-like current-induced transitions at tens of mA are reported for La1.2Sr1.8Mn2O7 [C-012] and Joule-heating switching for manganites [C-009].

**Alternatives.** Smooth loops also arise from a capacitive lag, which this comparison does not address.

**Standard practice.** Adequate for the narrow contrast drawn.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The loops are smooth and evolve continuously with temperature, with no switching steps at the currents used.

### C-05: the crystal holds a voltage as memory of the last current

**Claim (verbatim).** "the material holds a memory of the last current applied" (Results, p4; Discussion, p7)

**Internal evidence.** Each zero-current voltage is one instant of a 1 Hz triangle wave. The paper says the response relaxes, that quasi-static sweeps retrace, and that tau is at most about 0.3 s. Any first-order lag, including a resistor with a parallel capacitor, gives V != 0 at I = 0 with the sign of the preceding current. No hold or decay curve is shown (P-12). The word 'holds' is therefore established only in the sense of hysteresis with sub-second decay, which was itself not measured directly.

The paper does state that the response relaxes (Results, p4), but its conclusions still say the crystal 'holds' or 'retains' a voltage and point to single-material memory, so the caveat does not reduce the severity.

**Literature.** [36] lists capacitive effects, polarization and internal emf as origins of non-zero-crossing loops [C-010].

**Alternatives.** Delayed response from a capacitance (instrumental, contact or in the sample); slow thermoelectric (Peltier) voltage, argued against on size (D-07); a slow internal state variable. The data shown do not separate the first from the last (D-03).

**Standard practice.** A decay transient is the direct test of retention (P-12).

**Strongest reading.** The voltage is hysteretic and lags the current, so that its value at I = 0 records the sweep direction while the sweep runs.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig 3b, Fig 5d, Results p4
- **Would settle it:** Stop the ramp at I = 0 (or open the current leads) after each polarity and record V(t) for several seconds, with a dummy resistor-capacitor network run the same way.
- **Summary:** What is shown is a voltage lagging a continuously swept current; no measurement holds the current at zero, and the paper reports relaxation within about 0.3 s.

### C-06: ambient loops come from stray capacitance

**Claim (verbatim).** "At ambient pressure, by contrast, the current–voltage characteristics at 1 Hz are reversible, and weak loops appear only near 97 Hz, consistent with the stray capacitance of the ambient-pressure measurement circuit" (Results, p4; Fig 3c, S10)

**Internal evidence.** Fig S10d,e: closed up to about 6 Hz, opening above about 25 Hz. 1.9 nF x 80 kOhm = 0.15 ms, matching Note 3. The crystal, contacts and cell differ from the high-pressure ones.

**Literature.** Not applicable.

**Alternatives.** None needed for the absence of low-frequency loops.

**Standard practice.** Adequate as an ambient baseline; it does not test the DAC circuit.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Loops are closed to about 6 Hz, and 1.9 nF across about 80 kOhm gives the quoted delay of about 150 microseconds.

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-05
- Registry changes made in this phase: none
