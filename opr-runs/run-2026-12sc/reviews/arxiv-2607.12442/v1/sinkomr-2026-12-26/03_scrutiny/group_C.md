# Scrutiny, group C: Magnetothermopower data

### C-01: Transition to mixed state

**Check.** Visible in Fig. 3A–C; the symmetrisation removes the odd-in-field part (Fig. 7).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3A–C show S = 0 at low field turning finite at a temperature-dependent field.

### C-02: Sign change of the field slope

**Check.** Checked on the vector traces of Fig. 3: positive slope for the highest temperatures and negative for the lowest in every panel. The sign is unaffected by the scale problem in C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** All four panels of Fig. 3 show positive slope near 40 K and negative slope at low T.

### C-03: Zero field tracks simulation

**Check.** Read from Fig. 4A: data 0.180–0.190, simulation about 0.176 µV/K², both nearly constant above about 13 K.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4A
- **Summary:** In Fig. 4A the zero-field data lie within about 5 % of the simulation above Tc*; see C-04 for the scale question.

### C-04: Absolute magnitude of |S/T|

**Claim (verbatim).** "Absolute Seebeck coefficient |S/T | of OD Bi2201 measured in magnetic fields up to 35 T." (Fig. 3 caption, p.5)

**Internal evidence.** Values read from the PDF vector paths (digitisation error below 0.5 %). At 33 K and 26 K, same labels, Fig. 3C is 1.056 times Fig. 4C at every field (0 T: 0.203 vs 0.192; 35 T: 0.239 vs 0.226 µV/K² at 33 K). The 41 K trace of Fig. 3C and 40 K trace of Fig. 4C differ by the same factor. The Fig. 4D differences equal 1.119 times those formed from Fig. 3C, for all ten temperatures. Fig. 7B at 5.1 K (0.793 µV/K at 5 T, i.e. 0.156 µV/K²) is 1.11 times Fig. 3C (0.140) with identical shape, and 1.19 times Fig. 4B (0.669 µV/K). The 35 T points of Fig. 4A follow Fig. 3C and its 0 T points lie nearer Fig. 4C. Temperature labels alone do not explain a constant factor at matched labels.

**Literature.** Not applicable.

**Alternatives.** Different runs or contacts would not share noise to this degree and are not mentioned; the shapes coincide, so these are one data set scaled differently. A temperature-labelling slip would need the same fractional error at every temperature (the Fig. 4D factor is 1.12 from 2.9 to 33 K). Which scale is right cannot be told from the paper.

**Standard practice.** One value per quantity across figures (P-9).

**Strongest reading.** The shapes, field-slope signs and temperature trends are consistent; the absolute magnitude is uncertain by up to about 18 %.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3C, Fig. 4B–D, Fig. 7B
- **Would settle it:** One calibrated OD6K data set, used in all figures, with the calibration and T assignment of each trace.
- **Summary:** The same OD6K traces appear on three amplitude scales, about 1 : 1.06 : 1.18; shapes, slope signs and the main conclusions are unaffected.

### C-05: Field versus zero field in Fig. 4A

**Check.** Marker positions in Fig. 4A: 0.237 (35 T) and 0.184 µV/K² (0 T) near 33 K, ratio 1.29; the single 33 K trace of Fig. 3C gives 0.239/0.203 = 1.18. The field dependence itself remains (Figs. 3C, 4C).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4A, Fig. 3C
- **Would settle it:** Replot both fields from the same traces.
- **Summary:** The panel mixes two amplitude scales, which enlarges the 35 T to 0 T gap at 33 K from about 18 % to about 29 %.

### C-06: Two-carrier functional form

**Check.** Fig. 4C traces start at 0.186–0.214 µV/K², not zero; the fitted expression must be S(0)/T + AH²/(1+BH²). A, B and residuals are not given (P-2).

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4C
- **Would settle it:** Print the fitted expression and parameters.
- **Summary:** The curves fit well, but only with an added zero-field constant that the printed formula omits.

### C-07: Two distinct terms inferred

**Claim (verbatim).** "This observation suggests that the normal-state thermoelectric response in OD Bi2201 consists of two distinct terms." (p.4)

**Internal evidence.** Fig. 4C is fitted with a constant plus AH²/(1+BH²). No parameters are reported and their T dependence is not examined.

**Literature.** The inverse of a field-dependent conductivity tensor produces this shape even for a single anisotropic band, through the Hall-mixing term (D-01).

**Alternatives.** Single-band anisotropic Boltzmann response at higher mobility; a saturating spin or fluctuation contribution. None is excluded.

**Standard practice.** A decomposition is normally supported by independent constraints on each term.

**Strongest reading.** The high-temperature field dependence has a smooth saturating form compatible with two-carrier expressions.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4C
- **Would settle it:** Show that fitted A and B behave as two-carrier theory requires across T and doping, or separate the terms independently.
- **Summary:** A three-parameter Lorentzian-type fit to a smooth monotonic curve does not identify two terms.

### C-08: Residual MTEP and Nernst resemblance

**Check.** Fig. 4D subtracts the 40 K trace and shifts each to zero at 35 T, so any contribution surviving at 35 T is removed and the decline toward zero is partly built in (P-6). Ref. [43] does show a hill-shaped Nernst signal in overdoped Bi2201 (Tc = 22 K) persisting to 40 K [C-007], but not on this sample.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4D; C-007
- **Would settle it:** Nernst and MTEP on the same crystal; Δ|S/T| shown without the shift.
- **Summary:** Suppression is visible, but traces are forced to zero at 35 T and no Nernst data are set beside them.

### C-09: Symmetrisation of the data

**Check.** Fig. 7 shows the two polarities, their average and half-difference. The antisymmetric part reaches about 15 % of the signal at low field. The amplitude mismatch of Fig. 7B with Figs. 3C and 4B is treated under C-04.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 7
- **Summary:** Averaging field polarities is the standard way to remove the odd Nernst admixture and is shown for one trace.

## Group C summary

- Verdicts: 4 Supported, 3 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
