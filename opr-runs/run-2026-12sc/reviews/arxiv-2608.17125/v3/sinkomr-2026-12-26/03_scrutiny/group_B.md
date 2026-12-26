# Phase 3: Group B

### B-01: phonon thermometer tracks phonons

**Claim (verbatim).** "the phonon thermometer is actually measuring the electron temperature of this island, but the relatively large normal-metal island volume and electron-phonon coupling result in close agreement between electron and phonon temperatures" (p. 3)

**Internal evidence.** Estimate at 120 mK with the paper's values: electron-phonon conductance of the island is 5 x Sigma x V x T^4 = 5 x 0.5e-9 W um^-3 K^-5 x (93 x 93 x 0.6 um^3) x (0.12 K)^4 = 2.7e-9 W/K. Bump phonon conductance, taking the AMM value T^3/B = 4.4 W m^-2 K^-1 and up to eight 4 um^2 bumps, is at most 1.4e-10 W/K. The ratio is about 20 or more (calculation).

**Literature.** The reviews of NIS thermometry note that such thermometers deviate at low temperature through sub-gap leakage and Andreev current [C-001].

**Alternatives.** Electrical noise heating the floating island, and Andreev distortion of the thermometer, would break the correspondence between reading and phonon temperature.

**Standard practice.** A zero-bias reading against bath temperature would show any offset (P-3, P-12); none is shown. Fig. 8a reads about 115 mK at zero current with a 120 mK bath.

**Strongest reading.** The island electrons should follow the chip phonons closely in thermal balance; the accuracy of the reading itself is a separate question.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Thermal-balance estimate favours the claim; calibration accuracy is not covered by it.

### B-02: thermometer reads warm

**Check.** The thermometer island is bumped to the warmer hot chip, so any conducted leak raises its temperature relative to the surrounding silicon. The direction is right; the size is not measured.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Sign follows from the heat-leak path.

### B-03: no Andreev feature at 150 mK

**Check.** Fig. 9, 150 mK panel, shows a monotonic rise of voltage from zero current with no central peak.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 9.

### B-04: SIS attributed to mini-gap

**Claim (verbatim).** "the SIS is attributed to proximitization through the thickness of the normal-metal up to the AlOx junction insulator of the coolers as a mini-gap" (p. 12)

**Internal evidence.** Fig. 10 shows flat high-voltage plateaux at 12, 25 and 50 mK that switch abruptly. The attribution is argued from the strapping under the normal metal; no test is reported.

**Literature.** Proximity-induced gaps are established; no source opened here addresses this stack.

**Alternatives.** A superconducting TiW layer (its Tc was not measured; XRD on the bilayer identifies the W phase, not the Tc of the alloy), a shorted or pinholed path, or wiring in series could give similar traces.

**Standard practice.** A film-resistance measurement of the TiW/W bilayer to base temperature, or a structure without the Al strap, would separate these (P-5).

**Strongest reading.** The thermometer is not a normal NIS junction at 50 mK and below; the cause is a hypothesis.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 12; Fig. 10
- **Would settle it:** R(T) of the bilayer alone to 10 mK; it would falsify the strap hypothesis if the bare bilayer superconducts.
- **Summary:** Mechanism is plausible but untested.

### B-05: W Tc below coldest runs

**Check.** The paper quotes 15 mK for alpha-W and calls this below its coldest experiments, but Figs. 9 and 10 include runs at 12 mK. The cited value (ref 40) was not opened.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 9 and 10, 12 mK panels
- **Would settle it:** Restate the comparison and measure the bilayer Tc.
- **Summary:** The coldest runs, 12 mK, are below 15 mK.

### B-06: cooling at 125 mK

**Check.** Fig. 10, 125 mK: voltage rises from about 0.2912 mV at zero current to 0.2975 mV near 0.4 uA.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Visible in Fig. 10.

### B-07: electrons cooled more than phonons

**Check.** Converting each thermometer's voltage rise with its own zero-bias slope between bath temperatures gives about 40 mK (electron) against 29 mK (phonon) at 150 mK (Figs. 9 and 10; calculation, about 5 mK reading uncertainty).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Raw sweeps agree with the statement.

### B-08: maxima at different bath temperatures

**Check.** Electron temperature drop against bath temperature is not plotted; Fig. 12c shows bias voltages only.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 12
- **Would settle it:** Add the electron cooling curve to Fig. 12a.
- **Summary:** The electron-temperature data are not shown.

## Group B summary

- Verdicts: 5 Supported, 0 Partially Supported, 1 Unsupported, 1 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01
- Registry changes made in this phase: splits or merges, or none: none
