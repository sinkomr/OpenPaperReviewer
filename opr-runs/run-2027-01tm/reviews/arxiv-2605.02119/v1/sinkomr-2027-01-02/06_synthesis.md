# Review of "Metastable MnBi2Te4 enabled by magnetic-field-assisted synthesis"

| | |
|---|---|
| Paper | arXiv:2605.02119v1 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MnBi2Te4 crystals grown in 9 T that it says have a ferromagnetic ground state (TC about 12.5 K), different electronic properties and a new synthesis route. The magnetization and transport data show a weak ferromagnetic signal near 12 K, and the crystals are hole-type where zero-field crystals are electron-type. What is not shown is that this is the ground state of MnBi2Te4. No composition was measured; the paramagnetic and high-field moments are about one seventh to one sixth of those expected; and the torque crystal, apart from a small low-field step, shows characteristic fields close to those of ordinary antiferromagnetic MnBi2Te4. Several derived numbers also do not follow from the plotted data (Hall coefficient, c-axis change, specific-heat fit). The single most important gap is the unknown composition and phase of the crystals.

**In plain language.** The team grew crystals inside a strong magnet and found that they behave a little like magnets at very low temperature. The crystals may not be the material they are thought to be, or only a small part of them may be magnetic. Measuring what the crystals are made of would go a long way to settling this.

## 2. What the paper establishes

- A crystal grown in 9 T shows an (00l) reflection series indexable with MnBi2Te4 spacing (within A-02).
- It has hysteresis at 2 K with the larger remanence along c, and a susceptibility-derivative anomaly at 12.5 K (B-01, B-08), fitted by a Curie-Weiss law above 30 K (B-04).
- Its specific heat has no sharp anomaly (C-01).
- Its resistivity has a kink near TC (D-01), with small negative low-field and large positive high-field magnetoresistance (D-03; D-04 in part).
- Its Hall response is hole-like, opposite to zero-field crystals (D-06).
- Its torque has a low-field step that the zero-field crystal lacks, consistent with a small net moment (Fig. 4a-c).
- The DFT band structures give a gapped antiferromagnet and a metallic ferromagnet (F-01, F-02).

## 3. Main problems

### 3.1 Critical

#### I-1: A ferromagnetic ground state of MnBi2Te4, and a synthesis route to it, are not established (B-02, F-05, G-01, G-02)

- **Moment.** C = 0.633 emu K/mol against 4.38 for Mn2+ with S = 5/2; 0.65 uB/f.u. at 14 T against about 3.9 uB/f.u. at 8 T in antiferromagnetic MnBi2Te4 [C-001].
- **Composition.** Not reported (p.4-5). Related materials are ferromagnetic near this temperature: Mn-doped Bi2Te3 [C-002] and MnBi8Te13 [C-011]. Neither is identified here: the XRD shows no separate series for them, and dilute doping as in [C-002] would give only about 0.17 uB per MnBi2Te4 mass.
- **Calculations.** Fig. 6 gives bands for two imposed magnetic orders, with no total energies and nothing about growth.
- **Control.** No matched zero-field growth is described; zero-field crystals follow the procedure of [28], which was not read.

Resolution: composition and neutron or XMCD measurements on the same crystals, and paired, repeated growths with and without field.

### 3.2 Major

#### I-2: Phase and structure identification (A-01, A-02)

(00l) reflections of one face fix only the c spacing. The field-grown (006) peak has a shoulder near 13.05 deg, close to the zero-field position (Fig. 1c).

#### I-3: The stated confirmations do not all confirm (B-03)

Specific heat shows no anomaly at TC (the paper says so, noting only a broad slope change in Cp/T). Torque at 0.4 K shows a small net moment but gives no TC and no ground-state order.

#### I-4: Torque does not establish a compensated ferromagnet (E-01, E-02)

At 15-75 deg both crystals give the same main torque shapes. Field-grown spin-flop and first saturation-like fields (about 3-4 and 8-10 T) resemble the antiferromagnet's [C-001]. The sign reversal appears only at 0 and 90 deg, where small misalignment sets the sign. The field-grown low-field step shows a net moment, but not which structure carries it.

#### I-5: The up-down-up compensated state (B-07)

An up-down-up stack would give about 1.7 uB/f.u. with S = 5/2, or 0.33 with the paper's suggested S = 1/2, not the observed 0.65, and Fig. 2d shows no field-induced step.

#### I-6: Specific-heat model and magnetic entropy (C-02, C-03)

Eq. (1) with the stated nD = 3, nE = 2 saturates at 125 J/mol K plus the linear term, about 135 J/mol K at 200 K; Fig. 2g shows about 185. nD = 4, nE = 3 reproduces the curve but not Fig. 2h.

