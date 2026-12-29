# Group A: Piezo system, drive and lifetime premises

### A-01: drive requirements

**Check.** Reference [2] states the same figures and gives I = ωCU, 5 µF, 300 Hz, 100 V, which recomputes to 0.94 A [C-001]. It is not cited at this sentence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches the DESY driver paper; 2π·300·5 µF·100 V = 0.94 A.

### A-02: vulnerability and no replacement

**Check.** Reference [2] says the same, and that each cavity carries a second piezo that can serve as a spare actuator [C-001], which softens the statement that replacing them is infeasible but does not contradict it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Stated in the group's earlier driver paper.

### A-03: 300 Hz and the mechanical resonance

**Check.** Reference [2] lists several mechanical resonances around 200-300 Hz [C-001]. The sentence describes operation before this work, which later adopts 275 Hz (p. 3); Fig. 4 has minima between 230 and 340 Hz depending on pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Consistent with resonances reported at 200-300 Hz.

### A-04: near-zero detuning

**Check.** Fig. 2 shows one cavity: flat-top detuning goes from about +33/-35 Hz with the piezo off to about -9/+2 Hz with it on. The cavity is not named and no distribution over cavities is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 2 shows the residual within about 10 Hz for one cavity.

### A-05: figure that demonstrates it

**Claim (verbatim).** "The effectiveness of this method is demonstrated in Fig. 1, which shows the detuning waveform with active piezo compensation." (Introduction, p. 1)

**Assessment.** Fig. 1 plots piezo voltage, not detuning. The detuning waveform is Fig. 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Figs. 1 and 2
- **Would settle it:** A corrected figure number.
- **Summary:** Fig. 1 is a voltage plot; the detuning waveform is Fig. 2.

### A-06: sample pulses of the search space

**Claim (verbatim).** "Three sample single-period piezo pulses (A, B, and C) from the parameter search space." (Fig. 1 caption)

**Assessment.** Successive maxima in Fig. 1 are at -1.74 and -0.49 ms: period 1/f = 1.25 ± 0.03 ms, f = 800 ± 20 Hz. The text gives about 300 Hz (period 3.33 ms) and a default of 275 Hz (3.64 ms), and Fig. 4 scans 200-400 Hz (2.5-5 ms). The curves as drawn lie outside that range. A wrong time-axis scale would explain it; the paper gives nothing to decide. The labelled amplitude (about 15 V) is of the order of Fig. 4 values.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 1; paper: Fig. 4; paper: Introduction, p. 1
- **Would settle it:** The frequency of the plotted pulses, or a corrected time axis.
- **Summary:** Fig. 1's pulses have a period of 1.25 ms (800 Hz), outside the 200-400 Hz search range.

### A-07: voltage as the primary lifetime factor

**Claim (verbatim).** "In the cryogenic environment of the EuXFEL, temperature and humidity can be assumed constant, leaving excitation voltage as the primary factor affecting long-term reliability." (Introduction, p. 1)

**Assessment.** Humidity is plausibly negligible in insulating vacuum, which [C-005] also notes. The piezo's temperature is not fixed by the bath: reference [2] says the energy dissipated sets the piezo temperature, with heat leaving only through the supports [C-001]; measurements on pulsed-LFD actuators show large self-heating under strong drive (91 K rise at 100 Hz, 100 V peak to peak, CW sine) [C-005], [C-006]. At the roughly 10-20 V amplitudes and 10 Hz pulsed duty here the rise should be far smaller (estimate: π/4 · 5 µF · 0.02 · 20 cycles/s · (30 V)² ≈ 1.4 mW, assumed C and tan δ), so the conclusion may hold in practice, but it is not shown. [4] and [5] could not be opened.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-001; C-005; C-006
- **Would settle it:** A measured or modelled piezo temperature rise at the operating amplitude.
- **Summary:** Humidity is fixed; piezo temperature depends on the drive, which the paper's own reference [2] treats as a limit.

### A-08: exponential lifetime law

**Claim (verbatim).** "As the lifetime of piezo actuators decreases exponentially with increasing operating voltage, minimizing the excitation voltage is essential for maximizing durability." (Introduction, p. 2)

**Assessment.** Neither [4] nor [5] could be opened [C-003], [C-004], so the law and its test conditions (DC or pulsed, temperature, humidity) are unchecked. Whether a room-temperature law carries over to pulsed bipolar drive in cryogenic vacuum is the point the paper would need to argue.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Introduction, p. 2
- **Would settle it:** The cited test data with their temperature, humidity and waveform.
- **Summary:** The cited lifetime sources could not be read.

### A-09: current slope and thermal runaway

**Claim (verbatim).** "operational experience indicates that reducing the current slope at the onset of the piezo pulse helps to prevent localized inrush currents and reduces the risk of thermal runaway caused by positive electrothermal feedback mechanisms." (Introduction, p. 2)

**Assessment.** No failure statistics, test or citation is given. The mechanism is plausible but neither a record of the experience nor a test of it is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Introduction, p. 2
- **Would settle it:** Failure or ageing data for piezos driven with and without a smoothed onset.
- **Summary:** The operational experience is not shown.

## Group A summary

- Verdicts: 4 Supported, 1 Partially Supported, 1 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-08
- Registry changes made in this phase: none
