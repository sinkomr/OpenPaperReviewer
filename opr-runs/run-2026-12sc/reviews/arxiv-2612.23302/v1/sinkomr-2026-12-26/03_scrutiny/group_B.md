# Phase 3: Group B: Magnetic temperature scales

### B-01: TSDW values

**Check.** The curves in Fig. 4(a)-(c) follow Bint,2 and the values agree with Ref. 9, whose exponents (1.58, 0.26) are used [C-001]. No uncertainties are printed on the three values and the exponents are fixed, which matters little for a shift of this size (P-3).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Fits follow the data and agree with Ref. 9; no uncertainties and fixed exponents.

### B-02: Suppression of f1

**Claim (verbatim).** "Upon warming, the magnetic fraction associated with one of these components is strongly suppressed" (Abstract; Figs. 3b, 4d-f)

**Internal evidence.** GPS: f1 falls from 0.22 (30 K) and 0.18 (50 K) to 0.02-0.04 above 125 K. GPD: from 0.10-0.14 to 0.015-0.05 at 0, 1.04 and 1.97 GPa. The fall is many error bars. The lowest-temperature points run the other way (0.10 at 20 K in GPS, 0.07-0.08 at 31 K in GPD), with f2 correspondingly high, so the statement that f1 falls nearly monotonically holds only above about 30-50 K.

**Literature.** Ref. 9 saw the fast-relaxing fraction grow at the expense of the oscillating one [C-001].

**Alternatives.** Two lines a few mT apart can exchange weight in a fit (f1 and f2 move oppositely at 20-31 K); the warming trend persists in both spectrometers, so it is not only that.

**Standard practice.** Fit covariance would be normal to report (P-21).

**Strongest reading.** The fitted weight of component 1 falls strongly on warming.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4d-f
- **Summary:** f1 falls from about 0.2 (0.1-0.15 in the cell) to 0.02-0.04 at all three pressures.

### B-03: Value of Tcr

**Claim (verbatim).** "strongly suppressed at a characteristic crossover scale Tcr ≃ 130–140 K" (Abstract; Sec. III.A-B; Figs. 3b, 4d-f)

**Internal evidence.** The dashed lines in Figs. 3(b) and 4(d)-(f) are linear fits to a "central part" whose limits are not stated. f1 never reaches zero: it levels at 0.02-0.04. Reanalysis of the Fig. 4 marker positions read from the PDF vector data: unweighted linear fits with lower limits 50-95 K and upper limits 105-130 K give zero crossings of 132-165 K at 0 GPa, 135-161 K at 1.04 GPa and 124 K to above 150 K (median 159 K) at 1.97 GPa. The temperature at which f1 is halfway between its 50-80 K mean and its mean at and above 125 K is about 104, 92 and 108 K. In GPS data f1 is at half its 50 K value near 90 K. At 1.97 GPa f1 stays at 0.084-0.108 up to 105 K and is 0.039 at 110 K, so the drawn line to 132 K does not follow the data there.

**Literature.** No source defines this scale; it is introduced here.

**Alternatives.** A crossover can be located by onset, midpoint or endpoint; the paper uses the endpoint only and does not say why.

**Standard practice.** The definition and its sensitivity should be stated (P-10, P-19). The paper does call Tcr a broad crossover and notes the 7 K GPS/GPD difference, which does not cover the 30-40 K between definitions.

**Strongest reading.** f1 declines over roughly 60-130 K; 130-140 K is where an extrapolated line ends, near the upper edge of that decline.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3b, Fig. 4d-f
- **Would settle it:** Tcr from one stated rule (fit window or a functional form with a floor) applied to all four data sets, with its window dependence in the error bar, or an independent marker such as the onset of the rise in the relaxation rate.
- **Summary:** Tcr is where a hand-chosen line reaches zero; f1 has mostly fallen by 100-110 K and the value moves with the window.

### B-04: Constancy of f2 and f3

**Claim (verbatim).** "The other two oscillating magnetic fractions, f2 and f3 , remain approximately temperature independent over the same temperature range and show no comparable anomaly." (Sec. III.A, Fig. 3c-d)

**Internal evidence.** In Fig. 3(c) f2 is 0.15-0.19 from 30 to 110 K, then 0.084 at 120 K, 0.14 at 125-130 K, 0.195 at 140 K and 0.09 at 150 K, with error bars near 0.01. f3 is about 0.06 with 0.084 at 130 K. The f1 change is about 0.2, so an excursion of about 0.08 in f2 is not small beside it. The dashed guides pass through these points.

**Literature.** None needed.

**Alternatives.** An unstable fit at one temperature (f1 is high and f2 low at 120 K together) is the likely reading, but the paper does not say so.

