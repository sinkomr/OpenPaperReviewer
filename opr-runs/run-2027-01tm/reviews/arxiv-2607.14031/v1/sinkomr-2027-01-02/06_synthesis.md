# Review of "Electric field controlled spin transport in a topological insulator interfaced with a ferroelectric antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2607.14031v1 |
| Notices on the paper | none found on arXiv or the published record. Published as Sci. Adv. 12, eaeh2170 (2026); this review is of v1 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sputters Bi2Te3 onto BiFeO3, shows that a nonlocal voltage between two Bi2Te3 wires switches hysteretically with the ferroelectric polarization and is odd in current, and reports that the switchable part shrinks in thin films. Those observations largely hold. The interpretation does not: no measurement separates surface from bulk conduction, the films are very heavily doped, and the paper's own text (p.13) says the thickness dependence suggests bulk-governed transport while the abstract says surface states dominate. The comparison with Pt does not establish an advantage: its Pt points match a thermal (second-harmonic) series in the cited source. The single most important reason is that the headline mechanism rests on a thickness curve and four weak-antilocalization prefactors, which cannot identify it.

**In plain language.** The device can be switched with an electric field and remembers its state, which is an interesting result. The paper has not shown that the special surface electrons of a topological insulator cause the signal. It has also not shown that this material does far better than platinum.

## 2. What the paper establishes

