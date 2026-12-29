# Group B scrutiny

### B-01: Dip pair

**Claim (verbatim).** "A pronounced zero-bias peak is flanked by symmetric negative-differential-conductance dips" (p. 3, introduction and junction)

**Internal evidence.** Fig.1c has a central maximum and two sub-baseline lobes growing together. Fig.2e shows similar local spectra.

**Literature.** [C-013, C-019] resolve finite-bias current peaks. [C-017] is a publisher synopsis, [C-020] concerns another chalcogenide and [C-021] cleaved FeSe.

**Alternatives.** Subtraction could move a baseline. Both polarities show localized minima.

**Standard practice.** P-18 and P-24 distinguish appearance and cause.

**Strongest reading.** A zero-bias peak with flanking negative dips is visible.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 3, Fig.1c; C-013; C-019; C-017; C-020; C-021
- **Summary:** A zero-bias peak with flanking negative dips is visible.

### B-02: Dip position

**Claim (verbatim).** "negative-differential-conductance dips at ~ ±0.4 meV" (p. 3, introduction and junction)

**Internal evidence.** The highest trace in Fig.1c bottoms near |V|≈0.30 ±0.05 mV from the 1 mV ticks. The 0.4 meV in Fig.2c is a sampling energy. At 0.4 mV the conductance still looks negative. Fig.2e gives inner minima around 0.35 ±0.06 mV on a different setting, consistent with p.3.

**Literature.** [C-013] gives an environment-dependent scale.

**Alternatives.** Different transparencies can move the minimum. A common sampling bias can work regardless.

**Standard practice.** P-3 and P-18 call for fitted minima by trace.

**Strongest reading.** Dips occur on a few-tenths meV scale. The deepest visible dips appear closer to 0.3 meV.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 3, Fig.1c and Fig.2 caption; C-013
- **Would settle it:** Report the fitted minima and confidence limits for each junction setting.
- **Summary:** Dips occur on a few-tenths meV scale. The deepest visible dips appear closer to 0.3 meV.

### B-03: Current extrema

**Claim (verbatim).** "featuring a pair of current extrema associated with the Josephson response" (p. 3, introduction and junction)

**Internal evidence.** A continuous signed derivative crossing zero on each side would require extrema. The plotted dips imply such crossings, but the independently described curves are absent.

**Literature.** [C-013] shows direct current traces in Pb.

**Alternatives.** Reconstructing from lock-in outputs does not check offsets or the pair assignment.

**Standard practice.** P-1 and P-24 require the auxiliary trace for this independent check.

**Strongest reading.** The extrema are expected. Their reported direct observation cannot be checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 3, Supplementary Fig.3; C-013
- **Would settle it:** Supply Supplementary Fig.3.
- **Summary:** The extrema are expected. Their reported direct observation cannot be checked.

### B-04: Finite-bias scale

**Claim (verbatim).** "appear near 𝑒𝑉 = ±𝛥𝑡𝑖𝑝" (p. 4, junction and imaging)

**Internal evidence.** Fig.1c symmetric maxima near ±1.55 ±0.05 mV are within roughly 11% of the approximate p.3 tip energy.

**Literature.** [C-042] discusses unequal gaps including difference structures. Its energies depend on the process.

**Alternatives.** A threshold may be shifted. Nearness is independent of the exact assignment.

**Standard practice.** P-5 limits precision.

**Strongest reading.** The peaks lie near the reported probe scale.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig.1c; C-042
- **Summary:** The peaks lie near the reported probe scale.

### B-05: Quadratic trends

**Claim (verbatim).** "Further quantitative analysis reveals that both 𝑔0 and 𝑔A scale linearly with 1/𝑅𝑁2 (Fig. 1d)." (p. 4, junction and imaging)

**Internal evidence.** Fig.1d reaches 7.33²=53.73 µS². Endpoint slopes ~0.018 and 0.027 µS⁻¹ imply ~128 and 192 nS at 2.67 µS. Fig.2b,d map ceilings 98 and 212.4 nS concern other positions. Fig.1c highest peaks ~0.98 and 1.55 ±0.04 µS agree approximately with d, where the last blue point falls slightly below its line. Points are visibly distinct.

