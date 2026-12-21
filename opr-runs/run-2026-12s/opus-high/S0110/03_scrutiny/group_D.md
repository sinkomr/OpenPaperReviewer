# Group D: Electrothermal interpretation

Passages re-read: §3.2.4 from "The observed diode-like response can be understood…" to the Fig. 5 caption (p. 8–9), Conclusion (p. 10–11), Fig. 4a–d, Fig. 5. Readings as in the Group C table.

Two estimates used below (calculations from the plotted values; ± ranges come from the 1 mA step):

- **Dissipation just before retrapping**, P_r = Ir² R_branch. CCR: (2 ± 1 mA)² × 7.2 Ω ≈ 29 µW (range 7–65 µW). 14 T system: (3.5 ± 1 mA)² × 2.8 Ω ≈ 34 µW (range 18–57 µW). In the standard self-heating picture, retrapping occurs when the dissipation falls below the heat the film can shed while held at Tc, P_r ≈ G(Tc − T_bath) (C-003 demonstrates the mechanism; C-004 is the paper's reference for it, record only). Equal P_r at the same nominal bath temperature would mean similar heat-escape conductance G in the two mounts. The two ranges overlap, so the data do not show a better G in the 14 T system.
- **Dissipation just after switching**, P_s = Isw² R_branch. CCR: (12 mA)² × 7.2 Ω ≈ 1.0 mW. 14 T system: (≈ 4–5 mA)² × 2.8 Ω ≈ 45–70 µW. The heat load that drives the film into the normal state is ≈ 15–20 times smaller in the 14 T system, simply because it switches at a lower current.

### D-01: Environment dependence attributed to electrothermal effects (abstract)

**Claim (verbatim).** "We attribute this strong dependence on the measurement environment to electrothermal effects arising from current-induced Joule heating and finite thermal relaxation." (Abstract, p. 1)

**Internal evidence.** What depends on the environment is the switching–retrapping hysteresis (C-02). That such hysteresis in a film dissipating ≈ 1 mW after switching is electrothermal is the ordinary explanation (C-003; C-002). The low Ir ≈ 2 mA against Isw ≈ 12 mA in the CCR fits it. Why the hysteresis collapses in the 14 T system is not shown to be thermal coupling. By the estimates above, the retrapping dissipation is the same in both systems within the reading (≈ 30 µW). The hysteresis shrinks mainly because Isw falls from ≈ 12 to ≈ 4–5 mA, which better cooling cannot cause (C-03). No test within one cryostat was made: sweep rate, dwell time, pulsed current or exchange-gas pressure (P-30). No temperature was measured on the chip, and no power balance was written (P-32).

**Literature.** C-003 shows directly that the retrapping current in lateral junctions is set by electron overheating; C-002 states that low Ir "is often attributed to self-heating". The paper's references [32], [33] were confirmed as records only (C-004).

**Alternatives.** For the hysteresis itself: weak-link capacitance (RCSJ) hysteresis, which C-003 argues is negligible for lateral structures, and which the 14 T result would not obviously remove. For its environment dependence: a different effective sample temperature, sample ageing, or different contacts between the two runs (C-03). The paper excludes none of these by measurement.

**Standard practice.** P-29 to P-32: Ir versus bath temperature, sweep-rate dependence, pulsed I–V, or a cooling change within one system.

**Strongest reading.** The large CCR hysteresis is very probably electrothermal (switching to the full normal state at ≈ 1 mW, retrapping at ≈ 30 µW). The difference between the two cryostats goes with a ≈ 3× lower switching current and is not shown to come from thermalization.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** C-02, D-07
- **Basis:** paper: Fig. 4a, 4b, p. 7; p. 8; C-003; C-002
- **Would settle it:** the hysteresis and Ir measured versus sweep rate or exchange-gas pressure in one cryostat, with the switching current held fixed.
- **Summary:** CCR hysteresis is plausibly electrothermal, but its collapse in the 14 T system comes with a ≈3× lower switching current, not a demonstrated better thermal coupling.

### D-02: Joule heating modifies the switching condition (abstract)

**Claim (verbatim).** "As the current approaches the superconducting-to-resistive switching condition, the emergence of a resistive component leads to a rapid increase in Joule heating, raising the sample temperature and modifying the switching condition." (Abstract, p. 1)

**Internal evidence.** Before switching, the voltage stays at zero to the resolution of the plots (a few mV on a ±0.18 V scale) in all CCR panels: no resistive precursor is visible below Isw. So the paper shows no Joule heating in the film that could modify Isw. Sub-mV precursors and lead or contact heating cannot be judged from the figures and are not discussed. Heating after a local switch explains the jump to the full normal state (runaway), not a change of the switching current. If heating lowered Isw in the poorly cooled CCR, Isw would be lower there than in the 14 T system; it is ≈ 3 times higher (C-03).

**Literature.** C-003 attributes the hysteresis to heating in the resistive state, that is, to retrapping, not to the switching current.

**Alternatives.** Contact heating at the current leads; not measured.

**Standard practice.** P-32.

**Strongest reading.** Once a resistive region forms, Joule heating drives the film into the full normal state (resistive branch ≈ Rn in the CCR).

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 1b, 4a, 4b, p. 4 and 7
- **Would settle it:** Isw measured with short current pulses against the DC value in the same cryostat.
- **Summary:** No resistance is seen before switching, and the switching current is higher in the CCR; heating explains the runaway, not a modified switching condition.

### D-03: Heating lowers the return current

**Check.** In the CCR the return to V = 0 occurs at ≈ 2 mA against a switching current of ≈ 12 mA (Fig. 1b), with ≈ 30 µW still dissipated in a film at full Rn. Retrapping set by overheating in the resistive state is directly demonstrated in C-003, and C-002 states that low Ir is commonly attributed to self-heating. The claim calls the return current a "switching current", a wording point.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** Retrapping far below switching, with tens of µW dissipated, is the established self-heating signature (C-003).

### D-04: P = I²R is polarity-independent, so the asymmetry reflects relaxation, history and boundary conditions (abstract)

**Claim (verbatim).** "Since P=I2R is independent of current polarity, the observed asymmetry is not associated with polarity-dependent Joule heating but with the interplay of thermal relaxation, sweep history, and thermal boundary conditions." (Abstract, p. 1)

**Internal evidence.** The first clause is true. The "observed asymmetry" is the Eq. 1 difference between the switching current at one polarity and the retrapping current at the other within one sweep (C-04). That difference is set by sweep history by construction. So the attribution to sweep history is correct, and is the whole story: there is no polarity asymmetry to be explained (B-02). The p. 8 version adds "any polarity-dependent electrical or thermal asymmetry of the measurement circuit", which is neither tested nor needed. "Thermal relaxation" and "thermal boundary conditions" are plausible contributors to the size of the hysteresis (D-01), but were not varied in any controlled way.

**Literature.** C-001 (definitions).

**Alternatives.** None needed for the polarity question; the loop is reciprocal.

**Standard practice.** P-24, P-28.

**Strongest reading.** The quantity the paper calls asymmetry is switching versus retrapping within one sweep, which depends on sweep history and, very probably, on self-heating; Joule heating cannot make a polarity asymmetry, and none is present.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-02, C-04
- **Basis:** paper: Eq. 1, p. 8; Fig. 1b, p. 4; C-001
- **Would settle it:** Ic+ and |Ic−| compared on the same sweep history.
- **Summary:** Right that sweep history drives the quantity, because that quantity is hysteresis; there is no polarity asymmetry to explain.

### D-05: "Thermalization-controlled, diode-like transport" rather than an intrinsic Ic difference

**Claim (verbatim).** "Thus, the observed current-direction asymmetry is more appropriately described as thermalization-controlled, diode-like transport rather than as direct evidence that the intrinsic critical current differs between the two current polarities." (§3.2.4, p. 8)

**Internal evidence.** The negative half is right, and more strongly than stated: the data show the critical currents for the two polarities are equal (B-02). The positive half, which the title adopts, is not supported. Nothing in the data is diode-like, since no current range conducts in one direction and not the other. "Thermalization-controlled" rests on D-01 and D-07.

**Literature.** C-001: a diode requires a current window between Ic+ and |Ic−| (here of zero width).

**Alternatives.** Not applicable.

**Standard practice.** P-24.

**Strongest reading.** The CCR curves give no evidence that the intrinsic critical current depends on polarity; they show a cooling-sensitive, reciprocal hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** B-03, D-01
- **Basis:** paper: Fig. 1b, 4a, p. 4 and 7; C-001
- **Would settle it:** as B-02.
- **Summary:** Correct that there is no intrinsic Ic polarity difference; "diode-like" (and the title's framing) has no support in reciprocal I–V loops.

Severity note: not headline, but the paper's title rests on this framing, so it is a substantial conclusion that must be reworded: Major.

### D-06: CCR cooling capacity 1–1.5 W at 4.2 K

**Claim (verbatim).** "the CCR (Oxford Instruments RDK-101D) provides a nominal cooling capacity of approximately 1-1.5 W at 4.2 K." (§3.2.4, p. 8)

**Internal evidence.** No source is given for this value or for the 14 T system's "0.2-0.5 W". The paper's argument does not use them beyond saying that nominal capacity is not what matters.

**Literature.** None opened. The reviewer recalls a substantially lower rating for this cold-head model; this is recollection, not checked in this run, and is flagged for an expert only.

**Alternatives.** Not applicable.

**Standard practice.** A manufacturer's specification cited for a quoted capacity (P-3).

**Strongest reading.** Both systems have cooling power far above the ≈ mW dissipated in the sample.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** paper: p. 8
- **Would settle it:** the manufacturer's specification for the cold head and the 14 T system.
- **Summary:** The cooling capacities are unsourced; they carry no conclusion.

### D-07: The 14 T configuration gives more effective thermal coupling

**Claim (verbatim).** "however, the present configuration provides more effective thermal coupling to the sample through the combined heat-removal pathways described in the experimental section." (§3.2.4, p. 8)

**Internal evidence.** No thermal measurement backs this: no chip thermometer, no heater-pulse response, no relaxation time. The support offered is the cryostat design (Fig. 5, schematic: He vapour in a VTI) and a room-temperature simulation (E-03). The transport data do not single out better coupling. The retrapping dissipation is ≈ 30 µW in both systems within the reading, which in the self-heating picture means similar heat escape. The 14 T switching current is ≈ 3 times lower at the same nominal temperature, equivalent to the CCR film at ≈ 5.1–5.6 K (C-03). And the resistive branch changes from ≈ Rn to ≈ 0.37 Rn. Better cooling could hold part of the film superconducting and give such a branch, but not the lower switching current; a change in the sample, its contacts or its temperature fits both.

**Literature.** None cited for the coupling claim.

**Alternatives.** Different sample temperature; ageing; contacts (C-03).

**Standard practice.** P-5, P-30, P-31, P-32.

**Strongest reading.** The 14 T system adds a convective path through He vapour, which may improve cooling; its effect on this sample was not measured.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Major
- **Confidence:** Medium
- **Depends on:** E-03
- **Basis:** paper: Fig. 4a, 4b, Fig. 5, p. 7–9
- **Would settle it:** a direct thermal measurement on the mounted chip in each system (e.g. a resistive thermometer on the substrate, or Ir versus bath temperature).
- **Summary:** Better coupling is inferred from design, not measured, and the transport data (equal retrapping power, ≈3× lower switching current) do not single it out.

### D-08: Conclusion: not solely a weak-link or SDE mechanism

**Claim (verbatim).** "the strong suppression of the current-direction asymmetry under improved sample thermalization indicates that the observed diode-like response cannot be attributed solely to an intrinsic weak-link or superconducting-diode mechanism." (Conclusion, p. 10–11)

**Internal evidence.** "Not a superconducting-diode mechanism" is established, more strongly than stated: there is no polarity asymmetry at all (B-02). "Not solely a weak-link mechanism" would follow if the 14 T change were due to cooling (D-07), which is not shown. Nothing else in the paper tests weak links (A-08).

**Literature.** C-001.

**Alternatives.** As D-01.

**Standard practice.** P-8, P-24.

**Strongest reading.** The data contain no evidence for an SDE.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Depends on:** B-03, C-02, D-07
- **Basis:** paper: Fig. 1b, 4a, 4b
- **Would settle it:** as D-07.
- **Summary:** No SDE is present, as claimed; the weak-link part depends on the unshown cooling difference.

### D-09: Conclusion: NbN supports the interpretation

**Claim (verbatim).** "This interpretation is further supported by NbN, where comparable hysteretic and asymmetric I-V characteristics are observed under conduction-dominated cooling despite the absence of the oxide-mediated weak-link structure proposed for Mo." (Conclusion, p. 11)

**Internal evidence.** "Comparable hysteretic" holds (Fig. 4c). "Asymmetric" does not: the NbN loop is reciprocal (C-07). "Absence of the oxide-mediated weak-link structure" is asserted, not measured (A-09). What NbN shows is that the same reciprocal, large hysteresis appears in a second material in the same CCR mount. That fits a mount-related electrothermal origin, but does not test weak links.

**Literature.** None.

**Alternatives.** Weak links of another kind in NbN (A-09).

**Standard practice.** P-8, P-16.

**Strongest reading.** A second film in the same CCR mount shows a comparable reciprocal hysteresis.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Depends on:** A-09, C-07
- **Basis:** paper: Fig. 4c, p. 7; §3.2.4, p. 7
- **Would settle it:** structural characterisation of the NbN film and NbN Ic± measured from zero.
- **Summary:** NbN shows comparable hysteresis, not asymmetry, and its lack of weak links is asserted, not measured.

### D-10: Measured switching current ≠ intrinsic value under self-heating

**Check.** A standard caution, consistent with C-003, which shows the retrapping current is set by overheating. The paper writes both quantities as "Jsw" (p. 8, p. 11), which makes the sentence read as self-contradictory; a notation slip.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** High
- **Summary:** Standard caution, consistent with the self-heating literature; the two quantities share one symbol.

## Group D summary

- Verdicts: 2 Supported, 5 Partially Supported, 3 Unsupported, 0 Contradicted, 0 Cannot Evaluate
- Claims that other groups depend on: D-01, D-07
- Registry changes made in this phase: none
