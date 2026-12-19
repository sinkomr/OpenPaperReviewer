# Group A: Drive, device and detector calibration

### A-01: Polarization purity of the pump

**Check.** Fig. S4.3 (p. 25) shows analyzer scans of near-circular transmission for both helicities, and S4 (p. 24) gives "an ellipticity of 0.95". "Purity" (p. 5) and "ellipticity" (S4) are not defined, but the lower bound of 95 % holds under either reading (a minor-to-major axis ratio of 0.95 corresponds to a degree of circular polarization of 0.999). A residual linear part cancels in the helicity half-difference only to first order (P-5, P-7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Analyzer scans in Fig. S4.3 support at least 95 % circular purity; the quantity is not defined.

### A-02: Pump isolation from the detector

**Claim (verbatim).** "The pump spectrum lay entirely within the Reststrahlen band and the SiC sample thickness was sufficient to suppress the pump transmission to the GaP detector." (p. 7)

**Internal evidence.** Fig. 2c shows the pump spectrum (about 25 to 27 THz, reading uncertainty 0.5 THz) inside the band, where the reflectivity is close to 1 (0.95 to 1.0). S8 gives an intensity penetration depth of 0.25 um, so 35 um is about 140 depths and a Beer-Lambert estimate gives complete suppression. S6.2 (p. 26) reports a control with linear pump polarization showing "no signal ... down to the detection limit shown in Figure 4" for the 35 um stack, and "a significant pump-induced birefringence" in the 15 um stack. The control traces are not shown. The 15 um result (60 depths) means leakage is not set by the Beer-Lambert estimate, so the isolation at 35 um rests on the control alone.

**Literature.** No reference is cited for it. Ref. 19 (C-004) uses an opaque barrier with a GaP detector, at 400 nm.

**Alternatives.** Pump leakage (edges, pinholes, a thin or scratched region of a hand-polished crystal), pump-induced heating of the stack, or pump-induced birefringence in GaP; the linear-pump control, if shown, tests the first and third.

**Standard practice.** A control in which the effect must be absent, shown with data (P-6, P-25); here it is reported in words.

**Strongest reading.** At 35 um no pump-induced birefringence in GaP was seen at the sensitivity of Fig. 4 with a linear pump; with a circular pump the isolation is inferred.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: S6.2, p. 26; Fig. 2c, p. 4
- **Summary:** Control and thickness support isolation, but the control data are not shown.

### A-03: Calibration of the GaP sensitivity

**Claim (verbatim).** "The sensitivity of these detectors was calibrated using the same polarization analysis setup used for the measurements." (S7, p. 28)

**Internal evidence.** Fig. S7.1 is a linear fit through five points from 0 to 11 mT with a Helmholtz pair itself calibrated with a gaussmeter. I read 115 +/- 3 urad at 11 mT, i.e. 10.5 nrad per microtesla for the detector used, in line with the text ("better than 1 µT, corresponding to a Faraday rotation of 10 nrad"). The stated Verdet constant of about 120 rad/T/m with 60 um double pass would give 14.4 nrad per microtesla, 37 % more; the calibration slope implies a double-pass length of 87 um, about 44 um per pass. The number to use is the calibrated one. Phase 7 correction: the right axis of Fig. 4b, read in its logarithmic part (10 and 100 microtesla), corresponds to about 14.4 nrad per microtesla (the nominal 120 rad/T/m x 2 x 60 um), not to 10.5, so the earlier statement that the calibration "agrees with the Fig. 4b axis" is not supported; which sensitivity drew the microtesla scale of Fig. 4b is not stated, and if it was the nominal one the band in microtesla is up to 37 % too tight (E-02). The calibration is at DC and at 800 nm, the operating wavelength.

**Literature.** The paper says the Verdet constant agrees "with reported literature values" without a citation; not checked.

**Alternatives.** A different GaP piece or thickness at the probe position than in the calibration (see D-02).

**Standard practice.** Calibration in situ with a known field (P-5).

**Strongest reading.** The sensitivity of the detector, 10.5 nrad per microtesla, is calibrated; the thickness at the probe position is the open point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. S7.1, p. 27; Fig. 4b, p. 7
- **Summary:** In-situ Helmholtz calibration gives 10.5 nrad per microtesla, as the text says; the right axis of Fig. 4b implies 14.4, which is unexplained.

### A-04: Noise and acquisition time

**Check.** In Fig. 4b (Phase 7 re-reading of the 300 dpi crop) the error bars are about +/-0.25 to 0.3 microtesla on the linear part of the left axis (half-length 31 px against 102 px from zero to the edge of the +/-0.8 microtesla band), i.e. about 3 to 4 nrad, against "~5 nrad per point" in S3.2; my first reading of +/-0.4 to 0.5 microtesla was too large. They are close to the 3.3 nrad shot-noise limit computed below. The shot-noise estimate in S3.2 is consistent: 2 kHz x 9 h = 6.5e7 pulses; for about 7e8 photons per pulse (the exponent is garbled in the text extraction) the limit is 1/(2 sqrt(7e8 x 6.5e7)) = 2.3e-9 rad, times sqrt 2 for pump on minus off = 3.3e-9 rad, against 5e-9 achieved. Fig. 4b has 16 points, so 9 h per point would be about 144 h against the ~110 h stated (about 7 h per point); at 7 h the shot-noise limit rises by 13 % and remains consistent with 5 nrad. The loops that compensate drift are described (S3.2, Fig. S3.2). The scatter of the points in Fig. 4b, about 0.26 microtesla rms (reading uncertainty 0.05), equals the error bars (P-23).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Error bars (3 to 4 nrad on my reading, 5 in the text) are near the 3.3 nrad shot-noise limit and equal the scatter.

## Group A summary

- Verdicts: 4 Supported, 0 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03, A-04
- Registry changes made in this phase: none
