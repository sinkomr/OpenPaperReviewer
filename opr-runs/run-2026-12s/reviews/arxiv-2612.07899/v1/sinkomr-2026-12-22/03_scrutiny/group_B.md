# Phase 3: Group B, Photoresponse, reset and latching

### B-01: Photodetection up to 10.1 K

**Claim (verbatim).** "we demonstrate fast photodetection above liquid-helium temperature in an exfoliated, hexagonal boron nitride (hBN)-encapsulated microbridge of the iron-based superconductor Fe(Te,Se)." (Abstract; Figs. 2-4)

**Internal evidence.** Pulses synchronous with the laser are shown at 3.7 to 10.1 K (Figs. 2a, 3a, 4b) and follow the 2.5 MHz period.

**Literature.** No prior demonstration was found in the searches made; the cited iron-based nanowire work reports transport and noise [C-013].

**Alternatives.** Electrical pickup or heating of the contacts: the bias dependence of rate and jitter and the period of the pulse train argue against pickup.

**Standard practice.** A dark or zero-bias trace would be a useful control (P-3); optional.

**Strongest reading.** The claim as written. The title's "above 10 K" rests on a single temperature, 10.1 K (and Device 2 at 10 K, in the SI).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 2-4
- **Summary:** Laser-synchronous pulses are shown up to 10.1 K.

### B-02: Latch-free self-reset

**Claim (verbatim).** "Under pulsed 531 nm illumination, the device self-resets without latching across the tested bias range" (Abstract; pp. 8-9; Fig. 4b)

**Internal evidence.** Jitter histograms and switching rates were recorded from 0.6 to 0.95 Ic; Fig. 4b shows a pulse on essentially every laser period. A latched device could not do this.

**Literature.** Latching is expected in short low-inductance wires [C-011].

**Alternatives.** Occasional latching with external reset would not be visible from the text; nothing reports any.

**Standard practice.** A stated count of latching events would be good to have.

**Strongest reading.** The claim as written, for the biases tested (up to about 0.97 Ic in Fig. 4d).

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c, Fig. 4b, Fig. 4d
- **Summary:** Repeated switching at 2.5 MHz over the whole bias range excludes persistent latching.

### B-03: Reset times 206 and 268 ps

**Claim (verbatim).** "with average reset times of 206 ps at 3.7 K and 268 ps at 10.1 K" (Abstract; p. 5; Fig. 2c)

**Internal evidence.** Fig. 2c plots the averages with SEM bars; text and figure agree (≈205 and 267 ps). The number of pulses averaged is not stated. In Fig. 2b the rise from 30% of peak to the maximum lasts about as long as the fall back to 30% (≈0.2-0.25 ns each). Ringing of about ±0.4 mV on a 3.5 mV peak is comparable to the 1 mV threshold; at 10.1 K the trace dips only to 27% of peak and returns to 38%, so the value depends on where the ringing falls. Fig. 2a shows the 10.1 K trace near 0.4-0.5 mV for several ns after the pulse.

**Literature.** The paper's own L/R estimate is 1 ps (p. 6). Amplifier bandwidth has obscured the true pulse shape of short devices before [C-003].

**Alternatives.** Readout bandwidth: a near-symmetric pulse far wider than the estimated L/R time is what a band-limited chain gives. Nothing in the paper excludes it. The oscilloscope and Fig. 2 amplifier bandwidths are not given in the main text.

**Standard practice.** P-15 and P-16 are not met. The paper states (pp. 5-6, 9) that the readout may influence the pulse and that the reported reset times may be limited by it, and that double-pulse measurements could reveal the intrinsic value. The title, abstract, summary and the comparison with low-Tc detectors still call these reset times. The authors can answer that a limited bandwidth only broadens a pulse, so the true electrical pulse is no longer than this and "sub-nanosecond" holds; and that τ30 of the output pulse is how ref. 14 reads dead time [C-001]. That supports the sub-ns scale, not 206 and 268 ps as properties of the device: recovery is usually defined by when a second event can be registered [C-017], which was not measured.

**Strongest reading.** The amplified output pulse falls to 30% of its peak in about 0.2-0.27 ns at 0.9 Ic. The device's current has very probably recovered on a sub-ns scale, given the 2.5 MHz pulse train and the small inductance, but its recovery time is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, Fig. 2b, pp. 5-6 and 9; C-003; C-001; C-017
- **Would settle it:** Measure the chain's impulse response (or use a faster chain), and a double-pulse or repetition-rate recovery measurement.
- **Summary:** The values are output-pulse widths through the readout, not a measured device reset time.

### B-04: Ringing origin

**Check.** Fig. 2a,b show the oscillation before t = 0. The independence of power and bias is stated, not shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** The oscillation is visible before the pulse.

### B-05: Temperature dependence of τ30

**Check.** The 10.1 K point is about 3 combined standard errors above the 3.7-8 K values; the 9 K point alone is under 2.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2c
- **Summary:** Fig. 2c agrees: about 205-219 ps to 8 K, then 245 and 267 ps.

### B-06: Kinetic inductance estimate

**Check.** ℏR□/(πΔ0) = 44 pH per square; × 8.4 = 0.37 nH; ln(10/3)·L/450 Ω = 1.0 ps and /50 Ω = 8.9 ps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 6
- **Summary:** Recomputes to 0.37 nH and 1 and 9 ps.

### B-07: Rise above 8 K not kinetic inductance

**Check.** The argument follows from the estimate; the other effects, which may include the amplitude dependence of a threshold-based τ30, are not identified.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 2c
- **Summary:** A 1-9 ps contribution cannot give a 50-60 ps rise.

### B-08: Current diversion prevents latching

**Check.** The fractions recompute (89% and 48%). But latching depends on how fast the current returns compared with cooling, and the paper's own estimate gives an L/R return of about 1 ps, which would normally favour latching [C-011]. No measurement or time-dependent model tests diversion against fast cooling. The paper words this as a suggestion.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: pp. 6, 8
- **Would settle it:** An electrothermal circuit simulation with the estimated L, or a series of external shunt or series resistances.
- **Summary:** The instantaneous divider does not show that current stays low while the hotspot cools.

### B-09: Device 2

**Check.** This is the only replication; the main text gives no figure. Its jitter (187 ps, Gaussian fit) differs by a factor of about two from Device 1 (370-470 ps) at 10 K.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 9; paper: SI S6-S7 not supplied
- **Would settle it:** Supporting Information S6-S7.
- **Summary:** All Device 2 data are in missing Supporting Information.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02, B-03, B-06
- Registry changes made in this phase: none
