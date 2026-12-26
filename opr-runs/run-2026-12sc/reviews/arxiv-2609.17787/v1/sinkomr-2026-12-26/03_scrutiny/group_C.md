# Group C: mechanical modes and control

### C-01: frequencies scale with gradient

**Check.** Eq. (1)–(2) are the sphere result f = sqrt(3/(8π²µ0ρ))·|b| [C-007] with the density of the four-sphere composite. At 3.55 A they give radial 62 Hz and, before the shape factor, axial 124 Hz; Fig. 4(a) shows radial peaks near 51 and 59 Hz. No frequency-against-current series is shown (P-23), but the linearity is established for these traps.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Eqs. (1), (2), Fig. 4(a); C-007; C-008
- **Summary:** Standard quadrupole-trap scaling, consistent with the observed peaks.

### C-02: axial frequency raised 1.3–1.4 times

**Check.** 167 Hz / 124 Hz = 1.35, inside the range. Flattened superconductors raise the axial frequency while changing the radial one slowly [C-005, C-006]. "Typical devices" is not backed by a count (P-18).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a), Eq. (1); C-005; C-006
- **Summary:** The one spectrum shown agrees with the factor and with published shape models.

### C-03: tilt modes

**Check.** No spectrum with the beam off-centre and no current dependence are shown (P-9). Tilt modes are expected for this shape.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 8
- **Would settle it:** spectra with offset probe at several currents.
- **Summary:** The observations described are not shown.

### C-04: initial radial amplitudes

**Claim (verbatim).** In the registry (p. 9).

**Internal evidence.** The fitted sinusoids in Fig. 3(a) have half peak-to-peak values of 67.05 and 8.51 µm (vector coordinates). The quoted 47.42 and 6.02 µm are these divided by 1.414. The same ratio holds in Fig. 3(b) (14.19/10.04, 2.49/1.77) and for y in 3(c) (0.99/0.70). The quoted numbers are root-mean-square values, not amplitudes.

**Literature.** Not needed.

**Alternatives.** None: the ratio is √2 to three digits in every case.

**Standard practice.** Say which measure is quoted (P-16).

**Strongest reading.** RMS displacements of 47.4 and 6.0 µm; peak amplitudes 67 and 8.5 µm.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a)
- **Would settle it:** relabel the values as RMS.
- **Summary:** The quoted "amplitudes" are the plotted fit amplitudes divided by √2.

### C-05: factor-of-five reduction

**Check.** 47.42/10.04 = 4.7 in x and 6.02/1.77 = 3.4 in y. "Five" describes x only.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(a, b)
- **Would settle it:** quote both factors.
- **Summary:** About 4.7 in x and 3.4 in y.

### C-06: feedback makes the signal usable

**Check.** After the two stages the camera shows sub-micrometre motion (Fig. 3c), and an axial spectrum with a clear 167 Hz peak was recorded (Fig. 4a). No spectrum without feedback is shown, but Fig. 3(a) displacements exceed the 20 µm dimple, so stabilization is evidently needed.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3, Fig. 4(a)
- **Summary:** Radial motion is reduced and interferometry then works.

### C-07: control of all three translations

**Claim (verbatim).** In the registry (Sec. V).

**Internal evidence.** Fig. 3 shows radial (x, y) reduction. Fig. 2(a) draws an axial loop at ω_Axial with a π/2 delay, and p. 5 mentions an axial feedback coil, but no figure, number or sentence in the results shows axial motion being changed by feedback. The abstract claims transverse feedback only.

**Literature.** The earlier sphere study showed axial feedback cooling with spectra at several gains [C-001]; that is for a sphere, not this device.

**Alternatives.** Axial feedback may have been used routinely without being reported.

**Standard practice.** Axial spectra or ringdown with the loop off and on (P-13).

**Strongest reading.** Control of the two radial degrees of freedom, with the axial motion read out.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV D, IV E, V; Figs. 2(a), 3, 4; C-001
- **Would settle it:** axial spectra at 167 Hz with feedback off and at two or more gains.
- **Summary:** Radial feedback is shown; no result shows axial control.

### C-08: frequency drift

**Check.** Fig. 4(b) falls from 167.42 to 166.44 Hz over 35–59 s, about −41 mHz/s by end points, agreeing with the fit −42.3 ± 1.8. One run; how each point was extracted is not stated (P-8).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 4(b)
- **Summary:** The fitted slope matches the plotted points.

### C-09: drift caused by heating and penetration

**Claim (verbatim).** In the registry (p. 9–10).

**Internal evidence.** Only the one drift record.

**Literature.** A sphere's frequencies collapse as its superconductor warms toward quench [C-001].

**Alternatives.** Flux entry or creep, a change of equilibrium position, or changing trap current or cryostat temperature (the paper does not say whether the cryocooler was off during this record) (P-7).

**Standard practice.** Drift with light on and off, and at two aperture sizes.

**Strongest reading.** The sign and size (0.6% in 24 s) are consistent with warming.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(b); C-001
- **Would settle it:** drift rate against optical power, with cryocooler state stated.
- **Summary:** Heating is consistent with the drift but not separated from other causes.

### C-10: Q at least 1500

**Claim (verbatim).** In the registry (p. 10).

**Internal evidence.** No ringdown, linewidth, record length or fit is given (P-2, P-24). Q = 1500 at 167 Hz means a linewidth of 0.11 Hz. A frequency drifting at 0.042 Hz/s smears a single spectrum to roughly sqrt(0.042) = 0.2 Hz, so a plain linewidth of one record would not reach this bound without drift removal.

**Literature.** Q up to 2.6×10^7 has been measured by proper means for a free sphere in a vibration-isolated quadrupole trap at 15 mK [C-007], so the bound is physically unremarkable.

**Alternatives.** The number may come from a drift-corrected fit; the paper does not say.

**Standard practice.** Ringdown, or a resolved linewidth with the analysis stated.

**Strongest reading.** A higher Q than 1500 is very likely, but the paper does not show how the bound follows.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 10, Fig. 4(b); C-007
- **Would settle it:** a ringdown measurement, or the spectrum, window and drift correction used.
- **Summary:** The method that gives the bound is not described.

### C-11: residual radial displacements

**Check.** Values are RMS, as in C-04 (peak y 0.99 µm from Fig. 3c). The x value 0.05(28) µm is consistent with zero and is an upper limit set by camera noise, which the caption says.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(c)
- **Would settle it:** quote RMS values, with x as an upper limit.
- **Summary:** Sub-micrometre motion is shown, but these are RMS values and x is only a bound.

## Group C summary

- Verdicts: 4 Supported, 4 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06, C-10
- Registry changes made in this phase: C-06 split into C-06 and C-11
