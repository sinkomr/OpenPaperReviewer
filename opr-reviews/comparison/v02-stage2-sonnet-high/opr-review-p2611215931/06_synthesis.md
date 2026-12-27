# Review of "Electrostatic and magnetic control of the anomalous Josephson phase in ferromagnetic hybrid junctions"

| | |
|---|---|
| Paper | arXiv:2611.21593, version v1 (Rana et al.) |
| Notices on the paper | none found (arXiv landing page checked in this run; no correction, withdrawal or retraction notice) |
| Review | standard; 2026-12-17 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.0-dev (commit 90b5089, unmodified) |
| Model | Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The "Citation verification" line above was set in Phase 7 from the checks of the review's own citations.

## 1. Summary

The paper reports an InAs/EuS/Al nanowire Josephson junction in an asymmetric SQUID, whose interferometer phase shifts continuously and hysteretically with an axial field, keeps a remanent offset at zero field, and has a gate-tunable excursion; a zero-field diode efficiency of -21%; and simulations and a toy model attributing the gate dependence to the Rashba coupling. The experimental core holds: a hysteretic, continuous phase shift with a remanent bias (C-02, C-03, C-04, D-04), a large back-gate dependence (E-01) and a zero-field nonreciprocity in the isolated junction (F-01, F-02). What is not established is the interpretation of the gate dependence. The claim that it reveals the transverse electronic structure (E-03), that the calculated Rashba coupling "follows" the measurement (G-05) and that it plays a "central role" (G-06) rest on a simulation that covers a small part of the measured gate range, changes the coupling by about 20%, and does not compute the phase. The single most important reason is that no calculation or measurement links the simulated quantities to the size of the measured phase excursion. Two further matters cut across the experiments: the Fig. 2c excursion (about 2.55π-2.7π, my reading) differs from the text and Fig. 3a (about 2π-2.14π) at the same stated gates, and the cross-talk correction for a 1° tilt is larger than the effect, with no uncertainty stated.

**In plain language.** The authors built a tiny superconducting loop with a magnetic nanowire in one arm and showed that the electrical phase across the wire can be set and kept by a magnetic field, and changed with gate voltages. These measurements look sound, with some missing controls and an unexplained size mismatch between two figures. They then say that the gates act by changing a spin-orbit effect inside the wire. The computer calculations they offer point the same way for some trends, but they do not predict the size of the effect, so this explanation is a reasonable guess and not yet shown.

## 2. What the paper establishes

- **A continuous, hysteretic interferometer phase shift under axial field (C-01, C-02, C-04).** The flux period of about 460 µT matches the loop (A-02, High confidence), the raw oscillations are shown next to the fits (Figs. 2a-b), and the extracted φ0(H∥) is a smooth curve with scatter well below its excursion. The paper also shows the contrast with the abrupt 0-π switching of [41] (C-05, H-01). The attribution to the magnetic wire rests on alternatives that are bounded but not measured (C-04, Medium confidence).
- **A remanent, history-dependent phase bias (C-03, D-01, D-02, D-04).** Branch separation at zero field is well above the point scatter (C-03, High) and appears in a second device (C-06). The programmed difference grows with the field excursion and saturates near 0.43π (my reading of Fig. 5b). Retention and repeatability are not shown.
- **A large back-gate dependence of the excursion in device 1 (E-01, E-02, E-04, E-05).** The excursion falls from about 2.1π at VBG = 10 V to about 0.5π at -7 V, and the plunger gate gives a smaller monotonic trend. The paper's argument that the phase depends on more than carrier density is supported.
- **Zero-field nonreciprocity in the isolated target junction (F-01, F-02, F-03, F-04, F-05).** The efficiency recomputes to -0.21 from the quoted currents, and the isolated-junction argument that it cannot come from interference between reciprocal junctions is supported by [47] (verified in the reference deep-dive).
- **Characterisation and simulation parts (B-01 to B-03, B-05, G-02, G-03, G-04, G-07 to G-09).** The superconducting window, the MAR gap, the calculated trends of α and hex, the dependence of the toy model on α and width, and the need for a y-component of the exchange field are supported as stated.
- **Literature statements (I-01 to I-04).** The imported statements agree with the sources opened (see Section 6).
- **Methods done well.** The fit function, flux period and reference-axis definition are stated; raw maps sit next to extracted values; the error bars on Fig. 3 combine fit uncertainty with variation from the switching-current threshold; δφ0 is defined by a fixed field excursion; the common cross-talk error largely cancels between gate settings; derived numbers (η, period) recompute; two devices are reported.

