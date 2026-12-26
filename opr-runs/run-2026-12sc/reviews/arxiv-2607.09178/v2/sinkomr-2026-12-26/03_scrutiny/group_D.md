# Group D: Frequency-noise spectra

### D-01: white level rises, roll-off falls

**Claim (verbatim).** "As xr increases, the resonator responsivity and time constant both increase, raising the white level of the measured spectrum and reducing the roll-off frequency, respectively." (Fig. 8 caption)

**Internal evidence.** Visible directly in Fig. 8: plateaus of about 5e-17, 1e-15 and 1e-14 /Hz and knees near 2 kHz, 300 Hz and 100 Hz. It also agrees with the paper's model, which the paper does not show: with Qr x = -0.4 and the labelled Qr xr, the loop gain gives static gains 1.6, 8.2 and near-divergent. The predicted amplitude ratio of the middle to the first trace is 5.0; the fitted plateaus give √(1.2e-15/4.5e-17) = 5.2. The third state is so close to the fold that the prediction is not constraining (gain 58 to unstable for Qr x between -0.38 and -0.42).

**Literature.** Matches the expected gain-bandwidth behaviour [C-001, C-005].

**Alternatives.** Heating changing the quasiparticle lifetime [C-003, C-007] could move the knee; the match to the reactive-gain ratio argues against it being the main cause.

**Standard practice.** Overlay of the model; repeat on more detectors (P-12).

**Strongest reading.** As written, for one detector.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; Eqs. 14-15
- **Summary:** Visible in the data and consistent with the model.

### D-02: single-pole fits and time constants

**Claim (verbatim).** "The spectra in Fig. 8 are fitted with a single-pole Lorentzian to extract the dominant time constant, which dictates the roll-off frequency." (Sec. III)

**Internal evidence.** The fits for the first two states follow the data above about 100 Hz (with a floor and 1/f excess not described). For Qr xr = -0.51 the fit does not: its plateau (≈ 2e-14 /Hz) is above most of the data between about 15 and 40 Hz (≈ 1.3e-14) and it falls below the data between about 100 and 500 Hz by up to about 2. The label τr ≃ 2 ms for that trace is therefore uncertain by something like a factor of 1.5 to 2 (read from the plot). No fit range, floor term or uncertainty is given.

**Literature.** Single-pole fitting is a usual first step.

**Alternatives.** Two poles (quasiparticle and driven resonator), 1/f or TLS noise amplified by the same gain.

**Standard practice.** State model, range, floor and uncertainties (P-3, P-10).

**Strongest reading.** The knee moves by roughly an order of magnitude or more; the three labelled values are indicative.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** A two-pole plus floor fit with stated range and uncertainties.
- **Summary:** The high-power trace is not well described by the single pole, and no uncertainties are given.

### D-03: low-power time constant is the quasiparticle lifetime

**Claim (verbatim).** "Under linear conditions, the rate of decay of perturbation modes in the system is fast, and so the time constant is dominated by the average lifetime of the quasiparticles." (Sec. III)

**Internal evidence.** Needs τr,0 = 2Qr/ω0 much shorter than the 0.08 ms of the lowest trace, but neither Qr nor ω0 is given (P-24). The spectra raise a question. From Eq. 21 at Qr x = -0.4, τr/τr,0 is 1.0 and 9.5 for the first two states, and about 40 for the third if its gain is taken as the plateau value of 34. The labelled 0.5 and 2 ms then give τr,0 ≈ 50 µs, not much shorter than the 0.08 ms of the lowest trace. This is a rough estimate with fitted values that carry no uncertainty. τr,0 = 50 µs would need Qr ≈ 1.6e5 at 1 GHz; at Qr = 3e4 and 1 GHz, τr,0 ≈ 10 µs and the 2 ms would need a gain of about 200, which the plateaus do not show. The paper's numbers decide which only if Qr and f0 are given. The first state, at Qr xr = -0.20, is also not a linear-regime state (model gain 1.6).

**Literature.** Readout-power effects on the quasiparticle lifetime are documented [C-007].

