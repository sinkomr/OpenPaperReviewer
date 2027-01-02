# Group E: Explanations of the high-power onset

### E-01: thermalized quasiparticles

**Check.** Ref. [39] shows this [C-004]; Ref. [31] works with a phonon-bath-temperature Arrhenius picture [C-005]. Ref. [48] reports the opposite for its device, a 'hot' non-thermal distribution [C-006].

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** C-004; C-006
- **Would settle it:** Drop Ref. [48] here or cite it as the counter-case.
- **Summary:** One of three cited works reports a non-thermal distribution.

### E-02: Al resonator quasiparticle density

**Check.** Qqp = (1/Q − 1/Q0)⁻¹ gives 5.9, 1.0, 0.19 ×10⁶, and C10 gives xqp ≈ 6×10⁻⁶, 4×10⁻⁵, 2×10⁻⁴, as tabulated to within rounding. Absolute values assume ∆ and a kinetic inductance taken from another film, with no uncertainty.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Recomputes under the stated assumptions.

### E-03: bandage resistance factor

**Claim (verbatim).** "the bandage resistance required to account for the data is approximately 500 times larger than that inferred for the Al resonator at comparable optical power" (p.3)

**Internal evidence.** From C10 and D1, at equal xqp Qtransmon/Qresonator = (LJ/2Lk)/(L′/L′k) = (10 nH/1 pH)/(410/10) ≈ 240 (about 200 with the √ω factor for 4.4 against 6.7 GHz), not 500; 500 would follow if the factor 1/2 of D1 were left out. 'Accounting for the data' also needs the measured Q: Nb T1 = 0.91 µs at 100 nW gives Q = 2π·4.404 GHz·0.91 µs = 2.5×10⁴, against Qqp = 1.9×10⁵ for the resonator. The required density ratio is 240 × (1.9×10⁵/2.5×10⁴) × √(4.4/6.7) ≈ 1500, and, since Rs ∝ xqp·√ω (C7), the resistance ratio about 1200.

**Literature.** Not needed.

**Alternatives.** Using another power changes the number, but Table II stops at 100 nW and the collapse is there.

**Standard practice.** Evaluate the model at the measured Q (P-12).

**Strongest reading.** Bandage loss needs a quasiparticle density about three orders of magnitude above the Al film's (resistance about 1200 times), so it is less plausible than the text suggests.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Eqs. C10, D1, D2; Fig. 2a; Table II
- **Would settle it:** Redo D2 with the factor 1/2 and the measured transmon Q.
- **Summary:** At the measured transmon Q the paper's equations give a resistance factor near 1200 and a density factor near 1500, not 500.

### E-04: simulated resistance factor

**Claim (verbatim).** "… the required resistance in the bandages to reproduce the measured quality factor in the transmon at Po = 100 nW is ∼ 400 times higher than what was observed in the Al resonator" (App. E)

**Internal evidence.** Fig. 7 gives transmon Q ≈ 4×10⁵ at 10⁻⁴ Ω/sq, scaling as 1/Rs. The measured Q at 100 nW is 2.5×10⁴, which needs Rs ≈ 1.6×10⁻³ Ω/sq: about 2300 times the resonator's 0.7 µΩ/sq. 400 × 0.7 µΩ/sq gives Q ≈ 1.4×10⁵ (T1 ≈ 5 µs), near the resonator's Q, not the transmon's.

**Literature.** Not needed.

**Alternatives.** A dark-loss contribution does not change this: it is small beside 1/2.5×10⁴.

**Standard practice.** As P-12.

**Strongest reading.** The simulation supports a required ratio of about 2300.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Fig. 7; Fig. 2a; App. E
- **Would settle it:** Read the required Rs at the measured transmon Q.
- **Summary:** Fig. 7 puts the required ratio near 2300 at the measured Q.

### E-05: resistance limit in simulation

**Check.** At 10 µΩ/sq the simulated Q is 4×10⁶, above the dark Q of about 1.3×10⁶.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Read from Fig. 7.

### E-06: weak power dependence at junction

**Check.** Holds for the density near the junctions, which is what the shift senses; it says nothing about the bandages or films.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Follows for the junction region.

## Group E summary

- Verdicts: 3 Supported, 1 Partially Supported, 0 Unsupported, 2 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
