# Group C scrutiny

### C-01: Standard deviations

**Check.** The 500 and 100 plotted points give 23.17 MHz and 0.297 MHz. The records differ in length (106 s, 21 s); 100-point blocks of the unlocked record give 15 to 29 MHz, so the ratio is about 50 to 95 rather than exactly 78.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3a,b
- **Summary:** Recomputed from the plotted points.

### C-02: Fitted frequencies shown in Fig. 3

**Check.** From the embedded raster of Fig. 3b the column maximum is at 6634.5 MHz (upper half-height edge 6637 MHz), while the circles average 6641.5 MHz, where the signal is at background. The band is steady either way, so the suppression is unaffected. The offset (display offset, fit model or background subtraction) is not explained.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b
- **Would settle it:** Overlay the fitted line shapes on individual locked traces.
- **Summary:** In Fig. 3b the circles sit about 7 MHz above the colour maximum of the same panel.

### C-03: Traces are snapshots

**Claim (verbatim).** "Individual traces were recorded at 213 ms intervals, which is shorter than the timescale of the dominant fluctuations, yielding snapshots of the cavity resonance." (Sec. IV, p.3)

**Internal evidence.** From the plotted points the lag-1 autocorrelation is -0.28 and lag-3 is +0.70; 66% of the variance lies at 1.45-1.95 Hz, against a sampling rate of 4.7 Hz.

**Literature.** None needed.

**Alternatives.** The 1.45-1.95 Hz band may be an alias of faster mechanical motion (3.0-3.2 Hz, 6.2-6.6 Hz, and so on). Nothing shown excludes it.

**Standard practice.** A faster record (single-frequency time trace) would settle the timescale (P-22).

**Strongest reading.** Each trace gives one frequency per 213 ms; that the dominant motion is slower than that is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a,c
- **Would settle it:** A continuous-wave phase record or faster sweeps of the unlocked cavity.
- **Summary:** Consecutive frequencies are anticorrelated and the dominant variation has a period of about three samples or is aliased.

### C-04: Nearly two orders of magnitude

**Claim (verbatim).** "The frequency fluctuations of the locked cavity mode are reduced by nearly two orders of magnitude" (Abstract)

**Internal evidence.** Recomputed: standard-deviation ratio 78; Allan ratio 109 at 0.21 s, 43 at 1.07 s, 32 at 2.1 s, 36 at 6 s. Table I's total 52.1 is not defined.

**Literature.** None needed.

**Alternatives.** The baseline is one unlocked record under conditions not fully stated (mean 6.725 GHz; probe power not given), dominated by a band near 1.6 Hz. A quieter baseline would give a smaller ratio.

**Standard practice.** No repeats or error bars (P-14, P-15).

**Strongest reading.** A reduction of 1.5 to 2 orders of magnitude for this pair of records; 'nearly two' is at the upper end over 1-6 s but fair for the standard deviation.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3b,c
- **Summary:** Standard deviations differ 78-fold and Allan deviations 30- to 110-fold depending on tau.

### C-05: Reaching the 1/f floor

**Claim (verbatim).** "reaching the 1/f noise floor" (Abstract; Sec. IV; Sec. V)

**Internal evidence.** Locked points: 0.105-0.122 MHz from 0.6 to 3.4 s, 0.146 MHz at 6 s. In Fig. 13b the 1/f component is 0.028 MHz, about a quarter of the total at 2 s; Brownian and phase terms are larger. The 100 traces also allow tau near 10 s, where the estimator applied to the plotted points gives 0.196 MHz; the curve shown stops at 6 s although the SM says tau goes to half the record.

**Literature.** A floor claim needs a measured instrumental contribution and long records [C-002].

**Alternatives.** White fit noise, slow drift and incompletely suppressed lines can add to a short plateau. This review's refit with variances added does make 1/f the largest term at 1-2 s, so the claim may be correct.

**Standard practice.** Only about 3 to 6 independent intervals at the longest tau shown; no error bars (P-14, P-20).

**Strongest reading.** The locked Allan deviation has an approximately flat region near 0.11-0.12 MHz between 0.6 and 4 s, consistent with flicker noise.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3c; Fig. 13b
- **Would settle it:** A locked record of several minutes with error bars, plus a linear reference resonator measured identically.
- **Summary:** The locked curve is flat from about 0.6 to 4 s and then rises; the paper's own decomposition does not make 1/f dominant.

### C-06: The floor is instrumental

**Claim (verbatim).** "suppressed by nearly two orders of magnitude, reaching the instrumental 1/f noise floor" (Sec. V; Sec. IV ("likely"))

**Internal evidence.** Sec. IV says 'likely dominated by instrumental noise'; Sec. V drops the qualifier. No floor measurement appears anywhere.

**Literature.** Instrument contributions are established by measuring a reference under the same conditions [C-002].

**Alternatives.** The floor could be residual cavity noise, pump amplitude noise converted through K_c (x depends on pump power), or fit noise.

**Standard practice.** P-20 not met.

**Strongest reading.** The origin of the locked floor is not identified.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. IV, Sec. V; C-002
- **Would settle it:** Measure the reference resonator or a stable tone with the same VNA settings and fit routine.
- **Summary:** No instrumental noise measurement is shown.

### C-07: Short-time behaviour is phase noise

**Claim (verbatim).** "the measured fluctuations are dominated by phase noise changing the instantaneous cavity frequency, as evidenced by the τ −1 scaling" (Sec. IV, p.4)