#### I-7: Quantum oscillation, hole band, Berry phase and Fermi surface (E-04, E-05, E-06, F-06)

One weak residual over about 2.5 periods, with unstated background and no temperature or angle dependence. A spin-degenerate 40 T pocket holds 1.4e18 to 1.4e19 cm-3, against a Hall density of 2e20 cm-3, so the Hall sign does not identify it.

## 4. Minor and cosmetic points

- A-03: the Fig. 1c shift (about 0.12 deg) corresponds to about 0.9% in c, not 0.2%.
- D-05: RH from Fig. 3e is about 0.026-0.031 cm3/C and n about 2-2.4e20 cm-3; the text's values are ten times off.
- A-04: the field-grown (006) peak has a shoulder.
- B-05: a low moment per assumed formula unit is not evidence of low-spin Mn.
- B-06: no data or calculation shows a field-induced orbital change; by the reviewer's estimate 9 T gives about 2.6 meV per Mn against kT of 84 meV at 973 K.
- B-09: 8.694 meV could not be checked.
- C-04: the MnSb2Te4 analogy could not be checked.
- D-02, D-07, D-08: Fermi-liquid, hot-spot and spin-orbit readings are not tested.
- D-04: MR is linear only at high field.
- E-03: torque depends on M and H as well as angle.
- E-07: 0.347 /nm is not larger than 0.4256 /nm; only the diameter is.
- F-03: [55] finds a ferromagnetic insulator at fixed experimental lattice constants (arXiv version) [C-005].
- F-04: [57] does not address magnetoresistance [C-006].
- Editorial: "Type equation here." in the Fig. 2 caption; [58] title reads "Couples"; [24] volume is printed as 91.

## 6. References

[44], [51], [11], [26], [48], [50] and [57] were read as preprints, and [55] too; [44], [51] and [57] support their use only in part, and [55] reports the opposite of what it is cited for on the fixed-lattice case. [28] was read as an abstract only. [47] could not be read. Two uncited works (Hor et al.; Hu et al.) report ferromagnetism in related materials; neither by itself is shown to explain this signal.

## 7. Methods

Sound: broad set of probes, two orientations, angle-resolved torque and MR to 35 T. Gaps: no composition analysis; no moment accounting; no torque alignment check; oscillation analysis without temperature or angle series; specific-heat model that does not reproduce; no matched control or stated replication; no data repository.

## 8. What would settle the open questions

