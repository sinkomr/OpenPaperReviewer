# Group F: Optical control

### F-01: laser triggers switching

**Claim (verbatim).** "Laser illumination (λ=532 nm) at the reverse-bias junction J2 triggers thyristor switching under open-gate conditions" (p. 9)

**Internal evidence.** Fig. 4b shows four current-sourced sweeps, dark and three powers; snapback is present in the dark too and moves to lower voltage with light. No experiment holds the device in the blocking state and switches it with a light pulse. The spot is given as 0.1 um in the Fig. 4 caption and about 1 um in the Methods. The smaller value is below the diffraction limit: for 532 nm and numerical aperture 0.9 the focal-spot full width is about 0.51 x 532 / 0.9 = 300 nm. Illumination of other junctions, as a position control, is not shown (P-25).

**Literature.** Optically triggered thyristors exist in bulk semiconductors (cited, p. 2); not needed for the observation.

**Alternatives.** Photoconduction or photogating of the whole channel, and heating (70 uW on a 1 um spot is about 9 kW/cm2), also lower the voltage at a given sourced current.

**Standard practice.** Time-resolved turn-on under voltage bias with a light pulse, and position and wavelength controls.

**Strongest reading.** Light at the nominal J2 position lowers the breakover voltage.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4b; p. 10; p. 12
- **Would settle it:** a light-pulse turn-on transient at fixed bias, with the spot moved across J1, J2, J3.
- **Summary:** Light lowers breakover; optical triggering from a blocking state is not shown.

### F-02: about 70 percent reduction

**Claim (verbatim).** "optical excitation reduces the turn-on voltage by approximately 70%" (abstract)

**Internal evidence.** Fig. 4b: VBO about 71.5 V dark, 22 V at 70 uW, a reduction of 69 percent. Fig. 4c: medians 70 and 17.5 V, 75 percent, six points per power. The figure holds at the highest power only; at 0.74 uW it is about 23 percent. The abstract omits the power.

**Literature.** Not needed.

**Alternatives.** As under F-01 for the cause; they do not change the size of the observed reduction.

**Standard practice.** Power calibration and incident position should be stated; the point where power is measured is not (P-4).

**Strongest reading.** As claimed, at 70 uW.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4b; Fig. 4c
- **Summary:** The example trace and six-point statistics agree on about 70 percent at 70 uW.

### F-03: ON voltage falls with power

**Check.** Figs. 4b and 4d both show the fall, although their values differ by a few volts (dark at 0.4 uA about 32.5 against 30 V; about 5 V against 7.5 V at 70 uW). The stated cause, carrier injection and barrier screening, is not tested against photoconduction of a series resistance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4b; Fig. 4d
- **Would settle it:** photoconductance of each segment separately.
- **Summary:** The fall is shown; the cause is not.

### F-04: threefold drop of ionization index

**Check.** No Miller plot or value under illumination is shown, and the text calls it a coefficient in one sentence and an index n in the next. The conclusion's "suppressing avalanche strength" rests on it.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 9; p. 12
- **Would settle it:** the illuminated multiplication fits, with M defined.
- **Summary:** No data support the stated threefold change.

### F-05: screening narrows the depletion region

**Check.** No depletion width under illumination and no photo-multiplication gain is measured. Photocurrent in series with the sourced current, photogating of traps and photoconduction in the neutral regions each lower VBO without narrowing J2.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** F-04
- **Basis:** paper: p. 9; Fig. 4b
- **Would settle it:** bias- and power-dependent photocurrent near breakover with spatial mapping.
- **Summary:** The proposed optical mechanism is not tested.

## Group F summary

- Verdicts: 1 Supported, 2 Partially Supported, 1 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: F-02
- Registry changes made in this phase: none