## 3. Main problems

### 3.1 Critical

None. No claim is Unsupported or Contradicted at headline level.

### 3.2 Major

**M1. The sensitivity to the "transverse electronic structure" is inferred, not measured (E-03, headline, Partially Supported).** The data show that δφ0 depends on VBG and VPG, with opposite signs of the plunger dependence in device 1 and device 2 (SM Fig. S2). Nothing measures how states are distributed across the nanowire cross section. The plunger gate acts on the leads and the back gate on leads and junction, so the gates also differ in which longitudinal region they tune. The paper's own toy model (End Matter C) shows φ0 depending strongly on the lead versus junction chemical potentials (μS = μN reduces φ0 from -0.12π to -0.02π, G-09), which is a longitudinal band mismatch. Would resolve: a comparison at fixed density, a measured density, or a calculation that separates the two.

**M2. The simulated Rashba coupling "follows" the measured gate dependence only by sign (G-05, headline, Partially Supported).** The simulated window (VBG -1.5 to 0 V, VPG -1 to 0 V) is a small part of the measured one (-7 to 10 V, -5 to 5 V). α changes by about 20% (7.1, 8.5, 10.3 meV nm), against a measured change of δφ0 of about a factor of four. hex (97, 83, 79 µeV) and Δ (190, 140, 170 µeV) trend the other way or flat, and my product α·hex changes by about 2% between panels b and c. The shell thicknesses in Table I (Al 10 nm, EuS 4 nm) differ from the device (20 nm, 2 nm). Device 2 has the opposite plunger trend, explained afterwards from an inferred shell orientation with no simulation (E-06, Unsupported, Minor; see Section 4). Would resolve: simulation of φ0 or δφ0 along the measured gate path, with the device geometry.

**M3. The "central role" of spin-orbit coupling is suggested, not shown (G-06, headline, Partially Supported, tier 3).** No calculation yields φ0 versus gate. The toy model gives |φ0| of about 0.12π at α = 25 meV nm, about 2.4 times the largest simulated α, against a measured excursion above 2π; it also requires a y-component of the exchange field while the EuS is magnetised along the wire axis (G-08). The word "suggesting" in the abstract is appropriate, whereas "correspondence" and "central role" in the conclusions go beyond it. Would resolve: a model with a φ0 of the measured size, for the stated magnetisation.

**M4. A platform for programmable and tunable phase biases (H-02, headline, Partially Supported).** Programmability (Fig. 5) and gate tuning (Fig. 3) are each shown, but not together at zero field, and the programmable range is about 0.43π (my reading) against an excursion above 2π. Retention and repeatability are not shown. Would resolve: gate tuning of the remanent phase at zero field, with repeats.

**Cross-cutting issues (no verdict changed, recorded in claims E-01, C-02, A-04 and in the methods topics).**
- *Excursion inconsistency.* Fig. 2c gives δφ0 of about 2.55π-2.7π (±0.1π) at VBG = 10 V and VPG = 5 V, while the text says about 2π and Fig. 3a plots about 2.14π at the same gates. The origin is not stated.
- *Cross-talk correction.* An out-of-plane misalignment of about 1° was corrected, with no uncertainty. At ±40 mT it is about 0.7 mT, about 1.5 flux periods, and a 0.1° error would shift δφ0 by about 0.6π (my arithmetic); the opposite-signed slopes of the two sweep branches at the +40 to +60 mT plateau bound a common residual tilt to under about 0.05° (my estimate). The error mostly cancels between gate settings, but not in absolute values or in the comparison with models.
- *Missing controls and disclosures.* No reference-only trace versus H∥; no stated target:reference ratio; no compensation voltages for the junction gate (A-06, Unsupported, Minor).

## 4. Minor and cosmetic points

