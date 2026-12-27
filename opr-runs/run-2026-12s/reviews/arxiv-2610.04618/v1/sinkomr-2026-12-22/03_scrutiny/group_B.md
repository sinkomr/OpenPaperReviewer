# Phase 3: Group B, sensitivity and phase

### B-01: continuous-wave sensitivity

**Claim (verbatim).** "Continuous-wave measurement reaches a sensitivity of 58 pT/√Hz" (abstract)

**Internal evidence.** Fig. 2c shows a noise-equivalent field spectrum that is roughly flat above about 0.5 Hz around the dashed 58 pT/√Hz line, with scatter of about 10–400, and rises toward 4×10^3 pT/√Hz at 0.02 Hz. The body gives the conditions: 240 nT bias field amplitude, readout at one fixed probe frequency. Scale check: Fig. 2a shows |S21| at that frequency changing from about 0.42 to 0.34 between 240 and 302 nT, a slope near 1.3×10^-3 per nT (secant); 58 pT/√Hz then needs amplitude noise near 8×10^-5 per √Hz, which is unremarkable for a network analyser. The slope used and the raw noise spectrum are not printed.

**Literature.** The definition is the usual noise-equivalent field per root bandwidth [C-008].

**Alternatives.** Drive-source amplitude noise is included, which would only worsen the number. The absolute scale inherits the field calibration (A-04).

**Standard practice.** Operating point and bandwidth are stated (P-13); no uncertainty (P-2). It is a single-point amplitude readout, not the full-spectrum fit used for imaging, and says nothing about noise per map pixel.

**Strongest reading.** As written, at the stated operating point and for the fixed-frequency readout.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p.2–3, Fig. 2a–c
- **Summary:** Spectrum shown; the figure applies to one operating point and readout, not to the images.

### B-02: white-noise averaging

**Claim (verbatim).** "The Allan deviation of the continuous readout[45–47] follows a T−1/2avg dependence over Tavg = 3.1–431.3 ms" (p.2)

**Internal evidence.** No Allan plot in the main text. The stated band 1.16–160 Hz equals 1/(2T) for the two ends, and Fig. 2c is flat over it.

**Literature.** Not needed.

**Alternatives.** Drift sets in below about 0.5 Hz in Fig. 2c.

**Standard practice.** Show the Allan plot (P-13).

**Strongest reading.** The flat spectrum in Fig. 2c is compatible with it; the plot itself is in the missing supplement.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.2–3
- **Would settle it:** Supply the Allan deviation plot.
- **Summary:** The data are not in the material available.

### B-03: phase recovery across powers

**Claim (verbatim).** "recovers phases across various powers" (abstract)

**Internal evidence.** Fig. 2e shows sinusoidal B² against reference phase for three set phases; Fig. 2d shows recovered phase tracking set phase over 360° at five attenuations (1–9 dB, an 8 dB range).

**Literature.** Not needed.

**Alternatives.** The phase is relative to a reference derived under the experimenter's control; a device under test would need a phase-coherent reference. No image uses phase.

**Standard practice.** Set-against-measured comparison is shown (P-4).

**Strongest reading.** As written: relative phase is recovered at one position over an 8 dB power range.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2d,e
- **Summary:** Recovered phase tracks set phase over the full circle.

### B-04: unit slope and zero intercept

**Claim (verbatim).** "the recovered phase ϕmeastar follows the set phase ϕsettar with unit slope and zero intercept displayed in grey line in Fig. 2(d), demonstrating accurate phase retrieval as the target-field amplitude varies" (p.3)

**Internal evidence.** Points depart from the ideal line systematically: at 9 dB, set 60° reads about 49° and set 75° about 63° (−11 to −12°), while at ±180° the offset is about +5°. The departure grows with attenuation. No fitted slope, intercept or residual is given; the grey line is the ideal, not a fit.

**Literature.** Not needed.

**Alternatives.** Threshold effects (B² near or below B0² at destructive interference) would give power-dependent distortion; not discussed.

**Standard practice.** Report fit and residual error (P-2, P-9).

**Strongest reading.** Phase is retrieved to within about 12° over this range, with a power-dependent systematic.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2d
- **Would settle it:** Plot residuals against set phase for each attenuation and quote the rms error.
- **Summary:** Systematic deviations up to about 12° are not mentioned.

## Group B summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
