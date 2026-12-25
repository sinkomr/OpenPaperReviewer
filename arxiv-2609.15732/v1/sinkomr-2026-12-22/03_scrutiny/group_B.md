# Phase 3: Group B, Switching, self-compliance, selector-free operation

### B-01: Forming-free

**Claim (verbatim).** "enabling forming-free bipolar switching without external selector devices" (Abstract)

**Internal evidence.** Fig. 2a is a representative loop, not a labelled first sweep. The forming statement rests on Supplementary Note 1.

**Literature.** Forming-free operation is reported in other oxide stacks.

**Alternatives.** A soft forming step during an initial sweep or during lithography and anneal.

**Standard practice.** First-sweep curves and initial resistance for many devices (P-7).

**Strongest reading.** Bipolar switching at about +1.4 and -2.1 V is shown; absence of forming cannot be checked.

- **Headline:** yes
- **Verdict:** Cannot Evaluate
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Pristine first-sweep I-V curves for all 100 devices.
- **Summary:** First-cycle data are not in the material supplied.

### B-02: No current compliance

**Claim (verbatim).** "Notably, all the resistive switching operations are performed without applying current compliance, showing inherent SC characteristics." (p. 7)

**Internal evidence.** Fig. 2a reaches about 4e-4 A at 2.7 V with no flat clamp. The source measure unit range and limit setting are not given.

**Literature.** None needed.

**Alternatives.** An instrument range limit or series line resistance (narrow 10 um metal lines) limiting current.

**Standard practice.** State the compliance and range setting.

**Strongest reading.** The representative device survives sweeps without a visible clamp.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: Fig. 2a
- **Would settle it:** Instrument settings and line resistance.
- **Summary:** Fig. 2a shows switching to about 4e-4 A; the analyzer range and limit are not stated.

### B-03: Self-compliance through TiOx

**Claim (verbatim).** "We observe that BiFeO3 memristive crossbar arrays become self-compliant through a naturally formed TiOx interfacial layer" (Abstract; p. 3; p. 5)

**Internal evidence.** The paper shows that devices switch without an applied compliance (B-02). It does not show the TiOx layer (A-01) or any device lacking it, so the cause is not tested.

**Literature.** Ref. 20, cited for the series-resistor role, describes in its abstract a diode-free array using intrinsic nonlinearity, not a TiOx compliance layer [C-007].

**Alternatives.** Series resistance of the thin Ti/Pt lines and probes; bulk or interface resistance of the BFO itself; a Schottky barrier at an electrode; analyzer range limiting.

**Standard practice.** Matched devices with an inert top electrode, or varied Ti thickness, plus interface imaging (P-3).

**Strongest reading.** The crosspoints switch without an external compliance setting (p. 7, Fig. 2a); that narrower statement is established, the TiOx cause is not.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** A-01
- **Basis:** paper: p. 5; paper: Fig. 1a; C-007
- **Would settle it:** Fabricate Pt/BFO/Pt crosspoints and a Ti-thickness series alongside, and compare overshoot and survival without compliance.
- **Summary:** Switching without applied compliance is shown; the TiOx cause is untested, with no interface measurement and no device without Ti.

### B-04: Every memristor switches alike

**Check.** Figs. 2b, c mark three failures and the text gives 97% yield, so "each" cannot hold. Fig. 2e, f show currents spread over more than an order of magnitude. Strongest reading: Most devices switch.

- **Headline:** no
- **Verdict:** Contradicted
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: Figs. 2b, 2c; paper: p. 8
- **Would settle it:** The underlying data and protocol.
- **Summary:** Three devices are reported failed and several show inverted or very different currents.

### B-05: Lower energy from self-compliance

**Claim (verbatim).** "The presence of SC behavior in the memristor, capable of reducing the overall current level during the switching operations, suppresses the overall energy consumption in the CBA26." (p. 7)

**Internal evidence.** No array energy or comparison is measured.

**Literature.** Ref. 26 not opened.

**Alternatives.** Currents of 1e-4 A are not low for oxide memristors.

**Standard practice.** A measured comparison (P-3).

**Strongest reading.** None beyond the currents of Fig. 2a.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** Medium
- **Basis:** paper: p. 7
- **Would settle it:** Energy per switch with and without the interface layer.
- **Summary:** No comparison of current or energy with a non-self-compliant device.

### B-06: Filamentary mechanism

**Claim (verbatim).** "The transport mechanism of the Pt/Ti/TiOx/BFO/Pt/Ti memristor indicate a filamentary switching mechanism governed by Vo migration and interfacial barrier modulation" (p. 7)

**Internal evidence.** Only supplementary items are cited.

**Literature.** Vacancy filaments are a common mechanism.

**Alternatives.** Electrode-ion filaments, interface trapping, polarization-modulated barrier.

**Standard practice.** Area and temperature dependence.

**Strongest reading.** Bipolar switching of undetermined mechanism.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 7
- **Would settle it:** Area and temperature scaling of ON and OFF currents.
- **Summary:** Evidence is supplementary only.

### B-08: Selector-free operation

**Claim (verbatim).** "Here, we demonstrate a robust selector-free memory based on a multiferroic BiFeO3 that combines self-compliance with stable bipolar switching, high yield, long endurance, and extended retention." (Abstract; p. 3)

**Internal evidence.** No sneak-current, read-margin, half-select or disturb measurement is reported, and bias on unselected lines is not stated. From Fig. 2a, ON current at 0.7 V over 0.35 V is about 3 (+/-30%), near the value of 2 for a resistor. The paper itself notes that selector-free pulsing raises breakdown and interference risk (p. 7); its answer, nonlinearity, is quantified only in Supplementary Fig. 7.

**Literature.** A passive-crossbar demonstration at larger scale reports half-select handling and array operations [C-001].

**Alternatives.** Single-crosspoint probing hides sneak paths that would matter in array reads.

**Standard practice.** Read margin against array size and disturb tests (P-9).

**Strongest reading.** A 10x10 crossbar layout whose crosspoints can be switched individually without a series element.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Fig. 2a; paper: p. 7; C-001
- **Would settle it:** Read margin of a selected cell with worst-case neighbour patterns, and V/2 or V/3 disturb data.
- **Summary:** Crosspoints switch without series selectors, but no array read margin or disturb test is shown; ON nonlinearity is about 3.

### B-09: Deployment bottlenecks addressed

**Claim (verbatim).** "addressing major bottlenecks that have limited the practical deployment of resistive memories." (Abstract; p. 3)

**Internal evidence.** The named bottlenecks are sneak paths, variability and overshoot. Sneak paths are not measured (B-08), currents spread widely (C-02) and states overlap (D-01).

**Literature.** Passive arrays of 1024 devices with about 98% yield at a DR threshold of 3 are reported [C-001].

**Alternatives.** Single-device behaviour that does not carry to array operation.

**Standard practice.** Array-level read and write with error rates.

**Strongest reading.** Crosspoints in a small array switch without an applied compliance or a series selector (p. 7, Fig. 2), which addresses part of the circuit overhead; array-level bottlenecks are not shown to be solved.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Blocked by:** B-08, D-01
- **Basis:** paper: Figs. 2e, 2f, 3c; paper: p. 7
- **Would settle it:** Array-level write and read-back of patterns with bit error rate.
- **Summary:** Compliance-free single-crosspoint switching is shown; sneak paths are untested and the spread in currents and states is large.

## Group B summary

- Verdicts: 0 Supported, 4 Partially Supported, 1 Unsupported, 1 Contradicted, 2 Cannot Evaluate
- Claims that other groups depend on: B-08
- Registry changes made in this phase: none
