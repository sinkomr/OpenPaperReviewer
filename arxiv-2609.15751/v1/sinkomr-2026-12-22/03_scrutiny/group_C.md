# Group C

### C-01: Node moves earlier with J

**Claim (verbatim).** "as J increases, the first node shifts to smaller τ" (p. 2, Fig. 2a)

**Internal evidence.** Fig. 2a arrows at about 5.85, 5.0, 4.2, 3.85, 3.4, 2.9 µs for 187 to 425 kHz; Fig. 2b is monotonic over 0.187 to 0.79 MHz.

**Literature.** Expected from a ZZ coupling.

**Alternatives.** Frequency shifts that grow with barrier pulse amplitude would need to track J closely.

**Standard practice.** Scatter in Fig. 2b is small; no error bars (P-3).

**Strongest reading.** The node moves to shorter τ monotonically with J.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 2a, 2b
- **Summary:** Clear monotonic trend.

### C-02: Beat frequency proportional to J

**Claim (verbatim).** "when exchange is much less than the Rabi frequencies, a beating pattern emerges in the Rabi oscillations, with a beat frequency proportional to exchange" (p. 1, introduction; Fig. 2b)

**Internal evidence.** Fig. 2b: for J/h from 0.187 to 0.325 MHz the points give 1/τnode = 0.89 to 0.92 times J/h.

**Literature.** Eq. (2) predicts a node at exactly h/J.

**Alternatives.** A roughly constant excess of τnode over h/J (C-06) also gives near-proportionality at small J.

**Standard practice.** Error bars are absent (P-18).

**Strongest reading.** At weak coupling 1/τnode rises in approximate proportion to J.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Summary:** Approximately proportional at weak coupling; the coefficient is treated in C-03.

### C-03: Node rate closely equal to J/h

**Claim (verbatim).** "when J/h ≪ ΩQ1 ≈ ΩQ2, τnode^−1 is closely approximated by J/h" (p. 2, Fig. 2b)

**Internal evidence.** The plotted points lie 7 to 11% below the dashed line throughout J/h = 0.187 to 0.325 MHz, the weakest exchange-pulsed coupling measured. No point reaches the line.

**Literature.** Eq. (2) gives 1/τnode = J/h.

**Alternatives.** Calibration error in J; an offset in the effective τ; bias of the Eq. (1) fit (C-04).

**Standard practice.** A fitted slope with uncertainty would show whether 0.9 differs from 1 (P-3, P-4).

**Strongest reading.** 1/τnode is about 0.9 J/h at J/h between 0.19 and 0.33 MHz.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2b
- **Would settle it:** Fit slope and intercept with uncertainties on τnode and J.
- **Summary:** A systematic shortfall of about 10% is present.

### C-04: Sinusoid with a cosine envelope

**Claim (verbatim).** "We analyze the data by fitting P2↑ (τ ) to a damped sinusoidal oscillation modulated by a low-frequency sinusoidal envelope" (p. 2, Eq. (1))

**Internal evidence.** Eq. (1) forces two beat components of equal weight, so the envelope goes to zero. Refitting Eq. (1) to the plotted data reproduces the authors' τnode at five of the six J values, with rms residuals of 0.026 to 0.036 in P2; two frequencies with independent amplitude and phase give 0.021 to 0.025. At 187 kHz the authors' curve has rms 0.057 and a single damped sinusoid does better (0.033), so that node is weakly constrained. The envelope minimum of the two-tone fits lies within 0.3 µs (5%) of τnode at all six J.

**Literature.** Not applicable.

**Alternatives.** The extra parameters may absorb pulse or readout imperfections; the freer fit has more parameters.

**Standard practice.** Residuals and parameter uncertainties would normally be shown (P-8, P-9, P-19).

**Strongest reading.** Eq. (1) locates the envelope minimum to about 5% but assumes a full node that the traces, most clearly at 187 kHz, do not show.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Fit with unequal weights and free relative phase, or with Eq. (2) plus detunings, and report residuals.
- **Summary:** The fit assumes a full node; node positions change little with a freer fit.

### C-05: Departure from linearity when J exceeds Ω

**Claim (verbatim).** "when J/h ≳ ΩQ1 ≈ ΩQ2, τnode^−1 deviates from the linear dependence" (p. 2, Fig. 2b)

**Internal evidence.** Ω = 1.1 MHz (Fig. 2a caption). The largest J/h in Fig. 2b is 0.79 MHz (J/hΩ = 0.72), so no point reaches J/h = Ω. The departure from the line grows from 7 to 11% at the lowest J to 14% at 0.425 MHz, 22% at 0.61 MHz and 31% at 0.79 MHz.

**Literature.** Not applicable.

**Alternatives.** Not applicable.

**Standard practice.** The stated regime should be one the data cover (P-13).

**Strongest reading.** The shortfall of 1/τnode from J/h grows as J approaches Ω, above J/h of about 0.4 MHz. The authors can read "≳" as "approaching"; the trend in Fig. 2b supports that reading, not one with J above Ω.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Fig. 2a caption
- **Would settle it:** State the onset as J approaching Ω, or extend J beyond 1.1 MHz.
- **Summary:** The departure grows as J approaches Ω; no point reaches J/h = Ω.

### C-06: More complex dynamics at stronger coupling

**Claim (verbatim).** "suggesting that more complex dynamics emerge at increased coupling" (p. 2)

**Internal evidence.** For exactly equal Rabi frequencies, exactly resonant drives and square pulses starting together, Eq. (2) puts the envelope minimum at h/J: fitting Eq. (1) to simulations returns 1/τnode = J/h to within 0.1% up to J/h = Ω. Those assumptions matter. A common drive offset of 0.15 to 0.23 MHz in Eq. (2) gives 1/τnode of about 0.91 J/h up to 0.79 MHz, and a 0.1 MHz Rabi mismatch moves it by up to about 17%. The measured τnode − h/J is 0.33 to 0.61 µs (mean 0.44 µs). A common delay of all pulses would not explain this, because the fitted Rabi phases are near zero.

**Literature.** Not applicable.

**Alternatives.** Drive detuning, unequal Rabi frequencies, exchange-pulse timing relative to the microwave pulse, error in the J calibration. None is tested; no new dynamics need be assumed, and none is excluded.

**Standard practice.** The model should be compared with the points it is invoked to explain (P-21).

**Strongest reading.** The departure is measured and the text only suggests a cause, which stays open.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 2b; paper: Eq. (2)
- **Would settle it:** Overlay Eq. (2), with measured drive frequencies, Rabi frequencies and pulse shapes, on Fig. 2b.
- **Summary:** The cause of the departure is suggested, not demonstrated.

## Group C summary

- Verdicts: 2 Supported, 3 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-01, C-04
- Registry changes made in this phase: none
