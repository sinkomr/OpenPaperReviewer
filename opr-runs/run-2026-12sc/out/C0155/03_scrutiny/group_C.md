# Phase 3: Group C, Prototype resonator measurements

### C-01: Coil inductance

**Check.** 1/((2π·1534)^2 · 592 nF) = 18.2 mH. An independent solenoid estimate from the stated geometry (four coils of about 880 turns) also gives about 18 mH (P-15).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Recomputed two ways.

### C-02: Intrinsic Q of prototype

**Claim (verbatim).** "Prototype measurements demonstrate a quality factor of Q ≃ 5 × 105" (Abstract)

**Internal evidence.** Fig. 3(d): envelope 0.20 V to about 0.058 V in 125 s gives τ ≈ 101 s and Q = πf0τ ≈ 4.9e5. Fig. 3(e): 1.50 to 0.30 V in 160 s gives τ ≈ 99 s, Q ≈ 4.8e5. Both agree with 5.0e5 within reading error (about 5%).

**Literature.** Earlier superconducting kHz resonators reach 1.6e6 and 1.8e6 [C-008] [C-009], so the value is unremarkable.

**Alternatives.** Amplifier loading is addressed by the intermittent connection. Excitation-amplitude dependence is not addressed.

**Standard practice.** P-3, P-17: no uncertainty, fit function or number of ring-downs. P-9: raw envelopes are shown.

**Strongest reading.** Q ≈ 5e5 for this resonator at 1.5 kHz, 4.2 K, zero applied field, inside a lead shield.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3(d), (e); C-008; C-009
- **Summary:** Ring-downs recomputed from the figure agree.

### C-03: Loaded Q matches amplifier loading

**Check.** 1/(1/5.0e5 + 1/5.7e5) = 2.66e5 against 2.5e5 measured, a 6% difference with no uncertainties quoted. Qa = 2πf0 C Ra = 5.7e5 recomputed.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Loading estimate agrees with measurement.

### C-04: Dewar-wall loss without shield

**Check.** Fig. 3(f) decay (1.65 V at 10 s to about 0.17 V at 60 s) gives Q ≈ 1.1e5. Removing the shield is a direct control (P-6); dewar eddy currents are the ordinary explanation, though no second test isolates them.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Shield in/out contrast supports the attribution.

### C-05: Prototype as benchmark of the concept

**Claim (verbatim).** "To provide an experimental benchmark for the proposed detector concept, a low-loss LC resonator was built" (Sec. IV, p. 7)

**Internal evidence.** The paper states that the alternating coil arrangement cannot detect the signal. No magnetic field is mentioned for any measurement; the best Q needs a superconducting lead shield, and Q falls to 1.0e5 without it.

**Literature.** Lead is a type-I superconductor with a critical field near 0.08 T (textbook value recalled; no source opened in this run), so the shield would be normal in 9-14 T. [C-006] gives Bc2 = 13 T for its NbTi, below the 14 T design field.

**Alternatives.** Q at field can be limited by vortex losses, normal shield and bore walls, none of which the prototype samples.

**Standard practice.** P-21 not met.

**Strongest reading.** The prototype benchmarks zero-field coil-plus-capacitor losses at 1.5 kHz and 4.2 K. The paper keeps Q = 1e7 at 14 T as a future target and the sensitivity conditional on it (Abstract; Sec. VII), so a caveat suffices.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-006
- **Would settle it:** Ring-down Q of a signal-capable coil in the magnet at field, without a lead shield.
- **Summary:** Benchmarks zero-field LC loss only, not detector conditions.

## Group C summary

- Verdicts: 4 Supported, 1 Partially Supported, 0 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: C-02
- Registry changes made in this phase: none
