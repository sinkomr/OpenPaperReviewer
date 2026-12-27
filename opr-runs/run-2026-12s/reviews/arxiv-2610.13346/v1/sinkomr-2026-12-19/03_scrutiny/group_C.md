# Group C: NMR spin-lattice relaxation

### C-01: Same 1/T1 temperature dependence on both lines

**Claim (verbatim).** "Our measurements at 9 T show that the left- and the right peak exhibit the same 1/T1 temperature dependence" (Sec. II, p. 4; Fig. 1f)

**Internal evidence.** In Fig. 1f the right-peak points (9 T, T >= 7 K) follow the left-peak fit multiplied by 5 within about 10-20 % up to about 60 K. Between 100 and 250 K they lie 30-40 % above the scaled curve. Right-peak data do not exist below 7 K, and carry no error bars. The paper concludes that both sites "probe the same magnetic fluctuations, differing only in their coupling strength". A rough check: for H perp c the relaxation is driven by the two transverse components, here c and the in-plane axis perpendicular to H. With the corrected couplings of Table S1 the ratio of summed squares is (169^2 + 78^2)/(112^2 + 6^2) about 2.8, against the observed factor 5; the same order, though not equal (anisotropy of the spectral density and of g are not accounted for).

**Literature.** none needed.

**Alternatives.** Different anisotropy of the couplings would give a temperature-independent ratio different from the coupling ratio; a growing weight of the quadrupolar background at the left peak at low T (see C-02) could distort it.

**Standard practice.** Equal temperature dependence is judged from data over the same range; here the range of the right peak is partial (P-23).

**Strongest reading.** Above 7 K and below about 60 K the two lines have 1/T1 in a fixed ratio of about 5; above 100 K the ratio drifts by 30-40 %.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f
- **Would settle it:** right-peak 1/T1 at 5.24 T down to 1.3 K with error bars
- **Summary:** ratio of about 5 holds at 7-60 K, drifts above 100 K, no right-peak data below 7 K

### C-02: Power-law exponent 0.58(3) for T <= 30 K

**Claim (verbatim).** "1/T1 increases as a power law with an exponent 0.58(3)" (Sec. II, p. 4; Fig. 1f)

**Internal evidence.** From Fig. 1f (left peak, reading +-10 %): 1/T1 is about 0.0097 ms^-1 at 1.3 K (mean of the three fields) and about 0.034 ms^-1 at 10 K, so the local exponent is ln(0.034/0.0097)/ln(10/1.3) = 0.61; with 0.0105 at 1.3 K it is 0.58. The Eq. (3) fit gives alpha = -0.55(3), i.e. 1/T1 proportional to T^0.55; the two numbers agree within their uncertainties. The quoted +-0.03 is a fit error; the three fields at 1.3 K scatter by about 40 % (0.0078-0.0115 ms^-1, error bars about 10 %), which alone moves the exponent by about 0.05. The fit extends to 30 K, near the broad maximum at about 45 K, over 1.4 decades in T. The paper states in Suppl. Fig. S4 that the NMR stretching exponent below 15 K may reflect an imperfect treatment of the quadrupolar background and line overlap.

**Literature.** The same form of fit is used in Ref. 18 [C-002].

**Alternatives.** Contamination of the left-peak recovery by the faster right peak or the quadrupolar background at low T would raise the apparent 1/T1 at low T and flatten the exponent.

**Standard practice.** An exponent with a range-dependent value should be given for more than one fit window (P-11, P-21).

**Strongest reading.** Over 1.3-30 K, 1/T1 of the left line follows T^(0.55 to 0.6), with a total uncertainty of order +-0.05.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. S3-S4
- **Summary:** exponent recomputed from Fig. 1f as 0.58-0.61, matching the Eq. (3) fit

### C-03: Power law consistent with persisting dynamics

**Claim (verbatim).** "a power-law temperature dependence, consistent with persisting spin dynamics below the exchange energy scale in a frustrated magnet" (Abstract; Sec. II)

