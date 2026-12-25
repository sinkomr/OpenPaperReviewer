# Group E

### E-01: Percolation established as the mechanism

**Claim (verbatim).** "we establish classical percolation as the underlying mechanism"

**Internal evidence.** Three lines are offered. Hall collapse: measured only at 2.0 V and above, far from the 1.4 V onset, and expected from gate electrostatics (B-02, B-04). Ea zero: an apparent slope with Ea below kT (C-02, C-03). Scaling: t set by a scan limit (D-01 to D-04). Fig. 3 is a schematic. No spatial measurement and no comparison with a competing model is made.

**Literature.** Percolation analyses in [15] and [16] rest on near-threshold σ(n) fits with free threshold [C-001, C-003]. Band tails in such devices are expected [C-010].

**Alternatives.** Thermally broadened band-tail conduction in a uniform-on-average channel, strong-to-weak localization crossover, or contact and screening effects would give the same kind of data; none is tested.

**Standard practice.** Establishing a mechanism needs a discriminating test (P-6, P-9, P-10).

**Strongest reading.** The data are compatible with disorder-affected conduction onset, including percolation. They do not establish it.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** Medium
- **Basis:** paper: Figs. 2, 4, S3-S6
- **Would settle it:** Near-threshold σ(n) at low T with free threshold and exponent, magnetoresistance or temperature tests against alternatives, and a device series with varied disorder.
- **Summary:** None of the three lines discriminates percolation from other disorder-related onset.

### E-02: Hall collapse as direct evidence (title)

**Claim (verbatim).** "Hall-Density Collapse as Direct Evidence for Percolative Conduction Onset in Monolayer MoS2 Transistors"

**Internal evidence.** The Hall data used lie at Vg of 2.0 V and above (ns about 1-3 x 10^13), well above VMIT = 1.4 V and nc. The paper says Hall signals there are unreliable near onset. A temperature-independent ns = C(Vg - V0)/q is the ordinary behaviour of a gated channel and follows from metallic, activated-tail or percolative pictures alike.

**Literature.** [16] used Hall data to calibrate density, not as evidence of percolation itself [C-003].

**Alternatives.** Capacitive charging above threshold explains the collapse fully. That the collapse follows Vg and not Vg - Vth, and that some charge near onset may be localized (B-05), do not single out percolation: band-tail filling gives both.

**Standard practice.** Direct evidence would probe the onset region or spatial connectivity (P-20).

**Strongest reading.** The Hall data calibrate the gate capacitance in the on state.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Fig. 2(a), S4
- **Would settle it:** Hall or capacitance data through the transition showing a signature that only percolation predicts.
- **Summary:** The collapse is measured far above onset and is what gate electrostatics predicts.

### E-03: Dielectric disorder is the key parameter

**Claim (verbatim).** "These findings identify dielectric-interface disorder, rather than channel quality alone, as the key parameter governing device turn-on."

**Internal evidence.** No experiment varies the dielectric material or interface while holding the channel fixed, or measures channel quality. All four devices use MOCVD MoS2 with HfO2; they differ in thickness and gating. Table S1 shows no systematic trend of Ea,max or VMIT with thickness.

**Literature.** [31] calculates interface-induced potential non-uniformity for WS2 and names surface inhomogeneity as limiting [C-005] (abstract); it is not a measurement on these devices. [26] compares stress stability on hBN and HfO2 [C-004].

**Alternatives.** Grain boundaries, sulfur vacancies, transfer residue and contacts are not excluded.

**Standard practice.** A 'rather than' claim needs both factors varied (P-5).

**Strongest reading.** Dielectric-interface disorder is a plausible contributor.

- **Headline:** yes
- **Verdict:** Unsupported
- **Severity:** Critical
- **Confidence:** High
- **Basis:** paper: Abstract, Table S1
- **Would settle it:** Devices with the same MoS2 on different dielectrics and different MoS2 quality on the same dielectric.
- **Summary:** No measurement separates dielectric disorder from channel disorder.

### E-04: Large activation barriers

**Claim (verbatim).** "The extracted activation barriers reach values substantially exceeding room-temperature thermal energies, indicating that disorder-driven conduction onset remains relevant well beyond cryogenic transport."

**Internal evidence.** Primary device: Fig. S3(b) shows 147 meV at 0.5 V, but Ea is 35 meV at 0.7 V and at or below 20 meV from 0.75 V up. The large values are deep in subthreshold, below the 6 K Vth of 1.09 V, where an Arrhenius slope at fixed Vg includes the temperature shift of the transfer curve. Secondary-device values of 57-121 meV are not plotted (F-03).

**Literature.** Not needed.

**Alternatives.** Ordinary thermally activated subthreshold conduction (Fermi level below the band edge) gives Ea growing steeply as Vg decreases, with no disorder.

