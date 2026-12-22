# Phase 3: Group D (pure pellets)

### D-01: n = 1 dark current

**Check.** Fig 4b: the n = 1 loop is near linear over ±5 V; slope (0.215 nA/10 V) gives 47 GΩ. At 1 V about 0.02 nA against about 80 and 30 nA, ratios of 4000 and 1500, so 3-4 orders. One pellet each.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig 4b
- **Summary:** Read directly from Fig 4b.

### D-02: tens of milliseconds response

**Claim (verbatim).** "we observe a fast photoresponse (Figure 3c) with rise and fall times on a timescale of tens of milliseconds" (p10, n=1 pellet (cites a nonexistent Figure 3))

**Internal evidence.** Fig 4c shows n = 1 switching on a 240 s axis; no sampling interval, time-resolved trace or fit is given, and the sentence points to a nonexistent Figure 3c.

**Literature.** Not needed.

**Alternatives.** The apparent edge is limited by the sourcemeter sampling and the manual or shutter switching, either of which could be far slower or faster than stated.

**Standard practice.** P-21, P-15.

**Strongest reading.** The n = 1 response is fast on the scale of the trace (about a second or faster).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig 4c; p10
- **Would settle it:** Chopped illumination with an oscilloscope readout, with fitted rise and fall times.
- **Summary:** No data with millisecond resolution are shown.

### D-03: reproducible hysteresis means ionic paths

**Claim (verbatim).** "The hysteretic behavior is reproducible over several consecutive scans, which indicates stable ionic current pathways." (p10)

**Internal evidence.** Fig 4b loops overlap over repeats; the number of scans and scan rate are not given. Ionic origin is not tested.

**Literature.** Not needed.

**Alternatives.** Capacitive charging, charge trapping, contact asymmetry (Au against carbon tape) or adsorbed water in ambient air also give reproducible loops.

**Standard practice.** P-5: no scan-rate or temperature dependence.

**Strongest reading.** The loops are repeatable.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 4b
- **Would settle it:** Scan-rate and temperature dependence, dry or vacuum measurement.
- **Summary:** Repeatability is visible; the ionic origin is not tested.

### D-04: shallow-trap ionic currents

**Claim (verbatim).** "This points to ionic currents mediated by shallow traps that can be effective under small electric fields." (p10)

**Internal evidence.** Only the loop shape (wider near 0 V) is offered.

**Literature.** Not needed.

**Alternatives.** A capacitive displacement current is also largest relative to conduction at low bias.

**Standard practice.** P-5.

**Strongest reading.** The loop is widest near zero bias.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 4b
- **Would settle it:** Impedance spectroscopy or temperature-dependent transients.
- **Summary:** Loop shape alone does not identify shallow-trap ionic transport.

### D-05: halide migration reported larger at higher n

**Check.** Only the bibliographic record of [40] was reached (a paper on ion migration in 2D perovskite heterostructures) [C-005]; its text was not read, so whether it says this, and with that reason, cannot be judged.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** Read [40] for the statement.
- **Summary:** The cited source could not be read.

### D-06: bi-exponential photocurrent components

**Claim (verbatim).** "Bi-exponential fitting reveals two components that could be related to free carrier and defect-mediated charge transport." (p11)

**Internal evidence.** No fit, time constants or amplitudes appear in the text or SI.

**Literature.** Not needed.

**Alternatives.** Drift of the dark current (acknowledged on p11) also adds a slow component.

**Standard practice.** P-6.

**Strongest reading.** The traces are not single fast steps.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p11; Fig 4c
- **Would settle it:** Report the fit windows and parameters.
- **Summary:** The fits are asserted but not shown.

### D-07: n = 2 saturates, n = 3 keeps rising

**Check.** Fig 4c: the n = 2 pulses flatten after a few tens of seconds; the n = 3 pulses are still rising at switch-off (about 70 s). The sign of the n = 2 axis is a separate point (D-10).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig 4c
- **Summary:** The time dependence is visible in Fig 4c.

