# Review of "Capacitance sensing in bilayer graphene with gate reflectometry"

| | |
|---|---|
| Paper | arXiv:2609.35125, version v2 (30 Sep 2026) |
| Notices on the paper | none found on the arXiv abstract page (checked 2026-12-19) |
| Review | standard; 2026-12-19 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper couples a lumped-element NbTiN LC resonator (about 686 MHz) to the top gate of a dual-gated, graphite-gated BLG/WSe2 device and measures reflection together with four-terminal DC resistance. It claims that the RF signal tracks the displacement-field gap, is less affected by disorder-induced percolation than DC transport, identifies a hBN moiré alignment, gives a gap-to-metal capacitance change of about 6 fF that a capacitance-network model explains, and proposes a two-resonator scheme for layer polarizability, concluding that this "establishes" a scalable, powerful method for topological phases. What holds: the RF response follows the gap line and grows with |D| (B-01); the extracted capacitance change at D = +8.5e8 V/m, 6.4 ± 0.3 fF, matches the geometric screening-to-penetration difference of 5.97 fF to about 10% (D-01); the twist angle of about 1.0° is recomputed correctly (C-01); and the circuit analysis is internally sound. What does not hold as written: the claim that RF is less affected than DC by disorder-driven percolation, because at 686 MHz a lateral resistance of the order of 1/(ωC) ≈ 21.5 kΩ or more (the gapped region is 100-650 kΩ) also lowers the response towards the gap value, and no test separates gap, edge conduction and resistive cutoff (I-1); the RF identification of the moiré alignment (I-2); the statement that the network model explains the origin, since only geometric plateau values are tested (I-3); and the closing claim of an established scalable method for topological phases (I-4). The single most important reason is that a high-frequency capacitance signal in a lossy device cannot by itself tell a thermodynamic gap from poor electrical connection to the contacts, and the paper's central comparison with DC rests on that distinction.

**In plain language.** The authors connected a small electrical circuit to one gate of a two-layer graphene device and watched how the circuit's resonance moved as they opened and closed an energy gap with an electric field. The circuit does respond to the gap, and the size of the response matches a simple capacitor picture. The paper goes further than the data allow in saying that this method sees the gap better than ordinary resistance measurements, in saying it identifies a moiré pattern, and in calling it a proven tool for exotic quantum phases: those need extra tests and were measured on only one device.

## 2. What the paper establishes

- The gate-coupled resonator and its circuit are sound (A-01, A-03; Qi ≈ 15.3 and Qc ≈ 16.5 recomputed from the SM formulas).
- The RF magnitude, phase and extracted capacitance follow the n = 0 gap line and its development with |D| (B-01, B-02 to B-04): δf0 ≈ 1.0 ± 0.3 MHz between the two states at the Fig. 2 set-points.
- At D = +8.5e8 V/m the capacitance falls by about 6 fF (6.4 ± 0.3 fF; D-01), consistent with the screening and penetration capacitances computed from the quantum Hall gate capacitances (CT0 = 10.81 fF, Cpen = 4.84 fF; D-07, D-08). This is the strongest result. The paper's own Fig. 4a also reconciles it with the sweep: at the negative-D set-point of Fig. 2 the map gives about 3.5 fF, i.e. 1.4 ± 0.2 MHz against the measured 1.0 ± 0.3 MHz.
- The lever arms (quantum Hall) and the moiré angle ϑm ≈ 1.01° are recomputed correctly (C-01, C-02), and the resistance peaks at ±5e16 m^-2 give 1.07°.
- The two readouts carry different information in the same sweep (B-11), and the double-resonator design is sound as a lumped-model check (E-01, E-02).
- The inversion of S11 into RΣ and CΣ is exact for the circuit; the network Eq. 4 reproduces the Young-Levitov linear response to four digits (ref [54] deep-dive).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The RF-versus-DC comparison does not isolate disorder or percolation (B-07, B-09, B-10)

