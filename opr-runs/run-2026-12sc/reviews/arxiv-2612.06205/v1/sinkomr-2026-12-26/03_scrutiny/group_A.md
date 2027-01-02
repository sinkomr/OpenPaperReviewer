# Group A: thermal environment and calibration

### A-01: engineered Markovian bath

**Check.** A 50 Ω Johnson source, amplified and attenuated, feeds the drive line; the analyzer shows noise spanning several GHz against a cavity linewidth of order 1 kHz (T1c = 250 µs, Fig. 7b, Table I), so Eq. (1) is the appropriate description. The same technique is used in [25] [C-007].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** broadband noise far wider than the linewidth justifies the Markovian bath

### A-02: agreement of the nth calibrations

**Claim (verbatim).** "The agreement between these independent methods establishes a consistent calibration between the injected noise power and the equilibrium thermal occupation of the bosonic mode." (p. 4)

**Internal evidence.** Fig. 7d overlays four methods. Above about 35 dB of attenuation (nth of a few or less) they agree. The characteristic-function points, the only ones that need no simulation, fall below the other three at high occupation. Read from Fig. 7d at 900 dpi (±5%): 15 dB, about 210 against 300 (pi-pulse) and 345 (Hahn echo); 16 dB, 120 against 170–190; 18 dB, 90 against 145; 20 dB, 54 against 65–75. The ratio to Hahn echo is 0.6–0.75, far outside the plotted error bars. App. C (p. 20) says the results "generally agree well", names a discrepancy only at small nth, says the characteristic-function fidelity is limited at high nth, and chooses Hahn echo as most robust to drifts. That could explain the highest characteristic-function points, but no number is given, and pi-pulse fits made at 14–18 dB also lie above them. No characteristic-function point exists below 15 dB of attenuation. At 0 dB, Hahn echo (used for all results) is about 1400, Ramsey and pi-pulse about 1200.

**Literature.** The characteristic-function method follows [23] [C-001].

**Alternatives.** The offset could come from the characteristic-function side (the beta amplitude calibration enters its Gaussian width as beta squared, so a 25% error in beta would explain it) or from the simulation-based side. The paper does not test either.

**Standard practice.** An independent check should agree within its uncertainty where it overlaps, or the difference should enter the error budget (P-24, P-4).

**Strongest reading.** The calibrations agree at low and moderate occupation; at nth of 100–350 they differ by up to about 40%.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Fig. 7d, App. C p. 20
- **Would settle it:** characteristic-function data with a stated beta calibration and uncertainty at 14–20 dB, compared numerically with the other three methods.
- **Summary:** the simulation-free check reads 25–40% lower than the calibration used at nth of 100–350

### A-03: nth up to 1400 ± 100 and more than 300 K

**Claim (verbatim).** "We demonstrate the robustness of our protocol by tuning up to nth = 1400 ± 100, corresponding to a noise temperature exceeding 300 K at the resonance frequency of the cavity of approximately 6 GHz." (p. 2)

**Internal evidence.** The conversion is right: hf/k = 0.291 K at 6.072 GHz, so nth = 1400 is about 408 K, and 300 K needs nth of about 1030. The value 1400 is the Hahn-echo calibration at 0 dB. It is an extrapolation: Hahn echo is fitted at 28–36 dB (nth of order 10) and carried to 0 dB with the measured noise-power map. The pi-pulse method, anchored closer at 14–18 dB, gives about 1200, as does Ramsey (Fig. 7d). The quoted ±100 does not cover that spread well. The simulation-free check does not reach this range and reads 0.6–0.75 of the Hahn value where they overlap (A-02). Fig. 11b shows a clear fringe at the highest setting.

**Literature.** No outside source bears on the value.

**Alternatives.** Heating or compression in the drive chain at high power is partly covered by measuring noise power at the fridge input. If the offset seen at 15–18 dB held at 0 dB, the occupation would be about 850–1050, at or below the 300 K threshold. Nothing shows whether it does.

**Standard practice.** A headline occupation normally carries an uncertainty that includes the method-to-method spread (P-3, P-24).

**Strongest reading.** Noise was raised to an occupation of about 1200–1400 as inferred by the simulation-based calibrations, with no independent confirmation above about 350.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** A-02
- **Basis:** paper: Fig. 7d, App. C
- **Would settle it:** an independent occupation measurement at 0–10 dB, or resolution of the 15–18 dB offset.
- **Summary:** 1400 rests on one extrapolated calibration family and the quoted uncertainty omits method spread

### A-04: transmon stays coherent above 1000 photons

**Check.** Fig. 11b shows a fringe of amplitude about 0.055 at nth of about 1400 with 2^9 = 512 shots per point (shot noise about 0.022), so coherence survives, though much reduced from about 0.45 at nth near 0. The stated occupation carries the caveat of A-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** fringes are well above shot noise at the highest noise setting

### A-05: ideal protocol keeps sensitivity at any nth

**Check.** Eq. (G19) follows from a Gaussian average over the P function: state-dependent terms are suppressed by exp[-(nth+1/2)|bj-bk|^2], and the rest do not depend on nth. For the cat protocol the sensitivity is exactly independent. For trained circuits the statement is that a non-zero remainder survives, shown numerically (Fig. 3c dashed line). Ideal conditional displacements are assumed, as stated.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** analytic result checked

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-03
- Registry changes made in this phase: none
