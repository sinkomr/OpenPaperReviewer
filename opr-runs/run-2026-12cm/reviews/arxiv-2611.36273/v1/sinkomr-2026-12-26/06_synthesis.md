# Review of "Wafer-Scale Route to Quantum-Sensitive Graphene: Making Every CVD Graphene Surface an Ultrasensitive Quantum Sensor Without Cleaning or Nanostructuring"

| | |
|---|---|
| Paper | arXiv:2611.36273v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper says polymer and photoresist residue on transferred CVD graphene forms nanodomes that act as room-temperature quantum dots, with Coulomb blockade, pseudomagnetic confinement, a quantized charge-relaxation resistance, microsecond coherence and a 20 ppb catalyst-free hydrogen sensor. The data support that the processed devices carry residue features and that some signals change with drive frequency or gas exposure. They do not establish the quantum claims or the detection limit. The single most important reason: the paper's own current-voltage curves are linear and highly conducting, and its own capacitance (62 fF) gives a charging energy of 2.6 µeV against 26 meV of thermal energy, so Coulomb blockade, on which the other claims build, is not shown and is inconsistent with these numbers.

**In plain language.** The authors say leftover dirt on graphene turns it into a room-temperature quantum sensor. The pictures do show leftover material. The measurements meant to show quantum behaviour are missing, do not match the text, or point the other way, and the hydrogen detection limit has not been demonstrated.

## 2. What the paper establishes

- Processed hourglass devices carry dense raised features, plausibly organic residue (A-01 in its narrower form), and contact scanning flattens them without bringing the channel down to the substrate (A-05).
- The plotted conductance maps have many more features at 200 MHz than at 250-300 MHz (C-09); the plotted trace in Fig. 4 oscillates past 70 µs (D-03). These are statements about the figures, not about their cause.
- The H2 binding energy and dissociation barrier are quoted correctly (F-10).
- A humidity series was run and the large loss of response with humidity is reported (F-09).

## 3. Main problems

### 3.1 Critical

#### I-1: Coulomb blockade is not shown and conflicts with the paper's numbers (C-01, E-03, E-02)

Fig. 5c is essentially linear from -3 to +3 mV with a slope near 0.6-0.7 A/V as labelled (about 17,000 e²/h). Even read as µA/mV it would be about 17 e²/h. No gap or staircase is visible except a bend in one trace. Calculation: e²/C = (1.6e-19 C)²/62e-15 F = 4.1e-25 J = 2.6 µeV; k_B T at 300 K = 25.9 meV. A room-temperature island needs a capacitance of order attofarads. The repeat sweeps of Fig. 5a therefore cannot be read as Coulomb peaks of a nanodome island. Resolution: calibrated stability diagrams with a charging energy, and temperature dependence.

![Fig. 5c of the paper: current against bias at ten points](figures/fig5c.png)

*The traces pass through zero bias without a gap; note the mA scale. From Fig. 5c of Sezen et al., arXiv:2611.36273v1; cropped.*

#### I-2: The RF transport numbers are assumed, not measured (C-02, C-04, C-05, C-03, D-06)

No resistance measurement and no capacitance trace appear anywhere. 1/(2π · 200 MHz · 12.9 kΩ) = 61.7 fF, so the quoted 62 fF follows from assuming R = h/2e² and taking the frequency of the strongest maps. The universal value is a zero-temperature, single-channel result [C-008] observed at millikelvin temperature [C-009]. The frequency dependence in Fig. 3 is not separated from the response of the unreported circuit. Resolution: calibrated complex admittance giving R and C separately.

#### I-3: Room-temperature coherence is not demonstrated (D-01, D-05, D-02, D-04)

