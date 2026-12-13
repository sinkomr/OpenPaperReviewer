# Group E: Electrothermal interpretation and simulation

Re-read: §3.2.4 (p. 8, the electrothermal argument), §3.2.5 (pp. 9–10), Figs. 5 and 6, Conclusion (pp. 10–11). References [32], [33] and the uncited Skocpol et al. were read at abstract level (ref_32, ref_33, ref_skocpol1974).

### E-01: Environment dependence attributed to Joule heating and finite thermal relaxation

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract)

**Internal evidence.** Two parts. (i) That the hysteresis itself is electrothermal is consistent with the data. The return currents (≈ 2 mA in Mo, ≈ 1 mA in NbN) are far below the switching currents, and dissipation in the resistive state is large: ≈ 1.2 mW just after switching in Mo, and ≈ 9 mW in NbN at 12 mA and ≈ 63 Ω. Hysteresis also narrows when the switching current falls with field (Fig. 1(c)). (ii) That the difference between the two cryostats is caused by their thermalization is not shown (C-02). The 14 T Mo data have a three-times lower switching current and a different resistive-branch resistance, and the NbN comparison is at a different temperature (D-03). No test separates thermalization from those differences: no sweep-rate or dwell dependence, no pulsed I-V, no bath-temperature series in each system (P-7, P-36). "Finite thermal relaxation" (a time-dependent effect) is invoked, but the sweep timing is never given (P-34).

**Literature.** Joule self-heating produces thermal bistability and hysteresis in superconducting films [C-001, abstract]; uniform heating alone can produce abrupt transitions [C-002, abstract]; a heating-maintained normal hotspot is "the dominant cause of the hysteresis observed in the I-V characteristics at low temperatures" [C-006, abstract]; low return currents are attributed to self-heating [C-005]. These support part (i). They describe a steady-state heat balance, not a relaxation-time effect.

**Alternatives.** For part (ii): a different true sample temperature, ageing of the film between runs, different contacts, a remanent field (C-02). None is excluded.

**Standard practice.** P-6, P-7, P-18, P-32, P-36.

**Strongest reading.** The hysteresis in the CCR data is plausibly electrothermal, consistent with established self-heating physics. That the change between the two cryostats comes from better thermalization, and that thermal relaxation time plays a role, is not established.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(c), 4(a–d); p. 8; C-006; C-005
- **Would settle it:** The I-V hysteresis versus sweep rate and versus bath temperature in each cryostat, compared at equal switching current.

### E-02: Heating raises the sample temperature as switching approaches and modifies the switching condition

**Claim (verbatim).** "As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition." (Abstract)

**Internal evidence.** In the CCR data (Fig. 4(a,c)), the voltage is zero up to switching and then jumps straight to the normal branch, with no visible resistive precursor before the jump. Heating after the jump readily explains why the film stays resistive down to the return current. That heating before the jump shifts the switching current is not shown; it would require comparing switching currents at different sweep rates or with pulses.

**Literature.** C-001, C-002 (abstracts) describe heating-driven switching in general.

**Alternatives.** Switching at the intrinsic depairing or depinning current, followed by heating (hotspot), would give the same curves [C-006].

**Standard practice.** P-7, P-18.

**Strongest reading.** Once the film switches, Joule heating keeps it resistive. Whether heating modifies the switching current itself is untested.

- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 4(a,c); C-006
- **Would settle it:** The switching current measured with short current pulses versus the dc sweep.

### E-03: Residual heating reduces the return current

**Check.** The return currents (≈ 1–3 mA) are far below the switching currents, and the hysteresis shrinks when the switching current and the dissipation are lower (Fig. 1(c) with field; Fig. 4(b)). This is the standard self-heating account of low retrapping currents [C-005, C-006 abstract]. "Finite thermal relaxation" adds a time element that is not tested, but the core statement (heating lowers the return current) is well supported.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium

### E-04: The asymmetry is due to sweep history and thermal effects, not polarity-dependent heating

**Claim (verbatim).** "Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract)

**Internal evidence.** The first half is a correct physical statement. The second half matches the data better than the paper's own framing does: the "asymmetry" is the difference between sweep-up and sweep-down branches (B-02, C-03), so it is a sweep-history effect by construction. Thermal boundary conditions plausibly set its size (E-01). That thermal relaxation (a time constant) is involved is not tested, since no sweep-rate or timing data are given. On p. 8 the paper also leaves open "any polarity-dependent electrical or thermal asymmetry of the measurement circuit", which is not examined either.

**Literature.** C-006 (steady-state hotspot hysteresis needs no relaxation time); C-005.

**Alternatives.** Steady-state bistability alone, without relaxation-time effects [C-006].

**Standard practice.** P-36: the dependence of hysteresis on sweep rate.

**Strongest reading.** The observed difference is a sweep-direction (hysteresis) effect, symmetric under reversing both current and sweep, and not a polarity-dependent heating effect. The specific role of thermal relaxation is untested.

- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Basis:** paper: Figs. 1(b), 4(a); p. 8; C-006
- **Would settle it:** Hysteresis width versus sweep rate over at least a decade.

### E-05: Enhanced thermalization suppresses the temperature excursion

