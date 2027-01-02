# Phase 3: Group A, Apparatus and energetics of the cycle

### A-01: Realization of the refrigerator

**Claim (verbatim).** "We report the experimental realization of a stochastic refrigerator that provides direct access to thermodynamic fluctuations far from the thermodynamic limit." (Abstract)

**Internal evidence.** Fig. 3 shows the four steps with the halving and doubling of V_C. In Fig. 4a, <Q_L> is positive and <Q_H> negative for r between about 0.40 and 0.91, where r = kT_L/kT_H is above λ² = 0.25. That is heat taken from the colder gas and given to the hotter one. Trajectory-level fluctuations are visible in Fig. 5a.

**Literature.** Earlier two-gas experiments give the platform [C-001, C-004].

**Alternatives.** Passive conduction would move heat from hot to cold, the opposite sign. A blade or motor asymmetry could shift the zero; no swapped-vessel control is shown, but the sign change near r = λ² as predicted argues against a large offset.

**Standard practice.** A null at equal temperatures and exchange of the vessels would be good to have (P-3); not needed for the existence of the pumping.

**Strongest reading.** A cyclic device that, on average, takes energy from the colder granular bath and delivers energy to the hotter one at a cost of externally supplied energy. The size of that cost is the subject of A-09.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 3; paper: Fig. 4a
- **Summary:** Cycles run and heat is on average drawn from the colder bath for part of the range.

### A-02: Single Brownian degree of freedom

**Check.** One capacitor charge carries the energy between the baths.

- **Headline:** yes
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 1b
- **Summary:** One capacitor charge carries the energy between the baths.

### A-03: Granular gases as effective baths

**Claim (verbatim).** "previous studies have shown that they behave, to a remarkable extent, as effective heat baths characterized by a well-defined temperature [15–18]." (p. 1)

**Internal evidence.** No new evidence offered.

**Literature.** [C-002] obtains a characteristic energy from a fluctuation relation and cautions that its physical meaning needs further work; [C-003] (abstract) reports two concordant temperature measurements; [C-001] and [C-004] find mean heat flux linear in the temperature difference. In [C-004] the temperature is kT = a + bJ<θ̇²>/2 with a ≈ 4e-7 J and b ≈ 2.5, not the blade kinetic energy used here; this paper's definition is its own and its results depend only on blade energies.

**Alternatives.** An effective temperature can depend on the probe.

**Standard practice.** None needed for a background statement.

**Strongest reading.** The cited works support effective-bath behaviour of blade probes in these gases.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** C-001; C-002; C-003; C-004
- **Summary:** The cited experiments report effective temperatures from fluctuation-theorem and response measurements.

### A-04: Amplified fluctuations

**Check.** kT_H = 2.16e-6 J is about 5e14 times k_B T at room temperature (4.1e-21 J).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3 caption
- **Summary:** kT_H = 2.16e-6 J is about 5e14 times k_B T at room temperature (4.1e-21 J).

### A-05: Capacitor energy and RC time

**Claim (verbatim).** "The characteristic time of the RC-circuit is approximately 1.4 ms." (p. 3)

**Internal evidence.** With R_H + r = 30.0 + 21.2 = 51.2 Ω, RC is 0.51 ms for C1 = 10 µF and 1.02 ms for C1 + C2 = 20 µF, not 1.4 ms. The mechanical time J/(α²/R) is about 0.1 s for J ≈ 4e-8 kg m² (reviewer estimate from the blade size; J is not stated), so the condition RC ≪ mechanical time holds either way. Collision-driven velocity changes are faster than this inertial time and are not quantified.

**Literature.** [C-001] gives J = 3.33e-8 kg m² for a thinner blade, consistent with the estimate.

**Alternatives.** Relay on-resistance or wiring could account for the difference; the paper does not say.

**Standard practice.** The measured or computed value should be reconciled (P-10).

**Strongest reading.** The capacitor follows the EMF on time scales longer than about a millisecond.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: pp. 2–3
- **Would settle it:** State the total series resistance including relays, or the measured charging time.
- **Summary:** The quoted time is not what the listed R and C give.

### A-06: Expansion and compression act as scaling

**Check.** Fig. 3 steps are 0.058→0.029 V and −0.07→−0.14 V, as λ = 0.5 requires.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 3
- **Summary:** Fig. 3 steps are 0.058→0.029 V and −0.07→−0.14 V, as λ = 0.5 requires.

### A-07: Minimum work for full charge transfer

**Check.** Correct as a lower bound if all the charge is moved onto C1 with none discarded; the circuit does not do that (A-09).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: p. 2
- **Summary:** Correct as a lower bound if all the charge is moved onto C1 with none discarded; the circuit does not do that (A-09).

### A-08: Independent random energies

**Check.** 0.5 s contacts are long compared with the millisecond fluctuations in Fig. 3; no correlation is plotted.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: p. 3; paper: Fig. 3
- **Summary:** 0.5 s contacts are long compared with the millisecond fluctuations in Fig. 3; no correlation is plotted.

### A-09: Work supplied by the source

**Claim (verbatim).** "This operation requires the external work W[n] = (1−λ)/λ U_L[n]." (p. 3, step (4))

**Internal evidence.** Just before compression the capacitors hold U_L = (C1+C2)V²/2. Opening s_D leaves λU_L on C1 and (1−λ)U_L on C2. The protocol then discharges C2 through R_Z and has G raise C1 to V/λ, where its energy is C1V²/(2λ²) = U_L/λ. The energy added to C1 is therefore U_L/λ − λU_L = (1−λ²)U_L/λ = 1.5 U_L at λ = 0.5, against (1−λ)U_L/λ = 1.0 U_L stated. A source that imposes the voltage V/λ delivers charge C1V(1/λ−1) at that voltage, C1V²(1−λ)/λ² = 2(1−λ)U_L/λ = 2.0 U_L, before amplifier losses. The stated value is the change in the particle's energy, which omits the (1−λ)U_L lost in R_Z. The recorded signals are V_L, V_H and V_C only; no current from G is recorded.

**Literature.** No source needed; this is circuit theory.

**Alternatives.** If the charge on C2 were returned to C1 without loss, W = (1−λ)U_L/λ would be the minimum. The protocol states a discharge through a resistor instead.

**Standard practice.** Work is normally obtained from the measured voltage and current of the source (P-9).

**Strongest reading.** (1−λ)/λ U_L is the increase of the working capacitor's energy, a lower bound for an ideal cycle that recovers C2; it is not the work supplied to the circuit as built. p. 2 says "at least" this value, but step (4) on p. 3 and Eq. (5) use it as the work supplied.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 3, step (4); paper: Fig. 1b
- **Would settle it:** Measure v(t) and i(t) at the output of G (or the supply power of G) over the compression step.
- **Summary:** The protocol discards C2 before recharging C1, so the source must add at least 1.5 U_L, not U_L, at λ = 0.5.

## Group A summary

- Verdicts: 7 Supported, 1 Partially Supported, 0 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: A-02, A-08, A-09
- Registry changes made in this phase: none
