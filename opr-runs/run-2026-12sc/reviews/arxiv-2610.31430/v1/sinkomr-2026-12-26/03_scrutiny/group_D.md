# Phase 3: Group D, Path to the target quality factor and temperature


### D-01: Q of 1e6 achievable at 1 kHz

**Check.** Published resonators report Q ≈ 1.6e6 at 250-1500 Hz [C-008] and 1.8e6 at 145-175 Hz [C-009] (abstracts read). Both are zero-field; the sentence claims nothing about field.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-008; C-009
- **Summary:** Abstracts of earlier work report such values.

### D-02: Q could reach 1e7

**Claim (verbatim).** "The resonator quality factor could potentially be improved to Q ∼ 107 ." (Sec. IV, p. 9)

**Internal evidence.** No measurement above 5e5. The target exceeds the prototype by 20 times.

**Literature.** Cited values are 1.6-2.1e6: kHz resonators [C-008] [C-009] and a 250 kHz, 315 mK resonator [C-007], all without a multi-tesla field on the coil.

**Alternatives.** Vortex loss at field, capacitor dielectric loss, SQUID-induced damping and wall loss can each limit Q.

**Standard practice.** P-21 and P-13 not met.

**Strongest reading.** Q of 1-2e6 has been reached in zero field; 1e7 at 14 T and 1-20 kHz is a target. The paper calls Q = 1e7 a future development target (Abstract; Sec. VII) and keeps the sensitivity conditional on it, so no conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV; C-007; C-008; C-009
- **Would settle it:** A demonstrated resonator Q at field and frequency.
- **Summary:** Demonstrations cited are at least five times lower and at zero field.

### D-03: NbTi loss at 2 T need not degrade kHz resonator

**Claim (verbatim).** "substantial intrinsic degradation of the NbTi resonator performance at 2 T is not necessarily expected in the kHz regime." (Sec. IV, p. 9)

**Internal evidence.** Argued from a single NbTi cavity result and a qualitative statement that vortex resistance falls below the depinning frequency; no source or estimate is given for the latter.

**Literature.** [C-006] (ref. [45]) measured a 9 GHz cavity at 4 K and 2 T, and models its sputtered film with Bc2 = 13 T [1-(T/Tc)^2]. It does not address kHz coils.

**Alternatives.** At kHz, pinned-vortex hysteretic loss in wire under AC field is a different mechanism from microwave surface resistance.

**Standard practice.** P-21 not met.

**Strongest reading.** A NbTi microwave cavity kept Q0 = 4.5e5 at 2 T. The inference to kHz wire coils, and to 14 T, is open. The sentence is hedged and the conclusions keep high-field Q conditional (Sec. VII), so no conclusion changes.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Sec. IV, p. 9; C-006
- **Would settle it:** Q of a NbTi coil at kHz versus applied field.
- **Summary:** Different frequency, object and field from the proposed detector.

### D-04: HTS wire may give 1e7 at 14 T

**Check.** The statement is hedged and names itself undemonstrated. The source [46] is a thesis on wireless power transfer (title); its repository was blocked, so it was not opened [C-012].

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-012
- **Would settle it:** Read the thesis passage that gives a Q of 1e7 at 14 T and kHz.
- **Summary:** Cited thesis could not be opened.

### D-05: Feedback cooling as a route to 1e-21

**Claim (verbatim).** "Higher-Q superconducting or high-temperature-superconducting implementations, optimized coupling, and feedback-assisted mode cooling then provide possible routes toward a narrow-band, tunable, tabletop detector targeting 10−21 Hz−1/2 strain sensitivity in the kHz band." (Introduction, p. 2)

**Internal evidence.** No calculation shows that feedback cooling lowers strain-referred noise. The projected total at 10 mK is above 1e-21 (4.36e-21 at 5 kHz).

**Literature.** [C-004] (ref. [20]) states that feedback cooling of the modes does not improve the sensitivity of the system as a GW detector, because it suppresses thermal noise and signal alike.

**Alternatives.** A lower mode temperature from feedback comes with a proportionally lower effective Q.

**Standard practice.** P-20 not met.

**Strongest reading.** Lower physical temperature, higher intrinsic Q and better coupling are routes; feedback cooling is not. The projections do not use feedback cooling, and the conclusions say further cooling gives only modest gain (Sec. VII).

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Introduction, p. 2; C-004
- **Would settle it:** A noise calculation with the feedback loop included.
- **Summary:** The cited source says feedback cooling does not improve sensitivity.

### D-06: 0.1 mK as effective mode temperature

**Claim (verbatim).** "it is far below a conventional dilution-refrigerator mixing-chamber benchmark and should be interpreted as an effective temperature of the relevant circuit modes" (Sec. V.B, p. 12)

**Internal evidence.** The 1 and 0.1 mK spectra scale Sd and SA with T at fixed Q. Sec. V.B justifies sub-mK values partly by the 0.17 mK feedback-cooled AURIGA mode.

**Literature.** [C-004]: feedback reduces mode temperature by damping and leaves GW sensitivity unchanged.

**Alternatives.** Only a physically lower bath temperature (with the same Q) lowers Sd as Eq. (41) assumes.

**Standard practice.** P-20 not met.

**Strongest reading.** The cold curves are valid for physically thermalized circuits at those temperatures. Sec. V.B says complete-detector operation at this temperature is not established; the headline values are at 10 mK and E-03 does not depend on the cold cases.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Sec. V.B, p. 12; C-004
- **Would settle it:** Restate the cold cases as physical temperatures, or include feedback damping in Q.
- **Summary:** Feedback-type effective temperature cannot be inserted as T at unchanged Q.

## Group D summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 2 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: D-02
- Registry changes made in this phase: D-02 headline flag set to no: the abstract calls 1e7 only a development target