**Internal evidence.** 1/T1 falls smoothly as T^0.55-0.58 from about 30 K to 1.3 K, with no gap-like drop and no anomaly at theta_CW of about 5 K. The lowest temperature is about theta_CW/4 and J1/kB = 5.8 K (Ref. 16). The measurements were made at 1.85-9 T. From the 2 K susceptibility of 0.12 emu/mol at 5 T (Fig. 1d), M = 0.12 x 5 x 10^4 / 5585 = 1.07 muB per Yb (1.11 with the value chi = 0.124 re-read from a 300 dpi crop in Phase 7), about half of the saturated moment of 2.1(1) muB reported at 0.5 K with saturation near 15 T in Ref. 18 [C-002]. The Zeeman energy is 1.6 meV at 9 T (paper), compared with J1 = 0.5 meV: about three times the exchange scale. The paper itself says that further measurements "at much lower temperatures and fields" are needed (p. 4) and attributes the differences with the zero-field muSR to "strong field effects" (p. 7).

**Literature.** Ref. 18 [C-002] reports the saturation at 15 T. Ref. 16 [C-001] gives J1 = 0.5 meV as a scale for comparison with INS.

**Alternatives.** At 5-9 T the system is partly polarised, where magnon-like excitations and a power law are expected without any spin-liquid character; a power law of exponent 0.55 is also expected in other gapless states. The statement "consistent with" does not claim more.

**Standard practice.** A claim about the zero-field low-energy state would use a field small against J1/(g muB), or show a field series that extrapolates to zero (P-27).

**Strongest reading.** At 1.85-9 T, the 71Ga relaxation rate follows a power law down to 1.3 K without a gap, which shows that spin fluctuations at the NMR frequency persist at those fields and temperatures; the data do not speak for zero field or below 1.3 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f, Fig. 1d; C-002
- **Summary:** claim is worded as "consistent with"; the power law is shown at 1.85-9 T down to 1.3 K

### C-04: Activation energy 19(1) meV

**Check.** The fit to Eq. (3) in Fig. 1f reproduces the 100-300 K data. Ref. 18 [C-002] reports E_A = 25(2) meV from a related form at 0.01 T; the paper calls the two "broadly consistent". The difference is 6 meV, about 2.7 combined standard deviations, with different fit functions and fields.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** fit reproduces Fig. 1f at 100-300 K; Ref. 18 has 25(2) meV

### C-05: A field-induced mechanism ruled out

**Check.** The activated regime has E_A of 19-25 meV, 12-16 times the Zeeman energy of 1.6 meV at 9 T, and the zero-field-like muSR value of Ref. 18 [C-002] is of the same size. A field-driven mechanism would be expected to scale with the Zeeman energy, so the argument is reasonable for this high-temperature regime. The word "comparatively" refers to E_A, not to J1 (see C-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Sec. II p. 4; C-002
- **Summary:** E_A is an order of magnitude above the Zeeman energy and near the 0.01 T value of Ref. 18

### C-06: Raman-like process with the 38 meV level

**Claim (verbatim).** "likely results from a Raman-like multi-phonon relaxation process involving the first excited CEF level at 38 meV" (Sec. II, p. 4)

**Check.** E_A = 19(1) meV is about half of 38 meV. A simple Orbach process would give an activation energy equal to the level (38 meV); Ref. 18 [C-002] compares 25 meV with calculated levels of 30-40 meV. The paper does not explain the factor of two, does not fit an Orbach or Raman form, and does not use the CEF energy of Ref. 19 [C-003] (38.0(1) meV) in a fit. The statement is hedged ("likely") and no conclusion depends on it.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. (3), E_A = 19(1) meV vs 38 meV; C-003
- **Would settle it:** a fit of the 50-300 K data with an Orbach or Raman form using the measured CEF energy
- **Summary:** E_A is half the cited CEF energy; the assignment is not tested

### C-07: No clear field dependence

**Check.** Fig. 1f shows left-peak 1/T1 at 1.85, 3.62 and 5.24 T at 1.3, 2 and 4.2 K (and 9 T for T >= 9.5 K). At 1.3 K the three values (0.0095, 0.0078, 0.0115 ms^-1) are not ordered by field; at 4.2 K they agree within 10 %. So no systematic dependence is seen, with a scatter of up to 40 % against error bars of about 10 %. The inference to "absence of saturation effects" is consistent with Ref. 18 [C-002], where saturation is near 15 T.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 1f; C-002
- **Summary:** three fields at three temperatures, no monotonic trend, scatter above the error bars

## Group C summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02, C-03
- Registry changes made in this phase: none
