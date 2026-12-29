# Group A: Devices and calibration

### A-01: E_J values of the two devices

**Claim (verbatim).** "frequencies at the zero-flux sweet spot of 3.9 GHz (Sample 1) and 3.1 GHz (Sample 2) with Josephson energies Ej of 8.3 GHz and 14.42 GHz and charging energy Ec of 0.164 GHz and 0.147 GHz, respectively." (p. 2)

**Internal evidence.** The transmon relation f01 ≈ √(8 E_J E_c) − E_c gives √(8 × 8.3 × 0.164) − 0.164 = 3.14 GHz and √(8 × 14.42 × 0.147) − 0.147 = 3.97 GHz. So (8.3, 0.164) is the 3.1 GHz device and (14.42, 0.147) the 3.9 GHz device, the reverse of the order printed. Fig. 5 agrees with the recomputation: red (sample 1) E_J ≈ 14.5 GHz before aging, green (sample 2) ≈ 8.3 GHz.

**Literature.** Standard transmon relation; no outside source needed.

**Alternatives.** The sample labels of the frequencies could be swapped instead of E_J and E_c; either way the sentence pairs them wrongly.

**Standard practice.** Values should match across text and figures (P-9).

**Strongest reading.** The four numbers are right and the two (E_J, E_c) pairs are assigned to the wrong samples.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 2; Fig. 5
- **Would settle it:** swapping the two pairs in the text.
- **Summary:** The (E_J, E_c) pairs are swapped between samples, per the transmon formula and Fig. 5.

### A-02: T1 range

**Check.** Table I lists 20–150 µs over 11 cooldowns, mostly 80–130 µs, so "range of 100 µs" holds as an order of magnitude. The p. 11 panel shows 50–80 µs off resonance for TLS 1, and the Fig. 3 fit uses a non-TLS qubit T1 of 50 µs, both below Table I's 125 µs for that cooldown; the paper does not say why.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Order of magnitude matches Table I, though some panels show shorter T1.

### A-03: Stark-shift formula

**Claim (verbatim).** "The Stark shift induced by a strong off-resonant drive follows, to leading order in the transmon’s weak anharmonicity α based on the first two levels," (Supp. II, p. 10)

**Internal evidence.** Eq. (S.1) gives Δf = (1/2π) α Ω²/(4 Δs (Δs + α)). With α → ∞ this is Ω²/(8πΔs), half the two-level ac Stark shift Ω²/(4πΔs). Second-order perturbation theory on three levels with drive term (Ω/2)(a + a†) gives a transition shift of magnitude α Ω²/(2Δ(Δ+α)) (sign set by the detuning convention): the two-level couplings add, 2 × Ω²/(4Δ), and the 1–2 matrix element is √2 larger.

**Literature.** Ref. [37] gives Δω = δq Ω²/(2Δ(δq + Δ)), twice the paper's expression [C-004].

**Alternatives.** Ω could be defined so that the drive term is Ω(a + a†)/(2√2); the paper calls Ω the Rabi rate, for which the factor is 2.

**Standard practice.** P-12. The paper says it calibrates the shift directly at each working point, so no result uses Eq. (S.1).

**Strongest reading.** The functional form is right; the prefactor is low by a factor of 2.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eq. (S.1); C-004
- **Would settle it:** correcting the prefactor or stating a non-standard definition of Ω.
- **Summary:** Eq. (S.1) is half the standard result; calibration is empirical, so no result changes.

### A-04: Identifying drive-induced lines

**Check.** Fig. 8 compares uncalibrated and calibrated spectra over 20–70 MHz of Stark-tone distance, and lines that move with the tone are visible. This is a working control for drive-induced processes (P-4).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Fig. 8 shows tone-dependent lines separated from stable ones.

### A-05: Qubit temperature

**Claim (verbatim).** "This qubit had a temperature of 10 mK at 3.13 GHz giving around 1 % of state 1" (Supp. IV, p. 13)

**Internal evidence.** Thermal equilibrium gives p1/p0 = exp(−hf/kT). hf/k = 6.626e-34 × 3.13e9 / 1.381e-23 = 0.150 K. At 10 mK, p1 = e^(−15.0) ≈ 3e-7. A 1 % population corresponds to T = 0.150 K / ln 99 = 33 mK.

**Literature.** Boltzmann statistics; no source needed.

**Alternatives.** 10 mK may be the cryostat plate temperature and 1 % the measured population; then the qubit's effective temperature is about 33 mK.

**Standard practice.** P-10.

**Strongest reading.** The population is about 1 %, which means an effective temperature near 33 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 13 (its own two numbers)
- **Would settle it:** stating which temperature was measured and how.
- **Summary:** 10 mK would give 3e-7 excited population, not 1 %.

## Group A summary

- Verdicts: 2 Supported, 0 Partially Supported, 0 Unsupported, 3 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