**Literature.** [C-013, C-044] motivate quadratic tests.

**Alternatives.** An additional linear term could hide in the scatter. Exact exponents are a stronger question.

**Standard practice.** P-4, P-10, P-23 call for residuals before interpreting small deviations.

**Strongest reading.** Both series are approximately linear against squared setpoint conductance over the plotted range.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 4, Fig.1d; C-013; C-044
- **Summary:** Both series are approximately linear against squared setpoint conductance over the plotted range.

### B-06: Phase diffusion consistency

**Claim (verbatim).** "consistent with phase-diffusive Josephson tunnelling" (p. 4, junction and imaging)

**Internal evidence.** For I=AV/(V²+Vp²), g0=A/Vp² and g reaches −g0/8 at √3 Vp. Fig.1c gives ~−0.23 ±0.04 µS against ~0.98 ±0.04 µS, deeper than −0.12 µS for that simple limit. This tests quantitative purity. Both signs and scaling are plausible. The figure legend claims consistency. Its proxy use on p.4 requires a separate spatial check (D-04).

**Literature.** [C-013] Eq.2 requires a fixed noise environment. [C-043] §2 models circuit fluctuations, [C-019] includes circuit modes.

**Alternatives.** Finite modulation, quantum environment and background could reshape dips. No fit separates these.

**Standard practice.** P-24 requires a joint fit for quantitative inversion. Consistency of the power alone survives.

**Strongest reading.** Quadratic scaling is consistent with phase diffusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig.1c,d; C-013; C-043; C-019
- **Summary:** Quadratic scaling is consistent with phase diffusion.

### B-07: Andreev compatibility

**Claim (verbatim).** "the lowestorder Andreev process" (p. 4, junction and imaging)

**Internal evidence.** Two amplitudes for electron transfer give probability of order transmission squared for a two-step process. Fig.1c finite peaks have this trend. For gaps of 1.4 and 10 meV the simple difference is 8.6 meV, far outside the scan.

**Literature.** [C-044] Eq.29 and following give transmission powers. [C-042] discusses asymmetric spectra.

**Alternatives.** Multiple reflections and energy filtering complicate a unique attribution. The wording here tests compatibility.

**Standard practice.** P-25 requires a peak model for uniqueness only.

**Strongest reading.** The leading Andreev channel is compatible with the observed scaling and probe-scale onset.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 4, Fig.1c,d; C-044; C-042
- **Summary:** The leading Andreev channel is compatible with the observed scaling and probe-scale onset.

### B-08: Pair tunnelling with atomic resolution

**Claim (verbatim).** "The resulting Nb-tip–FeSe junction enables Cooper-pair tunnelling while retaining the atomic spatial resolution of STM." (p. 3, introduction and junction)

**Internal evidence.** Fig.1 shows the spectral triplet and Fig.2a–e links it to resolved bonds. For a singlet tip, even local projection permits pair transfer off mirrors. R≈375 kΩ at the map setpoint gives GN/(2e²/h)≈0.034. A tunnel estimate IcRN of order Δtip/e gives ~4 nA before cancellations. A 60 nS feature over 0.2 mV carries order 12 pA, well inside that scale after fluctuations. Compare kBT≈2.6 µeV with e×0.3 mV≈300 µeV. The base temperature alone cannot set the width.

**Literature.** [C-011] tests atomic superconducting tips and [C-012] proposes order mapping. [C-013, C-019] document noisy pair currents. [C-021] discusses multiple channels in FeSe.

**Alternatives.** An isolated resonance need not give symmetric negative flanks and this distance scaling. Finite-bias pair transfer is distinct spectrally. Residual backgrounds remain possible.

**Standard practice.** P-13, P-24, P-26 support pair sensitivity. A reference switching test would improve calibration.

**Strongest reading.** The junction resolves atomic variation while detecting credible Josephson pair transport.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3, Figs.1–2; C-011; C-012; C-013; C-019; C-021
- **Summary:** The junction resolves atomic variation while detecting credible Josephson pair transport.

## Group B summary

- Verdicts: 6 Supported, 1 Partially Supported, 1 Cannot Evaluate
- Claims that other groups depend on: B-06, B-08
- Registry changes made in this phase: none
