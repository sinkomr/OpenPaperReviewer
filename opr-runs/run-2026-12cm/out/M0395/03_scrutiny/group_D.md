# Group D: Photodetector performance

### D-01: Peak responsivity of the m-plane device

**Claim (verbatim).** "the (002)-oriented device reaching a peak responsivity of 1.60 A/W at 220 nm" (Abstract; p. 17-18; Table 1)

**Internal evidence.** Responsivity uses a power density that is nowhere reported. Since Iph ~ P^0.71, R ~ P^-0.29: a tenfold change in irradiance changes R about twofold. Check against the inset, taking "Light power" as power in the whole spot (device fraction 0.0355): 355 nA at 5.1 µW gives 1.96 A/W; 1.6 A/W would correspond to about 10 µW, outside the plotted range. Taking it as power on the device gives 0.07 A/W. The same test gives 16 mA/W for r-plane (stated 5.8) and 3.3 mA/W for a-plane (stated 1.8) at their highest powers. The I-V curve reads 330 nA but the on/off plateau about 148 nA (the paper attributes this to incomplete saturation, p. 21; see D-08). Under the total-spot reading, the stated r and a values would need powers of several hundred µW if the power law held, far outside the inset range.

**Literature.** Not needed for the value itself.

**Authors' possible reply.** The formula, the area and the spot size are given, and the m-plane inset gives the stated order of magnitude. This supports the order of magnitude, not the value 1.60 A/W, since no irradiance appears in the paper.

**Alternatives.** Different optical power in the spectral scan than in the insets; persistent current carried between wavelength points; collection outside the finger area (no mesa).

**Standard practice.** Irradiance at each wavelength, the power-meter calibration and the sweep protocol are needed (P-3, P-15).

**Strongest reading.** The m-plane device has a responsivity of order 1 A/W near 220 nm at 5 V under an unstated irradiance.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c and inset; paper: Methods; paper: Table 1
- **Would settle it:** Table of irradiance per wavelength and R against irradiance at 220 nm, with the protocol.
- **Summary:** Of order 1 A/W is plausible, but irradiance is not given, response is sublinear and the power insets cannot be reconciled for all devices.

### D-02: Solar-blind rejection ratio 34.1

**Claim (verbatim).** "and a solar-blind rejection ratio (Rpeak/R280) of 34.1 at 5 V bias" (Abstract; p. 18; Table 1)

**Internal evidence.** 1603.7/34.1 = 47 mA/W at 280 nm, which is consistent with Fig. 6c within reading precision. 1603.7/153.4 = 10.5 mA/W at 400 nm likewise.

**Literature.** Not needed.

**Alternatives.** Sublinearity makes the ratio depend on the relative irradiance at 220 and 280 nm; a persistent current of 15-20 nA (Fig. 6i) could raise the long-wavelength points. Neither is tested.

**Standard practice.** Irradiance and dark-wait protocol should be reported.

**Strongest reading.** Measured as described, the m-plane spectrum has a peak-to-280 nm ratio near 34.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6c; paper: Table 1
- **Summary:** Matches the plotted spectrum as measured; irradiance dependence and dwell protocol are unstated.

### D-03: Three orders of magnitude above the other films

**Claim (verbatim).** "a peak responsivity nearly three orders of magnitude higher than those of the (101)-oriented films grown on r- and a-plane sapphire" (p. 17-18)

**Internal evidence.** 1603.7/5.8 = 277 (2.4 orders) and 1603.7/1.8 = 891 (2.9 orders). I-V photocurrents at +5 V give about 61 and 174; on/off plateaus about 29 and 85. Illumination for those panels is not stated.

**Literature.** Not needed.

**Alternatives.** Unequal irradiance between panels and devices.

**Standard practice.** Same irradiance for all devices.

**Strongest reading.** The m-plane device gives a much larger response, by one to nearly three orders depending on the device and the measurement.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table 1; paper: Fig. 6d-i
- **Would settle it:** All three devices at one stated irradiance.
- **Summary:** Table values give 280 and 890 times; photocurrents in other panels differ by about 30 to 200 times.

### D-04: m-plane device outperforms the others

**Claim (verbatim).** "substantially outperforming the devices fabricated on r- and a-plane sapphire" (Conclusions; p. 17)

**Internal evidence.** Spectra, power insets, I-V curves and time traces all show the m-plane current far above the r- and a-plane currents (at least about 30 times).

**Literature.** Not needed.

**Alternatives.** One device per film; device-to-device scatter unknown, but small against a factor of 30 or more.

**Standard practice.** Replicate devices would be good to have.

**Strongest reading.** The m-plane device measured has much higher responsivity and rejection than the other two measured.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6
- **Summary:** Every panel shows a photocurrent at least an order of magnitude larger for the m-plane device.

### D-05: D* and its trend

