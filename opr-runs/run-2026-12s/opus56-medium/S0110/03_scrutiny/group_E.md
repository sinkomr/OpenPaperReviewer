# Group E: Thermal simulation

### E-01: Simulated equilibration is faster with convection

**Check.** In Fig. 6 the sample temperature rises faster with convection at all three durations (for example about 14 against 4 deg C at 30 s). This is what the model shows, for its own conditions.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Basis:** paper: Fig. 6, p. 10
- **Summary:** Fig. 6 shows the faster rise with convection at all three durations.

### E-02: Simulation reproduces the two cryostats

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations" (Conclusion, p. 11; Sec. 3.2.5)

**Internal evidence.** The simulation runs from 0 to 50 deg C with room-temperature properties, no Joule heating and a warm plate heating the sample from below. It covers minutes. Neither cryostat's equilibration was measured, so there is nothing to reproduce. The drawn layers have equal thickness, unlike the stated 128 nm to 1 mm. The paper says the model "does not explicitly model helium-vapor flow or the detailed cryogenic boundary conditions" (p. 10), but the conclusion drops this limit.

**Literature.** None of refs [34-37] supplies cryogenic properties for the stack as used; the text itself says room-temperature values were assigned.

**Alternatives.** Any extra heat path speeds equilibration, whatever the experiment does.

**Standard practice.** Low-temperature properties, a heat source of about 1 mW in the film and a gas heat-transfer coefficient (P-11).

**Strongest reading.** Adding convection to a room-temperature stack speeds its warming.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.5, p. 9-10; Fig. 6, p. 10
- **Would settle it:** A steady-state model at 4.5 K with the measured power and cryogenic properties, compared with a measured film temperature.
- **Summary:** A room-temperature model with no Joule heating is compared with no measurement, so it does not reproduce either cryostat.

### E-03: Faster thermalization observed experimentally

**Claim (verbatim).** "consistent with the faster thermalization observed experimentally in the 14 T configurations" (Sec. 3.2.5, p. 10)

**Internal evidence.** No experiment in the paper measures a thermalization rate or a film temperature. Faster thermalization is inferred from the smaller loop and then used as an observation.

**Literature.** None cited.

**Alternatives.** The smaller loop follows also from the lower switching current (C-01).

**Standard practice.** A film thermometer or a thermal transient (P-9).

**Strongest reading.** A smaller loop was observed in the 14 T system.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.4-3.2.5, p. 7-10, no such measurement
- **Would settle it:** The resistance transient after a heating pulse in both systems.
- **Summary:** No thermalization time or film temperature was measured; the statement restates the interpretation as an observation.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
