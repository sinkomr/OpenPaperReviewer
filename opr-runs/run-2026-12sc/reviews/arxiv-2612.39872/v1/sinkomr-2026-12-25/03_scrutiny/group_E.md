# Group E: Vacuum squeezing

### E-01: Broadband squeezed vacuum generated

**Claim (verbatim).** "when the coherent field is replaced with vacuum, generates a two-mode squeezed vacuum" (Abstract)

**Internal evidence.** Low gain: the detected level averages -0.061 dB and is below 0 dB over about 94 % of the band, above 0 dB over 6 %, and below the stated physical floor over 6.5 %. The amplified port is well above pump-off (about 2.9 dB, Fig. 8f).

**Literature.** Interleaving of squeezer-on and -off records is used to limit drift in comparable work [C-001].

**Alternatives.** A small pump-dependent change of receiver gain or ripple (HEMT compression by leaked pump, changed reflections) could shift the ratio by hundredths of a dB. Points below the floor show that effects of about 0.03 dB are present. A common gain change cannot explain the large rise in the amplified port, so squeezing remains the leading reading.

**Standard practice.** P-4, P-9, P-10: no off-phase control, no stated interleaving, no phase sweep of the noise.

**Strongest reading.** With the pump on, the monitored squeezed port shows slightly less noise than pump-off over much of 1 GHz, consistent with two-mode squeezing.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Fig. 8f; Sec. VI E
- **Would settle it:** Interleaved acquisition with a θ sweep of the vacuum noise showing it moving above and below the pump-off level, with a stability trace of the receiver.
- **Summary:** Noise below pump-off in one port over most of the band is shown; receiver stability and phase dependence are not.

### E-02: Mean squeezing level of -4.8 dB

**Claim (verbatim).** "with a mean strength of -4.8 dB over a bandwidth again limited by the digitizer Nyquist frequency." (Abstract; Sec. VI E; Sec. VII)

**Internal evidence.** (1) Fig. 8f gives detected amplified levels of about 2.9 and 3.5 dB at median on/off gains of about 4.3 and 5.1 dB. The lossless maximum source level, (√G+√(G-1))², is about 9.3 and 10.4 dB. Through Eq. 22 with N_sys = 20.4, detected 2.9 dB means a source level of 16 dB (3.5 dB: 17 dB), several times that maximum. If instead the source level were at the maximum, N_sys would be near 3.5 and the same squeezed-port data would give only about -0.5 dB. Either the calibration or an unexplained excess noise affects the result.

(2) The source level is 1 + 41.8 (R_det - 1): a 0.01 dB shift of the detected ratio moves the result by roughly 1 dB.

(3) Points below the floor are omitted (Fig. 8 caption), 33 % of the 0-200 MHz range. From the plotted data a linear band average is -3.8 dB (matching the ΔR = 0.010 of App. C); decibel averages of the retained points differ. No rule for -4.8 dB is given.

(4) Reconstructed values below about -12 dB (about a tenth of the trace) exceed the lossless limit for the measured gain.

(5) No uncertainty is given.

**Literature.** For comparison, Qiu et al. quote asymmetric uncertainties on their levels [C-001].

**Alternatives.** Excess noise from the pumped KTWPA in the amplified port; receiver gain change with pump; wrong N_sys.

**Standard practice.** P-2, P-3, P-5, P-11.

**Strongest reading.** The detected noise in one port is lower than pump-off by a few hundredths of a dB on average; the source-referred level is not established.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Fig. 8f; Fig. 8a; Fig. 8b; Eqs. 17, 22; App. C
- **Would settle it:** Reconcile the amplified-quadrature level with the gain and efficiency; then give the averaging rule and a full uncertainty budget.
- **Summary:** Calibration fails the amplified-port check; the average is undefined and has no uncertainty.

### E-03: Squeezing spectra depend on four settings

**Claim (verbatim).** "Both the phase-sensitive coherent tone and squeezing spectra depend strongly on pump–LO phase, pump frequency, gain ripple, and pump power." (Abstract)

**Internal evidence.** Coherent: Figs. 5-7 show dependence on θ, pump frequency and power. Vacuum: Fig. 8 shows two powers and ripple-like oscillation; no θ or pump-frequency variation appears anywhere.

**Literature.** None needed.

**Alternatives.** Expected from theory, but that is not a measurement.

