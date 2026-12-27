# Review of "Electric Field Assisted Charge Transfer Mediated Electronic Coupling in Ferromagnetic/Multiferroic Hetero-structure"

| | |
|---|---|
| Paper | arXiv:2611.30598v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that in LaCoO3 (LCO, 5 nm) on BiFeO3 (BFO, 15 nm) on SrTiO3, electrons move from Co to Fe through oxygen, that a positive bias enhances this transfer, and that the transfer causes exchange bias and lowers the ferroelectric polarization. The growth of coherently strained films is well shown, the bilayer develops an Fe magnetic dichroism that the BFO film alone lacks, and a small loop shift that reverses with cooling field is measured. The charge-transfer account is not established. The paper's second set of absorption spectra shows neither the Co edge shift nor the loss of the Fe low-energy peak on which the zero-bias valence assignment rests. The bias-induced valence changes in the fits imply far more stored charge than the applied voltage can hold. The polarization change attributed to bias was measured in a temperature series with no bias history.

**In plain language.** The authors stacked two very thin oxide films and looked for electrons moving between them, and for a voltage controlling that movement. The films themselves look well made, and something magnetic does change when they are combined. The measurements shown do not demonstrate that electrons move in the way described, or that a voltage controls the magnetic or electrical behaviour.

## 2. What the paper establishes

