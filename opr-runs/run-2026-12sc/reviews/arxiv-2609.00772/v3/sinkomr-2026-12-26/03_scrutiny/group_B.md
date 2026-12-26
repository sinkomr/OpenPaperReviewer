# Group B: Single-junction (SJJ) memory and transmon bias

### B-01

**Claim (verbatim).** "We use a SPICE simulation model to capture the behavior of the SJJ flux memory" (p.5)

**Internal evidence.** Fig. 3 plots response against drive for two circuit variants. Ic, L, M, shunt R are not given, axes are not in the measured units, and no data are overlaid.

**Literature.** rf-SQUID hysteresis is textbook physics.

**Alternatives.** None for the qualitative behaviour.

**Standard practice.** Simulation with device parameters over data (P-3, P-12).

**Strongest reading.** The model reproduces generic rf-SQUID hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 5
- **Would settle it:** State parameters and overlay the simulation on Fig. 5.
- **Summary:** The simulation shows the generic hysteresis; no parameters are given and it is not overlaid on data.

### B-02

**Claim (verbatim).** "We observe the expected hysteretic behavior of a single memory cell by sweeping 𝛼 current in x-axis with the same sweep range and steps but in the opposite direction" (p.7, Fig. 5)

**Internal evidence.** Fig. 5a falls from about −0.02 Φ0 at 0 mA to a plateau near −0.17 Φ0 above 0.6 mA. Fig. 5b has no plateau. The paths differ, which is history dependence. The plateau also jumps by about 20 mΦ0 near 1.75 mA, unexplained. The repeated lines in 5b are spaced alternately about 0.54 and 0.46 Φ0, as expected for two crossings of a fixed probe per detector period.

**Literature.** Expected for a hysteretic rf-SQUID [C-001].

**Alternatives.** Detector drift or heating between sweeps; the sharp forward kink followed by a smooth reverse line argues against slow drift.

**Standard practice.** Several loops on one plot (P-10).

**Strongest reading.** The cell shows history-dependent output.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Forward and reverse sweeps follow different paths.

### B-03

**Claim (verbatim).** "we found that the detector measures 0.4 Φ0 at 0 mA 𝛼 current" (p.7)

**Internal evidence.** Pixel reading of Fig. 5b: at 0 mA the visible dip is at 0.01 ± 0.02 Φ0. The branch continuing from the end of Fig. 5a leaves the top of the axis (0.5 Φ0) near 0.2 mA and extrapolates to 0.55 ± 0.03 Φ0 at 0 mA. It crosses 0.4 Φ0 near 0.6 mA.

**Literature.** None needed.

**Alternatives.** The number may refer to a difference between states or to another data set; the text does not say.

**Standard practice.** Quoted values should match the plotted data (P-13).

**Strongest reading.** The return branch reaches a clearly different value, about 0.55 Φ0 by continuity.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 5b
- **Would settle it:** State which branch and point give 0.4 Φ0, or correct the number.
- **Summary:** Fig. 5b has no feature at 0.4 Φ0 at 0 mA.

### B-04

**Claim (verbatim).** "Our results agree with hysteretic behavior as a function of the 𝛼 current that our model predicts, as shown in Fig. 3." (p.7)

**Internal evidence.** Forward, the output moves about 0.15-0.2 Φ0 and then saturates. On return, following the branch continuously from −0.17 Φ0 at 3 mA, it moves about 0.73 Φ0 to 0.55 Φ0 with no saturation. A loop with rails symmetric about zero would saturate near +0.17 Φ0, about 1.5 mA into the return. Fig. 6 also shows compliance near ±0.17 Φ0 of transmon flux.

**Literature.** rf-SQUID theory gives rails set by ±Ic·L about any static bias.

**Alternatives.** A static Δ bias could shift both rails, allowing an asymmetric window; the Δ setting is not stated. The detector branch could also be misassigned.

**Standard practice.** Data with simulated rails overlaid (P-12).

**Strongest reading.** The data show hysteresis of the kind simulated; quantitative agreement, including the rail positions, is not shown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 5
- **Would settle it:** State the Δ bias during Fig. 5, extend the return sweep to its rail, and overlay the simulation.
- **Summary:** Agreement is qualitative; the return sweep shows no rail although it moves much further than the forward sweep.

### B-05

**Check.** The cell tunes the transmon from about 9.45 to 10.2 GHz and back, a symmetric arc of the cos-type law seen under room-temperature bias. That is about ±0.17 Φ0, far less than the 6-10 GHz range of the room-temperature source; the text does not compare the ranges.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows the transmon frequency following the memory-setting current through the sweet spot.

### B-06

**Check.** Above about 110 µA the frequency stays at 9.4-9.55 GHz, mirroring the value at zero current, as expected for symmetric ±Ic rails. Ic is not given, so the rail position is not checked against it.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Saturation at the arc's starting frequency is what a junction-limited cell does.