**Claim (verbatim).** "The EQE and D* followed the same orientation-dependent trend as the responsivity, reaching 900% and 4.6∙1012 Jones, respectively, for the (002)-oriented device on m-plane sapphire." (p. 18; Table 1)

**Internal evidence.** D* = R S^1/2/(2 e Idark)^1/2 with S = 1.008e-3 cm2, S^1/2 = 0.03175 cm. r: 5.8e-3 A/W and 38 pA give 5.3e10 (table 4.4e10). a: 1.8e-3 and 10 pA give 3.2e10 (table 7.4e10). m: 1.604 and 750 pA give 3.3e12 (table 4.6e12). The table has a above r although responsivity has r above a. The EQE values do follow from R (3.2%, 0.97%, 904%).

**Literature.** Not needed.

**Alternatives.** A different area or dark current may have been used; none reproduces all three.

**Standard practice.** Also, D* from dark-current shot noise alone ignores 1/f and persistent-current noise, so it is an upper estimate.

**Strongest reading.** With the paper's own formula D* is about 3e12 Jones for m-plane and a few 1e10 for r and a, with r above a.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 18 formula; paper: Table 1
- **Would settle it:** Recompute Table 1 and state the dark current used; measure the noise spectrum.
- **Summary:** The stated formula and inputs give 3.3e12, 5.3e10 and 3.2e10 Jones, not 4.6e12, 4.4e10 and 7.4e10.

### D-06: Dark currents

**Claim (verbatim).** "The dark currents at 5 V were approximately 38, 10, and 750 pA for the devices fabricated on r-, a-, and m-plane sapphire, respectively" (p. 20)

**Internal evidence.** Fig. 6i shows about 10 nA (±3) before the first illumination and 15-20 nA between pulses. Table 1 gives Iphoto/Idark = 50 and 95 for r and a, while the I-V photocurrents over these dark currents give about 140 and 190. The I-V dark curves cannot be read at the plotted scale.

**Literature.** Not needed.

**Alternatives.** A preamplifier or oscilloscope offset in the trace; persistent photocurrent from earlier exposure.

**Standard practice.** Dark current after a stated dark wait, on a readable (log) scale.

**Strongest reading.** The m-plane device has a distinctly higher dark current than the others; its value is uncertain between under 1 nA and about 10 nA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6i; paper: Table 1
- **Would settle it:** Log-scale dark I-V after a long dark period.
- **Summary:** The m-plane trace starts near 10 nA before any pulse, over ten times 750 pA; Iphoto/Idark for r and a also disagrees with the I-V curves.

### D-07: Response times

**Claim (verbatim).** "the device fabricated on m-plane sapphire exhibited a substantially slower response, with rise and fall times of 14.70 and 3.55 s, respectively, compared with 0.40/0.18 s for the r-plane and 0.51/0.14 s for the a-plane devices" (p. 20-21, Fig. 6g-i)

**Internal evidence.** In Fig. 6i the current is still rising at the end of each 20 s pulse and stays above its initial level after 20 s of dark, so 10-90% times depend on the window.

**Literature.** Not needed.

**Alternatives.** Slow components longer than the pulse.

**Standard practice.** Longer pulses and dark intervals, or a multi-exponential fit.

**Strongest reading.** The m-plane device is slower by more than an order of magnitude; its times are window-dependent.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6i
- **Would settle it:** Minute-scale pulses to steady state.
- **Summary:** The slower response is clear; the m-plane numbers come from a signal that neither saturates nor returns to baseline in the window.

### D-08: Gap between I-V and transient currents

**Claim (verbatim).** "The approximately twofold difference in photocurrent between Fig. 6(f) and (i) likely arises from the slow response of the m-plane device, which may not fully reach steady state" (p. 21)

**Internal evidence.** Over five pulses the plateau rises only from about 135 to 148 nA. The I-V value is 330 nA.

**Literature.** Not needed.

**Alternatives.** Different optical power or spot position in the two set-ups; accumulated persistent current in a long I-V sweep.

**Standard practice.** A single long exposure in one set-up.

**Strongest reading.** The two panels disagree by about a factor of two for an untested reason.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 6f,i
- **Would settle it:** A long exposure at the stated power showing the approach to 330 nA.
- **Summary:** The trace is levelling off near 150 nA, and no longer exposure is shown reaching 330 nA.

### D-09: Sublinear power dependence

**Check.** The six-point insets are sublinear and follow the curves. Sublinearity is commonly read as trapping or recombination; no fit uncertainty is given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6a-c insets
- **Summary:** Power-law fits are shown and clearly sublinear.

### D-10: Stable cycling over 15 minutes

**Check.** The six cycles in Fig. 6g-i are reproducible; the 15-minute record cannot be seen.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 20
- **Would settle it:** Fig. S7.
- **Summary:** Fig. S7 was not available; Fig. 6g-i show only about four minutes.

## Group D summary

- Verdicts: 3 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01
- Registry changes made in this phase: none
