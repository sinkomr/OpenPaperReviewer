# Phase 3: Group C, Artefact and alternative exclusions

### C-01: Heating minimized at 2 μA

**Claim (verbatim).** "An AC current I = 2 μA is applied to enhance the signal-to-noise ratio and minimize heating effects and other higher-order contributions." (p. 6)

**Internal evidence.** No measurement is cited for the statement. Joule power at 2 μA is about 0.4 μW per square (ρxx = 3.8 h/e² at −5 V, 0.25 T: P = I²ρ = (2e-6 A)² × 97.6 kΩ). Raising the current raises heating; it can only improve signal-to-noise.

**Literature.** Published SI [C-010] Fig. S10 (1 nA) and Fig. 1b (2 μA), same sample, Vg and temperature: ρxx near 35-40 h/e² against about 4.4 h/e². The published article keeps the sentence [C-011].

**Alternatives.** The current dependence could be electric-field-driven breakdown rather than electron heating. In either case the response at 2 μA is far from linear, so "other higher-order contributions" are not minimized either.

**Standard practice.** Electron-temperature estimate or current sweep at the operating point (P-15, P-16).

**Strongest reading.** 2 μA gives a good signal-to-noise ratio.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: p. 6, Fig. 1b; C-010
- **Would settle it:** ρxx(I) and an electron thermometer reading at 25 mK from 1 nA to 2 μA.
- **Summary:** The paper's own data show the state is strongly changed by a 2 μA current.

### C-02: Random domains excluded

**Claim (verbatim).** "This effect cannot be attributed to scattering, as the presence of random magnetic domains near the coercive field would induce a zero net nonreciprocal transport." (p. 6)

**Internal evidence.** The argument is that random domains average to zero net nonreciprocity. No measurement tests it.

**Literature.** The paper itself attributes the spike to domain scattering (p. 8).

**Alternatives.** Scattering other than random domains (edge-surface, edge-bulk), heating, capacitive effects.

**Standard practice.** An alternative is excluded by a measurement, not by argument (P-6).

**Strongest reading.** Randomly oriented domains alone would not give a systematic odd response. Scattering in general is not excluded, and several cited mechanisms are scattering mechanisms [C-002, C-005].

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 6, p. 8; C-005
- **Would settle it:** Demagnetized-state measurement; statement of which scattering process is meant.
- **Summary:** The argument covers random domains only, not scattering.

### C-03: Gate oscillation excluded

**Claim (verbatim).** "we exclude the possibility that the second-harmonic voltages observed in our samples arise from gate oscillations" (p. 6; ED Fig. 3)

**Internal evidence.** Extended Data Fig. 3 swaps which current contact is grounded, at 1.7 K, 5 μA, one gate voltage. Signs and shapes are unchanged. R nearly coincides; L changes (peaks about 226 against 260 μV) and so does V_yx (about 203 against 235 μV; saturation offsets about 7 against 26 μV) (panel and C-012).

**Literature.** Back-gate capacitive nonreciprocity depends on field sign and contact configuration [C-006]. The artefact in [C-007] changes with grounding; that work proposes grounding voltage electrodes individually.

**Alternatives.** Self-gating by the local source-drain potential, ~ (dR/dVg)·ΔV_g·I. Swapping the ground changes that potential from positive to negative, so for probes near mid-channel a pure self-gating signal would reverse. It does not: half the difference between the two traces is under 10 % of the peaks. At this setting self-gating is not the main source.

**Standard practice.** Test at the measurement conditions (25 mK, 2 μA), several gate voltages, and with quadrature phase reported (P-17).

**Strongest reading.** At −5 V and 1.7 K, gate oscillation is not the main source of the second harmonic. The 25 mK data, where the resistance is higher, and other gate voltages are not tested.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: ED Fig. 3; C-006; C-007
- **Would settle it:** Ground-swap and voltage-contact-grounding tests at 25 mK across the gate range.
- **Summary:** The ground swap argues against gate oscillation at one setting; 25 mK and other gates are untested.

## Group C summary

- Verdicts: 0 Supported, 1 Partially Supported, 1 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
