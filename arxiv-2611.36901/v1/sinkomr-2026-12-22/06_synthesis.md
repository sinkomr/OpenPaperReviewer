# Review of "KTaO3-based Double Quantum Dots in the single-electron limit"

| | |
|---|---|
| Paper | arXiv:2611.36901v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports conducting-AFM-written quantum dots at the CaZrO3/KTaO3(100) interface: Coulomb blockade in single dots, side-gate tuning, a two-to-one change of charge-transition families in one double dot, and low-occupancy charge labels in another. The data show that gate-tunable single-electron charging devices can be written on this material, with two charge centres of very different gate coupling. They do not yet establish the stronger statements. The empty state (0,0), and so the (1,1), (2,0), (0,2) labels, rests on transport lines vanishing, without charge sensing. The merger into one dot is not distinguished from one family of lines fading. The local-gating and material-comparison statements go further than the data. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The authors drew very small electron traps into an oxide crystal and controlled them with voltages. The data show that the traps work as switches for single electrons. They do not yet prove that a trap was emptied completely, or that two traps merged into one.

## 2. What the paper establishes

- Single-electron charging in c-AFM-written CZO/KTO devices (B-01).
- A zero-bias gap that shrinks with back gate (C-02), and clean parallel transition lines with fitted slopes in device S2 (D-01, D-02).
- Two families of transitions with distinct slopes in D1 (E-01); this review recovers about -3.1 to -3.5 and -0.9 to -1.1 from the figure image.
- Two gates that set the two charge numbers of D2 independently (F-03) in a weakly coupled regime (F-06).
- Background statements on KTO, oxide dot theory and superconductivity (A-04, A-06 to A-09), and a modest outlook (G-04).

Methods done well: the 0 to 18 T field series on S1, uncertainties on the Fig. 2 slopes, and points overlaid with fits in Fig. 4d.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The empty state and the absolute charge labels are not established (F-04, F-05)

In Fig. 4c the conductance falls toward the region labelled (0,0), which is at the noise floor. There is no charge sensor. As gate voltage lowers the electron number, tunnel barriers can close first, so lines vanish while electrons remain [C-001]. The data give some support: within the window, visible lines of one family are not crossed by further lines of the other for about one to three periods. That makes (0,0) plausible, not shown. The (1,1), (2,0) and (0,2) labels inherit this, and no interdot transition is resolved, so their use for singlet-triplet qubits is untested. The data are at 12 T, which the abstract does not say. What holds: successive charge transitions of two centres under two gates.

#### I-2: Merger into a single dot is not distinguished from loss of one family (E-03, E-04)

The single family at high voltage has slope about -0.85 to -1.05 (this review, from the figure image), consistent with the shallow family (-0.99). A merged dot should have a slope weighted between -3.25 and -0.99: about -2.1 for equal SG6 capacitances, which the stated SG6 position (centred on the interdot barrier) would suggest. A value near -0.99 needs the steep dot's SG6 capacitance below about 0.07 of the other's, which the paper does not show. The left dot opening to its lead would give the same map. No measure of interdot coupling is shown. What holds: the visible families go from two to one.

#### I-3: The identity of the two D2 islands is uncertain (F-02)

Line periods give side-gate capacitances of about 49 aF and 7 aF (calculation, from Fig. 4d). The Fig. 4b drawing puts the gate about 430 nm from two islands about 100 nm apart. A sevenfold difference is not expected from that layout if drawn to scale. An unintended dot near the gate would explain it.

#### I-4: Well-resolved diamonds are overstated (C-01)

At zero field the diamonds do not close and no edges are drawn. Blockade with diamond-like features is shown.

#### I-5: Local gating and its trend are shown only weakly (D-03, D-04)

Two gates with a coupling ratio of 1.4 do not separate local from long-range coupling; the STO long-range coupling also falls with distance [C-007]. The quoted distances (1.2, 1.6 um) disagree with the Fig. 2a scale bar (about 0.3, 0.5 um, if the schematic is to scale). The unequal couplings in D1 and D2 point to spatial selectivity, but depend on dot assignments that are not tested. No other-cooldown data are shown.

#### I-6: Summary and material-comparison conclusions go beyond the data (G-01, G-02)

Occupation and configuration control combine I-1 and I-2 from two devices. That KTO's properties enable control not achieved on STO has no comparison device or cited failed attempt.

## 4. Minor and cosmetic points

