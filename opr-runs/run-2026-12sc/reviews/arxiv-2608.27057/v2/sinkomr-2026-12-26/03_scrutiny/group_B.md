# Group B: Sensitivity

### B-01: Sub-millikelvin sensitivity

**Claim (verbatim).** "we achieve sub-millikelvin temperature sensitivity down to temperatures of 100 mK" (Abstract)

**Internal evidence.** From the vector data of Fig. 2 at 100 mK: σf = 3.0e5 Hz, dT/df = 1.0e-7 K/Hz, so one spectrum has σT = σf × dT/df = 31 mK. Dividing by sqrt(30 kHz) = 173 Hz^0.5 gives δT = 1.8e-4 K/sqrt(Hz), as in Fig. 2b. Reaching 1 mK needs a bandwidth of (1e-3/1.8e-4)^2 = 31 Hz, roughly a thousand spectra. Sec. III says δT "represents the minimum resolvable temperature change for a given measurement bandwidth"; the resolvable change is δT × sqrt(BW), and δT has units K/sqrt(Hz).

**Literature.** The same definition and units are used in [15] [C-001], where sensitivity is quoted per root hertz.

**Alternatives.** None needed; this is arithmetic on the paper's numbers.

**Standard practice.** Noise density must be quoted with its unit, and resolution with its bandwidth (P-10).

**Strongest reading.** The noise-equivalent temperature is below 1 mK/sqrt(Hz) from 100 mK upward.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eq. 3, Fig. 2; C-001
- **Would settle it:** Quote δT in K/sqrt(Hz) and the resolution at the bandwidth actually used in each measurement.
- **Summary:** True as a noise density (0.18 mK per root hertz); one 30 kHz spectrum resolves only about 31 mK at 100 mK.

### B-02: Sub-mK resolution with sub-microsecond response

**Claim (verbatim).** "these inductors enable sub-mK temperature resolution with sub-microsecond dynamic response" (Sec. I)

**Internal evidence.** Single-pass noise is δT × sqrt(BW). At BW = 1 MHz and 100 mK this is 1.8e-4 × 1000 = 0.18 K. It falls below 1 mK only where δT < 1e-6 K/sqrt(Hz), about 700 to 775 mK and a few single points higher in Fig. 2b. At the 30 kHz of the full sweep, sub-mK needs δT < 5.8e-6, met near 450 to 500 mK and above about 650 mK. Averaging repeated pulses lowers the noise but the quoted numbers do not include it.

**Literature.** No outside source needed.

**Alternatives.** Averaging over many repetitions gives lower noise with fast time resolution, for repeatable events only.

**Standard practice.** State resolution and time resolution for the same measurement (P-10).

**Strongest reading.** Sub-microsecond time steps with averaging; sub-mK single-pass resolution only near 0.7 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2b, Fig. 5a
- **Would settle it:** Measured temperature noise at 40 ns and 1 µs integration against TMXC, with the number of averages.
- **Summary:** At microsecond bandwidth, noise is near 0.2 K at 100 mK; sub-mK holds only in a narrow high-temperature window.

### B-03: Flat frequency noise

**Claim (verbatim).** "the measurement noise σfr remains essentially flat." (Sec. III)

**Internal evidence.** σf is 2.6 to 3.9e5 Hz from 100 to 400 mK, then swings between about 1e5 and 7.5e5 Hz, reaches 4.6e4 Hz near 875 mK and rises above 1e6 Hz above 900 mK. Fig. 2b inherits a factor of about ten bump near 575 mK. The paper does not comment.

**Literature.** No outside source needed.

**Alternatives.** Resonance distortion, standing waves on the line or fit failure at particular frequencies could produce the structure; none is tested.

**Standard practice.** Explain non-monotonic noise (P-9).

**Strongest reading.** The noise is flat from 25 to 400 mK only.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Would settle it:** Explain the structure in σf(T), for example with S11 traces and fit residuals at 500, 575 and 700 mK.
- **Summary:** Plotted noise varies by more than a factor of ten between 100 and 900 mK.

### B-04: Origin of the improvement

**Check.** From Fig. 2a, dT/df falls from 1.0e-7 to 1.5e-9 K/Hz between 100 and 700 mK while σf changes by a factor of about 3, so responsivity dominates.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a
- **Summary:** Responsivity changes about seventyfold from 100 to 700 mK, noise about threefold.

### B-05: Single-tone improvement estimate

**Claim (verbatim).** "it could yield a factor of √33 ≈ 6 improvement in sensitivity (δT )" (Sec. III)

**Internal evidence.** The argument counts 33 points against 1. Equal information per point is assumed; off-slope points of a resonance carry less phase or magnitude information than on-slope ones, so the factor relative to a fit of 33 points can differ from sqrt(33).

**Literature.** No source cited.

**Alternatives.** The gain could be larger or smaller than 6.

**Standard practice.** A measured single-tone δT would be needed.

**Strongest reading.** A single tone would reduce acquisition time 33-fold; the sensitivity gain is untested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III
- **Would settle it:** Measure δT in single-tone mode.
- **Summary:** The factor needs a single tone to be as informative as the whole sweep average, which is not shown.

## Group B summary

- Verdicts: 1 Supported, 3 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
