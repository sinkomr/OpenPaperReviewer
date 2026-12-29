# Phase 3: Group C, Statistical analysis

### C-01: stochastic treatment

**Claim (verbatim).** "Because both the noise and the ALP field are stochastic, the combined power P (fa ) is a random variable, and its statistics determine the bounds." (Methods, p.11; App. A)

**Internal evidence.** The reviewer checked Eqs. (A50)–(A55), (A88) and (A100)–(A108). Fig. 16 shows the spread of 100 injections agreeing with Eq. (A108). The lineshape (A25) matches Gramolin et al. Eq. (21) [C-007].

**Literature.** Consistent with the need identified by [C-006].

**Alternatives.** Assumes independent bins and equal noise within a line; stated.

**Standard practice.** Meets P-25. (P-25)

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Eqs. (A54)-(A108); C-006
- **Summary:** The moment algebra, including the noise–signal cross term, checks, and injections reproduce the predicted spread.

### C-02: independence of runs

**Claim (verbatim).** "Our data consist of N measurement runs taken at times further apart than the characteristic coherence time of dark matter in the investigated frequency range." (App. A 1 g, p.22)

**Internal evidence.** τa ≈ 1.2×10⁶/fa s from Eq. (A19). Fig. 2a shows several runs on consecutive days (86,400 s). τa exceeds that below about 14 Hz, and partial correlation persists somewhat above.

**Literature.** None needed.

**Alternatives.** The coherence time is defined only up to factors of order 2π [C-006].

**Standard practice.** Affects only the lowest decade edge, where limits are weak. (P-17)

**Strongest reading.** True above a few tens of hertz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (A19), Fig. 2a
- **Would settle it:** Treat adjacent-day runs as correlated below about 15–30 Hz, or show the effect is negligible.
- **Summary:** At 10 Hz the coherence time is 1.2e5 s (33 h), longer than the one-day spacing of several runs.

### C-03: gamma description

**Claim (verbatim).** "The matched filtered data are well represented by a gamma distribution, which is fully determined by its expected value and variance." (Results, p.4; App. A 3 b, Fig. 14)

**Internal evidence.** Fig. 14 right: mean about 1000, standard deviation about 800 (read, ±30%), so shape (mean/sd)² of about 1.5. Eq. (A114) gives shape N·M = 11 for 11 runs, one bin each and equal weights and noise. Either the panel shows a single run or one run's noise dominates the sum; the caption does not say. The first gamma-versus-normal comparison is still in the gamma's favour.

**Literature.** None.

**Alternatives.** Strongly unequal run noise (Fig. 2b shows it is not stationary) would also break the equal-noise assumption used in Eq. (A93).

**Standard practice.** Only 20 Hz is shown, while the claim covers five decades. (P-18, P-23)

**Strongest reading.** At 20 Hz a moment-matched gamma describes the plotted distribution.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 14, Eq. (A114)
- **Would settle it:** Show the histogram and fitted shape at several frequencies, say how many runs enter, and give per-run noise at 20 Hz.
- **Summary:** Shown at one frequency, and the histogram's skew implies a shape near 1–2, not the ≥11 that Eq. (A114) gives for 11 comparable runs.

### C-04: similar weights assumption

**Claim (verbatim).** "The variation in Kij is therefore small." (App. A 3 b, p.31)

**Internal evidence.** Kij = αj²βjλijκj. The argument compares runs j. Across bins i within one line, Fig. 14 (middle) shows λ going from 0 to its maximum, so Eq. (A114) with K constant does not apply when M > 1. The paper also says moment matching is used when weights differ "moderately".

**Literature.** None.

**Alternatives.** Moment matching may still be accurate; the histogram is offered for that.

**Standard practice.** A tail check of the weighted sum would settle it. (P-16)

**Strongest reading.** The weights vary little between runs.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 14 middle; p.29
- **Would settle it:** Justify the moment-matched gamma by simulation with the real weights.
- **Summary:** Kij is proportional to λij, which runs from zero to its peak across the bins i; only the run-to-run variation was shown to be small.

### C-05: window correction as printed

**Claim (verbatim).** "We therefore circularly cross-correlate the lineshape of Eq. (A26) with the spectral response of the window hf" (App. A 3 a, p.30, Eqs. (A120)–(A121))

**Internal evidence.** Eq. (A121) at k = 0, ±1 gives 1/2, −1/4, −1/4, the Hann amplitude response, which sums to zero. Convolving a power lineshape with it gives a second difference and, for a one-bin line, negative weights. The power response is |hf|², proportional to (2/3, 1/6, 1/6). Fig. 3 shows only positive filtered powers, so the code probably uses the power form; this is an inference.

**Literature.** None.

**Alternatives.** A transcription error in the text.

**Standard practice.** Code would settle it. (P-9)

**Strongest reading.** The window response is folded into the lineshape.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Eqs. (A120)-(A121)
- **Would settle it:** Release the code or correct the equation.
- **Summary:** As printed, the window response sums to zero, so it cannot redistribute power; the squared modulus is needed.

### C-06: coverage

**Claim (verbatim).** "The resulting limits are therefore conservative: their true coverage is at least 95%." (Methods, p.12; App. A 2 a)

**Internal evidence.** The CLs ratio gives over-coverage relative to the model's own pdfs. No systematic uncertainty enters.

**Literature.** Standard CLs property.

**Alternatives.** An error in T or calibration shifts every limit (A-07, B-03).

**Standard practice.** No uncertainty budget (P-3, P-4). (P-4)

**Strongest reading.** Conservative for the statistical model with its inputs taken as exact.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.12; App. A
- **Would settle it:** A toy-experiment coverage test and nuisance parameters for calibration and T.
- **Summary:** CLs over-covers only for the assumed distributions; calibration, transfer-function and halo uncertainties are not included and coverage was not simulated.

### C-07: injection validation

**Claim (verbatim).** "We validate the analysis by signal injection." (Methods, p.12; Figs. 7, 16)

**Internal evidence.** Fig. 7: one file, one frequency, one noise realisation. Fig. 16: 100 signal realisations, 40 min. Neither passes through the three candidate cuts, the 11-run combination or T.

**Literature.** HAYSTAC [C-009] is the benchmark analysis description.

**Alternatives.** None.

**Standard practice.** The gap for candidate search is judged in D-02 and D-03. (P-24)

**Strongest reading.** The point estimate and bound behave as expected at 6 kHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p.12, Figs. 7, 16
- **Would settle it:** Inject stochastic signals over frequency and strength into all files and run the whole pipeline.
- **Summary:** Injections at 6 kHz in one file test the estimator and bound, not coverage across frequency or the candidate cuts.

### C-08: limits independent of candidate search

**Check.** Follows from Eqs. (A109)–(A111); noise neighbours exclude the candidate frequency. Read with the usual 95% statistical meaning.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p.6, App. A 2
- **Summary:** The bound is set from the measured power at each frequency, so a missed signal raises it.

## Group C summary

- Verdicts: 2 Supported, 4 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-06
- Registry changes made in this phase: none