- Oriented Bi2Te3 grows on BiFeO3 by sputtering at 150 °C, with several in-plane domain variants (A-01, A-05, A-06).
- Resistivity rises as the film thins; 12–70 nm films show weak-antilocalization cusps and the 5 nm film none (B-01, B-07, B-10). Published Hall data give n-type densities of order 10^15 cm^-2 (B-04).
- A nonlocal voltage switches with BiFeO3 polarization, holds at zero field, is linear in current and reverses with it (C-04, and the narrow form of C-01). The remanent readout at zero field and the current sweep are good practice.
- The switchable voltage is smaller at 10 nm and below than at 22–60 nm, if all points were taken at one current (narrow form of E-01).
- The BiFeO3 electrode layer introduces no metallic shunt (F-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Surface-state origin and topological transition are not established (E-02, E-03, E-04, E-05)

No probe of surface states, gap or topology is used. α is measured at four thicknesses, only two shared with the voltage data, and is plotted on a freely scaled axis. α counts coherent channels at 2 K and does not separate surface from bulk. The Hall density is of order 10^15 cm^-2; two Dirac surfaces would hold at most about 1.6×10^13 cm^-2 (calculation, assuming kF ≤ 0.1 Å^-1 per surface), a few percent or less. The signal is already five times down at 10 nm, about ten quintuple layers, where surface hybridization is not expected, and MBE Bi2Te3 of 5–10 quintuple layers has been reported to show a Dirac cone [C-003]. The 5 nm film has a sheet conductance of about 0.08 e²/h, so disorder alone is a sufficient candidate (hypothesis). Page 13 says the thickness dependence suggests bulk-governed transport, against the abstract; that inference is itself not established. Resolve by moving the Fermi level into the gap (gate or compensation) and tracking conversion, plus spectroscopy of the thin films.

#### I-2: The magnitude comparisons do not measure conversion efficiency (D-02, D-01, D-03, D-04, E-06)

Fig. 3D plots V/(I·L) without resistivity. The paper states its measurement is insensitive to layer resistance, yet its own Methods write the conversion field as proportional to ρ, as does standard analysis [C-007, C-001]; differencing two polarization states removes offsets, not that factor. The Pt points at 1–4 µm follow, within 0.02 decade, the relative values of the series labelled "BFO/Pt Thermal" in the preprint of reference 26 [C-001]; the published reference was not opened. The SrIrO3 efficiency of 0.33–0.4 quoted there is a torque efficiency from ferromagnetic resonance, so similar voltages give no spin Hall angle for Bi2Te3. At 1 µm the source's SrIrO3 and Pt voltages differ about 60-fold but the plotted values about 6,500-fold, and the paper does not say how fixed-power data were converted. The Bi2Te3 points scatter about 30-fold at 2 µm (40-fold over 1.8–2 µm) and mostly lie below the SrIrO3 points. The statement that the high resistance of thin films has no influence is not tested. Resolve with Pt and Bi2Te3 electrodes on one BiFeO3 film, first harmonic, normalized by measured resistivity.

### 3.2 Major

#### I-3: Electric-field control lacks a leakage control (C-01, C-05)

A hysteretic, current-odd voltage is also what polarization-dependent leakage through BiFeO3 would give (hypothesis). The GΩ resistance is stated, not shown. In an order-of-magnitude estimate (24 nm wire, 0.7 mA, ≈10 V on the injector) up to ≈10 nA could cross 1 GΩ; the resulting detector voltage depends on grounding and could be far below or above the 4–8 µV signal. The trend with thickness argues against leakage if the current was the same for all films, which is not stated. The signal sits on a 56–94 µV background (published Fig. S9). Resolve with the measured injector–detector resistance in both states, spacing dependence and a non-spin–orbit control electrode. A leakage origin would show as a signal that follows that resistance and does not decay with magnon length; its absence would falsify this alternative.

#### I-4: The 5 nm null and the thickness threshold need drive conditions (E-01)

Fig. 4 gives no current, temperature or spacing. The signal is already down by about a third at 15 nm and to about a fifth of the plateau at 10 nm. A 5 nm wire (100 × 1.5 µm) is about 6 MΩ even at 300 K (calculation from Fig. 2B), so 0.4 mA would need 2.3 kV. At about 20 µA the expected signal (≈0.2 µV from the Fig. 3C slope) would sit below the 0.6 µV error bar, and "vanishes" would not follow. The estimate assumes the wire has the Hall-bar resistivity.

#### I-5: Carrier density comparison (B-05)

The density called "slightly higher" than typical is 10–190 times the values in the cited study [C-005].

#### I-6: "High-quality and scalable" platform (A-07)

Orientation is shown. Electronic quality is not (very high doping, several domain variants, disrupted interface patches), and scalability is not tested.

## 4. Minor and cosmetic points

- A-03: a = 3.95 Å is inconsistent with the paper's own (015) 2θ (a ≈ 4.37 Å); Fig. 1D's "Bi2Te3 015" label sits at the BiFeO3 in-plane position and far from where (015) should lie. Correct before citing the value.
- A-02: (015) is threefold; twelve peaks need four variants. A-04: interface is less abrupt than stated.
- B-02: weak localization is offered for the 5 nm upturn although the film's conductance is far below e²/h and its magnetoconductance is flat; the paper's own "strong localization or gap opening" (p.7) is the consistent reading.
- E-05: the p.13 sentence attributing transport to bulk conduction does not follow from the thickness curve alone and conflicts with the abstract.
- B-09: α = −0.17 is one channel and cannot show that both surfaces contribute; the Fig. 4 line labelled 1/2π is drawn at about −0.19 instead of −0.159.
- B-08, B-09: 1/π and 1/2π are swapped in the 70 and 15 nm sentences. The HLN formula on p.7 omits "ln".
- B-03, B-06, B-11: hopping versus Kondo, quality on BiFeO3, and "topological" features are stated more firmly than shown.
- C-02, C-03, C-06, C-07, C-08: switching fields differ by about 45 kV/cm; artifact-free is too strong; Fig. S10's caption names Pt electrodes; antiferromagnetic state is not measured; sign reversal does not identify surface states.
- D-05: 100 mV is about 2.5×10^4 above the signal. D-06: eq. 5 has wrong units.
- F-01, F-02, F-04: priority and potential wording.
- Cosmetic: "Fig. 5" and "Fig. 1B" point to the wrong figures; "Bi2FeO3"; Fig. 4 caption says red for blue squares; references 13 and 35 are identical; reciprocal-space axes are λ/(2d) but labelled Å^-1.

## 6. References

Reference 26 [C-001] supports microvolt nonlocal signals in a related system, but not the use made of its efficiency, and its preprint has only thermal Pt data. Reference 24 [C-005] contradicts the density comparison. Reference 28 [C-006] reports a single coherent channel, not two. Reference 25 had no open copy. Reference 39 carries an author correction [C-011], which changes one figure label and does not affect the use made of it here.

## 7. Methods

Sound: zero-field remanent readout, current dependence and reversal, second-harmonic check (published), c-axis structural characterization. Gaps: no leakage or spacing control, drive conditions missing, Fig. 4 error bars and device numbers undefined, cross-material comparison without resistivity, 5 nm analysis outside weak-localization conditions, no data repository.

## 8. What would settle the open questions

Smallest set for the Critical findings (items 1 and 2):

1. Gate or compensation series moving the Fermi level into the bulk gap, with ΔV/I and Hall density on the same devices.
2. Co-fabricated Pt and Bi2Te3 electrodes, first harmonic, same current and spacing, converted to efficiency with measured resistivity.
3. Injector–detector resistance in both states, spacing dependence, control electrode.
4. Table of current, temperature, spacing and device number for Fig. 4, including what was sourced at 5 nm.
5. ARPES or tunnelling on 5 and 10 nm films.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: High-quality, scalable sputtered platform | established in part |
| C-01: Electric-field control | established in part |
| D-02: Orders of magnitude above Pt | not established |
| E-01: Thickness threshold | established in part |
| E-02: Hybridization and a trivial insulating phase | not established |
| E-03: Coherency factor tracks conversion | not established |
| E-04: Surface states dominate | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | (00l) orientation and c | 1 | Supported |  | High |
| A-02 | Twelve-fold φ-scan | 1 | Partially Supported | Minor | High |
| A-03 | In-plane lattice constant 3.95 Å | 2 | Contradicted | Minor | High |
| A-04 | Abrupt interface | 2 | Partially Supported | Minor | Medium |
| A-05 | BiFeO3 out-of-plane parameter | 1 | Supported |  | High |
| A-06 | Epitaxy of both layers | 1 | Supported |  | Medium |
| A-07 | High-quality, scalable sputtered platform | 2 | Partially Supported | Major | High |
| B-01 | Resistivity against thickness | 1 | Supported |  | High |
| B-02 | Weak localization as origin of 5 nm upturn | 2 | Contradicted | Minor | High |
| B-03 | VRH rejected, Kondo form fits | 1 | Partially Supported | Minor | Medium |
| B-04 | n-type, density of order 10^15 cm^-2 | 1 | Supported |  | Medium |
| B-05 | Density slightly higher than typical | 1 | Contradicted | Major | High |
| B-06 | Quality retained on BiFeO3 | 1 | Partially Supported | Minor | Medium |
| B-07 | Weak antilocalization cusp | 1 | Supported |  | High |
| B-08 | 70 nm: one channel | 1 | Contradicted | Minor | High |
| B-09 | 15 nm: two channels | 2 | Unsupported | Minor | High |
| B-10 | 5 nm: WAL quenched | 1 | Supported |  | High |
| B-11 | Topological-insulator features preserved | 2 | Partially Supported | Minor | Medium |
| C-01 | Electric-field control | 2 | Partially Supported | Major | Medium |
| C-02 | Voltage follows polarization exactly | 2 | Partially Supported | Minor | High |
| C-03 | Data free of field artifacts | 1 | Partially Supported | Minor | Medium |
| C-04 | Sign reversal with current | 1 | Supported |  | High |
| C-05 | Leakage excluded | 2 | Unsupported | Major | Medium |
| C-06 | Second harmonic shows thermal magnons | 1 | Partially Supported | Minor | Medium |
| C-07 | Ferroelectricity unchanged for thin electrodes | 1 | Partially Supported | Minor | Medium |
| C-08 | Sign reflects Fermi-surface shift | 2 | Unsupported | Minor | High |
| D-01 | Similar spin Hall angle to SrIrO3 | 2 | Unsupported | Major | High |
| D-02 | Orders of magnitude above Pt | 3 | Unsupported | Critical | High |
| D-03 | Insensitive to layer resistance | 2 | Contradicted | Major | High |
| D-04 | Comparable to or above SrIrO3 | 2 | Partially Supported | Major | Medium |
| D-05 | Tuning can reach 100 mV | 3 | Unsupported | Minor | High |
| D-06 | Edelstein spin density, eq. 5 | 1 | Contradicted | Minor | High |
| E-01 | Thickness threshold | 2 | Partially Supported | Major | Medium |
| E-02 | Hybridization and a trivial insulating phase | 3 | Unsupported | Critical | High |
| E-03 | Coherency factor tracks conversion | 2 | Unsupported | Critical | High |
| E-04 | Surface states dominate | 3 | Unsupported | Critical | High |
| E-05 | Bulk conduction governs spin transport | 2 | Unsupported | Minor | Medium |
| E-06 | Film resistance has no influence | 2 | Unsupported | Major | High |
| F-01 | Simple, direct new approach | 2 | Partially Supported | Minor | High |
| F-02 | First electric-field modulation in a TI | 2 | Cannot Evaluate | Minor | Medium |
| F-03 | No parasitic shunting | 1 | Supported |  | Medium |
| F-04 | Technological potential | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | X. Huang et al. (doi:10.1038/s41563-024-01854-8) | full text | confirmed |
| C-002 | J. Park (arXiv:1212.0481) | full text | confirmed |
| C-003 | J. J. Lee et al. (arXiv:1205.4258) | full text | confirmed |
| C-004 | Y. Zhang et al. (doi:10.1038/nphys1689) | full text | confirmed |
| C-005 | H.-T. He et al. (doi:10.1103/PhysRevLett.106.166805) | full text | confirmed |
| C-006 | Y. S. Kim et al. (doi:10.1103/PhysRevB.84.073109) | full text | confirmed |
| C-007 | O. Mosendz et al. (arXiv:1009.5089) | full text | confirmed |
| C-008 | L. J. Cornelissen et al. (doi:10.1038/nphys3465) | full text | confirmed |
| C-009 | Y. Kumar et al. (doi:10.1126/sciadv.aeh2170) | full text | confirmed |
| C-010 | S. M. Farzaneh and S. Rakheja (doi:10.1103/PhysRevMaterials.4.114202) | full text | confirmed |
| C-011 | Author Correction to reference 39 (doi:10.1038/s41563-026-02612-8) | full text | confirmed |

## Appendix C: Limits of this review

- The preprint's supplement (cited as Figs. S1–S12) was not available. The published supplement (S1–S10) was used; it may differ from what the preprint referred to, and findings that use it say so.
- The published main text was only compared at selected passages. It keeps the bulk-conduction sentence, the "slightly higher" density and a = 3.95 Å.
- C-001, C-004, C-005, C-006, C-008 and C-010 were read as arXiv versions. The Pt finding depends on the preprint of reference 26.
- The current source's compliance limit and typical Pt film resistivity were not verified.
- References 25, 35, 39 and most background references were not opened; their records only were checked.
- Values read from plots carry the stated reading uncertainties; no raw data are available.
