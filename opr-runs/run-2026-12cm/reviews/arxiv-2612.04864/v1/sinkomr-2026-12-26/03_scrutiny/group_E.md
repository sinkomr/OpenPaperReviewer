# Phase 3: Group E, Relaxation time and its pressure dependence

### E-01: two tau analyses agree near the maximum

**Claim (verbatim).** "the two analyses agree near the maximum of τ" (Results, p6; Fig 5d)

**Internal evidence.** Fig 5d: at 24 K 0.31 and 0.256 s; at 30 K 0.07 and 0.01 s; at 45 K 0.14 and 0.035 s. The paper notes that values depend on procedure.

**Literature.** Not applicable.

**Alternatives.** Agreement at one peak can be accidental when the two procedures differ elsewhere by nearly an order of magnitude.

**Standard practice.** Uncertainties (P-2, P-3).

**Strongest reading.** The two curves have peaks and a secondary maximum at similar temperatures.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig 5d
- **Would settle it:** Fit both data sets with one model and show residuals and uncertainties.
- **Summary:** Both give about 0.26-0.31 s at 22-24 K, but they differ by factors of 2-8 across 28-60 K where the loops are large.

### E-02: tau reaches about 0.3 s at 5.7 GPa

**Claim (verbatim).** "At 5.7 GPa, τ reaches ∼0.3 s." (Results, p6; Fig 5d)

**Internal evidence.** Fig 5c (5 uA): area is near zero below about 25 K and largest at 28-32 K. Fig 5d takes its maximum at 22-24 K, from fits to loops at the bottom of the colour scale, where the resistance is only a few kOhm (Fig 2c, 6 GPa). At 30 K the loop value is 0.01 s. A single lag of 0.01 s gives a zero-crossing voltage of about R s tau = 500 kOhm x 24 uA/s x 0.01 s = 0.1 V (a few tenths of a volt even for a threefold larger differential R) for the 1 Hz, 6 uA loop of Fig S7, which shows about 2.5 V. The AC-phase value rests on one unstated frequency (E-04).

**Literature.** Not applicable.

**Alternatives.** Nonlinear resistance in parallel with a capacitance gives an effective delay that varies along the loop; no single tau then describes it.

**Standard practice.** Fits and uncertainties (P-2, P-13).

**Strongest reading.** Delays of order 0.1-0.3 s occur in this sample at 5.7 GPa; the value and its temperature of maximum are model dependent.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig 5c, Fig 5d, Eqs 1-4, Fig S7
- **Would settle it:** Show A(f) data, fits, A0, p and uncertainties at 22, 24, 30 and 45 K, and a direct V(t) transient after a current step.
- **Summary:** The 0.3 s value sits at 22-24 K, where the loop-area map shows almost no hysteresis; where the loops are large the loop analysis gives about 10 ms.

### E-03: loop-area fit as a Debye-like relaxation model

**Claim (verbatim).** "The frequency dependence of the hysteresis loop area was analyzed using a Debye-like relaxation model" (Methods, p10, Eqs 1-2)

**Internal evidence.** For a Debye response the loop area is proportional to w tau/(1 + (w tau)^2): zero at low f, maximal at w tau = 1. Eq 1 has a finite low-frequency limit and is fitted only above the maximum, with p and A0 free. Example: p = 1 with A0 equal to the peak area matches the high-frequency tail 2/(w tau) at fc = 2/(2 pi tau), so Eq 2 returns tau/2. The bias depends on p, A0 and the fit range, none of which is reported, and no fit is shown.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** Model consistent with the observable; fits shown (P-6, P-13).

**Strongest reading.** fc is an empirical roll-off frequency of the loop area.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Eqs 1-4, Fig 3d; linear-response derivation
- **Would settle it:** Fit A(f) with A0 w tau/(1 + (w tau)^2), or integrate a stated R(I) with a relaxing state variable, and show the fits.
- **Summary:** Eq 1 does not describe the loop area of a Debye relaxation, so tau = 1/(2 pi fc) is not the Debye time.

### E-04: phase-derived tau

**Claim (verbatim).** "An independent estimate of τ was obtained from the AC phase response using" (Methods, p10, Eqs 3-4)

**Internal evidence.** Eq 4 is used at a single frequency, which Methods and Fig 5d do not state (the numbers are consistent with 1 Hz: tan 63 deg/(2 pi) = 0.31 s). No frequency test of the Debye form is shown. A single Debye element gives |Z| = R0 cos(phi) <= R0, while Fig 2c has AC above DC. At 4.5 GPa the phase passes -90 degrees, outside any single element.

**Literature.** Not applicable.

**Alternatives.** Partial relaxation (a non-relaxing series part) changes the tan-phi to tau relation.

**Standard practice.** A frequency sweep (Cole-Cole) is the normal test (P-13).

**Strongest reading.** tan|phi|/(2 pi f) is an effective delay at the measurement frequency.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Eqs 3-4, Fig 2c, Fig S1d
- **Would settle it:** Measure Z at several decades of frequency at fixed T and fit real and imaginary parts.
- **Summary:** tan|phi|/(2 pi f) is a time only if the whole impedance is one Debye element, which also requires |Z| = R_dc cos phi, contrary to the measured AC above DC.

