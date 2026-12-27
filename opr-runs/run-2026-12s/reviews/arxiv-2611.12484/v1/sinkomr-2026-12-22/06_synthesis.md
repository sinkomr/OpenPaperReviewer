# Review of "Schottky barrier height modulation and memristive behavior in a mechanically exfoliated MoS2 flake with multiple lateral electrodes"

| | |
|---|---|
| Paper | arXiv:2611.12484v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports three lateral MoS2 devices of different electrode width on one flake, fits thermionic-emission barriers of 63–208 meV, observes hysteretic current–voltage loops to ±15 V, and links the barrier differences to volatile versus non-volatile switching. The loops and their cycle-to-cycle repeatability are shown clearly. The link to barriers is not established: there is one device per width, the sign of the barrier difference between polarities does not track the loop asymmetry, and no barrier was measured in either resistance state. The fitted energies also do not behave like the barriers that limit the current. Retention, which "non-volatile" requires, is not shown for these devices.

**In plain language.** The team built three tiny electronic devices on one sheet of a layered material and found that their resistance depends on the voltage applied before. That memory-like behaviour is visible in the data. The explanation offered, that an energy barrier at the metal contacts controls it, has not been tested. Whether the devices keep their state over time was not measured.

## 2. What the paper establishes

- Device geometry and three distinct low-bias current levels, with current rising as electrode width falls (A-04, B-01).
- Fitted activation energies, reported consistently with the figure (B-08), all below the ideal Ti/MoS2 value, which is expected with Fermi-level pinning (B-11).
- Repeatable hysteresis on all three devices over 50 cycles (C-01, C-07, C-11).
- Device A carries its higher-current branch into the opposite polarity during a sweep (C-02); Device B's branches nearly merge below about −5 V (C-06); Device C's loop is nearly symmetric and A and B are not (C-09).
- Switching windows at +2 V of about 17–29, 7–9 and 1–2 (C-12).

Showing all 50 cycles for each device, and using one flake and one contact process for the comparison, are sound choices.

## 3. Main problems

### 3.1 Critical

#### I-1: Barriers are not shown to cause the switching differences (D-04)

Barrier, electrode width and position change together across only three devices. At negative bias B and C have fitted barriers of 63.6 and 63 meV (Fig. 3a) while their loops are described differently. The authors could reply that B and C differ at positive bias (109, 68.7 meV), and that the difference between each device's two values (about 80, 45, 6 meV) ranks with loop asymmetry. But A's higher value is at negative bias and B's at positive bias, while both carry more current at negative bias at high voltage (Fig. 4d,e). No barrier was extracted in the high or low resistance state, and none was varied independently. A replicated series with the contact barrier changed at fixed geometry would test this.

### 3.2 Major

#### I-2: The fitted energies are not established as contact barrier heights (B-03, B-04, B-06)

Contacts are assumed to dominate without a four-probe or transfer-length test. The 40-fold difference in current per width at equal channel length argues against a uniform channel as the cause, but not against local variation or a channel contribution. Calculation: a thermionic contact with the fitted barriers and A* = 5.4e5 A m⁻² K⁻² would pass 2e3 to 6e4 times the measured current density at 280 K (the gap shrinks only 8.5 times for a 0.6 µm injection length). Fitted prefactors can depart from theory, but none is reported. Assuming similar prefactors for the two polarities, Device B's barriers (63.6 and 109 meV) predict 6.6 times more current at −2 V than at +2 V; Fig. 2a shows about 0.7. For A the prediction is 0.04 and the observation about 0.8. Eqs. 2 and 3 also carry sign errors. A two-junction model with series resistance [C-003], fitted to the full data, would resolve it.

#### I-3: The area trend rests on one device per size (B-07)

The barrier rises with size monotonically at positive bias only; at negative bias B and C coincide. Each width is one device at a different position, so size is confounded with local flake and contact properties. Several devices per width, at randomised positions, would resolve it.

#### I-4: Volatility and non-volatility are inferred from sweeps alone (C-03, C-04, C-17)

No read after removing bias, no sweep rate and no retention for these devices are given. Endurance, cited as confirmation, measures rewriting and not persistence, and the 500-cycle data are for another device and not supplied. Pulse–read measurements on A, B and C would settle it.

#### I-5: Defect mechanism is inferred, not measured (D-01, D-02)

The migration category is assigned from a static barrier reduction relative to the ideal value, which says nothing about how the barrier changes when defects move. Defects and their motion are not measured. Electronic trapping is not excluded.

#### I-6: The case for contact engineering is narrower than stated (D-05)

