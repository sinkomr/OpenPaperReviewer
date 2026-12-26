# Group C: bit-flip times and scaling

### C-01: cooling brings the minutes-long protection

**Claim (verbatim).** "Autonomous cooling thus brings minutes-long bitflip protection to Kerr-cat qubits" (Abstract)

**Internal evidence.** The long lifetimes are measured (C-03). The link to cooling rests on the T1 dip of Fig. 2d (one flux bias, first excited manifold) and on the operating points being placed on resonances. No lifetime is shown with the cooling absent at the same Δ and n̄, and no lifetime simulation with and without the exchange is given. Fig. 3a shows no lifetime maximum on the readout-resonance line and only a broad plateau around the filter-resonance line (C-02). In favour of the paper, on the filter side TX falls by up to about five decades above the line although n̄ rises (C-02), so detuning and photon number do not control the whole map.

**Literature.** Engineered single-photon dissipation lengthened Kerr-cat lifetimes to 3.6 ms [C-001], so cooling can help. Detuning alone also lengthens them, quasi-exponentially with photon number in a small range [C-005].

**Alternatives.** Large detuning. Every Fig. 4a point sits near Δ = 3L/10 with n̄ ≈ L/5K, so Δ/K ≈ 1.5 n̄ (about 11 to 50). The deep detuned double well may by itself suppress switching. Reviewer's order-of-magnitude estimate (hypothesis, not a simulation): on the ray Δ = 6ε2 the classical barrier is 2Δε2/K = 0.75 Kα⁴ and the level spacing 2Kα², so about 0.375 rungs are added per photon. With a heating ratio p1/p0 ≈ 0.15 (S6), thermal activation alone gives a lifetime factor of about 0.15^-0.375 ≈ 2.0 per photon, near the observed 1.82. The estimate ignores tunnelling from intermediate rungs and anharmonicity, so it does not predict the absolute lifetime; it shows that the slope alone does not identify cooling. The estimate does not reproduce the fall of TX at high drive on the filter side, which could reflect loss of cooling above the resonances or harmful resonances such as the unassigned lines of Fig. S11; the paper does not separate these. No measurement or calculation in the paper excludes the alternative for the Fig. 4a points.

**Standard practice.** A comparison with the cooling removed (P-6, P-7).

**Strongest reading.** Minutes-long lifetimes are reached at strongly detuned operating points where cooling resonances are available; the share due to cooling is not measured.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 2d, 3a, 4a; S7B; S8; C-005
- **Would settle it:** TX at matched Δ and n̄ with the cooling suppressed, or a master-equation TX calculation with and without the readout exchange that reproduces the data.
- **Summary:** Long lifetimes are shown; their attribution to cooling lacks a control.

### C-02: enhancement along the resonances

**Claim (verbatim).** "The bit-flip time is strongly enhanced along the cooling resonances" (p.1–2)

**Internal evidence.** I digitized the Fig. 3a cell colours against its colour bar (accuracy about ±0.2 decade). In columns δb/2π = 59–115 MHz, log10(TX/ms) rises or levels off, within the digitization accuracy, as εsq passes the ω01 = δb marker; there is no local maximum there. Example at 75 MHz (resonance at εsq ≈ 0.30): 2.5 at 0.27, 3.2 at 0.35, 4.2 at 0.45, 4.7 at 0.80. In Fig. 3b the point between the resonances (n̄ = 27.3) lives 30 times longer than the point on the readout resonance (n̄ = 22.4); the Fig. 4a slope alone predicts 1.82^4.9 ≈ 19, the same order. The filter side differs: in columns δb/2π = 31–39 MHz, TX is highest in a broad band around and just above the ω01 = δp markers and falls at higher drive (at 31 MHz, log10(TX/ms) ≈ 4.8 at εsq = 0.45, 2.5 at 0.62, 1.0 at 0.80, against a marker near 0.34), although n̄ rises.

