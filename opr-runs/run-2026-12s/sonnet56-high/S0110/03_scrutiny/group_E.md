# Group E: Cooling configurations and thermal simulation

### E-01: Cooling capacity of the CCR

**Claim (verbatim).** "the CCR (Oxford Instruments RDK-101D) provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K." (§3.2.4)

**Internal evidence.** No specification is cited.

**Literature.** RDK-101D is a Sumitomo (SHI) cold head. The measured load map of this cold head, plotted over the standard map, places the second stage near 4 K only for loads of order 0.1 W; at 1 W it is near 9 K and at 1.5 W near 15 K [C-010]. That measurement used a different compressor, but the underlaid standard curve agrees on the order of magnitude. The manufacturer's page could not be reached.

**Alternatives.** The figure may refer to a larger cold head or a warmer temperature.

**Standard practice.** Quote the specification (P-3).

**Strongest reading.** The CCR has roughly 0.1 W at 4.2 K. This removes the premise that it has more nominal power than the 14 T system (0.2–0.5 W, no model given). Power of this size is still far above the sample's milliwatt dissipation, so the paper's point that the sample's thermal link matters more is unaffected.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2.4; C-010
- **Would settle it:** The data sheet for the installed cold head and compressor.
- **Summary:** An RDK-101D delivers about a tenth of the stated capacity at 4.2 K.

### E-02: Simulation equilibrates faster with convection

**Check.** Fig. 6 curves with convection lie above and saturate earlier than conduction-only at all three durations. This is a statement about the model's output, and adding a heat path must have this sign.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Basis:** paper: Fig. 6
- **Summary:** Fig. 6 shows it, as an output of the model.

### E-03: Agreement with observed thermalization

**Claim (verbatim).** "This provides a qualitative representation of enhanced heat removal and is consistent with the faster thermalization observed experimentally in the 14 T configurations." (§3.2.5)

**Internal evidence.** No thermalization time, temperature transient or cooling curve was measured in either system.

**Literature.** Not needed.

**Alternatives.** The "observation" may refer to the narrower hysteresis, which is not a thermalization measurement (C-02).

**Standard practice.** Compare a simulated quantity with the measured one (P-15).

**Strongest reading.** The simulation agrees with an assumption.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2.5, Figs. 4–6
- **Would settle it:** Measured thermal time constants in both mounts.
- **Summary:** No experimental thermalization data exist in the paper to agree with.

### E-04: Simulation reproduces the two cooling configurations

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion)

**Internal evidence.** The simulation (§3.2.5, Fig. 6) uses room-temperature κ, c and ρ, temperatures of 0–50 °C, warming from an imposed gradient over 0.5–4 min, no Joule source, and generic convection rather than helium vapour, which the text itself notes it does not model. The experiment is at 4–12 K with milliwatt Joule heating.

**Literature.** Energy2D is presented by its author as an educational tool [C-018]. No cryogenic material data are used.

**Alternatives.** Not applicable.

**Standard practice.** Cryogenic properties and interface resistances, the measured power as source, and a predicted temperature rise or switching current (P-15). From recollection, not verified: the specific heats of Cu and Si fall by three to four orders of magnitude between 300 K and 4 K, so the simulated timescales do not carry over. At the stated room-temperature values the 200 µm tape alone has a diffusion time L²ρc/κ of about 0.5 s, so the minutes shown come from the rest of the model geometry.

**Strongest reading.** In a room-temperature toy model, adding convection speeds equilibration.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: §3.2.5, Fig. 6
- **Would settle it:** A steady-state and transient heat balance at 4.5 K with measured power.
- **Summary:** Room-temperature, heat-source-free, minutes-long warming says nothing quantitative about 4.5 K switching.

## Group E summary

- Verdicts: 1 Supported, 0 Partially Supported, 2 Unsupported, 1 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: none
- Registry changes made in this phase: none