- E-06 (Unsupported, Minor): the plunger-gate difference of device 2 is attributed to the shell orientation in the SM, which the paper itself calls a "qualitative explanation"; the orientation is called "independently determined" without a method, no simulation is shown for it, and device 2 has two points per gate trace and no error bars (a change of about 0.2π against a factor of about 4 in device 1). Would resolve: more gate points with error bars and a calculation for that geometry. Phase 7 lowered its severity from Major to Minor, because no headline claim depends on it beyond what G-05 already records.
- A-06 (Minor): the ratio control "approximately constant" is asserted without values.
- B-04 (Minor): the gap reduction is attributed to magnetic proximity without a control; the tunnelling device (Fig. S4) lists no EuS.
- G-01 (Minor): the main text says Schrödinger-Poisson, the SM describes a Thomas-Fermi charge model, as in [30].
- ISW scales differ between Fig. 2 (about 3-14 nA), the Fig. 3a inset (10-40 nA) and Fig. 6 (5-8 nA); Fig. 1 is at VPG = -5 V where other figures use +5 V; the SM Fig. S2c caption gives VBG = 5 V; the Fig. 3a upper-left inset annotation reads about 0.9π against 0.5π plotted.
- Ref. [44] is cited with its v1 title; the arXiv record now has the title "Voltage-tunable Josephson diode at zero applied field" and a journal reference (PRB 114, 305305). The correction notice on the record of [48] (doi:10.1126/sciadv.adk3281) was not opened.
- The error on η (±2%) is statistical only; the magnetic preparation before the Fig. 6 measurement is not stated. [44] reports a zero-field diode only after a demagnetisation protocol.
- The data statement gives no place for data and no code.

## 5. Concerns raised at intake

none (standard review)

## 6. References

Twelve references were read at the stated depth (`04_references/`). Records for 47 main-text references with DOIs or arXiv ids matched on first author and year (six title warnings come from the rendering of symbols).
- **Support their use:** [14] (mechanism, exchange component along the spin-orbit axis), [41] (abrupt 0-π switching), [44] (diode, offset correction, noncollinear texture), [47] (isolated-junction argument), [21], [46], [30], [33].
- **Support in part:** [35] (supports the existence and distribution of the EuS stray field, not a phase shift or its orbital contribution) and [48] (supports an orbital route to nonreciprocity, not a phase shift or a stray-field origin; its record carries a correction notice that was not opened). The statement they back (I-04) is hedged ("may also contribute"), so it stands.
- **Limited access:** [20] and [19] at abstract or opening level; [43] (Nandi et al.) at abstract level only and with no reference file.
- **Not opened:** [37], [36] (downloaded, not read), [39], [40], [42], [17], [18], and the Supplemental Material references.

## 7. Methods

Eight topics are in `05_methods.md`. In brief:
1. Interferometric extraction: sound fit and raw data display; gaps are the missing reference-only baseline, ratio and unwrapping, and the Fig. 2c versus Fig. 3a mismatch.
2. Field calibration: a 1° tilt correction larger than the effect, without uncertainty; partly mitigated by cancellation between gates.
3. Gate studies: large back-gate effect; compensation voltages not given; device 2 reproduces the sign for VBG but not for VPG.
4. Diode measurement: isolated-junction design is sound; preparation, controls and systematic uncertainty are not shown.
5. Simulations against experiment: method follows [30, 33]; range, size and trends do not match the measurement closely.
6. Toy model: right ingredients; magnitude far below the data and a premise (y-component of the exchange field) that is not argued.
7. Replication and statistics: two devices; one carries the quantitative claims; error bars on Fig. 3 only.
8. Characterisation and availability: MAR analysis adequate; no data or code place.

The close-out table answers all 35 checklist items; no verdict changed (Phase 7 lowered the severity of E-06 from Major to Minor, see 07_verification.md).

## 8. What would settle the open questions

In order of decisiveness:
1. A calculation of φ0 or δφ0 along the measured gate path with the device's shell dimensions (settles M1 to M3, E-06).
2. A reference-only (target depleted) interferometer trace versus H∥ and gates, with the target:reference ratio, and the reconciliation of the Fig. 2c and Fig. 3a excursions (the figures and text must agree before the absolute excursion is compared with any model).
3. The tilt calibration with an uncertainty, propagated to δφ0, with a bound on stray flux through the loop.
4. The compensation voltages and measured ratios for every gate point; a repeated plunger sweep with error bars on device 2.
5. The magnetic preparation before the zero-field diode measurement, a repeat after demagnetisation and reversed saturation, and a nonmagnetic control.
6. Zero-field gate tuning of the remanent phase, with repeats (H-02).
7. Deposited data and analysis scripts for Figs. 2-6.