**Alternatives.** The fall on the filter side is compatible with cooling being lost above the resonances, and also with harmful multiphoton resonances at high drive. The rise on the readout side may reflect higher rungs coming into resonance above the ω01 crossing (the paper's band argument) or simply larger n̄; the map does not distinguish these.

**Standard practice.** A cut of TX against detuning at fixed n̄ across a resonance (P-6).

**Strongest reading.** Lifetimes are strongly enhanced in a broad region that contains the resonances, far longer than at zero detuning, but not specifically on them: points between and beyond the lines are as long or longer. The paper says on p.5 that the region extends well beyond the readout resonance and assigns part of it to the filter resonance.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 3a, 3b
- **Would settle it:** fine cuts of TX at constant n̄ through the ω01 = δb and ω01 = δp lines.
- **Summary:** Enhancement covers a broad region; no peak on the readout-resonance line, only a broad plateau on the filter side.

### C-03: 448 s idle bit-flip time

**Claim (verbatim).** "we infer an idle bit-flip time of TX = 448 ± 57 s" (p.5)

**Internal evidence.** 62 flips in 15 h at D > 10 ms give T/2N = 54000/124 = 435 s with a Poisson error of 1/√62 = 13 % (±55 s): agrees with the fit. One run: 13 flips in 11 ks gives 423 s. The definition T/2N matches the ⟨Z⟩ decay constant. The mean dwell time is 2TX ≈ 15 min. Flips are thresholded at ±h/2 with h about 11σ.

**Literature.** Click-record counting follows prior practice [C-004].

**Alternatives.** Readout-induced stabilisation: the interval sweep to 10 s shows no trend at long intervals. Burst artefacts in the readout (S4B) reduce signal without flipping the assignment.

**Standard practice.** Adequate (P-21). One device, one operating point.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 5d; Fig. S5; Methods
- **Summary:** Flip counts reproduce the value within Poisson error.

### C-04: five orders beyond previous Kerr cats

**Check.** 448 s / 3.6 ms = 1.24×10⁵ [C-001]. Other Kerr-cat values read for this review are 1.2 ms and about 1 ms [C-005, C-002]. A web search found no longer value; it was not exhaustive.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-005
- **Summary:** The ratio holds against the best prior value found.

### C-05: exponential scaling with photon number

**Claim (verbatim).** "We observe the predicted exponential scaling of Kerr-cat bit-flip times with photon number" (Abstract)

**Internal evidence.** Fig. 4a follows a straight line on a log scale over about seven decades. My refit of digitized points gives slope 0.601 ± 0.030 per photon (factor 1.82), matching. Readout points alone give 1.77, Purcell points 1.99. Residual scatter is 0.4 decade rms, up to 0.8 decade, far beyond the error bars: points come from different flux biases with different K, T1 and g21. The paper states this.

**Alternatives.** Parameter drift across bias is too small to mimic seven decades. n̄ and Δ/K grow together, so the trend is scaling with cat size along the ray Δ ≈ 6ε2, not with n̄ at fixed Δ; that is a legitimate self-similar scaling.

**Standard practice.** Per-point parameter table and a single-bias sweep (P-19) would strengthen it; optional.

**Strongest reading.** As written, understood along the minimum-photon resonance ray.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 4a; Methods; S7B
- **Summary:** Exponential trend over seven decades reproduces; it holds along a ray where detuning grows with n̄.

### C-06: factor 1.82 ± 0.06

**Check.** Reproduced by refit (1.824; ln-slope error 0.030). The error reflects scatter only, which the Methods say; horizontal errors are not propagated separately.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Refit of digitized data agrees.

### C-07: seven decades without saturation

**Check.** 448/52×10⁻⁶ = 8.6×10⁶ (6.9 decades). The last point uses the click method while others use decay fits; the nearby decay point at n̄ = 33.7 reads about 2×10² s, a factor 2 below, within the figure's scatter.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Arithmetic and figure agree.

### C-08: scaling not previously observed

**Claim (verbatim).** "exponential suppression of bit flips with photon number is a defining prediction for Kerr-cat qubits, it has not previously been observed experimentally." (p.5)

**Internal evidence.** Asserted.

**Literature.** Earlier Kerr-cat lifetimes increased in steps with exponential segments [C-002], and a detuned Kerr cat showed a quasi-exponential staircase with photon number [C-005]. Neither spans many decades.

**Strongest reading.** A sustained exponential over many decades had not been reported.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** C-002; C-005
- **Would settle it:** stating the range over which earlier data were or were not exponential.
- **Summary:** Short exponential-like segments were reported before.

### C-09: lifetimes at the three points

**Check.** Decay traces in Fig. 3b match the values. The first point gave 0.64 ± 0.03 s in another run (Fig. 5b), a 2.5σ difference the paper notes; fit errors understate run-to-run spread. Repetition counts are not stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Values match the traces.

### C-10: millisecond scale near zero detuning

**Check.** The Fig. 3a inset and the low-n̄, small-Δ cells show sub-ms to ms values, consistent with [C-001] and [C-002].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Map colours match the stated scale.

### C-11: multiphoton resonances degrade protection

**Check.** The cited theory explains reported breakdowns by such resonances [C-003].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Source supports the statement.

## Group C summary

- Verdicts: 8 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-03
- Registry changes made in this phase: none
