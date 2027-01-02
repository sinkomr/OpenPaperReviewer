# Group A: samples, calibration and reference

### A-01: Young's moduli of the three gels

**Claim (verbatim).** "For PDMS10, PDMS20 and PDMS70, we obtained (1455 ± 100), (600 ± 50) and (1.3 ± 0.1) kPa, respectively." (§2, p. 3)

**Internal evidence.** Hertz fits are named but not shown. The theory curves of Fig. 4a are consistent with G = E/3: inverting eq. (3.6) on the plotted curves gives |U| between 0.91 and 0.99 of the stage speed on approach.

**Literature.** An earlier study of 70:1 Sylgard 184 gives the same static value, 1.3 ± 0.1 kPa, with a frequency-dependent complex modulus above it [C-002].

**Alternatives.** Static indentation may not equal the modulus at the rate of a drainage run. With the law fitted in [C-002] (exponent 0.55, time 0.9 ms) extrapolated to rates of order 1-10 per second, |E| exceeds the static value by a few per cent only; this is an extrapolation below the 25 Hz lower end of that fit.

**Standard practice.** Fits, probe geometry and number of indentations would normally be given (P-3, P-5).

**Strongest reading.** Static moduli with about 7-8 % uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: §2; C-002
- **Summary:** Values agree with theory curves and, for 70:1, with an earlier measurement; fits are not shown.

### A-02: spring constant of the second probe

**Claim (verbatim).** "For the softer PDMS70 sample, we used a second probe with R = (56.5 ± 0.5) μm and kc = (0.11 ± 0.05) N m−1." (§2, p. 3)

**Internal evidence.** No calibration data for this probe are shown. A 45 % uncertainty, if independent of the Taylor force used in the analysis, would move F_EHA/|F0| = 1 − F/F0 by (1 − F_EHA/|F0|)×0.45, that is ±0.25 at kappa_n = 1, where the measured values are 0.39-0.51. Yet the PDMS70 points lie within about 25 % of the other samples there (Fig. 5), and, for kappa_n of 1-9, within 12 % of the full constant-speed theory for three of the four frequencies, the fourth being 4-17 % above (reviewer calculation, Topic 2).

**Literature.** The drainage method takes radius and viscosity as known and returns k_c [C-012]; a calibration done this way shares its error with F0 and largely cancels in the ratio.

**Alternatives.** The ±0.05 may be a typing error, a conservative bound, or a real repeatability; the paper does not allow a choice.

**Standard practice.** Show the calibration and propagate its uncertainty (P-4, P-19).

**Strongest reading.** The nominal value is consistent with the data; the stated uncertainty is not reflected anywhere and, taken at face value, is too large for the collapse to be tested with this probe.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: §2, p. 3; Fig. 5 caption
- **Would settle it:** The drainage calibration curves on mica for this probe, with the fitted k_c and its repeatability.
- **Summary:** Calibration data are not shown and the 45 % uncertainty is not propagated.

### A-03: distance origin from far-field alignment

**Claim (verbatim).** "We determined the distance origin for the PDMS measurements by aligning the −F/U curves with those for mica in the far field" (§2, p. 4)

**Internal evidence.** Fig. 3 shows overlap at d above about 1 µm. The fitting window, the shifts, whether approach and retraction got one shift or two, and the uncertainty are not given. The alignment forces F_EHA to zero in the window used. An origin error delta changes F_EHA/|F0| by about (1 − F_EHA/|F0|)·delta/d: for PDMS10 at 1 Hz, kappa_n = 0.01 falls near d = 0.8 µm, where delta = 20 nm already shifts the ratio by more than its value of about 0.02.

**Literature.** No outside source needed.

**Alternatives.** Origin error would mainly affect small kappa_n. The agreement of PDMS10 with the full theory at kappa_n of 1-9 (within 2 %) argues against a large error there.

**Standard practice.** State window, shift and uncertainty (P-20).

**Strongest reading.** A reasonable origin procedure whose uncertainty is unknown.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §2, p. 4; §4.1, p. 6
- **Would settle it:** The window, fitted shifts and the change in Figs. 4 and 5 when the window is varied.
- **Summary:** The method is stated but its window and uncertainty are not.

### A-04: mica follows the Taylor law

**Check.** Fig. 3a shows both frequencies and both branches on 6πηR²/d, with scatter of about 20 % below 0.2 µm. The amplitude is fixed by the drainage calibration on mica, so the test is of the 1/d shape and speed independence.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fig. 3a shows it, with the amplitude set by calibration.

## Group A summary

- Verdicts: 2 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
