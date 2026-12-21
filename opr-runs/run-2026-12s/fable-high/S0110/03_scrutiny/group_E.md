# Group E: The electrothermal explanation, the cryostats and the simulation

### E-01: The dependence on environment is due to Joule heating and finite thermal relaxation

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract; elaborated in the next two abstract sentences and in Sec. 3.2.4, p. 8)

**Internal evidence.** Two parts. (1) Joule heating as the cause of the hysteresis: consistent with everything shown. Once the Mo film switches it dissipates 14 mA × 103 mV = 1.4 mW (4 mA × 30 mV = 0.12 mW at the last resistive point before it returns), and a return current far below the switching current is what a self-heated film does. The paper offers this as an argument; it reports no sample temperature, no dissipated power, no thermal conductance and no estimate of the temperature rise. (2) "Finite thermal relaxation": this is a statement about time, and nothing in the paper varies time. There is no sweep-rate or dwell-time series, no pulsed measurement, and the dwell per step is not stated (C-07). Steady-state self-heating gives two stable states and hence hysteresis with no relaxation time involved, so the data do not call for this ingredient. The abstract's sentence that heating near switching ends up "modifying the switching condition" is likewise not tested: the switching current was not measured against sweep rate or duty cycle. (3) "This strong dependence on the measurement environment" is the comparison of D-01, which is confounded.

**Literature.** Self-heating as the origin of switching-return hysteresis: [C-003], [C-004], [C-002]. The paper's own sources for this, [32] and [33], could not be opened (A-03).

**Alternatives.** For the hysteresis, none competitive. For the role of relaxation time: static thermal bistability, which needs none.

**Standard practice.** P-21: the usual quantitative checks are the return current against bath temperature (in the linear hotspot model the hotspot current scales as √(Tc − Tb) [C-009]), DC against pulsed sweeps, and a thermometer on the sample. P-9: one line of evidence only.

**Strongest reading.** The hysteresis in the CCR is of the kind Joule self-heating produces, and attributing it to self-heating is the established reading. That thermal relaxation time plays a part, and that the difference between the two cryostats is due to heat removal, are not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** D-01
- **Basis:** paper: Sec. 3.2.4, p. 8; Fig. 4; Sec. 2 (no dwell time); C-003; C-004; C-009
- **Would settle it:** I-V at several sweep rates and with current pulses of varied length and duty cycle, plus the return current as a function of bath temperature in each cryostat.
- **Summary:** Self-heating as the cause of the hysteresis is the established reading; "finite thermal relaxation" is never tested (no time is varied) and the environment comparison is confounded.

### E-02: The asymmetry comes from relaxation, sweep history and boundary conditions, not polarity-dependent heating

**Claim (verbatim).** "Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract; Sec. 3.2.4, p. 8; Conclusion)

**Internal evidence.** The first half is correct and is the most important sentence in the paper: Joule heating cannot tell positive from negative current. And "sweep history" is exactly right, more completely than the sentence suggests. The data of Figs. 1(b), 1(c) and 4(a, c) show an "asymmetry" that is nothing but sweep history: the film switches at the same current for both polarities and returns at the same current for both polarities (C-01, C-02, C-05). Once the two sweep directions are compared like with like, there is no residual polarity dependence left for "thermal relaxation" or "thermal boundary conditions" to explain. Read loosely, with "thermal relaxation" meaning only that the film stays warm after switching, the sentence comes close to this; the verdict takes its three named ingredients as written, which is a matter of reading. The body text goes further and allows for "any polarity-dependent electrical or thermal asymmetry of the measurement circuit" (p. 8); the data show no such thing and need none. The roles given to relaxation time and boundary conditions are not tested (E-01).

**Literature.** [C-001], [C-002] for what a polarity asymmetry would look like.

**Alternatives.** None needed.

**Standard practice.** P-20: reversing the sweep order, or starting each branch from zero, separates history from polarity; Fig. 1(c) effectively does this and shows no polarity effect.