B-07, B-09 and B-10 are Major; the agreement of the RF diamond with the 70 meV outline (B-08) is Supported and is the observation the issue starts from. The abstract's claim (B-10) is that the RF signal "proves to be less affected by the percolating transport channels caused by sample disorder". What the data show (Fig. 3g-j, S4): at D = -7e8 V/m the DC region above 500 kΩ is a thin sliver (about 15 meV, B-05), whereas the RF phase map shows a region the size of the 70 meV theory outline (B-08). The same diamond is also visible in the DC map with "blurred edges" at lower resistance, so part of the difference is a difference of threshold. Four things are not shown.
First, the signal depends on lateral resistance at this frequency (B-09). At 685.7 MHz a 10.81 fF gate capacitor has ωC = 4.66e-5 S, so ωRC reaches 1 at R* = 21.5 kΩ in a lumped estimate. In the diamond R4P is 100-400 kΩ (650 kΩ at the Fig. 2 insulating point), i.e. ωRC of about 5-30; when ωRC ≫ 1 the BLG cannot exchange charge with the grounded contacts and the gate sees the series capacitance CT0-CBLG-CB0 = Cpen = 4.84 fF, which is the same value as in a gap. A resistive but ungapped region would therefore also lower the capacitance. The roll-off of a distributed flake is more gradual than the lumped estimate (a uniform RC line contacted at both ends keeps 59% of its capacitance at ωRC = 10 and 26% at 30; Phase 7 calculation; and outside the diamond R4P reads about 20-30 kΩ while the phase stays at its D = 0 baseline), and which resistance enters, and the contact geometry, are not given; so the argument shows that lateral resistance can account for a reduction of the order of the observed 55%, not that the response is cut off sharply at 21.5 kΩ. Ref [55] (Young et al.) shows, for monolayer graphene in a low-frequency two-terminal bridge measurement, that a resistive contribution adds in parallel to the capacitance signal, and checks the capacitive nature of the signal in a magnetic field; no such check is made here. The paper's explanation, that RF "averages the quantum capacitance across the entire gated flake ... not selective to conducting channels" (B-09), is asserted; it is the standard thermodynamic picture of capacitance ([54]: capacitance "probes all states equally"), which holds when ωRC ≪ 1, and at 686 MHz the signal is also selective to the regions that are connected to the contacts.
Second, the reason for the small DC gap is not identified (B-07): disorder-induced percolation is a plausible mechanism ([68]; ref [13] shows that graphite-gated BLG can reach the full gap, so this device must differ), but edge conduction along the etched Hall bar (cited in the paper's own introduction; [47] reports that edge conduction caps the Hall-bar resistance of gapped graphene at a few resistance quanta, below the 0.65-1 MΩ peak here), a parallel path through WSe2 and bias heating are not excluded.
Third, the RF diamond does match the 70 meV outline (B-08; at zero bias the half-depth edges lie within about 0.01e16 m^-2 of its vertices, Phase 7 re-read), but no edge is extracted by a stated rule from either map, and the paper's own text also shows the diamond in the DC map ("a diamond shape with blurred edges"), so the comparison is partly one of threshold.
Fourth, only one device and one temperature are shown.
What stands (narrow form): in this device the RF phase map shows lowered response over a window comparable to the expected gap, wider than the DC > 500 kΩ region.
What would resolve it: the diamond at a second readout frequency or by a low-frequency bridge at the same set-points, the same maps in an edge-free (Corbino) geometry or at higher temperature, and edge contours extracted from DC and RF maps by one rule.

#### I-2: The readout is said to "identify" the moiré alignment, but the alignment is found by DC and quantum Hall data (C-04)

The twist angle and the superlattice density ns come from the Landau fans (Fig. S1) and the resistance peaks. The RF features at nm are faint (a few percent of the baseline in |S11|, Fig. 3c-f), are marked with dashed lines placed from the DC data, and no density or angle is extracted from the RF data. The Conclusion's "reflectometry results are in agreement with ... quantum Hall measurements returning the twist angle" overstates this (C-05). What stands: the RF response shows weak imprints at the DC-defined densities (C-03). What would resolve it: extraction of nm and its uncertainty from the RF data alone.

#### I-3: The capacitance model is said to explain the origin of ΔC, but only geometry is tested (D-06, with D-05, D-07)

The plateaus of Eq. 4 are CT0 = 10.81 fF (screening) and Cpen = 4.84 fF (penetration), set by the quantum Hall gate capacitances and the 0.3 nm interlayer spacing; they do not depend on the compressibility. The 5.97 fF difference is matched by the data to about 10% (D-01), which supports the screening-penetration picture (already used in ref [56] and derived in [54]). The compressibility-dependent parts are not tested: the data transition spans about 2e15 m^-2 against a sharp step, which the paper itself attributes to impurities left out of the calculation (p. 5), so that point is a stated limitation; ν0 and Λ are not stated; the metallic plateau is about 0.5 ± 0.2 fF above the model's upper bound CT0; and at negative D the data reach only about 7 fF (ΔC ≈ 3.5 fF), a shallower lobe that the paper does not discuss and does not compare with Eq. 4, which is shown only at +8.5e8 V/m (Fig. 4a). The authors can fairly reply that "its origin" means the origin of ΔC, which is screening against penetration; the review accepts that for the size of ΔC (5.97 against 6.4 ± 0.3 fF) and withholds it for "comprehensive", for the compressibility terms, and for the attribution of the non-screening state to a gap rather than to lateral resistance. The in-gap level agrees by construction because Cp is fixed to equate it to Cpen (SM p. 15). Because an RC cutoff gives the same asymptote, the plateau agreement cannot alone distinguish a gap from a resistive state (I-1). What would resolve it: a disorder-broadened calculation compared with the transition width and with the -D lobe, with ν0 and Λ given.

#### I-4: "Establishes gate reflectometry as a highly scalable and powerful methodology for ... topological phases and internal charge dynamics" (F-01)

One device is shown. No topological phase is probed; layer polarizability is a calculation (E-01, E-02) and CdB is not measured; scalability rests on a wire-bonded off-chip inductor and on a statement that on-chip resonators "can be" scalable; no capacitance resolution or noise figure is given. What stands: gap and capacitance sensing in one BLG/WSe2 device with a simultaneous DC reference. What would resolve it: a second device, a correlated or topological state, a stated capacitance resolution, and a measured CdB.

## 4. Minor and cosmetic points

- D-03 (Contradicted, Minor): the discrepancy between the 2.3 MHz predicted for 6 fF and the 1 MHz observed is attributed to loss. SM Fig. S7 and Eq. 1 give the same shift as Eq. 2 at RΣ ≈ 4 kΩ (recomputed 2.33 MHz; 2.45 MHz with the 4.1 → 3.8 kΩ change), so loss does not reduce it. The cause is the comparison of ΔC at +8.5e8 V/m with a sweep at negative D, where Fig. 4a shows ΔC ≈ 3.5 fF (D-02).
- D-04: the S11 calibration, the tolerance of Cc and an uncertainty on ΔC are not given; the sensitivity of ΔC to Cc ±10% is -17%/+19%, to a 5° phase offset about ±7%, to a 10% gain error about ±11% (Phase 7 recomputation). The phase baseline differs between Fig. 3e,f (+30°), 3h (about -70°) and 3j.
- D-05: Cp = 381.7 fF is chosen to fit the in-gap level (stated in the SM).
- D-10: the loss changes from RΣ = 4.1 to 3.8 kΩ (8% more loss) in the gap, opposite to the sign a series-resistance device loss predicts (at most 5.8 µS in the metallic state against a 19 µS change), while the SM says the loss is "reduced".
- A-04: the gate capacitances rest on an undefined area (Aflake = 14.7 µm²) and are 36-41% below the dielectric estimates.
- B-05: the 15 meV DC gap depends on an unstated threshold and bias convention.
- C-05 and E-04: prospects (twistronic applications; charge-flavor measurements) with no test.
- E-03: Π is about -0.09 in the gap for the measured gate capacitances while the Fig. 5 caption says about 0.
- A-05 (Cosmetic): [S1] is a spin Hall magnetoresistance paper cited for dry transfer.
- Notation: Eq. 4 uses "∥" for the reciprocal sum (series for capacitors), contradicting the stated "parallel"; Eq. S27 has a term with the wrong units; "me" in ν0 is not defined; Fig. S6b's colour scale tops at 4.0 kΩ against 4.1 kΩ in the text; Cp ≈ 385 fF (Sec. II) against 381.7 fF (Sec. V); [24], [40], [45] and [57] are given without identifiers.

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

Opened and read in full (arXiv versions): [54] Young and Levitov (supports; the network is taken correctly, Eq. 4 verified against its linear response), [56] Maji et al. (supports in part: same gate-coupled screening/penetration picture on BLG, the paper's own method is a different circuit), [13] Icking et al. (supports in part: gap magnitude, subgap states in other devices), [68] Rossi and Das Sarma (supports in part: a possible mechanism, edge modes considered as an alternative), [57] An et al. (supports in part), [55] Young et al. (supports in part), [66] Ahmed et al. (supports). [S1] (abstract only) does not support the sentence it is cited for. Opened in Phase 7 (C-009 to C-017): [58], [62] (cryogenic capacitance bridge; support F-03), [59] (RF tank circuit at the source contact; supports F-03), [61] (low-frequency AC capacitance; supports F-03 loosely), [67] (moiré-wavelength formula inverts to the SM's Eq. S4; supports C-01, C-02), [47] (edge conduction in Hall-bar gapped graphene; abstract), [2] (abstract), [69] (abstract), [S3] (abstract). Not opened: the other background references of the paper's list, on which no statement of this review depends. The records of all listed sources were checked against arXiv or Crossref; the year of [55], [58], [59] and [62] differs only as arXiv posting year against journal year.

## 7. Methods

- Resonator circuit: sound; no tolerance on Cc, no uncertainty on L; Qi, Qc computed (Topic 1).
- S11 calibration and inversion: exact for the circuit; calibration not described (Topic 2).
- Sweeps against maps: consistent once like set-points are compared (Topic 3).
- DC against RF: no frequency dependence, no edge-free geometry; lumped ωRC = 1 at 21.5 kΩ, gradual roll-off in a distributed flake (Topic 4).
- Network model: correct linear response; plateaus geometric; compressibility untested (Topic 5).
- Gate capacitances and D: lever arms good; area undefined; Eq. S27 units (Topic 6).
- Moiré angle: sound (Topic 7). Statistics and availability: one device, no uncertainties, data on request (Topic 8). Double-resonator design: sound in the lumped model (Topic 9).

## 8. What would settle the open questions

Smallest set that resolves the Major issues is marked ★.
1. ★ Frequency dependence (second readout frequency or a low-frequency bridge) of the gap response at the same (n, D, Vbias) set-points, with an RC analysis (I-1, I-3).
2. ★ Temperature dependence of the peak resistance and bias diamond, or an edge-free (Corbino) device (I-1).
3. ★ Edge contours of the RF and DC diamonds extracted by one rule, with the gap and its uncertainty from each (I-1).
4. S11 calibration, Cc tolerance and an uncertainty budget for ΔC; sweeps and map at the same (n, D) (D-01, D-03, D-04).
5. The RF-only extraction of nm and ϑm with uncertainty (I-2).
6. The disorder-broadened model compared with the transition width and with the -D lobe; ν0 and Λ given (I-3).
7. A second device, a capacitance-resolution figure and a measured bottom-gate capacitance (I-4, E-01).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: "The microwave readout reliably tracks the opening of a displacement field-induced band gap in the device." | established |
| B-10: RF "less affected by the percolating transport channels caused by sample disorder" | established in part |
| C-04: "we use the gate based readout to identify a small-angle alignment" | established in part |
| D-01: "device capacitance decrease of ΔC ≈ 6 fF in the gapped region" | established |
| D-06: "a comprehensive capacitance network model to explain its origin" | established in part |
| E-01: the double-resonator scheme "capable of" extracting the layer polarizability | established |
| F-01: "establishes gate reflectometry as a highly scalable and powerful methodology" | established in part |
| F-02: "an alternative readout method based on gate reflectometry" | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | probe capacitance via top-gate LC resonator | 1 | Supported | none | High |
| A-02 | L = 61 nH | 1 | Supported | none | Medium |
| A-03 | Qi ≈ 15, Qc ≈ 17, RΣ ≈ 4 kΩ | 1 | Supported | none | High |
| A-04 | gate capacitances from quantum Hall | 1 | Partially Supported | Minor | Medium |
| A-05 | dry transfer [S1] | 1 | Unsupported | Cosmetic | High |
| B-01 | RF tracks the gap | 2 | Supported | none | High |
| B-02 | δf0 ≈ 1 MHz | 1 | Supported | none | High |
| B-03 | f up means C down | 1 | Supported | none | High |
| B-04 | magnitude up, phase down in the gap | 1 | Supported | none | High |
| B-05 | DC gap 15 meV | 1 | Partially Supported | Minor | Medium |
| B-06 | theory gap 70 meV | 1 | Supported | none | Medium |
| B-07 | reduction attributed to disorder | 2 | Unsupported | Major | Medium |
| B-08 | RF diamond aligns with theory | 2 | Supported | none | Medium |
| B-09 | RF uniform by averaging | 2 | Unsupported | Major | Medium |
| B-10 | RF less affected by percolation | 2 | Partially Supported | Major | Medium |
| B-11 | complementary information | 1 | Supported | none | Medium |
| C-01 | twist angle 1° | 1 | Supported | none | High |
| C-02 | moiré superlattice | 1 | Supported | none | High |
| C-03 | RF sensitive to superlattice | 1 | Supported | none | Medium |
| C-04 | readout identifies alignment | 2 | Partially Supported | Major | Medium |
| C-05 | effective for twistronics | 1 | Unsupported | Minor | Medium |
| D-01 | ΔC ≈ 6 fF | 2 | Supported | none | Medium |
| D-02 | 2.3 MHz is almost twice the shift | 1 | Partially Supported | Minor | Medium |
| D-03 | attributed to loss | 2 | Contradicted | Minor | Medium |
| D-04 | inversion of S11 | 1 | Partially Supported | Minor | Medium |
| D-05 | agreement with Eq. 4 | 2 | Partially Supported | Minor | Medium |
| D-06 | model explains origin | 2 | Partially Supported | Major | Medium |
| D-07 | penetration and screening confirmed | 2 | Supported | none | Medium |
| D-08 | interlayer capacitance dominates in gap | 1 | Supported | none | High |
| D-09 | RΣ ≈ 4 kΩ, few percent change | 1 | Supported | none | Medium |
| D-10 | gate-dependent RF loss | 1 | Partially Supported | Minor | Medium |
| E-01 | double-resonator scheme | 2 | Supported | none | Medium |
| E-02 | Π opposes P outside the gap | 1 | Supported | none | Medium |
| E-03 | Π ≈ 0 at neutrality | 1 | Partially Supported | Cosmetic | High |
| E-04 | opens a way to charge-flavor measurements | 1 | Partially Supported | Minor | Medium |
| F-01 | establishes a scalable, powerful method | 2 | Partially Supported | Major | High |
| F-02 | alternative readout method | 1 | Supported | none | Medium |
| F-03 | bridge and source-drain capacitance methods | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. F. Young and L. S. Levitov, Capacitance of graphene bilayer as a probe of layer-specific properties, Phys. Rev. B 84, 085441 (2011); arXiv:1105.1801 | full_text | confirmed |
| C-002 | K. Maji et al., Superconducting Cavity-Based Sensing of Band Gaps in 2D Materials, Nano Lett. 24, 4369 (2024); arXiv:2403.05867 | full_text | confirmed |
| C-003 | E. Icking et al., Transport Spectroscopy of Ultraclean Tunable Band Gaps in Bilayer Graphene, Adv. Electron. Mater. 8 (2022); arXiv:2206.02057 | full_text | confirmed |
| C-004 | E. Rossi and S. Das Sarma, PRL 107, 155502 (2011); arXiv:1103.3012 | full_text | confirmed |
| C-005 | S. J. An et al., On-chip superconducting GHz RF reflectometry of the capacitance response in bilayer graphene (2026); arXiv:2606.14431 | full_text | confirmed |
| C-006 | A. F. Young et al., Electronic compressibility of layer-polarized bilayer graphene, Phys. Rev. B 85, 235458 (2012); arXiv:1004.5556 | full_text | corrected |
| C-007 | I. Ahmed et al., Radio-Frequency Capacitive Gate-Based Sensing, Phys. Rev. Appl. 10, 14018 (2018); arXiv:1801.09759 | full_text | confirmed |
| C-008 | J. Kim et al., Spin Hall Magnetoresistance in Metallic Bilayers, Phys. Rev. Lett. 116, 097201 (2016); arXiv:1503.08903 | abstract | confirmed |
| C-009 | E. McCann and M. Koshino, The electronic properties of bilayer graphene, Rep. Prog. Phys. 76, 056503 (2013) ([2]); arXiv:1205.6953 | abstract | confirmed |
| C-010 | M. Yankowitz et al., Emergence of superlattice Dirac points in graphene on hexagonal boron nitride, Nat. Phys. 8, 382 (2012) ([67], [S4]); arXiv:1202.2870 | full_text | confirmed |
| C-011 | M. J. Zhu et al., Edge currents shunt the insulating bulk in gapped graphene, Nat. Commun. 8, 14552 (2017) ([47]); arXiv:1612.05902 | abstract | confirmed |
| C-012 | S. C. de la Barrera et al., Cascade of isospin phase transitions in Bernal-stacked bilayer graphene at zero magnetic field, Nat. Phys. 18, 771 (2022) ([58]); arXiv:2110.13907 | full_text | confirmed |
| C-013 | T. Johmen et al., Radio-Frequency Reflectometry in Bilayer Graphene Devices Utilizing Microscale Graphite Back-Gates, Phys. Rev. Appl. 20, 014035 (2023) ([59]); arXiv:2212.00175 | full_text | confirmed |
| C-014 | E. A. Henriksen and J. P. Eisenstein, Measurement of the electronic compressibility of bilayer graphene, Phys. Rev. B 82, 041412 (2010) ([61]); arXiv:1004.2543 | full_text | confirmed |
| C-015 | B. M. Hunt et al., Direct measurement of discrete valley and orbital quantum numbers in bilayer graphene, Nat. Commun. 8, 948 (2017) ([62]); arXiv:1607.06461 | full_text | confirmed |
| C-016 | X.-Z. Yan and C. S. Ting, Compressibility of interacting electrons in bilayer graphene, Phys. Rev. B 84, 035457 (2011) ([69]); arXiv:1103.5098 | abstract | confirmed |
| C-017 | A. J. Annunziata et al., Tunable superconducting nanoinductors, Nanotechnology 21, 445202 (2010) ([S3]); arXiv:1007.4187 | abstract | confirmed |

## Appendix C: Limits of this review

- Only the arXiv v2 PDF and its SM were read; no published version was found. Values read from plots carry the reading uncertainties given in 00_extraction.md; the colour-bar readings along n ≈ 0 of Fig. 4a (used for the negative-D capacitance drop) are good to about ± 0.3 fF.
- The raw data were not available; the |S11| calibration and the exact set-point (n, D) of Fig. 2 are not given, so the like-for-like check of the 1 MHz shift against Fig. 4a is approximate (the D of the set-point was recomputed from the lever arms as 6.2e8 V/m in magnitude; the paper marks it at -7e8).
- Several calculations (frequency shifts, sensitivities to Cc and S11 errors, the network check) were done in scratch scripts, not archived with the review; the formulas and input values are given in the text.
- Sources [2], [47], [69] and [S3] were read at abstract level only (Phase 7); the other background references of the paper's list were not opened, and no statement of this review depends on them. The compressibility matrix of S22-S31 was not independently recomputed. The lumped R* = 21.5 kΩ is an order-of-magnitude scale; the roll-off of a real flake depends on contact geometry and on which resistance enters, neither of which is given.
- Ref [56] and [57] are accessed in their arXiv versions; refereed status of [57] was not checked.
