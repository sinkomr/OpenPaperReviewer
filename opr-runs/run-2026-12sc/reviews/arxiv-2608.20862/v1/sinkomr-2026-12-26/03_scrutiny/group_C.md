# Group C: Reconstruction method

### C-01: Multiharmonic reconstruction

**Claim (verbatim).** "We present a multiharmonic lock-in detection approach that utilizes the inverse Fast Fourier Transform to reconstruct the time evolution of thermal susceptibility with high spatial resolution." (Abstract)

**Internal evidence.** Fig. 4 reconstructs a chopped square wave on top of the oscilloscope trace; Figs. 5 and 6 apply the same processing per pixel.

**Literature.** Inverse-FFT reconstruction from phase-coherent multifrequency lock-in data is used in scanning-probe work [C-001]; magnetization loops are rebuilt from harmonics [C-005].

**Alternatives.** Phase or delay errors between lock-ins could distort waveforms; a photodiode channel is used as timing reference, but no overlap check between the three instruments is shown (P-2).

**Standard practice.** A known-signal test was done (P-1). It was done with up to an unstated number of harmonics at 188.27 Hz, not with the three-instrument configuration.

**Strongest reading.** As written, for periodic, non-hysteretic responses, which the paper states.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4; paper: Fig. 6b; C-001
- **Summary:** The mirror test and the resonator data show that periodic responses are reconstructed pixel by pixel.

### C-02: Coefficient definition

**Check.** With Eqs. 2 to 4, Vx is the sine coefficient and -Vy the cosine coefficient (up to scale). Synthesis with exp(+inωt) then needs C_n = (-Vy) - i Vx. Eq. 5 is its complex conjugate, which returns x(-t) under that convention and is correct only with an exp(-inωt) inverse. The measured Fig. 4 agrees with the oscilloscope, so the processing was evidently consistent; the paper needs the convention (and the rms-to-peak factor) stated.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data acquisition, Eq. 5, p. 5
- **Would settle it:** The inverse-transform formula as coded, or the code.
- **Summary:** Eq. 5 gives a time-reversed signal under the usual exp(+iωt) inverse convention, which is not stated.

### C-03: Hermiticity doubles resolution

**Check.** N harmonics up to N f1 determine a real signal at 2N points per period, spacing 1/(2N f1). Hermitian extension is how this is computed; it does not improve resolution beyond the bandwidth N f1. The sample spacing stated is correct.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5
- **Would settle it:** a statement of the missing details named above.
- **Summary:** The 2N samples are the Nyquist sampling of N harmonics; Hermitian extension adds no information.

### C-04: Minimum time step

**Check.** A bound from the instrument's stated 102 kHz limit. The resonator data use 300 harmonics of 180 Hz (54 kHz), a spacing of 9.3 µs (see C-12).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5
- **Summary:** 1/(2 × 102 kHz) = 4.9 µs as a sampling bound.

### C-05: Oscilloscope would be much poorer

**Check.** "Resolution" is not defined (time, voltage or noise). Fig. 4 uses the oscilloscope trace as ground truth and it is at least as sharp as the reconstruction. A lock-in may well reject noise better than a short oscilloscope record, but that is not shown against an averaged, triggered digitizer (P-4).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Data acquisition, p. 5
- **Would settle it:** Noise and rise time of both methods on one device signal for equal acquisition time.
- **Summary:** No comparison is made, and the paper's own reference for time accuracy is the oscilloscope trace.

### C-06: Simultaneous recording of 300 harmonics

**Check.** Each instrument is assigned 100 harmonics, and C-07 says the time falls by the number of instruments, so each instrument steps through its range. At most three harmonics are then recorded at once (this reading assumes one detection frequency per SR830, which the reviewer did not verify in the manual). At 180 Hz and τ ≫ 1/(n f1), the number of scans, τ, dwell time, pixel count and total time decide whether drift affects the frames, and none is given (P-2, P-5).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 6
- **Would settle it:** The scan protocol: passes, τ, dwell per pixel, total time and drift check.
- **Summary:** Three instruments can run at once, but not 300 harmonics at once; the sequence, time constant and dwell are not given.

### C-07: Speed-up from parallel lock-ins

**Check.** Follows if settling per harmonic dominates the time. The 10 MΩ inputs in parallel matter only for a high-impedance source.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Case study, p. 6
- **Summary:** Splitting a serial harmonic sweep over N instruments divides its duration by about N.

### C-08: Traces centred on zero

**Check.** Fig. 5a runs from 0 to -0.1 and the image scales from 0 to -1 or -0.2; Fig. 6b is normalized 0 to 1. A zero-mean reconstruction cannot look like this without a subtraction, presumably of the value at laser switch-on, which is not stated (P-3).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5
- **Would settle it:** The offset and normalization rules per pixel.
- **Summary:** Figs. 5 and 6b are plotted from 0 downward or from 0 to 1, so further offsets and normalization were applied.

### C-09: DC term only shifts the trace

**Check.** Holds for each pixel. Per-pixel offsets do affect spatial contrast at a fixed time, see C-08.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5
- **Summary:** The zero-frequency term is a constant.

### C-10: Square-wave spectrum

**Check.** Fig. 4c: n = 1 about 45 mV, matching the rms fundamental of a 0 to 100 mV square wave, (2 × 100/π)/√2 = 45 mV.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5, Fig. 4b,c
- **Summary:** Bars follow the 1/n curve; even terms are orders of magnitude smaller.

### C-11: Fidelity of the mirror reconstruction

**Check.** Fig. 4c inset: red points lie on the measured edge to within about one sample spacing (roughly 5 µs, reading). The number of harmonics used and a residual are not given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Data acquisition, p. 5, Fig. 4d
- **Summary:** The reconstructed points follow the oscilloscope trace, including the edge.

### C-12: Few-µs resolution on the resonator

**Check.** 300 harmonics at 180 Hz give a spacing 1/(2 × 300 × 180 Hz) = 9.3 µs (frame times 46 and 185 µs are about 5 and 20 steps). Fig. 4c inset shows the chopper edge spreading over roughly 20 µs (read ±5 µs), so features of a few µs are not excited. Signal-to-noise at high harmonics on the resonator is not shown. Narrower statement: about 10 µs sampling.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction, p. 2
- **Would settle it:** Resonator harmonic spectrum with noise floor, and the measured rise time.
- **Summary:** The sample spacing is 9.3 µs and the optical edge itself is about 20 µs wide.

### C-13: Cited AFM precedent

**Check.** [C-001] reconstructs current against time and voltage at every pixel at 1000 pixels/s with a multifrequency lock-in, which is sub-millisecond resolution within the drive period. Its subject is current-voltage curves.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; paper: Introduction
- **Summary:** The source reconstructs the time-periodic current from harmonics at 1000 pixels per second.

## Group C summary

- Verdicts: 7 Supported, 5 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
