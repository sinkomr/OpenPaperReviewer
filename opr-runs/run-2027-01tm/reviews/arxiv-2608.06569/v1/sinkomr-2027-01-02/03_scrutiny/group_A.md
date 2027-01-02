# Scrutiny: group A, Technique and excitation conditions

### A-01: SVP range and saturation field

**Check.** Fig. 1e and Extended Data (ED) Fig. 2c show hysteresis over the stated D range; loops close at roughly 50 to 70 mT (reading uncertainty about 10 mT from the stacked traces).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1e; Extended Data Fig. 2c
- **Summary:** Hysteresis map and loops show the stated range; loops close within tens of mT.

### A-02: Charge dynamics are short

**Check.** ED Fig. 4b gives 43 to 50 ns at all fluences, consistent with the claim at D = -6 mV/nm, the only D shown.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 4b
- **Summary:** Parallel-probe channel decays in about 45 ns at all fluences.

### A-03: Late signal is magnetic

**Check.** ED Fig. 4c shows the sign reversal. At D = -6 mV/nm the two plateaus read about +0.15 and -0.12 (±0.01), so a small even part of order 0.015 may remain; it is about a tenth of the odd part and changes no conclusion.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Extended Data Fig. 4c
- **Summary:** The signal reverses with polarizer angle at both D values.

### A-04: Field reset between pulses

**Claim (verbatim).** "an external magnetic field resets the system to its initial state after each pump pulse" (Methods, Connection between dynamics and optical switching, p.20)

**Internal evidence.** ED Fig. 9a (D = -6 mV/nm, 2.5 K): the signal before the pump is about 0.165 (±0.008) a.u., the plateau at 2 to 9 µs about 0.15 to 0.17, and the peak about 0.245. Fig. 2e shows the same: about 0.55 before the pulse and 0.55 to 0.58 at late delays (normalized). Pulses arrive every 10 µs, so most of the long-lived signal was left by earlier pulses. The D = 60 mV/nm and 4.5 K traces do return to near zero.

**Literature.** No outside source is needed.

**Alternatives.** A static pump-on/pump-off offset (for example a slowly switched domain that persists while the chopper is open) would also give a pre-pulse level; either way the state is not reset after each pulse.

**Standard practice.** The pre-pulse level is the standard test of reset (P-16). The claim needs it to be zero.

**Strongest reading.** The applied field relaxes ordinary domains between pulses (D = 60 mV/nm); it does not reset the long-lived component. The Methods lifetime estimate (p.21-22, Eqs. 3-4) does say that amplitude accumulates over pulses, but the spin-flip estimate and switching argument do not carry that through, so the severity is not lowered.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Extended Data Fig. 9a; Fig. 2e
- **Would settle it:** Record the long-lived trace at a repetition period several times its lifetime (for example 100 Hz to 1 kHz) and show the pre-pulse level returns to zero.
- **Summary:** The signal just before each pulse equals the late-delay plateau, so the system is not reset.

### A-05: Single-pulse regime

**Claim (verbatim).** "Our measurements use a much lower pump repetition rate of 100 kHz, which is closer to the single-pulse regime" (Methods, Connection between dynamics and optical switching, p.20)

**Internal evidence.** The paper gives τ ≥ 50 µs and a pulse period T = 10 µs, so τ/T ≥ 5. For independent exponential pulses the steady population is 1/(1 − exp(−T/τ)) times the single-pulse one: 5.5 at τ = 50 µs, 10.5 at 100 µs, 30 at 300 µs. The pre-pulse signal (A-04) shows this directly.

**Literature.** No outside source is needed.

**Alternatives.** If a nonlinearity destroyed all walls at each pulse the carry-over would vanish; the pre-pulse level shows it does not.

**Standard practice.** P-16.

**Strongest reading.** The sentence compares with the 78 MHz of Ref. 26: 100 kHz is closer to the single-pulse limit than that, and is in it for the fast component (about 1 µs), not for the long-lived one. What follows for switching is judged in E-02.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, lifetime estimate; Extended Data Fig. 9a,b
- **Would settle it:** State the measured regime as a steady state under a 100 kHz train and re-derive the switching argument, or measure with single pulses.
- **Summary:** Closer to single-pulse than 78 MHz, but the long-lived component is accumulating, not in the single-pulse regime.

### A-06: Both perturbative and switching regimes

**Claim (verbatim).** "the long-lived spin-valley excitations are observed both in the perturbation regime (~10% flips) and the switching regime (~50% flips)" (Methods, Estimation of the spin flip density, p.21)

**Internal evidence.** The estimate is one pulse: 5.4 µJ/cm² × 0.05 / (1.123 eV) = 1.5 × 10¹² cm⁻², against 3.8 × 10¹² holes (arithmetic agrees). The 5% absorption is assumed, not measured. The 1.4 µJ/cm² threshold corresponds to about 10% per pulse.

**Literature.** The cited references support about one flip per exciton; they were not opened and no verdict rests on them.

**Alternatives.** The density in the sample at threshold may be several times the single-pulse value (factor 5 or more if the walls simply add), possibly near the switching regime.

**Standard practice.** P-16.

**Strongest reading.** The long-lived signal is seen at fluences whose single-pulse flip densities are about 10% and 50%. The high-density end holds; carry-over means the perturbative end is not established. The Methods lifetime estimate states the accumulation (p.21-22) and Extended Data Fig. 9c bounds the lifetime, so no conclusion about the existence of the signal changes.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Methods, spin flip density; Extended Data Fig. 9a
- **Would settle it:** Quote the steady-state flipped fraction including carry-over, or measure the threshold at low repetition rate.
- **Summary:** The percentages are single-pulse values; the measured state holds carry-over from many pulses.

## Group A summary

- Verdicts: 3 Supported, 2 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-01, A-05
- Registry changes made in this phase: none
