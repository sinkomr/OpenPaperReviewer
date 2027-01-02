# Group B: optical probe and density calibration

### B-01: sign, rise and decay of the signal

**Check.** Fig. 3a shows the sign-reversed signal rising, peaking near 1–2 ps and decaying at all six probe energies; the caption states the reversal.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in Fig. 3a.

### B-02: largest signal at 1.228 eV

**Check.** Fig. 3b has its maximum (2.54×10^-3) at 1.228 eV among the six energies sampled.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 3b.

### B-03: exciton binding energy range

**Claim (verbatim).** "Previously reported exciton binding energies in bulk-like γ-InSe range from approximately 10 to 20 meV, below the thermal energy of 26 meV at room temperature" (Sec. III, p.6)

**Internal evidence.** Citation only.

**Literature.** The abstracts of [6] [C-006] and [14] [C-004] give no binding energy; their full texts were not opened. [3] states that bulk binding energies lie below the thermal energy [C-001], which supports the second half but not the range.

**Alternatives.** Not applicable.

**Standard practice.** Adequate as cited if the sources say so.

**Strongest reading.** Binding below kT in bulk is supported; the 10–20 meV range was not checked.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-001
- **Would settle it:** The full texts of [6] and [14].
- **Summary:** The cited full texts could not be read for the range.

### B-04: mostly free carriers

**Check.** A binding energy below kT in bulk makes a mainly free population the ordinary expectation, and [3] takes the same view [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001
- **Summary:** Ordinary expectation, shared by the cited PL study.

### B-05: injected density

**Claim (verbatim).** "the injected density at the front surface of the γ-InSe flake was estimated to be 8.9×1016 cm−3 for an incident pump fluence of 1 µJ cm−2" (Sec. III, p.7)

**Internal evidence.** Recomputed: 1 µJ cm^-2 / (3.024 eV × 1.602×10^-19 J/eV) = 2.06×10^12 photons cm^-2; × 0.28 = 5.78×10^11 cm^-2; / 87×10^-7 cm = 6.64×10^16 cm^-3 (average, agrees). Front/back = 8.9/4.8 = 1.85, so the profile used has α = ln 1.85 / 87 nm = 7.1×10^4 cm^-1, which matches −ln[T0/(1−R0)]/d = 7.2×10^4 cm^-1.

**Literature.** None cited for α.

**Alternatives.** The single-pass estimate ignores thin-film interference in hBN/InSe/quartz. Whether 1 µJ cm^-2 is a peak or mean fluence, what "spot size approximately 6 µm" measures, and how the equal-sized probe weights the pump profile are not stated; for Gaussian spots of equal size the probe-weighted fluence is half the pump's on-axis value.

**Standard practice.** State fluence and spot definitions and an uncertainty (P-2, P-3).

**Strongest reading.** The arithmetic is right for the stated assumptions; the absolute scale may be off by a factor of order two, and γ scales inversely with it.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. III, p.7
- **Would settle it:** Fluence and spot definitions, measured beam profiles, and a transfer-matrix absorption estimate.
- **Summary:** Arithmetic reproduces; the absolute scale has unstated assumptions and no uncertainty.

### B-06: linear absorption

**Check.** At the highest density, 4.9×10^17 cm^-3 average, no saturation of 3 eV absorption is expected; this is the ordinary assumption, though not tested.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Ordinary assumption at these fluences.

### B-07: saturating peak signal

**Check.** Fig. 4b shows clear sublinearity of peak signal against injected density. Part of it could come from carriers lost before the peak (see B-09); the observation itself stands.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown in Fig. 4b.

### B-08: saturation fit

**Check.** With the quoted parameters the formula gives 0.51, 2.42 and 4.97 (10^-3) at N = 0.15, 1.02 and 4.87×10^17, against plotted points near 0.48, 2.40 and 4.96. No parameter uncertainties are given.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** The quoted curve reproduces the plotted points.

### B-09: calibration enables quantitative dynamics

**Claim (verbatim).** "we established an empirical relation between the optical response and carrier density, allowing quantitative analysis of the recombination dynamics" (Abstract; Sec. III, p.8)

**Internal evidence.** Fig. 4b relates peak signal to injected density. Fig. 4c applies it at every delay. Two assumptions are needed and neither is tested. (i) No carriers are lost before the peak (about 1–2.4 ps). The paper's own γ and τ give, after 1 ps, N/N0 = e^(−1/7)/[1+γτN0(1−e^(−1/7))] = 0.50 for N0 = 2.03×10^17 and 0.32 for 4.87×10^17, so the calibration assumes away a loss of 50–70% that the analysis then reports. (These fractions use the paper's own γ and τ, which C-03 and D-02 question; they show an internal inconsistency, not the true loss.) (ii) Signal at a given N is the same at 1 ps and at 10 ps, although carriers cool and the band gap shifts in that time.

**Literature.** InSe transient signals before about 6 ps are shaped by hot carriers [C-002], and photocarriers shrink the gap [C-004]. That this shrinkage changes between 1 and 10 ps as carriers cool and recombine is an inference of this review, not a statement of either source.

**Alternatives.** Part of the "saturation" may be loss before the peak; nothing excludes it.

**Standard practice.** Calibrate at a delay where loss is small or model it, and check the inversion at late delays (P-14).

**Strongest reading.** The relation rescales the signal monotonically into an injected-density-equivalent unit. It does not show that the converted traces are the true N(t).

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. III, pp.7–8, Fig. 4; C-002; C-004
- **Would settle it:** A time-resolved calibration: signal against injected density at several fixed delays after thermalization, with loss before each delay modelled.
- **Summary:** The calibration assumes no loss before the peak, contrary to the fitted rates, and is untested at later delays.

## Group B summary

- Verdicts: 6 Supported, 2 Partially Supported, 0 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: B-05, B-09
- Registry changes made in this phase: none
