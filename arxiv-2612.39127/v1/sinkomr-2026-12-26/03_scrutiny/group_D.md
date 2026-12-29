# Phase 3: Group D

### D-01: 700 ns onset

**Claim (verbatim).** "…gradually grows to its maximum amplitude 700 ns after the pulse initiation." (Sec. IV)

**Internal evidence.** Fig. 3b,c: the mode stays at the floor until about 0.5 µs and reaches its plateau at about 0.7-0.8 µs, within the noise. One pulse is shown.

**Literature.** Not applicable.

**Alternatives.** Propagation over 10 µm and filter rise time are expected to be far shorter than this (estimate, not from the paper).

**Standard practice.** Onset from noise jitters shot to shot; a distribution is normal (P-7). Averaging is not stated.

**Strongest reading.** One record shows an onset of about 0.7 µs at this pump power.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** The trace shows the delayed rise; repeatability is not reported.

### D-02: Pump ramp-down

**Check.** Fig. 3c: pump r(t) is about 47 mV in the first 0.7 µs and about 44-45 mV afterwards, consistent with depletion; the step is comparable to the noise.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** A small step is visible.

### D-03: Onset shows a nonlinear process

**Check.** A tone that appears ~0.5 µs after the pump, at a different frequency, cannot be a linear response. The reading is the expected one for a threshold instability.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** Delayed appearance at a new frequency requires nonlinearity.

### D-04: Growth from thermal noise to saturation

**Check.** This is the standard picture of a parametric instability. The thermal seed is not measured. [14] describes the mode in the same terms [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; C-001
- **Summary:** Standard mechanism, consistent with the data.

### D-05: Amplitudes assigned to the modes

**Claim (verbatim).** "…the pump mode and the spontaneous mode exhibit an amplitude of 23 mV and 45 mV, respectively" (Sec. IV)

**Internal evidence.** Fig. 3c shows the pump near 45 mV and the spontaneous mode near 23 mV: the values are swapped. The next words (50%) use the correct assignment.

**Literature.** Not applicable.

**Alternatives.** None.

**Standard practice.** P-6.

**Strongest reading.** Pump ≈ 45 mV, spontaneous ≈ 23 mV.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Cosmetic
- **Confidence:** High
- **Basis:** paper: Fig. 3c
- **Would settle it:** Swap the two values.
- **Summary:** The two values are interchanged.

### D-06: 25% of pump output by oscilloscope

**Claim (verbatim).** "up to 25% of the pump output power measured by oscilloscope." (Sec. VI)

**Internal evidence.** *Calculation:* (23/45)² = 0.26, using Fig. 3c values read as ±2 mV, giving about 0.20-0.34.

**Literature.** Not applicable.

**Alternatives.** Different LO frequency for the two records (conversion gain assumed equal); pump channel also contains any direct electromagnetic feedthrough, which would make the ratio to the magnon-borne pump higher, not lower. The narrow detection antenna weights the two wavevectors differently.

**Standard practice.** Calibrate the two RF paths (P-2).

**Strongest reading.** At the output port the spontaneous tone carries about a quarter of the power of the transmitted pump.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c
- **Summary:** The amplitude ratio is as stated, within reading and calibration limits.

### D-07: "Up to 25% of the pump power"

**Claim (verbatim).** "…highly power-efficient and spectrally narrow, up to 25% of the pump power" (Abstract)

**Internal evidence.** The 25% is mode output over transmitted pump output (D-06). The pump power the paper defines is Ppump = −16.5 dBm at the input. *Calculation:* −45.9 − (−16.5) = −29.4 dB, about 0.1% of the input (using Fig. 1d; reference planes and cable losses are not given). The pump itself arrives at −38.9 dBm, 22.4 dB down.

**Literature.** [14] uses the output-referred definition and says so [C-001].

**Alternatives.** Input and output cable losses would raise the on-chip ratio; loss of 5 dB on each side would give about 1%, still far below 25%.

**Standard practice.** Define the ratio and reference planes (P-9).

**Strongest reading.** The mode's output is up to about 25% of the pump's output.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. II, Fig. 1c, 1d, Sec. VI
- **Would settle it:** Say "of the transmitted pump power" and give the input-referred, de-embedded ratio.
- **Summary:** Holds only relative to the pump at the output, not the pump supplied.

### D-08: "Power conversion efficiency of 25%"

**Claim (verbatim).** "…leading to a power conversion efficiency of 25%." (Sec. I)

**Internal evidence.** As D-07: an output-to-output ratio is not a conversion efficiency in the usual sense of converted power over supplied or absorbed power. The absorbed or magnon-borne pump power is not determined.

**Literature.** [14] uses the same wording for its 5% figure [C-001], and defines it against pump output.

**Alternatives.** The ratio also includes the detection antenna's preference between kp and 2kp, so it need not equal the ratio inside the film.

**Standard practice.** P-2, P-9.

**Strongest reading.** An output power ratio of about 25%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. I, Sec. II, Fig. 1
- **Would settle it:** Measure input, reflected and transmitted powers at the chip and de-embed both antennas.
- **Summary:** No conversion efficiency is measured, only a ratio of two outputs.

### D-09: Orders of magnitude more efficient

**Claim (verbatim).** "…orders of magnitude more efficient than most other nonlinear dynamic systems." (Sec. IV)

**Internal evidence.** No system, number or definition is given for the comparison.

**Literature.** No reference is cited.

**Alternatives.** Against the input pump the ratio is about 0.1% (D-07), which changes any comparison.

**Standard practice.** A comparison table with a common definition (P-5).

**Strongest reading.** None beyond the measured output ratio.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. IV
- **Would settle it:** Tabulate efficiencies of named systems with one definition.
- **Summary:** A large comparative claim without any comparison.

### D-10: No significant added noise

**Claim (verbatim).** "…there is no significant additional noise added to the spontaneous mode and the amplitude fluctuation mainly comes from the equipment measurements." (Sec. IV)

**Internal evidence.** *Calculation:* the off-pulse r(t) averages about 4-5 mV; for two-quadrature Gaussian noise that is σ ≈ 3.5 mV per channel, and the on-pulse spread of both tones (about ±5-8 mV) is of that order.

**Literature.** Not applicable.

**Alternatives.** Mode noise smaller than the instrument floor cannot be seen.

**Standard practice.** An rms comparison would make this quantitative (P-3).

**Strongest reading.** Any added amplitude noise is below the instrument floor.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3
- **Summary:** On- and off-pulse fluctuations are of similar size.

## Group D summary

- Verdicts: 6 Supported, 2 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-06
- Registry changes made in this phase: none