1. EDS/WDS or ICP on the crystals used for magnetization, Cp, transport and torque. (Smallest set, with 2 and 3.)
2. Magnetization and torque on one and the same crystal, and neutron diffraction or XMCD for the ordered state.
3. Paired growths with and without 9 T, same recipe, repeated.
4. Refinement of the structure and STEM for stacking.
5. Temperature and angle dependence of the oscillation.
6. Corrected Hall, lattice and specific-heat numbers.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: Same crystal structure | established in part |
| B-02: Ferromagnetic ground state | not established |
| B-03: Four-fold confirmation | established in part |
| E-04: 40 T oscillation | established in part |
| F-05: DFT support for synthesis effect | not established |
| G-01: Effective route | not established |
| G-02: Metastable state realised | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Composition as made | 2 | Partially Supported | Major | High |
| A-02 | Same crystal structure | 2 | Partially Supported | Major | High |
| A-03 | Change in c | 1 | Contradicted | Minor | High |
| A-04 | Peak width | 1 | Partially Supported | Minor | High |
| B-01 | Hysteresis at 2 K | 1 | Supported | none | High |
| B-02 | Ferromagnetic ground state | 3 | Unsupported | Critical | High |
| B-03 | Four-fold confirmation | 3 | Partially Supported | Major | High |
| B-04 | Curie-Weiss fit | 1 | Supported | none | Medium |
| B-05 | Low-spin Mn | 3 | Unsupported | Minor | High |
| B-06 | Field lifts orbital degeneracy | 3 | Unsupported | Minor | High |
| B-07 | Up-down-up compensated state | 3 | Unsupported | Major | High |
| B-08 | Easy axis | 1 | Supported | none | Medium |
| B-09 | 8.694 meV | 2 | Cannot Evaluate | Minor | Low |
| C-01 | No Cp anomaly | 1 | Supported | none | High |
| C-02 | Debye-Einstein fit | 1 | Contradicted | Major | High |
| C-03 | Entropy peak | 2 | Unsupported | Major | High |
| C-04 | MnSb2Te4 analogy | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Resistivity kink | 1 | Supported | none | High |
| D-02 | Fermi liquid | 2 | Unsupported | Minor | Medium |
| D-03 | Negative low-field MR | 1 | Supported | none | High |
| D-04 | Linear MR | 1 | Partially Supported | Minor | High |
| D-05 | Hall coefficient | 1 | Contradicted | Minor | High |
| D-06 | Hall sign | 2 | Supported | none | High |
| D-07 | MR mechanism | 2 | Unsupported | Minor | Medium |
| D-08 | Orbital MR | 2 | Unsupported | Minor | Medium |
| E-01 | Opposite torque | 2 | Unsupported | Major | High |
| E-02 | Compensated FM from torque | 3 | Unsupported | Major | Medium |
| E-03 | Torque angle statement | 1 | Contradicted | Minor | High |
| E-04 | 40 T oscillation | 2 | Partially Supported | Major | Medium |
| E-05 | Hole band | 2 | Unsupported | Major | High |
| E-06 | Berry phase | 3 | Unsupported | Major | High |
| E-07 | kF versus band width | 1 | Partially Supported | Minor | Medium |
| F-01 | FM band structure | 1 | Supported | none | Medium |
| F-02 | AFM gap | 1 | Supported | none | Medium |
| F-03 | Citation of Weyl prediction | 1 | Contradicted | Minor | High |
| F-04 | Linear MR and Weyl | 2 | Unsupported | Minor | High |
| F-05 | DFT support for synthesis effect | 3 | Unsupported | Critical | High |
| F-06 | Fermi surface differs | 2 | Partially Supported | Major | Medium |
| G-01 | Effective route | 3 | Unsupported | Critical | High |
| G-02 | Metastable state realised | 3 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lai et al., Defect-driven ferrimagnetism and hidden magnetization in MnBi2Te4, Phys. Rev. B 103, 184429 (2021) | full_text | confirmed |
| C-002 | Hor et al., Development of ferromagnetism in the doped topological insulator Bi2-xMnxTe3, Phys. Rev. B 81, 195203 (2010) | full_text | confirmed |
| C-003 | Rajbanshi et al., An alternative ground state of MnBi2Te4 obtained by magnetic annealing, APL Materials 13, 101110 (2025) | abstract | confirmed |
| C-004 | Lei et al., Magnetically tunable Shubnikov-de Haas oscillations in MnBi2Te4, Phys. Rev. B 105, 155402 (2022) | full_text | confirmed |
| C-005 | Zhang et al., Topological axion states in the magnetic insulator MnBi2Te4 with the quantized magnetoelectric effect, Phys. Rev. Lett. 122, 206401 (2019) | full_text | corrected |
| C-006 | Li et al., Magnetically controllable topological quantum phase transitions in the antiferromagnetic topological insulator MnBi2Te4, Phys. Rev. B 100, 121103 (2019) | full_text | confirmed |
| C-007 | Lee et al., Spin scattering and noncollinear spin structure-induced intrinsic anomalous Hall effect in antiferromagnetic topological insulator MnBi2Te4, Phys. Rev. Research 1, 012011 (2019) | full_text | confirmed |
| C-008 | Yan et al., Crystal growth and magnetic structure of MnBi2Te4, Phys. Rev. Materials 3, 064202 (2019) | full_text | confirmed |
| C-009 | Li et al., Intrinsic magnetic topological insulators in van der Waals layered MnBi2Te4-family materials, Science Advances 5, eaaw5685 (2019) | full_text | confirmed |
| C-010 | Lei et al., Surface-induced linear magnetoresistance in the antiferromagnetic topological insulator MnBi2Te4, Phys. Rev. B 102, 235431 (2020) | full_text | confirmed |
| C-011 | Hu et al., Realization of an intrinsic ferromagnetic topological state in MnBi8Te13, Science Advances 6, eaba4275 (2020) | full_text | confirmed |
| C-012 | Murakami et al., Realization of interlayer ferromagnetic interaction in MnSb2Te4 toward the magnetic Weyl semimetal state, Phys. Rev. B 100, 195103 (2019) | none | unverified |

## Appendix C: Limits of this review

- No supplementary material or raw data exists to check; values from plots carry the stated reading uncertainties.
- [28] read as abstract only (publisher 403; no open copy found). [47] not read. The book [58] and [37] were not opened. Other background references were not read.
- Sources on arXiv were read as preprints; the published versions were not opened, including where F-03 rests on [55].
- The DFT was not reproduced. No source was opened for the quantum-oscillation and torque-symmetry theory used in E-04 to E-06 and E-01.
- Phase 7 was a separate check by an agent of the same model; no human has checked the review.
- The textbook scales used in B-06 (Zeeman energy, Hund exchange) and Dulong-Petit counting are standard physics, not checked against a source in this run.