**Standard practice.** Show the fits behind the large values and separate band-edge activation from disorder barriers (P-6).

**Strongest reading.** The primary device has apparent activation energies up to about 147 meV in deep subthreshold. That they measure the disorder landscape, or matter for on-state operation at room temperature, is not shown.

- **Headline:** yes
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: Figs. 2(b), S3(b)
- **Would settle it:** Arrhenius plots for 0.5-0.75 V and for all devices, compared with a disorder-free subthreshold model.
- **Summary:** Large values exist only deep in subthreshold, where activation need not reflect disorder.

### E-05: Comparison with first-principles fluctuations

**Claim (verbatim).** "These values are of the same order of magnitude as oxide-induced electrostatic potential fluctuations predicted by first-principles calculations of TMD/oxide interfaces"

**Internal evidence.** No values from [31] are quoted.

**Literature.** The abstract of [31] reports non-uniform potential at WS2/amorphous Al2O3 and HfO2 interfaces but gives no amplitude [C-005]. Full text was not accessed. The system is WS2, not MoS2.

**Alternatives.** Not applicable.

**Standard practice.** A numerical comparison states both numbers (P-12).

**Strongest reading.** Interface-induced potential non-uniformity has been predicted for TMD/oxide stacks.

- **Headline:** no
- **Verdict:** Cannot Evaluate
- **Severity:** Minor
- **Confidence:** Low
- **Basis:** C-005
- **Would settle it:** Quote the calculated amplitude and its location in [31].
- **Summary:** The amplitudes being compared are not given and the source text was not reached.

### E-06: Three voltage scales

**Claim (verbatim).** "These voltages correspond to the onset of measurable current, percolative metallic conduction, and reliable Hall transport, respectively, demonstrating that threshold behavior in realistic TMD transistors cannot be fully captured by Vth alone."

**Internal evidence.** With constant-current Vth, 0.41-1.09 V < 1.4 V < 2.0 V holds. VHall is set by Hall noise, as the paper says. 'Percolative' metallic conduction at 1.4 V rests on C-03. With extrapolated Vth the first inequality reverses (A-06).

**Literature.** Not needed.

**Alternatives.** The scales can reflect three measurement criteria and need not be stages of one physical transition.

**Standard practice.** Definition dependence should be stated (P-8).

**Strongest reading.** A 1 nA threshold, a zero of the high-temperature slope and a Hall noise limit occur at different gate voltages; a single Vth does not describe all three.

- **Headline:** no
- **Verdict:** Partially Supported
- **Severity:** Major
- **Confidence:** High
- **Basis:** paper: p. 6, Figs. 1, S1, S2
- **Would settle it:** Show the ordering under alternative definitions and verify the percolative character of 1.4 V.
- **Summary:** Three operational voltages differ; the percolative meaning and definition independence are not shown.

### E-07: No quantum phase transition required

**Check.** A limited statement: the data do not demand a quantum transition. No quantum-critical scaling is attempted, so none is excluded either; the paper's next sentences leave the question open.

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Medium
- **Summary:** A modest statement; the paper does not claim to exclude a QPT.

### E-08: nc as figure of merit

**Claim (verbatim).** "nc may serve as a useful figure of merit for device and dielectric co-optimization, since it directly reflects the disorder landscape governing low-density transport"

**Internal evidence.** nc is an extrapolated gate charge (B-08) at a voltage whose interpretation is open (C-03). No link between nc and any device figure or disorder measure is shown across devices; nc is not reported for the other three.

**Literature.** Not needed.

**Alternatives.** nc also includes fixed charge and work-function offsets through V0.

**Standard practice.** A figure of merit is shown to track performance or disorder (P-10).

**Strongest reading.** It is a proposal worth testing.

- **Headline:** no
- **Verdict:** Unsupported
- **Severity:** Minor
- **Confidence:** High
- **Basis:** paper: p. 6
- **Would settle it:** nc for a device series with known disorder, against mobility or swing.
- **Summary:** Proposed without data relating nc to disorder or performance.

### E-09: Few studies with calibrated densities

**Check.** [16] used Hall-calibrated densities for percolation in Si [C-003]; for TMDs I did not find a counterexample, but no systematic search was made. The statement is hedged ('remains limited').

- **Headline:** no
- **Verdict:** Supported
- **Severity:** none
- **Confidence:** Low
- **Summary:** Hedged statement; no contrary TMD study was checked for exhaustively.

## Group E summary

- Verdicts: 2 Supported, 2 Partially Supported, 4 Unsupported, 0 Contradicted, 1 Cannot Evaluate
- Claims that other groups depend on: E-01
- Registry changes made in this phase: none