- Epitaxial, c-axis oriented, coherently strained LCO and BFO layers on SrTiO3, with internally consistent lattice parameters (A-01, A-02).
- A net Co moment at 3.5 K and 6 T, and a parallel Fe moment in the bilayer that the BFO film alone does not show (D-05, D-06). Using the BFO film as a null for the Fe dichroism is a sound control.
- A magnetic onset near 75 K matching the LCO film, over a second contribution that persists to high temperature (D-01, in part).
- A loop shift, opposite for the two cooling directions, of about 20-30 Oe up to 40 K and 6-9 Oe at 65-100 K (D-03 and D-04, in part).
- The bilayer device passes more current and gives a smaller apparent loop polarization than the BFO device (E-01, E-03, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Valence changes that define the charge transfer are not established (F-01, F-02, B-03, B-04, C-01)

*Co.* Fig. 2a shows the bilayer Co edge about 0.4-0.55 eV above that of the LCO film. The XMCD-run spectra of the same two structures (Figs. 4e, S4c) have Co L3 at 777.8 eV and L2 at 793.1 eV in both. No energy calibration is described. The cited source for Co4+ reports coincident L3 energies for LaCoO3 and La0.7Sr0.3CoO3 in its dichroism spectra [C-005].

*Fe.* Fig. 2b shows the low-energy L3 peak smeared into a shoulder in the bilayer, read as filled t2g states. Fig. 4f shows the same peak clearly resolved in the bilayer. In reference iron oxides, Fe2+ raises the relative weight of this peak rather than lowering it [C-001].

*Photoemission.* The zero-bias Co fit uses components closer together than the measured width, without stated constraints or a single-valence reference.

**Would resolve it:** depth-resolved EELS or XAS on bilayer and single films with valence standards and a simultaneous energy reference.

#### I-2: The bias dependence does not show enhanced or one-way transfer (C-04, C-05, C-06, C-02, C-03)

*Size (calculation by this review).* Table-1 has Co4+ rising from 43 % to 76 % and Fe2+ from 26 % to 55 % at +9.5 V. With a = 3.9 Å, one electron per unit-cell area is 105 µC/cm². The changes correspond to about 450 µC/cm² (Co) and 1100 µC/cm² (Fe). All 9.5 V across 15 nm of BFO with an assumed ε_r of 100 holds about 56 µC/cm². The estimate assumes the fractions apply to the whole layer; depth weighting lowers the Fe figure but still needs several hundred µC/cm². A large steady current with non-equilibrium valences would evade the bound, but the paper reports no current in this measurement.

*Fits.* At +9.5 V the 2p3/2:2p1/2 area ratios are 2.4-3.2 instead of about 2, and Fe satellites are fitted only at +9.5 V.

*Potential shifts.* The O 1s and core-line shifts are not separated from the electrostatic drop across the stack. Their appearance at one polarity only argues against a simple drop, but a leaky junction also responds asymmetrically.

*Negative bias.* The text says nothing significant changes. Figs. 3b-d show changes in the Co satellite region, the O 1s shoulder and the Fe line.

**Would resolve it:** a voltage series of both signs with return to 0 V, Au, La and Bi reference levels, one constrained fit model, and the current at each point.

#### I-3: The polarization change is not tied to bias or to Fe2+ (E-05, E-02, E-03)

The 30 K value (18.8 µC/cm²) comes from a 100 Hz loop with no static bias history. The bias-dependent spectra were taken separately at 20 K. A colder, more resistive LCO taking more of the voltage, or incomplete switching at ±10 V, would also shrink the loop. The loops are rounded, as lossy samples can give [C-003], PUND is named in the methods but not shown, and the leakage current axis reaches about 0.9 A. The link from leakage to Fe valence is asserted.

**Would resolve it:** PUND switched charge before and after a dc bias at 20-30 K, with I-V at the same temperature and a BFO control.

### 3.2 Major

#### I-4: Interfacial magnetic coupling is shown only in part (D-02, D-03, F-05)

The spin reorientation said to vanish in the bilayer is at most a weak change of slope in the BFO film (Fig. S4b), too small to test its absence in the bilayer. The loop shift is small (about 5 % of the coercive field at 5 K, 9 % at 40 K), with no field protocol, remanence check [C-002] or LCO-film loop, so its interfacial origin is open, although its temperature dependence argues against a purely instrumental offset. Loops stay open at 125 K, well above LCO ordering [C-010]. The Fe dichroism does point to some interaction between the layers, but not to the charge-transfer, bias-driven coupling the abstract describes. **Would resolve it:** identical ±field-cooled loops on an LCO film and a standard, and a spacer or thickness series following the Fe dichroism.

#### I-5: The exchange mechanism and spin states are assumed (B-06, D-07, D-08)

High-spin states are assumed in the dichroism discussion and then described as shown by it. XMCD cannot identify double exchange. For high-spin d5 and d6 ions both eg shells are half filled, for which the usual 180° rule gives antiferromagnetic superexchange, not the ferromagnetic sign stated (textbook rule, not checked against an opened source). **Would resolve it:** multiplet or sum-rule spin moments and an orbital-resolved exchange calculation.

#### I-6: Interface chemistry and the role of strain are untested (A-03, F-03)

HAADF contrast cannot see Co/Fe exchange, which would itself produce mixed valence and an Fe moment. Only one strain state was grown. **Would resolve it:** EELS profiles and a strain series.

## 4. Minor and cosmetic points

- F-06: no magnetic quantity is measured under an electric field, so the voltage-controlled anisotropy application is an outlook without data.
- B-02: the plotted L3 shift is about 0.4 eV, not 0.6 eV; the text's 781 and 796 eV sit about 1 eV above the figure.
- B-01, B-05: spin mixture and orbital polarization rest on small or uncalibrated features; the Fe dichroism changes sign across L3.
- D-01, D-04: the state above 76 K is not simply paramagnetic; the blocking temperature is only bracketed.
- E-01, E-04: current units look wrong; the BFO loops at 30 and 300 K differ more than "unaffected" suggests.
- F-04: bias-enhanced strain is an untested suggestion.
- Fig. 2 caption reads "dyz / dyz"; "Tittle", "splited", "then LCO" and a table-of-contents draft remain in the file.
- The single BFO film's moment (8.8-10.9 emu/cm³) is several times the bilayer's and unexplained.

## 6. References

Merz et al. [15] does not support reading a Co edge shift as Co4+ [C-005]. Hill et al. [27], on hafnia films, does not support an Fe valence assignment [C-008]. Meng et al. [17], which carries a 2023 correction whose content was not read, supports Fe2+ by interfacial transfer at a different interface [C-006]. Li et al. [13] supports the LCO transition [C-010]. Zhao et al. [21], Park et al. [28] and Siemons et al. [S7] could not be judged.

## 7. Methods

Structural characterization is sound apart from missing chemical mapping. Measuring both cooling directions and a BFO-film XMCD null are good practice. The gaps are energy calibration and valence standards for spectroscopy; reference levels, reversibility and a constrained fit for bias photoemission; a stated field protocol and LCO-film control for magnetometry; switched-charge measurements for the ferroelectric data; sample counts; and raw data.

## 8. What would settle the open questions

The first three form the smallest set that would address the Critical findings.

1. Operando HAXPES voltage series with reference levels, return to 0 V, current log and constrained fits.
2. Co and Fe valence across the interface (EELS or XAS with standards) on bilayer and single films.
3. PUND before and after dc bias at low temperature, with I-V and a BFO control.
4. Loop-shift protocol with LCO-film and standard-sample controls.
5. Spacer or thickness series following the Fe dichroism.
6. Magnetic anisotropy under gate voltage.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: Co to Fe charge transfer via oxygen | not established |
| F-02: multivalency of Co and Fe | not established |
| D-03: exchange bias at the interface | established in part |
| C-04: bias enhances the transfer | not established |
| C-06: transfer is unidirectional | not established |
| E-05: enhanced transfer lowers polarization | not established |
| F-05: electronic coupling of the layers | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | c-axis, single phase | 1 | Supported | none | High |
| A-02 | Strained epitaxy | 1 | Supported | none | High |
| A-03 | No interdiffusion | 2 | Unsupported | Major | Medium |
| B-01 | Mixed-spin Co3+ in LCO | 1 | Partially Supported | Minor | Medium |
| B-02 | 0.6 eV Co shift | 1 | Contradicted | Minor | High |
| B-03 | Co4+ from shift | 2 | Unsupported | Major | Medium |
| B-04 | Fe t2g filling | 2 | Contradicted | Major | Medium |
| B-05 | XLD orbital polarization | 2 | Partially Supported | Minor | Medium |
| B-06 | High spin from XLD | 2 | Unsupported | Major | Medium |
| C-01 | Co3+/4+ from zero-bias fit | 2 | Unsupported | Major | Medium |
| C-02 | O 1s shift as extra electrons | 2 | Unsupported | Major | Medium |
| C-03 | No change at negative bias | 2 | Contradicted | Major | High |
| C-04 | Bias enhances transfer | 3 | Unsupported | Critical | High |
| C-05 | Size of bias-induced valence change | 3 | Unsupported | Critical | High |
| C-06 | Unidirectional transfer | 2 | Unsupported | Critical | High |
| D-01 | Transition below 76 K | 1 | Partially Supported | Minor | High |
| D-02 | Absent spin reorientation | 2 | Unsupported | Major | Medium |
| D-03 | Exchange bias | 2 | Partially Supported | Major | Medium |
| D-04 | Blocking temperature 125 K | 2 | Partially Supported | Minor | Medium |
| D-05 | Co XMCD | 1 | Supported | none | High |
| D-06 | Parallel Co and Fe moments | 2 | Supported | none | Medium |
| D-07 | Double exchange from XMCD | 2 | Unsupported | Major | Medium |
| D-08 | GKA ferromagnetic sign | 2 | Unsupported | Major | Medium |
| E-01 | Bilayer leaks more | 1 | Partially Supported | Minor | Medium |
| E-02 | Leakage from Fe valence | 2 | Unsupported | Major | Medium |
| E-03 | Pr values | 2 | Partially Supported | Major | Medium |
| E-04 | BFO Pr unchanged on cooling | 1 | Partially Supported | Minor | Medium |
| E-05 | Bias lowers polarization | 3 | Unsupported | Critical | High |
| F-01 | Co to Fe transfer | 2 | Unsupported | Critical | Medium |
| F-02 | Co and Fe multivalency | 2 | Unsupported | Critical | Medium |
| F-03 | Strain initiates transfer | 2 | Unsupported | Major | Medium |
| F-04 | Bias-enhanced strain | 2 | Unsupported | Minor | Medium |
| F-05 | Electronic coupling | 3 | Partially Supported | Major | Medium |
| F-06 | VCMA usefulness | 3 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Fe valence spectra, arXiv:1605.06869 | full_text | confirmed |
| C-002 | Sawicki et al., SQUID magnetometry artefacts | full_text | confirmed |
| C-003 | Scott, Ferroelectrics go bananas (2008) | abstract | confirmed |
| C-004 | Nakajima et al., electron-yield saturation (1999) | abstract | confirmed |
| C-005 | Merz et al. (2010) | full_text | corrected |
| C-006 | Meng et al. (2019) | abstract | confirmed |
| C-007 | Zhao et al. (2022) | metadata | unverified |
| C-008 | Hill et al. (2024) | abstract | confirmed |
| C-009 | Park et al. (2007) | abstract | confirmed |
| C-010 | Li et al. (2023) | full_text | confirmed |
| C-011 | Siemons et al. (2014) | abstract | confirmed |
| C-012 | Yu et al. (2010) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from plots carry reading uncertainty; no raw data were available.
- Of the paper's references, only [13], [15], [17], [27], [28], [34] and [S7] were opened for content, several as abstracts; [21] could not be read, the others were not read, nor was the correction to [17].
- The Goodenough-Kanamori argument and the HAXPES practice items rest on the reviewer's knowledge, not on opened sources.
- The electrostatic bound uses an assumed permittivity and a parallel-plate model.
