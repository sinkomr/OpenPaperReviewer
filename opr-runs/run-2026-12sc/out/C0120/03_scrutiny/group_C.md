# Group C: Time-domain operation

### C-01: pulse routing with more than 30 dB

**Claim (verbatim).** "Time-resolved measurements show that the device routes pulses from 2 µs to 1 ms with more than 30 dB of contrast and switches within a few microseconds." (Abstract; Conclusions; Fig. 5e-g)

**Internal evidence.** 1 ms pulse: 33.3-33.6 dB throughout (Fig. 5e,f), well supported. At 10.0245 GHz, +0.5 dBm the forward level after switching is -9.6 dB, i.e. about 89 % of the forward power is not delivered, against 4.6 dB quoted for CW. Neither abstract nor conclusions give this. In Fig. 5e the 5 µs forward pulse stays blocked until about 3 µs and is below the backward level until about 1.1 µs. Fig. 5f, a maximum over the grid, passes 30 dB at about 0.5 µs (5 µs pulses) and 0.6 µs (2 µs pulses), and reaches 33 dB near 2 µs. Forward and backward are separate acquisitions. DC port bonded, so a different device state from the 53 dB data.

**Literature.** A search found no earlier time-resolved study of a passive superconducting diode (E-02).

**Alternatives.** Instrument floor excluded for 1 ms (backward 30 dB above floor) and by 8-18 dB for 5 µs.

**Standard practice.** Pulse routing should quote forward loss and contrast integrated over the pulse, or usable window (P-11, P-12). Pulse-averaged values are absent.

**Authors' reply considered.** The text states the -9.6 dB level, the 0.2-1.6 µs delays and the bonded configuration, and the abstract says switching takes microseconds. The conclusions still set the pulse claim beside the -4.6 dB CW value without the pulse loss, and no single-setting 2 µs trace supports the 2 µs end of the range.

**Strongest reading.** After a power-dependent delay of 0.2 to several µs, the device holds about 33 dB contrast at about 10 dB insertion loss, for as long as 1 ms.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e,f; Time-domain operation; Methods, Time-domain measurements
- **Would settle it:** Report pulse-integrated forward energy transmission and contrast at one stated frequency and power for each width.
- **Summary:** Above 30 dB holds late in the pulse at the best grid points, with about 9.6 dB forward loss at the showcased point; the 2 µs grid maximum passes 30 dB only after about 0.6 µs.

### C-02: 2 µs pulses give the same value

**Claim (verbatim).** "The 2 µs pulses give the same value." (Time-domain operation)

**Internal evidence.** Preceding sentence: 10.0245 GHz, +0.5 dBm, 33 dB. Fig. 5e (5 µs trace) at 2 µs: forward about -29 ± 2 dB, backward about -42 dB, so about 13 dB; switching occurs near 3 µs. A 2 µs pulse sees the same onset. Fig. 5g shows delays near 1.3 µs at 10.0255 GHz, +0.5 dBm, so the slightly lower frequency could plausibly be slower. Fig. 5f shows 2 µs pulses reaching about 33 dB at some grid setting, not necessarily this one.

**Literature.** None needed.

**Alternatives.** The sentence may mean the 2 µs grid maximum (Fig. 5f gray, 32.8 dB), which is at another setting; or thermal history differs between the 20 µs and 50 µs periods (both 10 % duty).

**Standard practice.** Show the 2 µs trace at the same setting (P-11).

**Strongest reading.** Some 2 µs setting reaches about 33 dB at the end of the pulse.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 5e; Fig. 5g; Methods, Time-domain measurements
- **Would settle it:** Show the 2 µs trace at 10.0245 GHz, +0.5 dBm.
- **Summary:** At the setting named in the preceding sentence the forward pulse has not switched by 2 µs (Fig. 5e), where the contrast is about 12 dB.

### C-03: contrast stable through 1 ms

**Check.** Figs. 5e,f agree with the values; the backward level is about 29 dB above the floor. Time resolution for these pulses is about 7 µs.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5e,f
- **Summary:** Fig. 5f shows a flat 33.5 dB from 10 µs to 1 ms.

### C-04: switching delay far exceeds Kerr-only prediction

**Claim (verbatim).** "A model with only the Kerr shift and the measured rates predicts 10–60 ns. Successive pulses are almost identical, so the slow switching is deterministic." (Time-domain operation, Fig. 5g)

**Internal evidence.** Energy decay time 1/(2γ) = 15 ns. Fig. 5g delays are 200-1300 ns. Near a fold, a pure Kerr resonator also slows, but Fig. 5h shows slow zero motion for backward drive too, which argues for a delayed shift. Pulse repeatability is asserted, not shown.

**Literature.** Critical slowing near a bistability fold is expected in general (recollection; no source verified for it).

**Alternatives.** Critical slowing: covers delays near threshold only. Source or detector rise (65 ns): too short.

**Standard practice.** Stochastic versus deterministic switching would be shown by per-pulse histograms (optional).

**Strongest reading.** The claim as written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5g,h
- **Summary:** Delays of 0.2-1.6 µs and a slow drift of the zero at all powers exceed the ring-up time.

### C-05: delayed part of the resonance shift

**Check.** Fig. 5h at 150 ns against values at 2 µs: +2 dBm forward about 3.2/9.5, backward 1.5/5.9; -3 dBm backward about 0.45/2.2. Percentages agree within reading error. Time constants near 3 µs exceed the 2 µs window, so "final shift" is itself uncertain.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5h
- **Summary:** Read from Fig. 5h: about 14-34 % at 150 ns; time constants beyond 2 µs are extrapolated.

### C-06: origin of the delayed part

**Claim (verbatim).** "The collapse holds for the delayed part as well, so it is driven by the energy absorbed in the resonator, pointing to local heating of the film or nonequilibrium quasiparticles rather than to the measurement lines." (Time-domain operation)

**Internal evidence.** Only the statement and the 3.3 dB shift are given. The CW collapse shift is 2.43 dB; the pulsed data use another source and a 1.7 ± 0.5 dB route correction.

**Literature.** None cited here.

**Alternatives.** Line heating would scale with incident power, so a port-dependent collapse does argue against it. Stored versus absorbed energy are proportional and cannot be distinguished by collapse.

**Standard practice.** Temperature, duty-cycle and repetition-rate dependence would separate heating from quasiparticles (P-4).

**Strongest reading.** The slow shift is associated with the resonator, mechanism open.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Time-domain operation (collapse data in Supplementary Information)
- **Would settle it:** Supply the time-resolved collapse and vary duty cycle and bath temperature.
- **Summary:** The time-resolved collapse is in the missing supplement; its shift, about 3.3 dB, differs from the 2.43 dB of the CW data without explanation.

### C-07: power needed for short pulses

**Check.** Rests on the supplement. It is qualitatively consistent with the delays in Fig. 5g.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Time-domain operation (Supplementary Information not supplied)
- **Would settle it:** The missing supplementary material.
- **Summary:** No main-text figure shows these two powers.

## Group C summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
