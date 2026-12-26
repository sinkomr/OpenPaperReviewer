# Group D: Lifetimes, coupling and linewidth

### D-01: Lifetimes above one second

**Claim (verbatim).** "Pump–probe measurements at varying detunings from these objects reveal intrinsic lifetimes exceeding one second." (abstract)

**Internal evidence.** Fig. 4c has measured lifetimes above 1 s for two objects: 2.4 and 2.1 s at 3.819 GHz (−1.4 and +1.7 MHz), and 3.3 s at 3.044 GHz (+10.4 MHz), with 1.2–1.35 s at two smaller detunings (read from the panel, about ±10 %). Because the measured rate is the intrinsic rate plus a non-negative Purcell rate, each such point is a lower bound on the intrinsic lifetime, independent of Eq. (1). A refit of the digitised points by this review (1/T = Γ⁰ + C/(Γ² + (2π(δ − δ0))²), log residuals) gives T⁰ ≈ 3.6 s (statistical range 3.0–4.6 s) for 3.044 GHz and no resolvable Γ⁰ for 3.819 GHz. Limits: no decay curve is shown for any lifetime above 0.4 s (Fig. 4b is the 0.3 s object); the green points have no visible error bars; delays used, repetition period and background removal are not stated.

**Literature.** Ref. [25] reported TLSs with intrinsic relaxation of at least 50 ms [C-002], and donor spins with seconds or longer are known [C-008], so seconds are not physically excluded.

**Alternatives.** Baseline drift or unsubtracted background could distort long decays; drive or leakage repopulation during a long Stark-tone delay could mimic slow decay. A no-pump run at the same delays would exclude both (P-3). The smooth growth of lifetime with detuning, following a Purcell form over three decades, argues against a detuning-independent artefact.

**Standard practice.** P-5, P-6: raw decays for the headline points.

**Strongest reading.** As written, for two objects, on the plotted fit results.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Several plotted lifetimes above 1 s on two objects follow a Purcell trend; raw decays are not shown.

### D-02: Purcell fits with fixed T2

**Claim (verbatim).** "The solid lines show the fitted Purcell decay in which the width Γ of the Purcell formula is taken to be the qubit T2 fixed at 15, 50, and 7 µs." (Fig. 4 caption)

**Internal evidence.** The curves describe the points to about 0.15–0.2 decades. Refitting the digitised data gives g ≈ 10, 5.5 and 5.2 kHz (legend 8, 6, 5) and T⁰ ≈ 0.4 s for the 3.948 GHz object (legend 0.3 s). Away from resonance only g²Γ is determined, so g ∝ √T2. Table I gives T2 = 20 µs for the 3.044 GHz cooldown, not 7 µs; with 20 µs, g would be about 5 × √(20/7) ≈ 8.5 kHz. No uncertainty is given for g or T_TLS.

**Literature.** The 1/(1 + 4δ²/κ²) Purcell form is as in Ref. [35] [C-005].

**Alternatives.** A linewidth other than the qubit Γ2 (D-05).

**Standard practice.** P-2, P-14.

**Strongest reading.** The fits describe the detuning dependence; g is known to perhaps a factor of 2, and T_TLS for the longest object rests mainly on one far-detuned point plus the trend.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4c; Table I
- **Would settle it:** fits with Γ from a measured linewidth, with uncertainties, and the reason for T2 = 7 µs.
- **Summary:** Curve shapes fit, but one fixed T2 disagrees with Table I and no uncertainties are given.

### D-03: Kilohertz coupling

**Claim (verbatim).** "Their weak coupling to the qubit, in the kilohertz range" (abstract)

**Internal evidence.** Purcell fits give 5–8 kHz. An independent check for the 3.948 GHz object: the area under the exchange rate against detuning is 2πg² whatever the lineshape's width. The p. 11 T1 dip has peak excess rate 1/33 µs − 1/62 µs ≈ 1.4e4 s⁻¹ and FWHM ≈ 0.10 MHz; with a Lorentzian, g² = (π/2) × 1.4e4 × (2π × 1.0e5)/(2π) = 2.2e9 s⁻², so g/2π ≈ 7.5 kHz (about ±25 % from reading errors and lineshape).

**Literature.** None needed.

**Alternatives.** A different assumed Γ changes g by its square root; a factor of 5 in Γ still leaves kHz.

**Strongest reading.** As written.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** kHz coupling follows from the fits and an independent area estimate.

### D-04: Linewidth of about 100 kHz

**Check.** Fig. 4a and the p. 11 dip both have full widths near 0.1 MHz. Whether pump saturation or Stark-amplitude drift (Supp. II) contributes cannot be told, since N and t_pump for Fig. 4a are not stated; the width is an upper bound on the intrinsic one.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The measured feature is about 0.1 MHz wide.