**Internal evidence.** Splitting the plotted unlocked series: the 1.45-1.95 Hz band alone gives Allan deviations 23.9, 9.2, 1.2, 6.7, 2.9 MHz at m = 1-5, following the zig-zag of the data (26.2, 11.4, 4.7, 7.5, 4.6). A sinusoid has sigma = sqrt(2) A sin^2(pi f tau)/(pi f tau), whose envelope falls as 1/tau.

**Literature.** None needed.

**Alternatives.** Periodic mechanical or cryocooler motion moving the resonance is the ordinary explanation. Also, frequencies come from line-shape fits with a fitted background and phase (SM Sec. VIII), and no route is shown by which output-signal phase noise (Eq. 15) would move a fitted line centre by tens of MHz.

**Standard practice.** No spectrum of the frequency series is shown (P-22).

**Strongest reading.** At short tau the unlocked Allan deviation falls roughly as 1/tau; its cause is not phase noise on the evidence shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 3a,c; Eqs. 14-15
- **Would settle it:** A power spectrum of the frequency series and an accelerometer record.
- **Summary:** A band near 1.6 Hz (or its alias) reproduces the tau^-1 envelope and zig-zag points without any phase noise.

### C-08: Unlocked noise is phase and Brownian above flicker

**Claim (verbatim).** "The unlocked cavity is dominated by phase and Brownian noise contributions that substantially exceed the flicker-noise floor" (Sec. V, p.4)

**Internal evidence.** Read from the vector curves of Fig. 13a at tau = 5.3 s: 1/f 2.65, Brownian 1.13, phase 0.85 MHz; at 30 s: 5.02, 2.68, 0.15 MHz. Reading 'flicker-noise floor' as the locked floor of about 0.1 MHz, the unlocked terms do exceed it, but 'dominated by phase and Brownian' still fails at long tau. The main text's 'slope 1/2' rise is also not there: the data go from 3.4 MHz at 2.3 s to 7.7 MHz at 30 s, a mean slope of 0.32.

**Literature.** [C-002] reports random-walk noise in a different regime.

**Alternatives.** The fit is itself unreliable (C-10); this review's variance-sum refit also makes 1/f the largest term at long tau (67% of variance at 6 s).

**Standard practice.** P-4, P-5 not met.

**Strongest reading.** Phase-like behaviour dominates below about 1-2 s and a flicker term dominates at long tau.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 13a; Table I
- **Would settle it:** Correct the fit and the text to the dominant components it gives.
- **Summary:** Fig. 13a has the 1/f term as the largest component at all tau above about 3 s, well above the Brownian term.

### C-09: Unlocked cavity does not reach the pink limit

**Claim (verbatim).** "The unlocked bare cavity does not reach the pink-noise limit because this contribution is overwhelmed by other noise processes." (Sec. IV, p.4)

**Internal evidence.** Fig. 13a: the 1/f curve levels off near 5.0 MHz beyond about 15 s; total there is 8 MHz (linear sum of components).

**Literature.** None needed.

**Alternatives.** With the components added in variance the pink share is larger still.

**Standard practice.** P-5 not met.

**Strongest reading.** The long-tau unlocked data are consistent with a large flicker contribution plus a smaller drift term.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 13a
- **Would settle it:** Revise the sentence to match Fig. 13a.
- **Summary:** The paper's own fit shows the pink term reaching its plateau near 15-20 s as the largest contribution.

### C-10: Component-by-component reduction

**Claim (verbatim).** "With the feedback on, each contribution is reduced by one to two orders of magnitude." (Fig. 13 caption; SM p.19, Table I)

**Internal evidence.** From the vector curves, the green total equals the linear sum of the four components to 0.5% at every tau tested (locked, 2.1 s: total 0.115, linear sum 0.114, quadrature 0.070 MHz; unlocked, 13 s: 6.86, 6.86, 5.05). Eqs. 16-18 are linear in S(f), so variances add.

**Literature.** None needed.

**Alternatives.** Refitting the plotted points with variances added (this review; two independent fits, unweighted in log deviation, f0 free) gives reductions of about 50 to 60-fold (1/f), 25 to 30-fold (Brownian) and 90 to 100-fold (phase-like). The white term depends on the fit (zero in the unlocked record in one, 33-fold in the other). The locked data are then dominated by 1/f at 1-2 s.

**Standard practice.** No fit uncertainties (P-18, P-21).

**Strongest reading.** Total noise is much lower with the lock (C-04, Fig. 3c, no fit needed). The printed coefficients are not valid estimates, but a corrected fit keeps reductions of one to two orders for the three terms it constrains.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 13a,b; Eqs. 16-18
- **Would settle it:** Refit with sigma_total^2 = sum of sigma_eta^2 and report uncertainties.
- **Summary:** The fitted total is the sum of component deviations, not of variances, so the coefficients are not valid estimates.

### C-11: Brownian ratio in Table I

**Check.** The Brownian Allan term is proportional to C (Eq. 20), so the ratio is 11.5; the plotted lines (0.49 and 0.043 MHz at 1 s) agree. The other rows recompute to within rounding.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Table I
- **Would settle it:** Correct the entry.
- **Summary:** 0.848/0.074 = 11.5, not 25.8.

## Group C summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-04, C-10
- Registry changes made in this phase: none
