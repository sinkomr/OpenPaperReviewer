# Phase 3: Group E

### E-01: No population change under heating

**Claim (verbatim).** "no statistically significant variation was observed over the entire explored energy range." (Sec. V)

**Internal evidence.** Stated in one sentence; no population data, sensitivity or upper limit is shown (P-2, P-10).

**Literature.** [66] is cited for qubit thermometry [not used for this verdict].

**Alternatives.** Traces are kept only if P(g)<0.11 and P(e)>0.7, which would remove heated traces if this cut was applied (not stated). Heat may leak during the 15 ms pulse so the peak temperature stays well below the quoted 240 mK.

**Standard practice.** Show population versus heater energy and a positive control with a steady temperature step.

**Strongest reading.** The authors saw no variation in an analysis that is not shown.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. V, Supp. D
- **Would settle it:** Plot P(e), P(g), P(f) versus heater energy without trace cuts.
- **Summary:** The null is asserted without data, sensitivity or statement of whether state-population cuts were applied.

### E-02: No triggered excess from heater

**Check.** Fig. 5: at days 5.9 and 6.75 the predicted heater rates (3–4 s⁻¹) are some 30 times above the measured rates, which follow the source fit. The day-5.75 prediction (0.06–0.08 s⁻¹) is unexplained and not informative. The statement is true of this trigger and selection; whether that algorithm could see a slow response is taken up in E-03.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 5
- **Summary:** Measured rates during heating stay near the source expectation, far below a 10 Hz heater response.

### E-03: Not temperature alone

**Claim (verbatim).** "demonstrating that the qubit response to radiation cannot be explained by a transient increase in substrate temperature alone." (Abstract; Sec. V)

**Internal evidence.** Heater pulses last 15 ms and repeat at 10 Hz; particle energy arrives far faster (microseconds or less, established phonon physics; not measured here). Equal energy therefore does not give equal peak temperature or power. The 240 mK figure is computed from heat capacity, not measured, although the NTD could report temperature. The trigger compares 2.4 ms with the preceding 6 ms, so a slow rise enters the control window and is suppressed by construction. No positive control shows that the qubit and this algorithm respond to any thermal stimulus.

**Reply open to the authors.** If the substrate loses heat much more slowly than 15 ms, a heater pulse reaches nearly the same peak temperature as an instantaneous deposit of equal energy. The paper gives no thermal time constant.

**Literature.** Attribution of radiation bursts to athermal phonons is standard [C-002, C-003].

**Alternatives.** Slow heating with heat leak; analysis insensitivity; trace cuts.

**Standard practice.** Match pulse duration to particle pulses or show the measured temperature transient (P-5, P-6).

**Strongest reading.** 15 ms heater pulses of 1–11 MeV did not produce burst events as this algorithm defines them.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. V, Fig. 5
- **Would settle it:** Report NTD-measured temperature rise for heater and particle pulses and verify the algorithm on a known thermal excursion.
- **Summary:** The heater pulses differ greatly in time structure and reached temperature is unmeasured, so a temperature-driven response is not excluded in general.

### E-04: Consistent with non-equilibrium phonons

**Check.** The wording claims only consistency. Events track the source activity (Fig. 3), coincide on two qubits (Fig. 2) and match the established phonon mechanism [C-002, C-003]; the heater adds limited discrimination (E-03).

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 3; C-002
- **Summary:** The cautious statement agrees with the data and the established mechanism.

## Group E summary

- Verdicts: 2 Supported, 1 Partially Supported, 1 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
