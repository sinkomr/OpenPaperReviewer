# Review of "A Vertically Stacked Semiconductor Spin Qubit Array"

| | |
|---|---|
| Paper | arXiv:2612.15143v1 (9 December 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports hole spin qubits in two stacked germanium wells: vertical Pauli spin blockade, coherent shuttling within and between layers, single-qubit benchmarking at four sites, and g-tensors that differ between layers and with hole number. The core demonstrations hold. The main problem is that the deposited data behind the lower-layer D4L benchmarking panel (Fig. 3i) match a run at a different field orientation, gate voltages, drive and sequence count from those of the other panels and from what the paper states. Three further points need narrowing: the opening priority statement, given what the paper's reference 29 already reported; the attribution of the larger out-of-plane g-factor in the lower layer to weaker confinement; and the case for hole occupancy as a control knob for hopping gates.

**In plain language.** The authors built a chip with quantum bits on two floors and showed they can read them and move them between floors. Those results are well supported. One of the four accuracy numbers comes, according to the deposited files, from a measurement made under different settings from the ones described. Some of the explanations and forward-looking statements go further than the data.

## 2. What the paper establishes

- Four sites in two layers host driven, read-out hole spins, two at a time, with virtual-gate loading of the lower dots (A-01, A-02, A-03).
- Vertical Pauli spin blockade initializes and reads spin parity (B-01, B-02).
- Coherent transfer of spin superpositions within and between wells, with Ramsey and spectroscopy in agreement, spectator-spin controls and ramp-time calibrations (C-01, C-02, G-02). The transferred fraction between layers is not quantified.
- Residual inter-layer exchange below a bound of tens of kHz, with finite exchange at large detuning; tunable intra-layer exchange in both layers (C-03, C-04).
- Layer-dependent gz (about 6.8 upper, 10.6 lower) and g-tensors that change with hole number; the gz values recompute from the tabulated G matrices (D-01, D-02, D-06, F-01).
- Dephasing times of 3.6 to 10.4 µs and 73Ge modulation of the echo (E-04, E-06).
- Data and code are public, and the raw files carry enough metadata to check the experimental settings.
- "Candidate platform" is a proportionate conclusion (G-03).

## 3. Main problems

### 3.2 Major

#### I-1: The D4L benchmarking run does not match the stated conditions (E-01, E-02, E-03)

SI 5 states that voltage and field conditions are identical for all single-qubit benchmarking (20 mT, θ = 90.75°, ϕ = -30°). In the Zenodo record [C-001], the figure script assigns to Fig. 3i the file with uuid 1773238867869255110. Its contents:

| Setting | D4L file behind Fig. 3i | Stated or other sites |
|---|---|---|
| Title and date | "Vertical PSB vs ramptime", 2026-03-11 | RB files, 2025-12-15/16 |
| Magnet (x, y, z), mT | 0.0, 0.0, 20.0 | December Ramsey files: 10.0, 0.3, 17.3 (ϕ = -30°, as stated) |
| Field in the paper's frame | θ = 90.0°, ϕ = 0° | θ = 90.75°, ϕ = -30° |
| DC gate settings | 31 of 35 differ, by up to 311 mV | identical in the seven December files |
| Drive frequency | 98.62 MHz | Table S3 D4L: 72.58 MHz |
| X90 pulse | 270 ns, amplitude 8 | Table S3 amplitude 15; December D4L Ramsey 1728 ns |
| Sequences × shots | 5 × 600 | SI 5.4: 10 × 400 |

Refitting the stored fractions gives FC = 0.9819, matching the 0.982 of Fig. 3i, so this is the plotted run. It may be D4L at another operating point, but the file does not establish which dot was driven: reviewer fits to the record's resonance data reproduce all four December drive frequencies, yet do not give 98.6 MHz for D4L at the March field (52 or 70 MHz, depending on the tensor set; gate voltages may account for this). The 99% for D4L is therefore not shown at the stated operating point, and the layer comparison rests on the D3/D3L pair alone. Resolution: benchmark D4L at the Table S3 setting, or state the dot and conditions of Fig. 3i. The authors' analysis package was not run.

#### I-2: The priority statement omits what reference 29 reported (G-01)

The abstract says semiconductor spin qubits "have so far been limited to a single plane". Reference 29 [C-002], cited in the introduction only for a three-dimensional array, reports coherent spin control in a germanium double-well array (T2* = 2.31 µs) and hopping-induced spin rotations by shuttling between the wells. What is new here (vertical readout, both kinds of shuttling, per-site characterization) stands. Resolution: say what [29] showed and what this paper adds.

#### I-3: The cause of the larger lower-layer gz is not isolated (D-04, D-07)

One heterostructure is measured, in which well width, gate distance, strain, field and dot size differ together. The model has 14 parameters for 9 quantities, its exact fits use a larger strain splitting in the lower well (15-30 meV) than the upper (6-13 meV), the fit requires the lower dot to be at least as wide laterally as the upper, and no run varies width or gate distance alone. A rough infinite-well estimate by the reviewer (speculative) gives a confinement heavy-light splitting of about 64 meV at 10 nm and 25 meV at 16 nm, which in the SI's own trend (smaller splitting, lower gz) would push the other way; a finite well and field could change this. So neither "weaker confinement" nor width and gate proximity as design tools is shown. Resolution: single-variable model runs, or stacks differing in one variable.

#### I-4: Occupancy as a knob for hopping gates is shown only in part (F-05, F-06)

The rotation of the in-plane axes between three and five holes is large (68-83° in four dots; 75.6° for D4 at a second voltage setting), and neighbours change by a few percent at most. But: no dephasing time or gate fidelity is given at three or five holes (a Rabi trace at three holes and EDSR tracking show the spins can be driven), and blockade contrast falls from 0.85 to 0.39; the D4 axis at fixed occupancy moves by tens of degrees between voltage settings (five holes: 96.3° in Table S6, 53.7° in Table S9), so occupancy alone does not fix it; and the misalignment angle β assumes the two dots' spin bases are not rotated relative to each other, which SI 6.3 states and the main text does not. The in-plane maximum is 39.5°. Resolution: diabatic vertical hopping data at three and five holes, which measure the angle, plus coherence and gate-fidelity data.

## 4. Minor and cosmetic points

- B-03: the identity of the initialized state (|↑↓⟩) is inferred from diabatic passage, not measured.
- B-04: parity selectivity is tested with four states only at (1,1); contrast falls with occupancy.
- C-05: "independently tunable" exchange is not shown; both virtual barriers drive gate B34.
- D-03: in-plane anisotropy ratios differ between layers (1.5-2 against 2.7-2.9).
- D-05: the model fit has more parameters than data.
- E-05: {I, Xπ/2, Zπ/2} cannot average 1.875 primitives (at least 3.1 with positive rotations, 2.2 with ±). The deposited sequences use ±X90, ±Z90 with 2 X pulses per Clifford, so the quoted per-gate numbers are not overstated by this; correct the description.
- F-02, F-03: the orbital assignment rests on a tuned model; cited support [52], [53] concerns out-of-plane g and drive efficiency.
- F-04: neighbours change slightly (D4 axis 2°, gy 0.285 to 0.297 when D3 is loaded).
- F-07: the statement about a thinner barrier is a forecast without data or model.
- Cosmetic: reference 18 has no volume number (online-first).

## 6. References

All 53 main-text references match their records; reference 2 carries a published correction and is background only. Deep-dives: [7], [27], [28] support their use; [29], [52], [53] support in part. [29] is the one that changes a conclusion (I-2). Record matching says nothing about content for references not deep-dived.

## 7. Methods

Sound: charge virtualization, shuttling controls (spectator spin, ramp times), the inter-layer exchange null with bound, public data with instrument snapshots. Gaps: operating-point consistency of benchmarking (I-1), g-tensor uncertainties that exclude setting-to-setting variation, an underdetermined model, one device.

## 8. What would settle the open questions

1. D4L benchmarking at the stated setting, or a statement of the Fig. 3i dot and conditions (smallest set for I-1).
2. Vertical hopping oscillations between D4 and D4L at three and five holes.
3. T2* and benchmarking at three and five holes; repeat tensors at fixed occupancy over voltage settings.
4. Single-variable model runs for well width and gate distance.
5. A rewording of the priority sentence against [29].
6. Exchange of both layers along one barrier sweep.

No finding is rated Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: addressable bilayer array | established |
| B-01: vertical blockade initialization and readout | established |
| C-01: coherent shuttling within and between layers | established |
| D-01: g-tensors depend on layer | established |
| D-02: g-tensors depend on occupancy | established |
| E-01: 99% fidelity at every site | established in part |
| F-06: occupancy as independent control, bilayer and planar | established in part |
| G-01: spin qubits so far limited to one plane | established in part |
| G-02: qubits vertically integrated and routed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Bilayer array | 2 | Supported | none | High |
| A-02 | Layer-independent control | 1 | Supported | none | Medium |
| A-03 | Lower-dot loading | 1 | Supported | none | High |
| B-01 | Vertical PSB | 2 | Supported | none | Medium |
| B-02 | Parity mode | 1 | Supported | none | High |
| B-03 | Diabatic mapping | 2 | Partially Supported | Minor | Medium |
| B-04 | Parity at higher occupancy | 2 | Partially Supported | Minor | Medium |
| C-01 | Coherent shuttling | 3 | Supported | none | High |
| C-02 | Ramsey and EDSR agree | 1 | Supported | none | High |
| C-03 | Inter-layer exchange null | 1 | Supported | none | High |
| C-04 | Tunable exchange | 2 | Supported | none | High |
| C-05 | Independent tunability | 2 | Unsupported | Minor | High |
| D-01 | Layer dependence | 2 | Supported | none | High |
| D-02 | Occupancy dependence | 2 | Supported | none | High |
| D-03 | Similar anisotropy | 1 | Partially Supported | Minor | High |
| D-04 | gz from weaker confinement | 2 | Unsupported | Major | Medium |
| D-05 | Model reproduces tensors | 2 | Partially Supported | Minor | High |
| D-06 | Layer gap above spread | 1 | Supported | none | High |
| D-07 | Design tools for gz | 2 | Unsupported | Major | Medium |
| E-01 | 99% at every site | 2 | Partially Supported | Major | Medium |
| E-02 | Identical conditions | 1 | Contradicted | Major | High |
| E-03 | No layer dependence | 2 | Partially Supported | Major | Medium |
| E-04 | Dephasing times | 1 | Supported | none | High |
| E-05 | Gate set and 1.875 | 1 | Contradicted | Minor | High |
| E-06 | 73Ge modulation | 1 | Supported | none | Medium |
| F-01 | Rotation 3h to 5h | 2 | Supported | none | High |
| F-02 | px and py attribution | 2 | Partially Supported | Minor | Medium |
| F-03 | Model sequence | 2 | Partially Supported | Minor | High |
| F-04 | Neighbours unchanged | 2 | Partially Supported | Minor | High |
| F-05 | β approaching 45° | 2 | Partially Supported | Major | Medium |
| F-06 | Occupancy as control | 3 | Partially Supported | Major | Medium |
| F-07 | Thinner barrier forecast | 2 | Unsupported | Minor | Medium |
| G-01 | Limited to one plane | 3 | Partially Supported | Major | Medium |
| G-02 | Vertical integration | 3 | Supported | none | High |
| G-03 | Candidate platform | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zenodo record 10.5281/zenodo.24971196 | full_text | confirmed |
| C-002 | Tidjani et al., arXiv:2512.01634 | full_text | confirmed |
| C-003 | Epstein et al., arXiv:1308.2928 | full_text | confirmed |
| C-004 | Wang et al., arXiv:2402.18382 | full_text | confirmed |
| C-005 | Ivlev et al., arXiv:2401.07736 | full_text | confirmed |
| C-006 | Sommer et al., arXiv:2602.09913 | full_text | confirmed |
| C-007 | John et al., arXiv:2412.16044 | full_text | confirmed |
| C-008 | Tidjani et al., arXiv:2305.14064 | full_text | confirmed |
| C-009 | Zwerver et al., Nat. Electron. 5, 184 (paper ref. [2]) | metadata | unverified |
| C-010 | Ono et al., Science 297, 1313 (ref. [32]) | metadata | unverified |
| C-011 | Blumoff et al., PRX Quantum 3, 010352 (ref. [33]) | metadata | unverified |
| C-012 | Seedhouse et al., PRX Quantum 2, 010303 (ref. [34]) | metadata | unverified |
| C-013 | Kelly et al., Nat. Electron. 9, 1089 (ref. [35]) | metadata | unverified |
| C-014 | van Riggelen-Doelman et al., Nat. Commun. 15, 5716 (ref. [37]) | metadata | unverified |

The verification status is "partial" because C-009 to C-014, named through the paper's reference numbers, were checked as records only. No verdict or severity rests on them.

## Appendix C: Limits of this review

- The authors' analysis package was not installed or run; published fit values and thresholds were not regenerated. Raw-data statements come from reading eight Figure 3 files of the Zenodo record and refitting stored fractions.
- December benchmarking files hold no magnet readings; magnet values are those stored in each file's instrument snapshot.
- The reviewer's g-tensor fits to the record's resonance points are a consistency check, not a reproduction of the authors' fits.
- Supplementary Video 1 was not viewed.
- Deep-dived references [7], [27], [28], [29], [52], [53] were read as arXiv versions; published versions were not opened.
- The infinite-well estimate in I-3 is a rough reviewer calculation, not a model of this device.