- C-04: the bias values marked in Fig. 1a (about ±2.9 and -4.3/+4.8 mV) far exceed the Table S1 charging energies (0.45 to 1.0 meV, at 18 T). The series dot proposed on p. 8 would divide the bias, so these values need not be energies of the main dot; the Fig. 1 caption should say so or show the division.
- C-08: the series dot is offered as a possible cause ("can instead arise") and is not tested.
- A-01: "oxide quantum dot devices have so far involved a single dot" conflicts with the ZnO multi-dots the paper cites and with [59].
- A-02, A-03: the STO consequences are inferences from waveguide data.
- A-05: greater uniformity and reproducibility of KTO is asserted.
- B-03: island size is a design value. B-04: Fig. S3 is missing.
- C-03: the excited-state mechanism is possible but not matched to cotunneling steps.
- C-05: Table S1 has no uncertainties; row D1 gives Cs+Cd+Cg = 161.8 aF against CSigma = 160.7 aF.
- C-06, C-07: pairing statements rest on one device.
- E-02: D1 dot assignment is after the fact.
- E-05: the abstract says side and back gate; Fig. 3 uses two side gates. The Fig. 3 caption calls them GL and GR.
- F-01: per-line slopes range wider than quoted.
- G-03: bulk microwave loss does not predict low-frequency charge noise.
- D-02 note: the Vbg ratio is -4.24 and -4.29, closer to -4.3 than to -4.2.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Sources [46], [48], [49], [52] and [24] support their use. [27] supports its numbers but not the double-dot consequence drawn from them. [58] supports low bulk loss, not low charge noise. [59] is a concurrent oxide double dot. [31] was read only as an abstract, which gives no permittivity value; the number is corroborated by [C-008]. Other background references were checked for record only or not at all.

## 7. Methods

The writing recipe is stated in enough detail to follow. Gaps: no scaled layout for D1 and inconsistent distances for S2; no diamond fits; no slopes for the merged regime; no charge sensing; one device per observation; no deposited data.

## 8. What would settle the open questions

