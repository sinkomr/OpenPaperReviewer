# Phase 3: Group E, amplifier

### E-01: maps of the switching amplifier

**Claim (verbatim).** "these maps show the field emerging from the measurement noise level and developing a localized hotspot over the amplifier chip and output region before decaying after the bias is turned off" (p.6)

**Internal evidence.** Fig. 4b: weaker field at τ = 1 and 20 µs, strong output-line field at 4 and 15 µs. The background level is the method floor (A-04), and at 1 µs the input line already carries field (continuous input tone), so "noise level" applies only away from the lines.

**Literature.** Not needed.

**Alternatives.** None for the change in output-side field.

**Standard practice.** Flag below-threshold pixels (P-6).

**Strongest reading.** Output-side field builds up and decays with the control pulse.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The build-up and decay are visible; the background is a floor value.

### E-02: nonuniform switching dynamics

**Claim (verbatim).** "our reconstruction resolves nonuniform switching dynamics" (abstract)

**Internal evidence.** Field at the input port stays roughly constant across Fig. 4b while the output side changes; G(τ) in Fig. 4d varies by about 4 dB. So time dependence differs between locations. No map of position-dependent time constants is given in the main text.

**Literature.** Not needed.

**Alternatives.** Constant input with switched output is expected for any gated amplifier.

**Standard practice.** One amplifier, no repeat stated (P-12).

**Strongest reading.** As written, in the sense of input-side and output-side behaving differently.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b,d
- **Summary:** Output switches while input stays; this is spatially nonuniform in the basic sense.

### E-03: temporal latencies

**Claim (verbatim).** "our method reveals spatially nonuniform near-field evolution and temporal latencies during switching" (p.2)

**Internal evidence.** No latency (delay between control edge and field response, or between positions) is quantified or visible as a dead time: the Fig. 4c trace starts rising at the edge.

**Literature.** Not needed.

**Alternatives.** The slow 9.5 µs rise may be what is meant; that is a time constant, not a latency.

**Standard practice.** Quote latency with uncertainty (P-7).

**Strongest reading.** Field evolution is slow and position dependent; no latency is shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2, p.6, Fig. 4c
- **Would settle it:** Give onset delays against position.
- **Summary:** No latency is measured.

### E-04: position and growth of output maximum

**Claim (verbatim).** "The position of the field maximum on the output side remains within 1 mm of the amplifier output port, while its amplitude increases by 32.8% over the first 1.5 µs" (p.6)

**Internal evidence.** Derivation is in Supplementary Note 5. In Fig. 4b(ii),(iii) the brightest pixels are in the last column (x ≈ 24 mm), at the edge of the scanned area, so the true maximum may lie outside it.

**Literature.** Not needed.

**Alternatives.** Not assessable.

**Standard practice.** Uncertainty on 32.8% (P-2).

**Strongest reading.** The largest mapped output field is at the edge of the scan near the port.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 4b
- **Would settle it:** Supplementary Note 5, and a scan extending past the port.
- **Summary:** Numbers rest on unavailable material.

### E-05: trace follows RF envelope

**Claim (verbatim).** "After normalization, the measured local magnetic-field trace follows the RF output envelope" (p.6)

**Internal evidence.** Digitised Fig. 4c traces, each normalised to its own range, differ by at most 0.08 (rms 0.03).

**Literature.** Not needed.

**Alternatives.** Both follow the control voltage; the agreement is with an independent instrument.

**Standard practice.** Adequate (P-8).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shapes agree within a few percent.

### E-06: 9.5 µs rise time

**Claim (verbatim).** "The measured local magnetic field exhibits 10–90% rise […] times[50] of 9.5 µs" (p.6)

**Internal evidence.** Digitised Fig. 4c gives about 9 µs if 0% is the lowest value in the window and 100% the value at 15 µs (the 90% crossing lies on a nearly flat part, so ± 0.5 µs). The starting value equals the value at 20 µs, where the trace is still falling, and at 15 µs it is still slowly rising, so both reference levels are set by the pulse timing, not by settled states.