**Strongest reading.** The observed asymmetry is sweep-history hysteresis and has no polarity-dependent part. This is a narrower and simpler statement than the one written, and the paper's data support it fully.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 1(c), 4(a), 4(c); Sec. 3.2.4, p. 8
- **Would settle it:** the four-current table of C-01, which would show the asymmetry to be history alone.
- **Summary:** Right that heating is polarity-blind and that sweep history matters; in fact the asymmetry is sweep history alone, with nothing left over for relaxation or boundary conditions to explain.

### E-03: The return transition always occurs at a lower current

**Check.** The statement is that the resistive-to-superconducting transition "always yields a lower switching current" than the superconducting-to-resistive one, because the film is still warm. Every hysteretic curve in the paper agrees (Mo: 2 to 4 mA against 12 to 14 mA; NbN: about 1 mA against 11 to 12.5 mA), and this is the standard account of the return current [C-002, C-003, C-004]. "Always" holds for a self-heated film; where heating is negligible the two coincide, as the paper's own Fig. 4(b) nearly shows.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Matches every hysteretic curve in the paper and the standard account of the return current [C-002, C-003, C-004].

### E-04: The CCR has 1 to 1.5 W of cooling capacity at 4.2 K

**Claim (verbatim).** "the CCR (Oxford Instruments RDK-101D) provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K" (Sec. 3.2.4, p. 8)

**Internal evidence.** Asserted, with no source and no uncertainty (P-3). The paper's own Fig. 5(a) labels the stages "40 K" and "4.2 K" but gives no capacity.

**Literature.** The manufacturer's page for a cold head of this model number could not be opened in this run (host not reachable) [C-014]. A web search summary of that page gave a second-stage capacity of 0.16 to 0.2 W at 4.2 K, several times lower than the paper's figure; because the page itself was not read, this is recorded as an unverified indication and is not used as a basis for the verdict.

**Alternatives.** The figure may describe a different cold head from the one named.

**Standard practice.** An instrument specification is normally cited.

**Strongest reading.** An uncited specification. The paper's argument does not depend on its value, since it goes on to say that the effective thermal coupling, not the nominal capacity, is what matters.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: Sec. 3.2.4, p. 8 (no source given)
- **Would settle it:** the manufacturer's capacity map for the cold head and compressor actually used.
- **Summary:** No source is given for 1-1.5 W; an unverified search indication suggests about 0.2 W for this model. The argument does not rest on the number.

### E-05: The 14 T system couples the sample to the bath more effectively

**Claim (verbatim).** "In the 14 T cryogenic system, the nominal cooling capacity at 4.2 K is approximately 0.2-0.5 W, lower than that of the CCR; however, the present configuration provides more effective thermal coupling to the sample through the combined heat-removal pathways described in the experimental section." (Sec. 3.2.4, p. 8; Fig. 5)

**Internal evidence.** The capacity figure has no source. The statement that matters, more effective thermal coupling, rests on Fig. 5, a drawing, and on the reasonable expectation that helium vapour adds a cooling path. It is not measured: no helium pressure, no sample thermometer, no thermal conductance. The one quantity in the data that responds to heat removal, the return current, does not show it: 3.0 ± 0.4 mA in the 14 T system against 2 to 4 mA in the CCR (D-01). The power at the last resistive point before the return is about 4.5 mA × 11 mV ≈ 0.05 mW in the 14 T system and 4 mA × 30 mV = 0.12 mW in the CCR. This inherits the unexplained resistance difference (D-02) and the coarse steps, so it does not prove the cooling is no better; it shows the data contain no evidence that it is.

**Literature.** A hotspot is maintained by Joule heating [C-004, abstract]; the current that sustains it rises with the thermal boundary conductance and with Tc − Tb [C-009].

**Alternatives.** Equal or poorer coupling in the second system, with the smaller hysteresis due to the lower switching current.