1. Charge sensing on D2, or a much wider negative sweep with barrier compensation (I-1). Smallest set for the main claim.
2. Slopes and line periods in regions I and II of D1, and anticrossings along the path between them (I-2).
3. Scaled layouts and a third gate to locate each dot (I-3, I-5).
4. Fig. S3 with fitted diamonds and a two-dot bias model for S1 (I-4; C-04, C-08).
5. Lever arm versus distance over a wide range, with several cooldowns (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: single-electron devices on CZO/KTO | established |
| C-01: well-resolved diamonds | established in part |
| D-03: side gates act locally | established in part |
| E-03: single-dot to double-dot crossover | established in part |
| F-04: filled from empty (0,0) | established in part |
| F-05: (1,1), (2,0), (0,2) accessible | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Oxide dots have been single so far | 2 | Contradicted | Minor | High |
| A-02 | Sketched-gate non-locality prevents double dots | 1 | Partially Supported | Minor | Medium |
| A-03 | An STO island cannot be emptied | 2 | Unsupported | Minor | Medium |
| A-04 | KTO is a high-permittivity quantum paraelectric | 1 | Supported | none | Medium |
| A-05 | KTO is more uniform and reproducible | 2 | Unsupported | Minor | Medium |
| A-06 | No gate-defined KTO dot before | 2 | Supported | none | Low |
| A-07 | d orbitals suppress contact hyperfine | 1 | Supported | none | Medium |
| A-08 | LAO/STO theory predicts high-fidelity SWAP | 1 | Supported | none | High |
| A-09 | Superconductivity at KTO interfaces | 1 | Supported | none | Medium |
| B-01 | Single-electron devices are demonstrated | 2 | Supported | none | Medium |
| B-02 | Canvas fabrication | 1 | Supported | none | Medium |
| B-03 | Island size | 1 | Partially Supported | Minor | Medium |
| B-04 | Supplementary items provided | 1 | Contradicted | Minor | High |
| C-01 | Well-resolved Coulomb diamonds | 2 | Partially Supported | Major | Medium |
| C-02 | Gap shrinks with back gate | 1 | Supported | none | High |
| C-03 | Excited-state lines from cotunneling-assisted tunneling | 2 | Partially Supported | Minor | Medium |
| C-04 | Onset assignments and excitation energy | 2 | Unsupported | Minor | Medium |
| C-05 | Table S1 diamond parameters | 2 | Cannot Evaluate | Minor | High |
| C-06 | No diamond doubling | 2 | Partially Supported | Minor | Medium |
| C-07 | Preformed pairs not generic | 2 | Partially Supported | Minor | Medium |
| C-08 | Gap from an accidental series dot | 2 | Unsupported | Minor | Medium |
| D-01 | Single family of lines in S2 | 1 | Supported | none | High |
| D-02 | Lever-arm ratios | 1 | Supported | none | High |
| D-03 | Side gates act locally | 2 | Partially Supported | Major | Medium |
| D-04 | Distance trend across cooldowns | 2 | Unsupported | Major | Medium |
| E-01 | Two families of lines in D1 | 2 | Supported | none | High |
| E-02 | Dot assignment in D1 | 2 | Partially Supported | Minor | Medium |
| E-03 | Single-dot to double-dot crossover | 2 | Partially Supported | Major | Medium |
| E-04 | Interdot barrier lowering | 2 | Unsupported | Major | Medium |
| E-05 | Gates named in the abstract | 1 | Contradicted | Minor | High |
| F-01 | Two line families in D2 | 1 | Partially Supported | Minor | Medium |
| F-02 | Assignment of families to the two islands | 2 | Unsupported | Major | Medium |
| F-03 | Independent control of occupations | 1 | Supported | none | High |
| F-04 | Empty double dot and filling from zero | 3 | Partially Supported | Major | Medium |
| F-05 | (1,1), (2,0), (0,2) for singlet-triplet qubits | 3 | Partially Supported | Major | Medium |
| F-06 | Weakly coupled limit | 2 | Supported | none | Medium |
| G-01 | Gates set occupation and configuration | 2 | Partially Supported | Major | Medium |
| G-02 | Control enabled by KTO | 2 | Unsupported | Major | Medium |
| G-03 | Low intrinsic dielectric noise | 2 | Unsupported | Minor | Medium |
| G-04 | First step toward hybrid devices | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | R. Hanson, L. P. Kouwenhoven, J. R. Petta, S. Tarucha, L. M. K. Vandersypen, Spins in few-electron quantum dots, Rev. Mod. Phys. 79, 1217 (2007) | full_text | confirmed |
| C-002 | W. G. van der Wiel, S. De Franceschi, J. M. Elzerman, T. Fujisawa, S. Tarucha, L. P. Kouwenhoven, Electron transport through double quantum dots, Rev. Mod. Phys. 75, 1 (2002) | full_text | confirmed |
| C-003 | G. Meucci et al., A Negative-U Double Quantum Dot in a LaAlO3/SrTiO3 Membrane on Silicon, arXiv:2611.27428 (2026) | full_text | confirmed |
| C-004 | K. Noro et al., Charge sensing of few-electron ZnO double quantum dots probed by radio-frequency reflectometry, Phys. Rev. Applied 26, 014065 (2026) | abstract | confirmed |
| C-005 | R. Schleser et al., Cotunneling-mediated transport through excited states in the Coulomb-blockade regime, Phys. Rev. Lett. 94, 206805 (2005) | abstract | confirmed |
| C-006 | K. Baba et al., Formation of few-electron triple quantum dots in ZnO heterostructures, Scientific Reports 15, 36612 (2025) | abstract | confirmed |
| C-007 | A. Nethwewala et al., Long-Range Nanoelectromechanical Coupling at the LaAlO3/SrTiO3 Interface, arXiv:2404.00575 (2024) | full_text | confirmed |
| C-008 | J. T. McCourt et al., Electrostatic control of quantum phases in KTaO3-based planar constrictions, arXiv:2506.18894 (2025) | full_text | confirmed |
| C-009 | Y. Fujii, T. Sakudo, Dielectric and Optical Properties of KTaO3, J. Phys. Soc. Jpn. 41, 888 (1976) | abstract | confirmed |
| C-010 | A. Sierant, J. Czarnecki, B. Szafran, P. Wójcik, Spin SWAP operation in double quantum dots at the LaAlO3/SrTiO3 interface, arXiv:2606.06948 (2026) | full_text | confirmed |
| C-011 | L. Chen et al., Two-Dimensional Superconductivity at the CaZrO3/KTaO3 (001) Heterointerfaces, ACS Nano 20, 11949 (2026) | abstract | confirmed |
| C-012 | G. E. D. K. Prawiroatmodjo et al., Transport and excitations in a negative-U quantum dot at the LaAlO3/SrTiO3 interface, Nat. Commun. 8, 395 (2017) | full_text | confirmed |
| C-013 | R. G. Geyer, B. Riddle, J. Krupka, L. A. Boatner, Microwave dielectric properties of single-crystal quantum paraelectrics KTaO3 and SrTiO3 at cryogenic temperatures, J. Appl. Phys. 97, 104111 (2005) | abstract | confirmed |

## Appendix C: Limits of this review

Fig. S3 was not available. No raw data were available; slopes and distances were read from figure images, and the slope analysis of Fig. 3a is this review's own projection of a compressed colour image. The paper's references other than those in the citations table were not opened; no finding rests on them. Novelty statements (A-06) were checked only by a brief search, which cannot show absence. Statements marked as recollection in A-04 and A-07 are not verified.