**Standard practice.** Outlying points should be discussed (P-20).

**Strongest reading.** f2 and f3 show no monotonic trend; they are not constant within errors near 120-140 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 3c-d
- **Would settle it:** Residuals and parameter correlations of the fits at 120-135 K, or repeat spectra there.
- **Summary:** f2 ranges from 0.08 to 0.195 between 120 and 140 K, far outside its error bars; f3 peaks at 130 K.

### B-05: Redistribution from f1 to f4

**Claim (verbatim).** "This demonstrates that the decrease of f1 is largely compensated by the increase of f4 and provides direct evidence for a redistribution" (Sec. III.A, Fig. 3e)

**Internal evidence.** f4 rises from 0.52 to 0.79 as f1 falls. Eq. (2) imposes f1+f2+f3+f4 = 1, so f1+f4 = 1-f2-f3 and its constancy is not independent evidence. The sum is 0.76-0.79 from 30 to 110 K but 0.85 at 120 K. The fraction fm, which multiplies all four, is not shown, so loss from the ordered volume is not tested in the figures.

**Literature.** Ref. 9 describes the same trade and offers shrinking correlation length [C-001].

**Alternatives.** Line broadening would move a resolved line into the zero-frequency term, as proposed; a change of fit assignment would look the same without relaxation rates.

**Standard practice.** Rates and fm would be shown (P-21).

**Strongest reading.** In the fit, weight lost by component 1 goes mainly to the fast-relaxing term.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eq. 2, Fig. 3e
- **Would settle it:** Relaxation rates and the total magnetic fraction versus temperature, showing that weight and second moment move from component 1 into component 4.
- **Summary:** Since the four fractions sum to 1, constant f1+f4 restates constant f2+f3; the loss of f1 does appear as f4.

### B-06: Pressure dependence of the f1 crossover

**Claim (verbatim).** "TSDW increases moderately, Tcr remains nearly unchanged, and Tρ is rapidly suppressed." (Abstract (the Tcr part is judged here; TSDW in C-03, Tρ in C-01))

**Internal evidence.** Endpoint values are 132/139, 138 and 132 K. Midpoint temperatures from the same markers are about 104, 92 and 108 K (see B-03). Neither set falls steadily with pressure, while Tρ falls by about 40 K. The precision is roughly 10-15 K, coarser than the quoted error bars.

**Literature.** None bears on it.

**Alternatives.** A pressure dependence of up to about 10 K cannot be excluded; it would not change the contrast with Tρ.

**Standard practice.** A stated limit on the change would be normal (P-18).

**Strongest reading.** The f1 crossover does not follow Tρ downward; it is constant to within roughly 10-15 K.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4d-f, Eq. 4
- **Summary:** Under either an endpoint or a midpoint definition the f1 crossover shows no fall with pressure like that of Tρ.

### B-07: Tcr slope and its error

**Claim (verbatim).** "whereas the pressure coefficient of Tcr , −1.3(2.7) K/GPa, is statistically consistent with zero" (Sec. III.D, Eq. 4)

**Internal evidence.** An equal-weight fit to (0,132), (0,139), (1.04,138), (1.97,132) gives a slope of -1.3 and an intercept of 136 K, as printed. The inputs carry a window choice that moves them by tens of K (B-03).

**Literature.** None.

**Alternatives.** A larger error leaves the slope consistent with zero.

**Standard practice.** Systematic terms belong in the error (P-4).

**Strongest reading.** No slope is detected; 2.7 K/GPa understates the uncertainty.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. 4, Fig. 4d-f
- **Would settle it:** Refit with Tcr errors that include the choice of window or definition.
- **Summary:** The fit reproduces, but its error omits the window dependence that dominates Tcr.

### B-08: WTF determination of TSDW and volume fraction

**Claim (verbatim).** "In the WTF experiments, TSDW was determined from the recovery of the slowly relaxing WTF asymmetry on warming" (Sec. III.D, Fig. 1)

**Internal evidence.** Fig. 1 shows WTF-derived TSDW points near the ZF ones. No WTF data or volume fractions appear in the main text.

**Literature.** Ref. 9 used the same method [C-001].

**Alternatives.** Not assessable.

**Standard practice.** The volume fraction matters for B-05 and D-02 (P-9).

**Strongest reading.** The WTF points agree with ZF as plotted.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. III.D, Ref. [30]
- **Would settle it:** The Supplemental Material with WTF spectra and magnetic volume fraction versus temperature at each pressure.
- **Summary:** The WTF data and analysis are only in the Supplemental Material, which was not supplied.

## Group B summary

- Verdicts: 3 Supported, 4 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-01, B-03, B-05, B-06
- Registry changes made in this phase: none
