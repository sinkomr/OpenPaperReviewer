### D-01: Fundamentals at 4.05 K

**Claim (verbatim).** "the fundamental peaks are present at 4.05 K, while the amplitudes of higher harmonics are suppressed." (p. 4, Fig. 4(d))

**Internal evidence.** Fig. 4(d): harmonics p ≥ 4 are nearly gone, but the second harmonics (about 0.7, 1.0) are larger than the fundamentals (0.5, 0.6).

**Literature.** No outside source needed.

**Alternatives.** None needed.

**Standard practice.** P-11.

**Strongest reading.** At 4.05 K, p ≥ 4 are strongly suppressed and the fundamentals have regained weight; p = 2 is still the largest.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(d)
- **Would settle it:** Wording: say p ≥ 4.
- **Summary:** The second harmonics exceed the fundamentals.

### D-02: Size of the low-temperature suppression of 1×

**Claim (verbatim).** "The amplitude of the 1 mα1 orbit is increasingly suppressed below 4 K. Below 1 K it decays to ≈ 20% of its peak value, while 10 mα1 approaches its maximum." (p. 5, Fig. 4(f))

**Internal evidence.** Values from the vector data of Fig. 4(f): 1× is 0.48 of its maximum at 0.98 K and 0.24 at 0.49 K, the lowest point. "≈ 20 %" holds only there. 10× does approach its maximum (0.52 K).

**Literature.** No outside source needed.

**Alternatives.** None needed.

**Standard practice.** P-10.

**Strongest reading.** The 1× amplitude falls below 4 K, to about one half at 1 K and about one quarter at 0.49 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(f)
- **Would settle it:** Quote the temperature at which 20 % is reached.
- **Summary:** Below 1 K should read: at the lowest temperature, about 0.5 K.

### D-03: Mass of α1

**Claim (verbatim).** "Fitting the ∂RT /∂T to the temperature dependence shown in Fig. 4(f) allowed us to extract the cyclotron masses, yielding mα1 = (0.362 ± 0.009) me" (p. 5)

**Internal evidence.** No fitted curve is visible in Fig. 4(f): its lines join the points. This review fitted A·|∂R_T/∂T| at B = 12 T to the 28 points of the 1× curve: m = 0.34 m_e over the full range, 0.39 below 5 K or below 2 K. The full-range fit leaves residuals up to about 0.16 of full scale, and at 10 K the data (0.49) are well above the model. The quoted ±0.009 is much smaller than this dependence on the range. Fit range, weighting and the field used are not stated.

**Literature.** Matin et al. obtain 0.29 m_e (α2: 0.32) by dHvA [C-001]; Pavlosiuk et al. 0.25 and 0.26 by SdH [C-002]. The paper compares neither.

**Alternatives.** Finite-width field window, leakage of α2 into the filtered α1 signal, thermometer calibration or a temperature-dependent ΔT could bias the fit.

**Standard practice.** P-2, P-8, P-17: uncertainty origin, fit and comparison are missing.

**Strongest reading.** The data give a light mass of roughly 0.34–0.39 m_e. Neither the abstract nor the Conclusion (p. 5) states a mass value, and no conclusion depends on the third decimal; the consequence for the mass comb is judged in D-05.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f); C-001; C-002
- **Would settle it:** Show the fit with residuals over the whole range, state B and range, and propagate thermometry and ΔT uncertainties.
- **Summary:** The value is of the right order, but its uncertainty understates the fit-range dependence and published values are not compared.

### D-04: Masses of α2 and β

**Claim (verbatim).** "mα2 = (0.372±0.009) me and mβ = (1.32±0.05) me." (p. 5)

**Internal evidence.** No temperature data or fit for α2 or β is shown, in the main text or the supplement.

**Literature.** Published dHvA gives 0.32 m_e for α2 [C-001].

**Alternatives.** Not applicable.

**Standard practice.** P-2.

**Strongest reading.** The values are reported.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 5, Fig. 4(f)
- **Would settle it:** Show amplitude against temperature and fits for α2 and β.
- **Summary:** Numbers with uncertainties but no data.

### D-05: Harmonics as a linear mass comb

**Claim (verbatim).** "The pth harmonics of α1 and α2 correspond to orbits with masses of p m∗α1,2 ." (Fig. 4 caption; abstract ("natural linear mass comb"))

**Internal evidence.** LK predicts that the p-th harmonic follows R_T with mass p m*. Fitting A·|∂R_T/∂T| at 12 T to the digitized 5× and 10× curves of Fig. 4(f) gives 1.24 and 2.51 m_e, that is 0.25 m_e per harmonic index, against 1.81 and 3.62 expected from 0.362 m_e. With 0.362p the 5× model peaks at 0.72 K (data 1.07 K) and the residual reaches about 0.37 of full scale (5×) and 0.27 (10×). Even using 15 T, the largest field in the record, gives only about 0.31 per index. The two curves agree with each other (0.248 and 0.251 m_e per index), so between p = 5 and 10 the comb is linear; the mismatch is with p = 1 (0.34–0.39 m_e). This review's simulation of the IFFT filter changes the fitted mass by no more than about 6 %.

**Literature.** The LK expression is as in [C-002], which also reports magnetic interaction in MoSi2. Its SdH α1 mass is 0.25 m_e, and [C-001] gives 0.29 m_e by dHvA, so the fault may lie in the fit of the fundamental rather than in the comb.

**Alternatives.** Magnetic-interaction harmonics have a weaker temperature damping than LK harmonics and would push the apparent mass down. A calculation for this review (fitting |d(R_T^p)/dT| with m = 0.362 m_e at the measured temperatures, 12 T) gives 0.16 and 0.12 m_e per index at p = 5 and 10, so pure magnetic interaction does not reproduce the constant 0.25. A mixture, a sample temperature differing from the thermometer, or ΔT varying with T are not excluded.

**Standard practice.** P-15, P-16: the comb was not checked harmonic by harmonic, and only α1 p = 1, 5, 10 are shown.

**Strongest reading.** The 5th and 10th harmonics behave as a linear comb with about 0.25 m_e per index, which does not match p times the reported 0.362 m_e.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(f), p. 5; C-001; C-002
- **Would settle it:** Fit m*(p) for every harmonic and plot it against p, with magnetic interaction tested.
- **Summary:** The 5× and 10× data agree on about 0.25 m_e per index, about 30 % below p times the paper's α1 mass.

### D-06: Temperature selects mass ranges

**Check.** Fig. 4(f): maxima at 3.5 K (1×), 1.07 K (5×) and about 0.5 K (10×); 10× is 0.08 at 2 K. R_T is the LK factor that carries T. Fig. 4(c,d) show the same trend in spectra.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Measured temperature ordering supports selection by T0; the quantitative masses are judged in D-05.

## Group D summary

- Verdicts: 1 Supported, 4 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-06
- Registry changes made in this phase: none