**Standard practice.** P-5, P-21, P-22.

**Strongest reading.** A plausible expectation about vapour cooling, not supported by any measurement in the paper.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Sec. 3.2.4, p. 8; Fig. 5; Fig. 4(a), (b); C-009
- **Would settle it:** the return current against bath temperature in both cryostats with the same contacts, or the temperature rise of a thermometer on the substrate under a known heater power.
- **Summary:** Better thermal coupling is expected from the vapour path but never measured; the return current, which senses heat removal, is the same in both systems.

### E-06: The simulations reproduce the equilibration dynamics of the two configurations

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion, p. 11; Sec. 3.2.5; Fig. 6)

**Internal evidence.** By the paper's own description the simulation is not a model of either cryostat: "Room-temperature values" of all constants; "No Joule-heating power was used as a source term"; it "does not explicitly model helium-vapor flow or the detailed cryogenic boundary conditions". Fig. 6 shows five equally thick layers above a hot strip, a 0 °C to 50 °C colour scale, and a sample temperature rising towards about 22 °C over minutes. Further: (1) the time scale is not that of the stated stack even at room temperature; with the paper's constants the diffusion time L²ρc/κ is (500 µm)² × 2329 × 700/130 ≈ 3 ms through the silicon and (200 µm)² × 1420 × 1090/0.12 ≈ 0.5 s through the tape, against 30 s to 4 min in Fig. 6. (2) No equilibration dynamics were measured in either configuration (E-07), so there is nothing to "reproduce". (3) Thermal properties at 4 K differ greatly from room-temperature values (general knowledge, not checked against a source here). The simulation shows that forced convection speeds heat exchange in a room-temperature model.

**Literature.** The Energy2D reference [34] was confirmed as a record only [C-015].

**Alternatives.** Not applicable.

**Standard practice.** P-25. P-10: Sec. 3.2.5 states the limitations, but the conclusion drops them and says "reproduce".

**Strongest reading.** A qualitative illustration that a convective path speeds thermal exchange; not evidence about the two cryostats or the transport response.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Sec. 3.2.5, pp. 9-10; Fig. 6; Conclusion, p. 11
- **Would settle it:** a steady-state heat-balance estimate at 4 K with a Joule source in the film, low-temperature conductivities and boundary resistances, compared with the measured return currents.
- **Summary:** Room-temperature constants, 0-50 °C, no heat source, minutes where the stack's own diffusion times are milliseconds to a second; it cannot reproduce or link anything at 4 K.

### E-07: The simulation is consistent with the faster thermalization observed experimentally

**Claim (verbatim).** "This provides a qualitative representation of enhanced heat removal and is consistent with the faster thermalization observed experimentally in the 14 T configurations." (Sec. 3.2.5, p. 10)

**Internal evidence.** The first half is a fair description: in Fig. 6 the sample temperature approaches its final value sooner when convection is included (after 30 s about 14.5 °C against 3.6 °C), and the paper calls this qualitative. The second half refers to an observation the paper does not contain. No thermalization time, cool-down curve or temperature transient is reported for either cryostat; the experimental sections report R(T) and I-V only.

**Literature.** Not needed.

**Alternatives.** Not applicable.

**Standard practice.** P-10.

**Strongest reading.** In the model, convection speeds equilibration. There is no experimental thermalization rate in the paper for it to be consistent with.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** E-06
- **Basis:** paper: Fig. 6; Sec. 3.2.5, p. 10; Secs. 2 and 3 (no thermal transient reported)
- **Would settle it:** a measured temperature transient of the sample stage in each cryostat after a heat pulse.
- **Summary:** The model does equilibrate faster with convection; "faster thermalization observed experimentally" refers to a measurement the paper does not report.

## Group E summary

- Verdicts: 1 Supported, 3 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-02), E-06 (E-07)
- Registry changes made in this phase: none