No interface was engineered; only electrode width and position differ. The data show that devices of different layout on this flake behave differently.

## 4. Minor and cosmetic points

- Flake thickness: the Raman separation (21–22 cm⁻¹) suggests 2–3 layers against a 3.9 nm AFM step (A-01) [C-001].
- Current does not scale with L×W, but lateral top contacts inject over about a transfer length (590 nm reported for undoped MoS2 contacts, C-004), not over L = 5.1 µm. Current per width still differs about 40 times, so the hedged statement survives with a caveat (B-02).
- The defect-concentration explanation is a stated possibility; no concentration is measured, and it is inferred from the behaviour it explains (D-03).
- A1g is 406 cm⁻¹ in the text and about 404.8 cm⁻¹ in Fig. 1d (A-02).
- Peak fits do not show crystal quality; the PL B/A ratio near 0.8 does not favour it (A-03).
- Table 1 could be checked only in part (A-05).
- "Endurance as large as 10³" understates cited Ref. [17], which reports 10⁷ (A-06).
- Fig. 2c omits the 280 K data, which lie a factor of 2 above the −2 V line (B-05).
- Fit-error procedure and SPCM are in the missing supplement (B-09, B-10).
- The band calculation takes the fitted barriers as inputs (B-12).
- "10⁻⁴ A/m²" should read about 10⁴ (C-05).
- Zero-bias offsets are not shown to be capacitive (C-08).
- Device A's HRS symmetry ratio is not monotonic, and B's falls by half, not slightly (C-10).
- Device A's switching window drifts from about 28 to 18 (C-13); this undercuts the dismissal of time-dependent effects (C-14).
- Endurance, retention, neighbour influence and literature comparison rest on data not supplied or not shown (C-15, C-16, C-18, C-19).
- The neuromorphic outlook has no stated test (D-06).

## 6. References

[25] supports the ranges behind its Table 1 entries (abstract). [17] contradicts the stated endurance maximum (full text). [16] and [9] agree with long retention in part. [29] could be read only as an abstract, and [28]'s 150 meV value was not located. [26], [27], [32]–[34] were not read.

## 7. Methods

Temperature-dependent transport and full cycling traces are good material. The extraction lacks series resistance, a suitable injection area and a prefactor check; switching lacks sweep rate and time-domain reads; there is no device replication; the supplement, data and modified code are not available.

## 8. What would settle the open questions