### E-05: tau maximum lies below the resistance maximum

**Claim (verbatim).** "The maximum of τ lies at a lower temperature than the resistance maximum, so the slow dynamics are not governed directly by the equilibrium transport anomaly" (Results, p6)

**Internal evidence.** Fig 5d: tau peak 22-24 K, resistance marker 28 K. Its reliability is limited as in E-02. A capacitive delay tau = RC would instead follow R(T), so a real offset would be informative.

**Literature.** Not applicable.

**Alternatives.** Extraction bias where the signal is weak.

**Standard practice.** Uncertainties on tau (P-2).

**Strongest reading.** As plotted, the two maxima differ by about 5 K.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig 5c,d, Fig S2c,d
- **Would settle it:** Establish tau(T) with shown fits or transients at 22-30 K.
- **Summary:** The curves peak below the resistance maximum, but the peak values come from the region of vanishing loops.

### E-06: 4.5 GPa: tau of 0.3 s from the 22-27 K loop window

**Claim (verbatim).** "Hysteretic I–V loops emerge in a well-defined window near 22–27 K, and the frequency dependence of the loop area permits Debye extraction of τ , reaching ∼0.3 s (Fig. S2d)." (SI Note 3, p8)

**Internal evidence.** From 300 dpi crops at zero field: loop area is near zero below 20 K and maximal at 24-26 K (S2c); tau is highest (red, 260-297 ms) at about 14-20 K and lowest (about 40 ms) at 23-28 K (S2d), with about 250 ms only near the 21 K edge.

**Literature.** Not applicable.

**Alternatives.** Fig S2c is at 1.5 Hz; loops too small to see on its colour scale might still have given fits at 14-20 K. No such data are shown, so the value is unestablished rather than disproved. The headline slowing factor and the main-text tau use 5.7 GPa (Results, p5-6; Fig 5d), not this value, so they do not change with it.

**Standard practice.** tau should not be quoted where there is no measurable loop (P-9).

**Strongest reading.** At 4.5 GPa loops appear at 22-30 K; in the middle of that window the plotted tau is tens of ms.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig S2c, Fig S2d, Fig 5b
- **Would settle it:** Show the loop data behind Fig S2d at 18 K, or restate tau in the loop window.
- **Summary:** Fig S2d has its 0.3 s maximum at about 14-20 K, where Fig S2c shows no loop area; at 24-28 K it shows about 40 ms.

### E-07: dynamics slowed by at least two orders of magnitude

**Claim (verbatim).** "slows the relaxation between them by at least two orders of magnitude, to ∼0.3 s" (Abstract; Discussion, p7-9)

**Internal evidence.** Ambient: below 1 ms for the dominant response (another crystal, set-up and contacts) plus a weak few-ms component. High pressure: up to about 0.3 s, a value with the problems in E-02 and E-06. No intermediate tau is extracted (3 GPa: not extracted), so no continuous tuning is measured. Note 3 says it cannot be established that ambient and high-pressure delays are the same process, and p5 that crystals and set-ups differ; the Abstract and Discussion state the factor without these caveats. Fig 5a shows weak loops rising toward low f at 20 K and 3 GPa.

**Literature.** Not applicable.

**Alternatives.** A cell-specific delay (contacts, wiring) that appears with pressure as contact and sample resistance rise.

**Standard practice.** Same sample and set-up across the pressure series (P-4).

**Strongest reading.** Under compression in the cell this sample shows delays of order 0.1 s; the ambient crystal shows none longer than about 1 ms in its dominant response.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: SI Note 3, Fig 5, Fig S2d
- **Would settle it:** One crystal in one cell, followed from below 1 GPa to 6 GPa, with a common observable (A(f) or Z(f)) at each pressure.
- **Summary:** Delays far longer than at ambient appear under pressure, but the factor compares different crystals and processes, and tau does not change between 4.5 and 5.7 GPa.

### E-08: weak few-ms component at ambient pressure

**Claim (verbatim).** "Between 1.5 and 177 Hz it grows by only a factor of ∼9, compared with a factor of 118 in frequency, indicating a characteristic timescale of a few milliseconds carried by a small fraction (∼5–10%) of the response." (SI Note 3, p7)

**Internal evidence.** Solving a w t/(1 + (w t)^2) for -0.12 degrees at 1.5 Hz and nine times that at 177 Hz gives t = 3.1 ms and a = 0.07.

**Literature.** Not applicable.

**Alternatives.** Circuit baseline with a different T dependence; the equal-resistance comparison argues against a pure sample-resistance effect, not against contacts.

**Standard practice.** Two frequencies only.

**Strongest reading.** As written.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A single Debye term with tau of about 3 ms and weight 7% reproduces the two phase values.

## Group E summary

- Verdicts: 1 Supported, 5 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-02
- Registry changes made in this phase: none