One trace, without pulse sequence, readout, power or detuning dependence or instrument control. Its oscillation period is about 0.75 µs, not the stated 66 ns (which is 1/15 MHz); its envelope decays with a 1/e time near 35-40 µs (this review's reading), while the text gives 7-18 µs and the abstract 50 µs for unshown "optimized devices"; the T2-versus-frequency panel the text describes is absent. Published GaAs charge qubits reach about 1-7 ns at dilution-refrigerator temperatures [C-006, C-007]. Resolution: power and detuning dependence, device-removed control, raw data.

![Fig. 4 time trace of the paper](figures/fig4_trace.png)

*Each 5 µs inset contains about seven periods. From Fig. 4 of Sezen et al., arXiv:2611.36273v1; cropped.*

#### I-4: Pseudomagnetic confinement has no measurement behind it (B-05, B-06, B-03, B-01, B-02)

No strain, field or level spectrum is measured; Fig. S1 is a schematic and a simulation without stated method. The Raman argument for concentrated strain uses ratios that disagree with Table S1 (reference D/G 0.91 and 2D/G 1.00 from the table, against 0.55 and 2.23 in the text), and the D band needs a defect [C-010], which smooth strain does not supply. Edge and process damage at the constriction are not excluded. Resolution: tunnelling spectroscopy or strain mapping, and Raman maps.

#### I-5: The hydrogen detection limit and its comparisons (F-02, F-05, F-06, F-07, F-04, F-11)

No noise, σ, blank, repeat or gas calibration is given. 20 ppb is the lowest tested point above a 3σ line of unstated origin (Δf ≈ 1.6); the points jump twentyfold from 15 to 20 ppb, and the paper's own fit would cross that line near 3.5 ppb. Proportionality fits only about 20-100 ppb. No carrier-only control excludes flow, moisture or drift; physisorbed H2 binds with less than 2 k_BT [C-004]. The improvement factor appears as "three orders", "300-fold", "one to three orders" and "250-2000×", and the comparator cited in the main text (ref. 22) is by its title an NO2 study [C-002, not read], and the supplement's source for the same range [C-015] was not read either. Resolution: blank statistics and replicated, calibrated exposures.

![Fig. 5f of the paper: frequency shift against H2 concentration](figures/fig5f.png)

*Compare the points at 10 and 15 ppb with those at 20 ppb and above. From Fig. 5f of Sezen et al., arXiv:2611.36273v1; cropped.*

#### I-6: Generality and scalability claims (G-01, G-03)

One supplier, one process, one chip and no device count cannot support "any CVD graphene surface", and the paper itself says the hourglass geometry is required. The sensor claim depends on the blockade, coherence and detection-limit claims above.

### 3.2 Major

#### I-7: Dewetting on annealing is not shown (A-01)

No image before annealing. The narrower statement, that residue features are present after processing, stands.

#### I-8: The conductance maps and the control are unexplained (C-08, C-07)

Figs. 3d and 4 show a device-shaped hourglass in gate-voltage coordinates (Vg1, Vg2), which the paper does not explain. The control strip in Fig. S4 reads exactly zero conductance with no noise although graphene conducts. Raw data and the processing chain are needed; without them the maps cannot be used as evidence either way.

![Fig. 3d of the paper: conductance against two gate voltages at 200 MHz](figures/fig3d.png)

*The pattern has the outline of the device, but the axes are gate voltages. From Fig. 3d of Sezen et al., arXiv:2611.36273v1; cropped.*

#### I-9: Recovery and lithography statements need narrowing (F-03, G-02)

Recovery appears only in normalized traces at unstated concentration (Fig. S6a). The devices are transferred and photolithographically patterned, so only "no nanolithography is needed to form the features" survives.

## 4. Minor and cosmetic points

- A-02, A-03: 2.7 nm in Fig. 2e is the substrate-to-channel step; 0.12° is incompatible with the feature widths.
- A-04, A-06: persistence through cleaning is not shown by Fig. S2; the XPS fit misses the data.
- B-04: no raised 2800-3200 cm⁻¹ hourglass baseline is visible in Fig. 2b.
- C-06: RC is 0.8 ns, not 5 ns.
- E-01, E-04: sweep offsets (0.3-0.5 mV) exceed the stated 0.3 mV; points 6 and 8 are not tied to domes.
- F-01, F-08, F-09, F-12: trend flat below 20 ppb; humidity dependence not monotonic; no support for "<30 s".
- G-04, G-05: ref. 6 is about silicon vacancies; ref. 18 as printed was not found.
- Figures print "mHz" for MHz and "0 ppa".

## 6. References

Supports, or supports in part: refs. 15, 29, 37, 38, 41 (zero-temperature theory, Raman defect activation, millikelvin charge qubits, H2 adsorption). Does not support: ref. 6 (different defect); Schedin et al. as used in Table S2 for H2. Not found as cited: refs. 18 and 21 (the article numbers belong to unrelated papers); ref. 13 carries the title of a Choi et al. article with different volume and pages; ref. 20 points to an unrelated article [C-017]; ref. 23's title, volume and article number differ from the Boateng review found [C-016]; ref. 17 was not found by search. Could not read: ref. 22. Gabelli et al. (Science 313, 499, 2006), the measurement of the h/2e² resistance, is not cited. Several other records (identifiers chosen by this review, since the paper prints few) match.

## 7. Methods

There is no methods section. Residue imaging on real devices and a humidity series are useful. Calibration, circuit, pulse protocol, gas delivery, uncertainty and device counts are absent; data are available only on request. See `05_methods.md`.

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) Calibrated I-V and bias-gate maps with temperature dependence; admittance data giving R and C; raw pulsed data with power dependence and a device-removed control; blank noise and replicated, calibrated H2 exposures with carrier-only switching.
2. Raw map files with axis definitions and processing.
3. Strain map or tunnelling spectroscopy of a dome.
4. Pre- and post-anneal AFM; corrected Raman ratios; corrected reference list.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Residue dewets into nanodomes on annealing | established in part |
| B-05: Pseudomagnetic confinement from strain | not established |
| C-01: Well-defined Coulomb blockade | contradicted |
| C-02: Crossover to resonant tunnelling near 200 MHz | not established |
| C-04: Quantized charge-relaxation resistance | not established |
| C-05: Discrete capacitance steps | not established |
| D-01: Coherence to room temperature, up to 50 us | not established |
| D-05: Rabi oscillations of two-level systems | not established |
| F-02: Detection limit 20 ± 4 ppb | not established |
| F-03: Reversible with full recovery | established in part |
| F-05: Matches platinum-group-metal sensitivity | not established |
| F-06: Three orders better than catalyst-free graphene | contradicted |
| G-01: Any CVD graphene surface can host islands | not established |
| G-02: No lithography; unpatterned as-grown graphene | established in part |
| G-03: Route to room-temperature quantum sensor on any surface | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Residue dewets into nanodomes on annealing | 2 | Partially Supported | Major | High |
| A-02 | Dome height 2.7 nm | 1 | Contradicted | Minor | High |
| A-03 | Dome slope angle 0.12 degrees | 1 | Contradicted | Minor | Medium |
| A-04 | Domes persist through cleaning | 1 | Unsupported | Minor | High |
| A-05 | AFM sweeping does not remove the material | 1 | Partially Supported | Minor | Medium |
| A-06 | XPS identifies PMMA and photoresist | 1 | Partially Supported | Minor | High |
| B-01 | Raman shows the geometry concentrates disorder and strain | 2 | Unsupported | Major | High |
| B-02 | Reference spot has lowest D/G and highest 2D/G | 1 | Contradicted | Major | High |
| B-03 | D band attributed to strain, not damage | 3 | Unsupported | Major | Medium |
| B-04 | Raised 2800-3200 cm-1 baseline | 1 | Contradicted | Minor | Medium |
| B-05 | Pseudomagnetic confinement from strain | 3 | Unsupported | Critical | High |
| B-06 | Hourglass geometry is required | 3 | Unsupported | Major | High |
| C-01 | Well-defined Coulomb blockade | 3 | Contradicted | Critical | High |
| C-02 | Crossover to resonant tunnelling near 200 MHz | 3 | Unsupported | Critical | High |
| C-03 | Island capacitance 62 fF | 2 | Unsupported | Major | High |
| C-04 | Quantized charge-relaxation resistance | 3 | Unsupported | Critical | High |
| C-05 | Discrete capacitance steps | 3 | Unsupported | Critical | High |
| C-06 | Charge-relaxation time of 5 ns | 1 | Contradicted | Minor | High |
| C-07 | Control strip shows no modulation | 2 | Unsupported | Major | Medium |
| C-08 | Maps reveal the hourglass transport geometry | 3 | Unsupported | Major | High |
| C-09 | Features strongest at 200 MHz, weak at 250-300 | 1 | Supported | none | High |
| D-01 | Coherence to room temperature, up to 50 us | 3 | Unsupported | Critical | High |
| D-02 | Oscillation period 66 ns at 15 MHz | 1 | Contradicted | Major | Medium |
| D-03 | Oscillations persist beyond 70 us | 2 | Supported | none | Medium |
| D-04 | T2 exponential in drive frequency | 2 | Unsupported | Major | High |
| D-05 | Rabi oscillations of two-level systems | 3 | Unsupported | Critical | High |
| D-06 | Phase-coherent single-channel transport | 3 | Unsupported | Major | High |
| E-01 | Two sweeps reproduce peak positions | 1 | Partially Supported | Minor | Medium |
| E-02 | Stationary confinement potential | 3 | Unsupported | Major | High |
| E-03 | I-V curves show blockade and steps | 3 | Contradicted | Major | High |
| E-04 | Points 6 and 8 are individual islands | 2 | Unsupported | Minor | High |
| F-01 | Resonance shifts with H2 | 2 | Partially Supported | Minor | Medium |
| F-02 | Detection limit 20 ± 4 ppb | 3 | Unsupported | Critical | High |
| F-03 | Reversible with full recovery | 2 | Partially Supported | Major | Medium |
| F-04 | Linear power law | 2 | Partially Supported | Major | Medium |
| F-05 | Matches platinum-group-metal sensitivity | 3 | Unsupported | Critical | High |
| F-06 | Three orders better than catalyst-free graphene | 3 | Contradicted | Critical | Medium |
| F-07 | Best prior catalyst-free graphene limit 5-40 ppm | 1 | Unsupported | Major | Medium |
| F-08 | Sensitivity falls monotonically with humidity | 1 | Contradicted | Minor | High |
| F-09 | Operative across humidity range | 2 | Partially Supported | Minor | Medium |
| F-10 | H2 physisorbs, high dissociation barrier | 1 | Supported | none | High |
| F-11 | Physisorbed H2 dipole shifts the resonance | 3 | Unsupported | Major | High |
| F-12 | Response time under 30 s | 2 | Unsupported | Minor | Medium |
| G-01 | Any CVD graphene surface can host islands | 3 | Unsupported | Critical | High |
| G-02 | No lithography; unpatterned as-grown graphene | 2 | Partially Supported | Major | High |
| G-03 | Route to room-temperature quantum sensor on any surface | 3 | Unsupported | Critical | High |
| G-04 | Alkene-terminated divacancies sense under ambient conditions | 1 | Unsupported | Minor | High |
| G-05 | Room-temperature records cited | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Widmann et al. 2015 | full_text | confirmed |
| C-002 | Chung et al. 2012 | metadata | unverified |
| C-003 | Ngo et al., Nat. Commun. | abstract | confirmed |
| C-004 | Costanzo et al. 2012 | abstract | confirmed |
| C-005 | Wang et al., ACS Sens. 2024 | abstract | confirmed |
| C-006 | Hayashi et al. 2003 | full_text | confirmed |
| C-007 | Petersson et al. 2010 | full_text | confirmed |
| C-008 | Nigg et al. 2006 | full_text | confirmed |
| C-009 | Gabelli et al. 2006 | full_text | confirmed |
| C-010 | Ferrari and Basko 2013 | full_text | confirmed |
| C-011 | Choi et al., RSC Adv. 2017 | metadata | unverified |
| C-012 | Park et al., Sens. Actuators B | metadata | unverified |
| C-013 | Acharyya et al., Sens. Actuators B | metadata | unverified |
| C-014 | Schedin et al. 2007 | full_text | confirmed |
| C-015 | Tang et al. 2025 | metadata | unverified |
| C-016 | Boateng et al. 2023 | metadata | unverified |
| C-017 | Zhao et al., Phys. Rev. B 91, 035419 | metadata | unverified |

## Appendix C: Limits of this review

- Ref. 22 and supplement ref. 12, the two sources for the graphene comparator, were not read; C-002 and C-015 are unverified.
- Refs. 8, 9, 14, 32, 33, 43-46 were checked as records only; no verdict rests on their content.
- "Not found" means Crossref, DOI-record and, for refs. 17 and 21, web searches gave nothing; it does not prove non-existence.
- arXiv preprints, not published versions, were read for C-001, C-006 to C-010 and C-014; for the long review C-010 only the parts on D-peak activation and strain.
- Figure values were read from rendered pages (about ±15 % on log plots).
- No raw data, code or methods section was available.