### B-07

**Check.** Fig. 7a shows about 15 well-separated plateaus, consistent with one quantum per step. The fainter displaced copies are discussed in B-09.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 7a
- **Summary:** Fig. 7a shows a clear staircase of discrete frequency states.

### B-08

**Claim (verbatim).** "a single memory state step change shifting the transmon frequency by 30MHz" (Fig. 7a caption, p.8)

**Internal evidence.** Pixel reading of plateau positions: 9.557 to 9.850 GHz in 11 steps, mean 26.6 MHz; further up, about 20-23 MHz. The fall with frequency is expected because the transmon's df/dΦ decreases toward the sweet spot.

**Literature.** None needed.

**Alternatives.** None.

**Standard practice.** Give the value at a stated frequency with uncertainty (P-1).

**Strongest reading.** Steps are 20-31 MHz depending on operating point.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a
- **Would settle it:** Quote the step against frequency, or in flux units with the transmon parameters.
- **Summary:** Plotted steps run from about 31 MHz down to about 20 MHz, mean about 26 MHz.

### B-09

**Check.** Displaced, parallel replicas are what spurious drive tones would produce, so the explanation is plausible. The IF frequency is not stated and no check (change of IF or LO) is shown, so offsets cannot be matched.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7a
- **Would settle it:** Show that the replicas move with the intermediate frequency.
- **Summary:** No sideband frequencies or mixer-off check are given.

### B-10

**Claim (verbatim).** "We found the transmon remained biased with a constant flux bias for over 20 hours" (p.9, Fig. 7b)

**Internal evidence.** Fig. 7b: main line at 9.815 GHz from 0 to 22.7 h (±0.5 h), no visible step at a resolution finer than the 20-30 MHz single-quantum shift. The text says room-temperature supplies feeding the memory were shut down; the data do not show the supply state.

**Literature.** Persistent-current storage is established [C-001].

**Alternatives.** A source left connected would also hold the line; excluded only by the authors' statement. Fig. 7a's quantized steps show the bias comes from a closed loop.

**Standard practice.** More than one run for a lifetime statement (P-9). The claim as written reports one observation.

**Strongest reading.** One cell retained its state for about a day in one trial.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** One run shows an unchanged resonance for about 22.7 h.

### B-11

**Claim (verbatim).** "after which the transmon frequency returned to its zero-flux resonance frequency of 10.2 GHz, outside the range shown in Fig. 7b" (p.9)

**Internal evidence.** The axis stops at 10.0 GHz. After 22.7 h the 9.815 GHz line vanishes and weak lines appear near 9.86, 9.96 and 9.97 GHz, which the text does not mention. Their offsets from 10.2 GHz do not match the replica offsets seen below the 9.815 GHz line (about 45, 105 and 200 MHz).

**Literature.** None needed.

**Alternatives.** The lines could be spurious-tone images of a resonance near 10.2 GHz, or a different final flux state.

**Standard practice.** Show the final resonance (P-5).

**Strongest reading.** The bias state changed abruptly at about 22.7 h; the final frequency is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7b
- **Would settle it:** Plot Fig. 7b up to 10.3 GHz or give a spectrum after the event.
- **Summary:** The 10.2 GHz resonance is not shown, and unexplained weak lines appear at 9.86-9.97 GHz.

### B-12

**Claim (verbatim).** "The flux memory state eventually experienced a flux event, likely due to thermal noise [16]." (p.9)

**Internal evidence.** From 9.815 GHz to 10.2 GHz is about 0.125 Φ0, or about 30 single-quantum steps of the size in Fig. 7a. If the reported return to zero flux is right, many quanta left at once. An overdamped, resistively shunted junction would be expected to relax one well per thermal event (hypothesis; depends on damping).

**Literature.** [16] measured thermally and externally noise-limited escape of junctions [C-004, abstract only]; it says nothing about this device.

**Alternatives.** Electrical transient, supply reconnection, magnetic or vibration disturbance, a heating pulse, or ionizing radiation. Order of magnitude: E_J/k_B = Φ0·Ic/(2πk_B) ≈ 24 K per µA of Ic, so at 30 mK thermal escape needs bias very close to Ic unless Ic is far below 1 µA.

**Standard practice.** Many events with a lifetime distribution against temperature or bias (P-9).

**Strongest reading.** A single abrupt event ended the state; its cause is unknown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 7; C-004
- **Would settle it:** Repeat at several temperatures and stored N, with the event log of lab instruments.
- **Summary:** One unrepeated event, possibly a loss of many quanta, does not identify thermal activation.

### B-13

**Check.** Follows from B-10 as a demonstration of possibility. It is not a lifetime figure: one event in one run gives no distribution.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7b
- **Summary:** One cell held a transmon bias for about a day.

## Group B summary

- Verdicts: 6 Supported, 3 Partially Supported, 3 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-10
- Registry changes made in this phase: none