1. Several devices per electrode width, positions randomised, plus a contact-metal or interlayer variation at fixed geometry. (Addresses I-1; this and item 2 are the smallest set.)
2. Barrier extraction in both resistance states, with transfer-length or four-probe structures and a two-junction fit.
3. Retention and relaxation reads after SET and RESET pulses; loops at several sweep rates.
4. Vacuum against ambient, and a structural or chemical probe of the contacts.
5. The supplement, raw data and simulation script.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: barriers from 60 to 208 meV in one flake | established in part |
| B-07: barrier tends to increase with contact area | established in part |
| B-11: barriers below the ideal Ti/MoS2 value | established |
| C-03: type 1 and type 3 memristors | established in part |
| C-04: smaller device is volatile | established in part |
| C-17: non-volatility confirmed by endurance | established in part |
| D-04: barrier differences are the main reason for switching differences | not established |
| D-05: contact engineering gives different memristive properties | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flake thickness | 1 | Partially Supported | Minor | Medium |
| A-02 | Raman peak positions | 1 | Partially Supported | Minor | Medium |
| A-03 | Crystal quality from line-shape fits | 1 | Unsupported | Minor | Medium |
| A-04 | Device geometry | 1 | Supported | none | High |
| A-05 | Literature barrier heights | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Literature retention and endurance | 1 | Contradicted | Minor | High |
| B-01 | Low-bias J–V of three devices | 1 | Supported | none | High |
| B-02 | Non-scaling current and barriers | 2 | Partially Supported | Minor | High |
| B-03 | Contacts dominate transport | 2 | Unsupported | Major | Medium |
| B-04 | Thermionic-emission model | 2 | Unsupported | Major | Medium |
| B-05 | Device B barrier, negative bias | 2 | Partially Supported | Minor | Medium |
| B-06 | Range of barrier heights | 2 | Partially Supported | Major | Medium |
| B-07 | Barrier versus contact area | 2 | Partially Supported | Major | Medium |
| B-08 | Reported fitted values | 2 | Supported | none | High |
| B-09 | Error bars from fitting | 1 | Cannot Evaluate | Minor | High |
| B-10 | SPCM agreement | 2 | Cannot Evaluate | Minor | High |
| B-11 | Below the ideal Ti/MoS2 value | 1 | Supported | none | Medium |
| B-12 | Band calculation | 1 | Partially Supported | Minor | High |
| C-01 | Hysteresis at large bias | 1 | Supported | none | High |
| C-02 | Device A sweep sequence | 1 | Supported | none | High |
| C-03 | Volatile and non-volatile classification | 2 | Partially Supported | Major | High |
| C-04 | Small device volatile | 2 | Partially Supported | Major | High |
| C-05 | Device B current value | 1 | Contradicted | Cosmetic | High |
| C-06 | Device B loop crossing | 1 | Supported | none | Medium |
| C-07 | Positive branch of B and C | 1 | Supported | none | High |
| C-08 | Zero-bias current as capacitive | 1 | Partially Supported | Minor | Medium |
| C-09 | Loop symmetry | 1 | Supported | none | High |
| C-10 | Trends of the symmetry ratio | 1 | Partially Supported | Cosmetic | High |
| C-11 | Cycle-to-cycle reproducibility | 1 | Supported | none | High |
| C-12 | Switching window size | 1 | Supported | none | High |
| C-13 | Switching window stability | 1 | Partially Supported | Minor | High |
| C-14 | No thermal or time effects | 2 | Unsupported | Minor | Medium |
| C-15 | Device D endurance | 2 | Cannot Evaluate | Minor | High |
| C-16 | Retention on other flakes | 2 | Cannot Evaluate | Minor | High |
| C-17 | Non-volatility confirmed by endurance | 2 | Partially Supported | Major | High |
| C-18 | No influence of neighbours | 2 | Cannot Evaluate | Minor | Medium |
| C-19 | Comparison with literature | 1 | Cannot Evaluate | Minor | High |
| D-01 | Migration category | 2 | Unsupported | Major | High |
| D-02 | Defects and migration | 2 | Unsupported | Major | Medium |
| D-03 | Inhomogeneous defect concentration | 2 | Unsupported | Minor | Medium |
| D-04 | Barriers as cause of switching differences | 2 | Unsupported | Critical | Medium |
| D-05 | Contact engineering | 2 | Partially Supported | Major | Medium |
| D-06 | Neuromorphic potential | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lee et al., Anomalous lattice vibrations of single- and few-layer MoS2, ACS Nano 4, 2695 (2010) | full_text | confirmed |
| C-002 | McCreary et al., A- and B-exciton photoluminescence intensity ratio as a measure of sample quality for transition metal dichalcogenide monolayers, APL Materials 6, 111106 (2018) | full_text | confirmed |
| C-003 | Grillo and Di Bartolomeo, A current-voltage model for double Schottky barrier devices, Advanced Electronic Materials 7, 2000979 (2021) | full_text | confirmed |
| C-004 | Du et al., Contact research strategy for emerging molybdenum disulfide and other two-dimensional field-effect transistors (2014) | full_text | confirmed |
| C-005 | Tang et al., Wafer-scale solution-processed 2D material analog resistive memory array for memory-based computing, Nature Communications 13, 3037 (2022) | full_text | confirmed |
| C-006 | Kim et al., Schottky barrier height engineering for electrical contacts of multilayered MoS2 transistors with reduction of metal-induced gap states, ACS Nano 12, 6292 (2018) | abstract | confirmed |
| C-007 | Zhou et al., Design-dependent switching mechanisms of Schottky-barrier-modulated memristors based on 2D semiconductor, Advanced Electronic Materials 9, 2201252 (2023) | abstract | confirmed |
| C-008 | Li et al., Wafer-scale fabrication of Al/MoS2/poly-Si memristors and insight of mechanism on the resistive switching, ACS Applied Electronic Materials 6, 777 (2024) | abstract | confirmed |
| C-009 | Sangwan et al., Multi-terminal memtransistors from polycrystalline monolayer molybdenum disulfide, Nature 554, 500 (2018) | full_text | confirmed |
| C-010 | Qiu and Kim, Electrically tunable and negative Schottky barriers in multi-layered graphene/MoS2 heterostructured transistors, Scientific Reports 5, 13743 (2015) | full_text | unverified |
| C-011 | Lee et al., Dual-gated MoS2 memtransistor crossbar array, Advanced Functional Materials 30, 2003683 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Tables S1, S2 and Figs. S1–S12 were not available; no published version was found.
- Refs. [26], [27], [32]–[34] and most background references were not read. [25], [16], [29], [18] were read as abstracts only.
- Values read from plots carry about ±15% on logarithmic axes.
- The order-of-magnitude tests assume an effective mass of 0.45 m0 and similar prefactors for the two polarities.
- No raw data or code were available.
