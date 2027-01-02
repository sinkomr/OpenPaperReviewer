# Group B: Resonance shifts

### B-01: Shifts up to e/2

**Claim (verbatim).** "In some devices, the Coulomb resonances show persistent shifts corresponding up to ∼ e/2 charge." (Abstract)

**Internal evidence.** Figs. 1c, 2 and 4a show resonances displaced across a line in (Vbg, B). From the raw Device 1 maps, the jump across the region-2 line is 2.2-2.4 mV of a 5.08 mV period (0.43-0.47 e). The features recur in sweeps taken at different fields and in the Fig. 4 stability diagrams. The second device channel read out over the same back-gate sweeps shows no jump along the region-1 line, so the feature is local to Device 1 (a control the paper does not present).

**Literature.** Trap-induced shifts of this kind are reported in [23] [C-001].

**Alternatives.** Global charge jumps or magnet artefacts would not follow one straight line, and would tend to appear in both channels.

**Standard practice.** Complies on reproducibility within one cool-down (P-5); history dependence (up and down sweeps) is not reported.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2, 4a; C-006
- **Summary:** Raw data confirm shifts near half a period in Device 1.

### B-02: Field moves the shifts

**Claim (verbatim).** "An axial magnetic field further displaces these shifts to higher or lower gate voltages." (Abstract)

**Internal evidence.** Fig. 1c and 2 show the jump position moving with B. A single-step fit to the raw Fig. 1c data in 10 mV windows from 5 to 75 mV gives dB/dV = −4.3 ± 0.9 T/V with intercept 1.19 T, matching the drawn −4.2 T/V. In region 2 the boundary moves to higher Vbg at roughly 40 T/V.

**Literature.** Consistent with [23].

**Alternatives.** A time-dependent drift would not produce the same line in sweeps taken on different days.

**Standard practice.** Adequate (P-5).

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Figs. 1c, 2, 4a; C-006
- **Summary:** Both directions of motion are visible and reproduced from raw data.

### B-03: Traced to zero field

**Claim (verbatim).** "These shifts can be traced down to zero magnetic field using a linear line" (Sec. II B)

**Internal evidence.** By eye Fig. 2 is hard to follow between 100 and 250 mV. Extracting the resonance phase in 10 mV windows from the raw files shows the jump following B = 1.18 − 0.0042·Vbg(mV) over the whole 0-290 mV range, including the three coarser segments.

**Literature.** None needed.

**Alternatives.** Chance alignment is unlikely across four separately taken segments.

**Standard practice.** The paper would be stronger showing this phase map (P-8).

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2; C-006
- **Summary:** Raw-data phase map follows the drawn line over the full range.

### B-04: Second device

**Check.** Fig. S3 and the raw second-channel data show field-dependent features in Device 3, but much weaker: at the S3a line the phase moves by about 0.6 mV of a 3.55 mV period (≈0.17 e) with reduced peak height, and the slopes (+14 and −54 T/V) differ from Device 1's. The SI calls them quite subtle; 'the same resonance shifts' overstates this.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. S3, SI S3; C-006
- **Would settle it:** Shift magnitudes with uncertainties for both devices.
- **Summary:** Device 3 shows weaker, analogous shifts, not the same ones.

### B-05: Trap-1 shift size

**Claim (verbatim).** "Similarly, for the trap ‘1’ with opposite spin state, the ∆Vbg ≈ 2.3 mV which leads to βt = 0.46." (Sec. II C)

**Internal evidence.** The Fig. 2 caption says the inset shifts of the same trap correspond to about e/5 at low field, which is ΔVbg ≈ 1.0 mV, not 2.3 mV. The raw Fig. 1c data, fitted as a step plus linear drift in six windows, give 0.9-2.2 mV (median about 1.3 mV); the 250-290 mV low-field segment gives about 1.5-1.9 mV (0.3-0.37 e). No uncertainty or reading method is given.

**Literature.** None needed.

**Alternatives.** The difference between e/5 and 0.46 may reflect thermal or drift effects; the paper does not say.

**Standard practice.** A value with uncertainty and the fit used (P-3, P-11).

**Strongest reading.** A shift of roughly 0.2-0.4 e, varying along the line.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2 caption, Sec. II C; C-006
- **Would settle it:** A documented fit of the step at each window.
- **Summary:** The 2.3 mV value is at the top of the range the raw data give and conflicts with the e/5 caption.

### B-06: One trap, two lines

**Claim (verbatim).** "The two lines have the same slope and the shifts are continuous in Vbg axis, suggesting that both trajectories originate from the same trap." (Sec. II B)

**Internal evidence.** The plotting notebook sets both slopes to 37.14 (one value, two intercepts, 2.9 and 3.34 T); the equal slope is imposed, not fitted. The lines are offset by 0.44 T, or about 12 mV in Vbg (2.3 periods). No separate fit of the two segments is given.

**Literature.** None needed.

**Alternatives.** Two different traps with similar lever arms; one trap after a nearby charge rearrangement.

**Standard practice.** Independent fits with uncertainties (P-6).

**Strongest reading.** The data are compatible with one trap plus an offset jump.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2; C-006
- **Would settle it:** Independent slope fits below and above 4 T.
- **Summary:** Equal slope was set by hand, so it cannot by itself identify one trap.

### B-07: Lever-arm change

**Claim (verbatim).** "The transition from the lower line to the upper one indicates a modification of the effective gate lever arm around 4 T" (Sec. II B)

**Internal evidence.** By Eq. 1 the lever arm fixes the slope ∂Vbg/∂B. The paper states, and the figure and code use, the same slope for both lines. A changed lever arm with an unchanged slope is not possible under Eq. 1; what differs is the intercept, i.e. the trap's zero-field position.

**Literature.** None needed.

**Alternatives.** A jump of the trap's offset charge or energy would give parallel displaced lines.

**Standard practice.** Internal consistency (P-12).

**Strongest reading.** A shift of the trap degeneracy point near 4 T, at unchanged lever arm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. II B, Eq. 1, Fig. 2
- **Would settle it:** Replace with an offset-jump statement, or show different slopes.
- **Summary:** Parallel lines imply an offset change, not a lever-arm change.

## Group B summary

- Verdicts: 3 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: B-01, B-02
- Registry changes made in this phase: none