The smallest set to resolve the principal open question (the role of spin-orbit coupling) is item 1 together with the device-2 repeat in item 4. There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: continuous evolution of the phase offset between saturated values | established (the excursion differs between Fig. 2c and Fig. 3a) |
| C-03: remanent branches at zero field | established |
| C-04: the shift is an anomalous phase shift tied to the magnetic wire | established; alternatives bounded, not measured |
| D-04: programmable Josephson phase battery | established (retention and repeatability not shown) |
| E-01: excursion strongly suppressed from 10 V to -7 V | established (absolute value differs from Fig. 2c) |
| E-03: sensitivity to the transverse electronic structure | established in part |
| F-05: field-free diode as evidence of intrinsic symmetry breaking | established |
| G-05: calculated α follows the measured gate dependence | established in part |
| G-06: central role of spin-orbit coupling | established in part |
| H-01: beyond discrete 0-π switching | established |
| H-02: platform for programmable and tunable phase biases | established in part |


## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | asymmetric interferometer regime | 1 | Supported | none | Medium |
| A-02 | flux period | 1 | Supported | none | High |
| A-03 | sinusoidal fit of the oscillations | 2 | Supported | none | Medium |
| A-04 | cross-talk correction | 2 | Supported | none | Medium |
| A-05 | difference removes a common offset | 1 | Supported | none | High |
| A-06 | compensation of the switching-current ratio | 2 | Unsupported | Minor | Medium |
| B-01 | superconducting window | 1 | Supported | none | High |
| B-02 | hysteretic features and abrupt changes | 1 | Supported | none | High |
| B-03 | superconducting gap from multiple Andreev reflections | 1 | Supported | none | Medium |
| B-04 | reduced gap and magnetic proximity | 2 | Partially Supported | Minor | Medium |
| B-05 | tunnelling gap versus MAR gap | 1 | Supported | none | Medium |
| C-01 | pattern shifts with axial field | 1 | Supported | none | High |
| C-02 | continuous evolution between saturated values | 2 | Supported | none | Medium |
| C-03 | remanent branches at zero field | 2 | Supported | none | High |
| C-04 | anomalous phase shift identification | 2 | Supported | none | Medium |
| C-05 | contrast with 0-π switching of [41] | 1 | Supported | none | Medium |
| C-06 | device 2 reproduces the hysteresis | 2 | Supported | none | Medium |
| D-01 | systematic displacement with excursion | 1 | Supported | none | High |
| D-02 | phase difference versus excursion | 2 | Supported | none | Medium |
| D-03 | reconfiguration of the EuS magnetisation | 2 | Supported | none | Medium |
| D-04 | programmable Josephson phase battery | 2 | Supported | none | Medium |
| E-01 | phase excursion versus back-gate voltage | 2 | Supported | none | Medium |
| E-02 | plunger-gate enhancement | 2 | Supported | none | Medium |
| E-03 | sensitivity to the transverse electronic structure | 2 | Partially Supported | Major | Medium |
| E-04 | phase depends on more than carrier density | 2 | Supported | none | Medium |
| E-05 | electrostatic control in both devices | 2 | Supported | none | Medium |
| E-06 | plunger-gate difference explained by shell orientation | 2 | Unsupported | Minor | Medium |
| F-01 | zero-field diode efficiency | 2 | Supported | none | Medium |
| F-02 | isolated-junction nonreciprocity is not interferometric | 2 | Supported | none | Medium |
| F-03 | diode linked to anomalous phase and harmonics | 1 | Supported | none | High |
| F-04 | intrinsic diode and symmetry breaking | 2 | Supported | none | Medium |
| F-05 | field-free diode as additional evidence for intrinsic symmetry breaking | 2 | Supported | none | Medium |
| G-01 | description of the electrostatic method | 1 | Partially Supported | Minor | Medium |
| G-02 | calculated α trends | 2 | Supported | none | Medium |
| G-03 | origin of the α trends | 2 | Supported | none | Medium |
| G-04 | calculated exchange field falls with VBG | 1 | Supported | none | High |
| G-05 | calculated α follows the measured gate dependence | 2 | Partially Supported | Major | Medium |
| G-06 | central role of spin-orbit coupling | 3 | Partially Supported | Major | Medium |
| G-07 | toy-model dependence on α and width | 1 | Supported | none | Medium |
| G-08 | y-component of the exchange field is required | 1 | Supported | none | High |
| G-09 | sensitivity of φ0 to the leads' electronic structure | 1 | Supported | none | Medium |
| H-01 | beyond discrete 0-π switching | 2 | Supported | none | Medium |
| H-02 | platform for programmable and tunable phase biases | 2 | Partially Supported | Major | Medium |
| I-01 | φ0 observed in other systems | 1 | Supported | none | Medium |
| I-02 | earlier EuS hybrid results | 1 | Supported | none | Medium |
| I-03 | mechanism citation to [14] | 2 | Supported | none | High |
| I-04 | stray-field orbital effects | 1 | Supported | none | Medium |

