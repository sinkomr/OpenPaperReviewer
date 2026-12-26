# Phase 3: Group A, Device, protocol and model

### A-01: Charge insensitivity

**Check.** The inductive shunt removes the offset-charge dependence, so there is no charge-parity splitting to monitor. Standard and consistent with Eq. (1), which contains no offset charge.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard property of an inductively shunted junction.

### A-02: Isolation by subtraction

**Claim (verbatim).** "By directly measuring quasi-instantaneous qubit excitation and de-excitation rates with and without QP injection, we isolate QP-induced energy relaxation from other loss channels." (Sec. I, p. 2)

**Internal evidence.** Injection and no-injection sequences are interleaved (Fig. 2b). Background rates in Fig. 3(b, c) stay flat against Vinj while post-injection rates rise only above 2ΔAl/e. Fig. 4(c) is free of the jumps seen in Fig. 4(a, b). The fit window (16 µs) is short against the millisecond recovery (Fig. 8).

**Literature.** Phonon-mediated injection is the method the paper relies on; no outside source was needed for the verdict.

**Alternatives.** Photons from the injector: shown weak for short pulses (Fig. 7). Heating of two-level systems or of the readout chain by the pulse: not tested separately, but the below-threshold points in Fig. 3 show no change. Leakage to other levels: affects the excitation rate and is discussed in Sec. IV D.

**Standard practice.** Control present (P-4). Error bars are not defined (P-2). (P-4, P-6, P-16)

**Strongest reading.** The subtracted de-excitation rate measures the extra relaxation caused by injection; the claim as written holds for that rate.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 2(b); Fig. 3(b, c)
- **Summary:** Interleaved controls and flat background against injector bias support the subtraction for the de-excitation rate; excitation is affected by leakage, which the paper states.

### A-03: Onset at 2Δ

**Check.** In Fig. 3(b, c) the rates leave the background near |Vinj| = 2ΔAl/e on both polarities, with the voltage calibrated before cooldown (not described further).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Onset sits at the calibrated pair-breaking threshold.

### A-04: Phonons dominate over photons

**Check.** Fig. 7 uses a 1 ms pulse to see a change of about 1-3 ms⁻¹ below 2ΔAl/e; Fig. 3 uses 4 µs and shows none there. Photon emission above 2ΔAl/e is not separated, as App. F says.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** The sub-2Δ response needs a millisecond pulse and is small.

### A-05: Recovery wait

**Check.** Fig. 8 shows recovery on Q2 at other injection settings. For Q1 the stronger check is that the interleaved background rates in Fig. 3(b, c) do not move with Vinj.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Q1 background rates show no dependence on injection strength, which is the direct check.

### A-06: Effective qubit temperature

**Claim (verbatim).** "we estimate the effective qubit temperature Tq to range from approximately 35 mK at Φext = 0.0 Φ0 to 80 mK at Φext = 0.5 Φ0 ." (Sec. III C, p. 5)

**Internal evidence.** Recomputed from Tq = hf01/(kB ln(Γ↓/Γ↑)). At 0 flux (f01 = 1.39 GHz, hf01/kB = 66.6 mK): Fig. 4(a) medians 14.6 and 0.84 ms⁻¹ give 23 mK; Fig. 3(b) near Vinj = 0, 24.0 and 1.65, gives 25 mK. 35 mK would need Γ↑/Γ↓ = 0.15, against 0.06-0.07 plotted. At 0.5 flux (f01 = 0.28 GHz, 13.3 mK): Fig. 4(a) 5.3 and 5.1 (ratio 0.96) gives several hundred mK; Fig. 2(c) 6.3 and 5.2 gives 70 mK; Fig. 3(c) 8.4 and 8.2 gives about 500 mK; App. J (6.4, 6.1) gives about 280 mK.

**Literature.** Detailed balance is standard; no source needed.

**Alternatives.** A different dataset behind the quoted values would explain them; none is identified.

**Standard practice.** No uncertainty is given; at half flux the estimate is ill-conditioned because the ratio is near 1 (P-2). (P-2, P-10)

**Strongest reading.** The qubit is well above the fridge temperature (below 10 mK), about 25 mK at 0 flux; at half flux the data give only a loose lower value of order 70 mK.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 4(a); Fig. 3(b, c); Fig. 2(c)
- **Would settle it:** A table of the background rates at both bias points and the calculation of Tq with its uncertainty.
- **Summary:** The plotted background rates give about 23-26 mK at 0 flux, not 35; at half flux the ratio is too near 1 to fix a value.

### A-07: Cosine term is small

**Check.** The factor 1 − ΔLΔH/(E(E − ħω)) is of order (energy above gap)/Δ, about 1/45 per GHz here. Consistent with Glazman and Catelani [C-001].

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Follows from the coherence factor near the gap edge.

### A-08: Which element dominates where

**Check.** Recomputed from Eqs. (1)-(4) with δΔ = 1.72 GHz and kBTqp/h = 1.2 GHz: small junction to array is 5.4:1.45 at 0 flux and 1.1:4.7 at half flux (arbitrary common units).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Reproduced by an independent diagonalisation.

## Group A summary

- Verdicts: 7 Supported, 0 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