**Alternatives.** Low-state roll-off set by the resonator ring time; or a lifetime that depends on readout power.

**Standard practice.** Quote Qr, f0 and an independent lifetime measurement.

**Strongest reading.** Possible; the data needed to judge it are absent.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III; Fig. 8; no Qr or f0 stated
- **Would settle it:** f0 and Qr of the Fig. 8 resonator and its ring-down or pulse decay time at low power.
- **Summary:** Resonator parameters needed to compare the two time scales are not given.

### D-04: readout current adds no quasiparticle noise

**Claim (verbatim).** "Our assertion that the increased readout current is not increasing the quasiparticle noise itself is supported by the ratio of an extrinsic signal (small peak at 37 Hz from a cryogenic LED) to the noise level." (Sec. III)

**Internal evidence.** Peak-to-floor ratios read from Fig. 8 are about 4.4, 3.3 and 4.6 (each ± 30 % or so), with no trend, while both grow by a factor of order 200. Added noise comparable to the existing noise would lower the ratio with power.

**Literature.** Readout power can create quasiparticles [C-007, C-003].

**Alternatives.** Heating that raised noise and LED response equally; unlikely to track so closely across a 200-fold change.

**Standard practice.** Tabulate peak and floor with uncertainties.

**Strongest reading.** Within a few tens of percent, the higher drive adds no noise relative to an external signal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Summary:** Signal-to-floor ratio shows no trend with drive within reading error.

### D-05: the noise is the intrinsic quasiparticle spectrum

**Claim (verbatim).** "we observe that the increase in responsivity applies equally to the intrinsic quasiparticle noise spectrum as to an extrinsic signal." (Fig. 8 caption)

**Internal evidence.** Floor and LED line scale together (D-04). That the floor is intrinsic quasiparticle noise is not shown: no dark spectrum, temperature or load dependence, or separation from TLS and photon noise. The LED is driven while the spectra are taken. A low-frequency rise is present in all three traces.

**Literature.** TLS noise is a resonance-frequency fluctuation and would be amplified by the same feedback [C-002, C-001].

**Alternatives.** Photon noise from the LED; TLS noise; quasiparticles made by stray light or readout power.

**Standard practice.** Separate noise contributions (P-25).

**Strongest reading.** The gain applies equally to the detector's own frequency noise, whatever its source, and to the LED signal.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8; C-002
- **Would settle it:** Spectra with the LED off and against bath temperature or LED level.
- **Summary:** The equal scaling is shown; the quasiparticle origin of the floor is not.

### D-06: higher tone power suppresses system noise

**Check.** Additive noise in frequency units falls as 1/Pg at fixed detuning. At the high-frequency end of Fig. 8 the low-drive floor is about 2.4 times the others, and the model's generator-power ratio between those states is about 2.3 to 2.5.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 8; Eq. 12
- **Summary:** Standard, and visible in the high-frequency floor.

### D-07: deviation from one pole reflects τr ≥ τqp

**Claim (verbatim).** "In the high power measurement, the spectrum visibly deviates from the single-pole approximation, consistent with τr becoming comparable to and larger than τqp." (Sec. III)

**Internal evidence.** The deviation is visible (D-02). Its cause is not tested: no two-pole fit with τqp fixed from the low state. Two well separated poles steepen the roll-off above the higher knee; the excess near 100-500 Hz over the fit is partly a matter of where the fit put its knee.

**Literature.** None cited.

**Alternatives.** 1/f or TLS noise; operating-point drift near the fold, where gain is very sensitive; nonlinearity of the response at large fluctuation amplitude.

**Standard practice.** Fit the proposed two-pole form (P-10).

**Strongest reading.** The deviation is compatible with a second pole, among other explanations.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 8
- **Would settle it:** Two-pole fit of all three traces with one common τqp.
- **Summary:** The deviation is real; the attribution is untested.

## Group D summary

- Verdicts: 3 Supported, 3 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03, D-06
- Registry changes made in this phase: none