### D-05: Linewidth close to qubit decoherence

**Claim (verbatim).** "The dashed lines show the Lorentzian fit with width around .1 MHz, close to the qubit decoherence rate of (15 µs)−1 ." (Fig. 4 caption)

**Internal evidence.** A Purcell line set by decoherence rate Γ has half width Γ/(2π) and full width Γ/π in frequency. For Γ = 1/(15 µs) = 6.7e4 s⁻¹ the full width is 21 kHz (16–32 kHz for T2 = 10–20 µs, Table I). The measured width is about 100 kHz, 3–6 times larger. Comparing 0.1 MHz with 1/(15 µs) = 0.067 µs⁻¹ directly omits the factor between a rate in s⁻¹ and a full width in Hz. The same discrepancy shows in the peak rate: g = 8 kHz with Γ = 1/(15 µs) predicts an on-resonance exchange time Γ/(2g²) = 13 µs, but the Fig. 3 fit uses 70 µs and the p. 11 dip implies about 70 µs.

**Literature.** Purcell lineshape as in Ref. [35] [C-005].

**Possible reply from the paper.** Read with δ in MHz against Γ = 1/(15 µs) = 0.067 µs⁻¹, Eq. (1) gives a half width of 0.067 MHz and a full width of 0.13 MHz, close to 0.1 MHz. That mixes a frequency in cycles with a rate: in consistent units δ is 2π times the frequency. A second reply is that Fig. 4a, taken with δ_pump = δ_probe after repeated pumping, is saturation-broadened. The peak rate does not depend on that width. The on-resonance trace on p. 11 also falls only to about 0.75 in the first 8 µs or so (read from the panel), as expected for an exchange time of about 55–70 µs, not 13 µs (about 0.57).

**Alternatives for the excess width.** Pump saturation (N not stated; the p. 11 dip has a similar width, though its T1 values are single-exponential fits to non-exponential decays and are only a rough check); slow jitter of the TLS frequency or of the Stark calibration; TLS dephasing. Reviewer's hypothesis: slow (inhomogeneous) frequency jitter of about 0.1 MHz, with homogeneous width Γ2 and g ≈ 8 kHz, would reconcile the far-detuned fits (g²Γ) with the lower, broader resonance (area 2πg²). It assumes the p. 3, p. 4 and p. 11 data are the same TLS in comparable conditions; repeated fast scans tracking the line would test it.

**Strongest reading.** The linewidth is about 100 kHz, several times the qubit-limited width.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 4a and caption; Table I; p. 11 panel
- **Would settle it:** a low-power linewidth measurement with interleaved qubit T2, on the same scale (FWHM against 1/(πT2)).
- **Summary:** A qubit-limited full width would be 21 kHz; the measured one is about 100 kHz.

### D-06: Qubit-dominated dephasing and coherent TLS family

**Claim (verbatim).** "the 100 kHz TLS linewidth (cf Fig. 4a) indicates the qubit as the dominant dephasing mechanism and suggests not only a long-lived, but also a remarkably coherent TLS family." (p. 4)

**Internal evidence.** Rests only on the comparison in D-05. The excess width is at least as large as the qubit contribution, so the data do not show that the qubit dominates, and no TLS coherence time is measured. The conclusion section itself says the dephasing remains to be measured directly.

**Literature.** None.

**Alternatives.** As D-05.

**Standard practice.** A Ramsey or echo measurement on the TLS, or a linewidth free of broadening.

**Strongest reading.** The 100 kHz width bounds the TLS dephasing: its coherence time is at least of order 1/(π × 100 kHz) ≈ 3 µs if the width were all homogeneous.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** D-05
- **Basis:** paper: Fig. 4a; p. 5
- **Would settle it:** a direct TLS Ramsey and echo measurement.
- **Summary:** The width exceeds the qubit limit several-fold, so it cannot show qubit-dominated dephasing.

### D-07: Lifetime grows with detuning

**Check.** Fig. 4b shows decay times rising from below 1 ms to about 0.4 s between 0.08 and 4.7 MHz, and Fig. 4c shows the same for all three objects.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Shown directly in the decay curves.

### D-08: Qubit as main decay channel on resonance

**Check.** Lifetimes of milliseconds near resonance against seconds far from it show that the qubit channel dominates there (Fig. 4c), as expected for Purcell decay [C-005].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Lifetime drops by orders of magnitude on approaching resonance.

## Group D summary

- Verdicts: 5 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-03
- Registry changes made in this phase: none