### D-08: carriers insufficient to passivate traps

**Claim (verbatim).** "The latter indicates that the photoexcited carriers are not sufficient to passivate all trap states." (p11)

**Internal evidence.** Rests on the n = 3 rise continuing during the pulse.

**Literature.** Not needed.

**Alternatives.** Slow ion redistribution, photo-thermal heating or ambient gas exchange also give a continuing rise.

**Standard practice.** P-5: no intensity dependence.

**Strongest reading.** The n = 3 response has not saturated at about 70 s.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 4c
- **Would settle it:** Power dependence of the rise kinetics, in vacuum.
- **Summary:** No intensity dependence or other test of trap filling.

### D-09: responsivity agrees with absorption

**Claim (verbatim).** "the spectral features of the responsivity are in good agreement with the absorption spectra." (p11; Fig 4d)

**Internal evidence.** Fig 4d: n = 1 responsivity is a narrow band peaking near 418 nm with about 0.1 mA/W at 370 nm (0.66 at peak) where absorbance is flat; n = 2 rises again from 500 to about 1.2 mA/W at 700 nm where absorbance is small; n = 3 has a tail to 530 nm. Onsets red-shift with n roughly with the edges.

**Literature.** A narrow peak at the edge with suppressed short-wavelength response is the known signature of charge-collection narrowing, where strongly absorbed light makes carriers that are poorly collected [C-003].

**Alternatives.** Collection efficiency depending on penetration depth (n = 1); sub-gap traps, lower-gap inclusions, or monochromator second order or stray light (n = 2, 3). None excluded; lamp normalization is only mentioned.

**Standard practice.** P-20, P-3.

**Strongest reading.** The main onset of responsivity follows the absorption edge as n changes.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig 4d; C-003
- **Would settle it:** Show collection-corrected EQE with bias and thickness dependence and a sub-gap noise floor.
- **Summary:** Onsets agree; spectral features do not, most clearly for n = 1.

### D-10: strong, slow photoresponse for n = 2 and 3

**Claim (verbatim).** "a strong, but slow photoresponse" (p10, n = 2 and n = 3 pellets; Fig 4c)

**Internal evidence.** Fig 4c, n = 2: the current axis reads 3 at the top and 5 at the bottom, so as drawn the value falls from about 5.1 to 3.3 nA during illumination. The text does not mention this. If the signs of negative currents were dropped, light reduces the current magnitude (negative photoconductivity); if the axis is mislabelled, the trace cannot be checked. n = 3 rises 9.1 to 11.3 nA normally.

**Literature.** Not needed.

**Alternatives.** Measurement at negative bias with a photovoltage opposing it, negative photoconductivity, or a plotting error. The bias is not stated.

**Standard practice.** P-12, P-10.

**Authors' reply.** p11 calls the baseline drift, plotted downward, an "overall decrease", which fits negative currents with minus signs dropped (upward = higher signed current). The repeatable slow response (Fig 4c) and largest responsivity (Fig 4d) then stand after relabelling.

**Strongest reading.** Both pellets show slow light-induced current changes of order 2 nA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig 4c
- **Would settle it:** State the bias and replot n = 2 with signed current.
- **Summary:** Slow, sizeable light response is shown; the n = 2 axis needs signs or a stated bias to be read.

### D-11: pellet diameter

**Check.** p10 says 5 mm diameter and about 200 µm; the methods (p18) say a 13 mm die with about 50 mg. p10 says Au was sputtered; p18-19 name an e-beam/thermal evaporator.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p10; p18
- **Would settle it:** State the actual diameter, thickness and deposition method.
- **Summary:** Two parts of the paper give different pellet diameters.

## Group D summary

- Verdicts: 2 Supported, 3 Partially Supported, 4 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-09
- Registry changes made in this phase: D-10, D-11 added
