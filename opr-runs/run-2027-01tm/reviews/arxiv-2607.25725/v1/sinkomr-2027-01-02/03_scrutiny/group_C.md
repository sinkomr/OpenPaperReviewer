# 03 Scrutiny, group C

### C-01: ohmic 1ω rules out Schottky barriers

**Claim (verbatim).** "This ideal Ohmic behavior confirms that Schottky barriers do not play a significant role in our devices." (p. 5)

**Internal evidence.** Fig. 3(b) is linear. U3ω/U1ω = 39.7 µV/157 mV = 2.5×10⁻⁴, far below what a plot of U1ω can show. Four-terminal sensing reduces contact terms.

**Literature.** None.

**Alternatives.** Weak contact nonlinearity; non-uniform current injection.

**Standard practice.** Lead permutation and source-drain reversal at 3ω (P-12).

**Strongest reading.** No large Schottky resistance is present.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b), Fig. 3(d)
- **Would settle it:** 3ω with swapped leads and two-terminal comparison.
- **Summary:** A linear 1ω curve bounds contact effects at the per cent level, while the 3ω signal is 2.5×10⁻⁴ of it.

### C-02: 1ω transverse much smaller than longitudinal

**Check.** U_y;x sits on zero in Fig. 3(b,c); the plot resolves only about two orders of magnitude, so "three" is not checkable. The axis of Fig. 3(c) reads Ω although Fig. 3(b) gives about 2.1 kΩ (see Methods, consistency).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(b,c)
- **Summary:** The transverse data are indistinguishable from zero on the plot, as symmetry requires.

### C-03: cubic current dependence of the 3ω voltage

**Claim (verbatim).** "The longitudinal voltage has a characteristic cubic current-voltage dependence, which can be reliably fitted" (p. 5)

**Internal evidence.** Fig. 3(d): at 8-15 µA the points are ≈2-2.5 µV; scaling 39.7 µV at 74 µA by (I/74)³ gives 0.05-0.3 µV. Above 25 µA the data follow the fit. The fit covers a factor of three in current; exponent and uncertainty are not given.

**Literature.** I³ scaling is also what resistive self-heating gives [C-004].

**Alternatives.** Instrument harmonic floor or pickup at low current.

**Standard practice.** Log-log exponent, noise floor, phase (P-6, P-12).

**Strongest reading.** The signal is consistent with cubic above 25 µA.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3(d)
- **Would settle it:** Log-log plot with source-distortion floor on a reference resistor.
- **Summary:** Cubic above about 25 µA; below it the signal stays near 2 µV, far above the cubic fit.

### C-04: transverse 3ω much smaller than longitudinal

**Check.** U_y;xxx and R(3)_y;xxx lie on zero in Fig. 3(d,e). Heating and any isotropic mechanism give the same null, so it does not discriminate origins.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3(d,e)
- **Summary:** The transverse 3ω data lie on zero; their ratio cannot be resolved more finely from the plot.

### C-05: third harmonic observed up to room temperature

**Claim (verbatim).** "third-harmonic generation that persists up to room temperature." (Abstract)

**Internal evidence.** R(3) is plotted at seven temperatures, 283-333 K, falling from 12.0 to 7.8×10⁷ Ω/A².

**Literature.** THz third harmonic in similar films at room temperature is reported in [C-001].

**Alternatives.** These concern the origin (D-01), not the observation.

**Standard practice.** One device, one frequency (P-10).

**Strongest reading.** A 3ω voltage exists at 283-333 K. Nothing below 283 K is shown, so "up to" means up to 333 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(e)
- **Summary:** A longitudinal 3ω voltage is shown from 283 to 333 K on one device.

### C-06: broadband third harmonic

**Claim (verbatim).** "observing a robust, surface-dominated, and broadband third-harmonic generation" (Abstract)

**Internal evidence.** The sole frequency with data is 37.5 Hz (Fig. 3). p. 8 describes a 350 GHz pump and detection near 1 THz, with no results in the main text.

**Literature.** Makushko et al. report THz third-harmonic generation in Bi films [C-001], a separate data set.

**Alternatives.** THz harmonics can arise from hot-carrier heating.

**Standard practice.** Spectra, fluence dependence, substrate reference (P-15).

**Strongest reading.** One low-frequency response is shown.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Abstract, p. 8 Methods
- **Would settle it:** The THz data of this study, with frequency and field dependence.
- **Summary:** Only 37.5 Hz data are shown; the THz harmonic data are said to be in the supplement.

## Group C summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: C-05
- Registry changes made in this phase: none