**Claim (verbatim).** "This enhanced thermalization suppresses the temperature excursion associated with current-induced heating and correspondingly reduces the apparent current-direction asymmetry." (p. 8)

**Internal evidence.** No temperature excursion is measured in either system, and no thermometer is on the sample. The claim follows from C-02, which is itself unsupported, and does not account for the three-times lower switching current in the 14 T system, which by itself reduces the heating (C-02).

**Literature.** C-006.

**Alternatives.** Lower switching current, higher true temperature, changed sample (C-02).

**Standard practice.** P-7, P-32.

**Strongest reading.** The hysteresis is smaller in the 14 T system; why is not shown.

- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Blocked by:** C-02
- **Basis:** paper: p. 8; Fig. 4(a,b)
- **Would settle it:** An on-chip thermometer or a calibrated R(T) of an adjacent normal strip during the sweep.

### E-06: RDK-101D cooling capacity 1–1.5 W at 4.2 K

**Claim (verbatim).** "the CCR (Oxford Instruments RDK-101D) provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K." (p. 8)

**Internal evidence.** No source is given. The model name RDK-101D designates a Sumitomo (SHI) cold head; the paper calls it Oxford Instruments.

**Literature.** A web search returned manufacturer and distributor pages listing about 0.1–0.2 W at 4.2 K for the RDK-101D, but none could be opened in this run (the manufacturer's host was not reachable). The source is therefore recorded as unverified [C-010] and is not the basis of this verdict.

**Alternatives.** The figure could refer to a different cold head or compressor combination.

**Standard practice.** Cite the manufacturer specification.

**Strongest reading.** The CCR has some nominal 4.2 K capacity; the number given is unsourced.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8 (no source)
- **Would settle it:** The manufacturer's specification sheet for the cold head and compressor used.

### E-07: 14 T system nominal capacity 0.2–0.5 W

**Claim (verbatim).** "In the 14 T cryogenic system, the nominal cooling capacity at 4.2 K is approximately 0.2-0.5 W, lower than that of the CCR" (p. 8)

**Internal evidence.** Unsourced; whether the system is cryogen-free or a wet VTI is not stated, so "nominal cooling capacity" is not well defined for a He-vapour VTI. The comparison with the CCR depends on E-06.

**Literature.** None.

**Alternatives.** Not applicable.

**Standard practice.** Cite the specification.

**Strongest reading.** Unsourced number.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8 (no source)
- **Would settle it:** The manufacturer's specification of the 14 T system's cooling stage.

### E-08: Simulation gives faster equilibration with convection

**Check.** Fig. 6 shows the sample temperature approaching equilibrium faster when convection is added (e.g. ≈ 22 °C vs ≈ 20 °C rising at 4 min, and much faster at 30 s). Adding a heat-transfer channel speeds equilibration, as expected. The convection parameters are not given (P-2), but the qualitative model result is what it says.

- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High

### E-09: Consistent with the faster thermalization observed experimentally

**Claim (verbatim).** "This provides a qualitative representation of enhanced heat removal and is consistent with the faster thermalization observed experimentally in the 14 T configurations." (§3.2.5, p. 10)

**Internal evidence.** No thermalization was observed experimentally: the paper reports no thermal-relaxation time, no temperature transient and no sweep-rate study. What was observed is a different I-V (C-01). The comparison is between a simulation and an inferred quantity.

**Literature.** None.

**Alternatives.** As C-02.

**Standard practice.** P-7, P-45.

**Strongest reading.** The simulation illustrates that an extra convective path speeds equilibration.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Blocked by:** C-02
- **Basis:** paper: §3.2.5; §2 (no thermal measurements)
- **Would settle it:** A measured thermal relaxation time of the sample in each cryostat.

### E-10: Simulations reproduce the two configurations' equilibration dynamics

**Claim (verbatim).** "The thermal simulations further reproduce the distinct equilibration dynamics of the two cooling configurations, linking the transport response to the thermalization pathway rather than to nominal cooling capacity alone." (Conclusion, p. 11)

**Internal evidence.** By the paper's own account the simulation used "Room-temperature values of thermal conductivity, specific heat capacity, and density", an imposed 0–50 °C gradient, "No Joule-heating power … as a source term", and it "does not explicitly model helium-vapor flow or the detailed cryogenic boundary conditions" (pp. 9–10). Nothing measured is reproduced, and no temperature rise of the film under current is computed. The simulated time scale (minutes) is not compared with the sweep timing, which is not given. The simulation therefore cannot link the transport response to anything quantitative.

**Literature.** Energy2D is an educational simulation tool [C-008, abstract]; that is not in itself a defect, but its use here is qualitative.

**Alternatives.** Not applicable.

**Standard practice.** A heat-balance estimate at 4–12 K with the measured dissipation (≈ 1 mW) and cryogenic material properties, compared with the observed return current (P-45).

**Strongest reading.** A qualitative illustration that adding convection speeds equilibration.

- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: §3.2.5 pp. 9–10; Fig. 6
- **Would settle it:** A cryogenic-temperature heat-balance calculation with the measured Joule power, predicting the return current in each system.

## Group E summary

- Verdicts: 2 Supported, 3 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: E-01 (F-01, F-02)
- Registry changes made in this phase: none