## Appendix B: Sources

Access is what was read in this run (C-001 to C-013 were read again in Phase 7 by a separate checker, who also opened the full text of each arXiv version). Status is the result of the Phase 7 verification of this review's own citations, as recorded in `citations.json`.

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Telkamp et al., arXiv:2508.12056 (v2); paper ref. [44] | full text | confirmed |
| C-002 | Seoane Souto, Leijnse, Schrade, PRL 129, 267702, arXiv:2205.04469; ref. [47] | full text | confirmed |
| C-003 | Reinhardt et al., Nat. Commun. 15, 4413, arXiv:2308.01061; ref. [21] | full text | confirmed |
| C-004 | Yokoyama, Eto, Nazarov, PRB 89, 195407, arXiv:1402.0305; ref. [14] | full text | confirmed |
| C-005 | Razmadze et al., PRB 107, L081301, arXiv:2204.03202; ref. [41] | full text | confirmed |
| C-006 | Liu et al., Nano Lett. 20, 456, arXiv:1910.03364; ref. [35] | full text | confirmed |
| C-007 | Maiani et al., PRB 107, 245415, arXiv:2302.04267; ref. [46] | full text | confirmed |
| C-008 | Strambini et al., Nat. Nanotechnol. 15, 656, arXiv:2001.03393; ref. [20] | abstract (and introduction) | confirmed |
| C-009 | Escribano et al., PRR 2, 033264, arXiv:2001.04375; ref. [33] | full text | confirmed |
| C-010 | Escribano et al., PRB 100, 045301, arXiv:1904.10289; ref. [30] | full text | confirmed |
| C-011 | Mayer et al., Nat. Commun. 11, 212, arXiv:1905.12670; ref. [19] | abstract (and introduction) | confirmed |
| C-012 | Davydova, Prembabu, Fu, Sci. Adv. 8, eabo0309, arXiv:2201.00831; ref. [48] (erratum on the record, not opened) | full text | confirmed |
| C-013 | Nandi et al., arXiv:2601.22051; ref. [43]; used in D-03 and I-02, no reference file was written | abstract (and introduction) | confirmed |
| C-014 | Szombati et al., Nat. Phys. 12, 568; ref. [17] | record only | unverified |
| C-015 | Assouline et al., Nat. Commun. 10, 126; ref. [18] | record only | unverified |
| C-016 | Vaitiekenas et al., Nat. Phys. 17, 43; ref. [39] | record only | unverified |
| C-017 | Vaitiekenas et al., PRB 105, L041304; ref. [40] | record only | unverified |
| C-018 | Zhao et al., PRL 136, 086302; ref. [42] | record only | unverified |
| C-019 | C.-X. Liu et al., PRB 104, 014516; ref. [36] | record only | unverified |
| C-020 | Escribano et al., PRB 104, L041404; ref. [37] | record only | unverified |

## Appendix C: Limits of this review

- References [37], [36] and the arXiv text of 2011.06566 were downloaded but not read; [39], [40], [42], [17], [18] were not opened; the Supplemental Material references were not checked. [20], [19] and [43] were read at abstract level only.
- The arXiv versions of the cited papers were read, which can differ from the published versions.
- The Supplemental Material is appended to the PDF and was read in full. No raw data, code or ancillary files exist for the paper, so no number was recomputed from data; all figure values are readings by eye from rendered pages, with the stated uncertainties (about one marker size or tick subdivision; Fig. 2c to about ±0.1π).
- Several estimates are mine and labelled as such: the target:reference ratio, the plateau-branch slopes, the bound on the residual tilt, the α·hex product, the Fig. 5b saturation.
- The verdicts are for a standard review without an expert in nanowire transport; Medium confidence is the default, High only where the paper's own numbers decide the point. The review was run in one agent session; no person checked it (human check: none).
- Phase 7 was done by a separate agent with a fresh context (see `07_verification.md`); it corrected several figure readings and estimates in the earlier phases and lowered the severity of E-06. Seven references the paper cites ([17], [18], [36], [37], [39], [40], [42]) are listed as unverified (record match only); the statements that touch them (I-01, I-02, G-01) rest on the opened sources in part.