**Standard practice.** P-10.

**Strongest reading.** Coherent spectra depend on all four; vacuum spectra depend on pump power and show ripple structure.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8
- **Would settle it:** Show vacuum spectra versus θ and pump frequency.
- **Summary:** Shown for the coherent tone; vacuum spectra vary only pump power (two values).

### E-04: Bandwidth set by the digitizer

**Claim (verbatim).** "over a bandwidth again limited by the digitizer Nyquist frequency." (Abstract; also Sec. I)

**Internal evidence.** Using Eq. 22 on the plotted low-gain data, the linear average is about -4 dB at 200-600 MHz, -2.4 dB at 600-800 MHz, -0.4 dB at 800-880 MHz (ripple peaks, 41 % of points above vacuum) and -2.1 dB at 880-1000 MHz (4 % above vacuum). The noise is still below vacuum where the measurement stops (Fig. 8a-b), so the data show no end of the band before 1 GHz. Ripple peaks above vacuum interrupt it, which Sec. VI E notes as an interplay with gain ripple.

**Literature.** None needed.

**Alternatives.** Squeezing could end just beyond 1 GHz; that extrapolation is judged under E-07. The level and the controls are judged under E-02 and E-01.

**Standard practice.** P-7.

**Strongest reading.** The claim as written: the measured band ends at the digitizer limit with sub-vacuum noise still present, not continuously over every separation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8a; Fig. 8b; Sec. VI E
- **Summary:** Sub-vacuum noise is still present at the 1 GHz digitizer limit, though weaker than at 200-600 MHz and interrupted by ripple peaks.

### E-05: Model cross-validates the reconstruction

**Claim (verbatim).** "We also use the framework of Sec. IV and VNA measurements of the phase-insensitive gain and insertion loss to cross-validate our squeezing reconstruction." (Sec. VI E, p. 11)

**Internal evidence.** Model curves are nearly flat near -6 to -7 dB for both settings. High-gain data average above vacuum (about +1.6 dB linear). Low-gain data range from below -20 dB to above 0 dB. No model curve for the amplified quadrature is shown.

**Literature.** The model is that of [C-007] without ripple.

**Alternatives.** Ripple, phase error or excess noise absent from the model could explain the gap, which then is not a validation.

**Standard practice.** P-11.

**Strongest reading.** The model gives the order of magnitude of the low-gain average.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8a; Fig. 8b
- **Would settle it:** A model including ripple and excess noise, compared for both quadratures, with stated residuals.
- **Summary:** The model curves do not follow the data; the high-gain case differs by about 7 dB.

### E-06: Data demonstrate idler-leak breakdown

**Claim (verbatim).** "to clearly demonstrate the gain-amplified idler-leak physics which destroys squeezing for even modest mode separations." (Sec. VI E, p. 11)

**Internal evidence.** The dashed high-gain curve, which includes the leak term of Eq. 13, stays near -7 dB across the band, while the data are near or above 0 dB. The observed loss of squeezing is therefore not what that physics predicts for these parameters.

**Literature.** [C-007] shows asymmetry can destroy squeezing in principle.

**Alternatives.** Intermodulation, excess noise, or an LO phase no longer optimal at the higher power.

**Standard practice.** P-10.

**Strongest reading.** Noise at the higher power is higher; the cause is not identified.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 8b
- **Would settle it:** Model that reproduces the high-gain data, or a measurement isolating idler leakage.
- **Summary:** The paper's own idler-leak model predicts strong squeezing at the high-gain setting.

### E-07: Squeezing expected beyond the measured band

**Claim (verbatim).** "wideband squeezing which is expected to extend beyond the bandwidth possible with the current room temperature hardware." (Sec. VI E, p. 11)

**Internal evidence.** The smooth model (Fig. 3b) predicts it, but the model does not match the data (E-05), and the data are weaker above 600 MHz than at 200-600 MHz.

**Literature.** Nothing further.

**Alternatives.** Squeezing could vanish just beyond the band.

**Standard practice.** P-7.

**Strongest reading.** The lossless-ripple model predicts it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8b
- **Would settle it:** Measure at larger separations.
- **Summary:** An extrapolation resting on a model that does not follow the data.

## Group E summary

- Verdicts: 1 Supported, 2 Partially Supported, 2 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01, E-02
- Registry changes made in this phase: none