**Literature.** [50] gives only the 10–90% convention, for an unrelated device [C-004].

**Alternatives.** A different duty cycle would give a different number.

**Standard practice.** Measure between settled states (P-2, P-6).

**Strongest reading.** Within this 15 µs on, 5 µs off cycle, the trace goes from 10% to 90% of its excursion in about 9–9.5 µs.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Lengthen on and off times until both levels settle.
- **Summary:** Holds only relative to unsettled levels of this cycle.

### E-07: 3.5 µs fall time

**Claim (verbatim).** "90–10% fall times[50] of 9.5 µs and 3.5 µs, respectively" (p.6; the 3.5 µs part)

**Internal evidence.** The off interval is 5 µs (15–20 µs). The trace at 20 µs is still dropping at close to its steepest rate and has not levelled off. The 0% level used must be the value at the end of the window; the 90–10% interval then covers about 0.8 of the off interval by construction. Digitised: 90% near 16.0 µs, 10% near 19.7 µs (about 3.7 µs, close to the printed 3.5 µs).

**Literature.** [C-004] defines the convention only.

**Alternatives.** A longer off window would give a longer and different fall time.

**Standard practice.** The final level must be reached (P-6).

**Authors' reply considered.** The number is a correct 90–10% time of this cycle's excursion, and the field follows the RF output (Fig. 4c). Neither the abstract nor the conclusion (p.6) uses a transition time, so dropping or qualifying it leaves every conclusion as written.

**Strongest reading.** The fall is not complete within 5 µs.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4c
- **Would settle it:** Record the trace until it settles after turn-off.
- **Summary:** The fall time is set by where the record ends.

### E-08: gain from near-field ratio

**Claim (verbatim).** "we calculate the time-dependent gain ratio G(τ ) = 10log10 [B 2 (P2 , τ )/B 2 (P1 , τ )] (Fig. 4(d)). These values characterize the transient response of the driven amplifier" (p.6)

**Internal evidence.** G runs from −1.4 to 2.7 dB. A near-field |B|² ratio at two points equals a power gain only if both points have the same line geometry, impedance and probe height and no standing wave (B follows current, not power). None of this is shown. Values near the floor B0 (A-04) compress the ratio. No comparison with a port gain measurement is given; the RF output envelope is shown only in arbitrary units. In Fig. 4e, read coarsely from colours under a photograph overlay, the output-to-input ratio looks larger (about 1.6–2, or 4–6 dB) than the 2.7 dB maximum of Fig. 4d.

**Literature.** Not needed.

**Alternatives.** Mismatch or reflections could change the ratio with bias state without the same change in gain.

**Standard practice.** Validate against a two-port gain measurement (P-10, P-3).

**Strongest reading.** The ratio of local field strengths at the two points changes by about 4 dB during the cycle.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p.6, Fig. 4d,e
- **Would settle it:** Compare G(τ) with time-resolved port power gain.
- **Summary:** A local field ratio, not a validated gain.

### E-09: fault detection

**Claim (verbatim).** "detects downstream field suppression from an open-contact fault" (abstract)

**Internal evidence.** Fig. 4f shows the output line beyond about x = 17 mm near background while it is strong in Fig. 4e, and a stronger field over the chip, as expected from reflection at an open.

**Literature.** Not needed.

**Alternatives.** Unit-to-unit variation between the two boards; too small to explain loss of the output-line signal. A same-board before and after would remove it.

**Standard practice.** One faulted board, known fault, no blind test (P-4, P-12).

**Strongest reading.** As written: a known, deliberately made open gives a clear downstream suppression.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4e,f
- **Summary:** Large, physically expected contrast, shown on one faulted board.

## Group E summary

- Verdicts: 4 Supported, 2 Partially Supported, 2 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
