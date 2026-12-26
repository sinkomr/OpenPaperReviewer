# Review of "Divalent Yb in the Ca3Pd4Bi8 Structure Type: Crystal Growth and Physical Properties of Yb3Pd4Bi8"

| | |
|---|---|
| Paper | arXiv:2610.32524v1 |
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

The paper reports growth of Yb3Pd4Bi8, assigns it the Ca3Pd4Bi8 structure type, finds it diamagnetic and metallic, and uses DFT with the Yb 4f shell in the core to discuss density of states and Dirac crossings. The central results stand: the structure type, the divalent, non-magnetic Yb, metallic transport, Bi-dominated states at the Fermi level and the symmetry-enforced fourfold lines. Several supporting statements do not. The Debye temperature of 107.5 K is incompatible with the plotted heat capacity for 15 atoms per formula unit, and two abstract statements about the calculation need narrowing. Smaller points: Table II omits one of the four Bi sites, and the resistive drop is called extrinsic without a test.

**In plain language.** The authors made a new metal containing ytterbium, and the evidence that ytterbium is non-magnetic in it is good. One table of atom positions is missing a row. A number describing its lattice vibrations does not fit their own graph. Whether it becomes superconducting at very low temperature is still open.

## 2. What the paper establishes

- A needle-like crystal grown from Bi flux with an orthorhombic Pbam cell matching the Ca analogue (A-01, A-03, F-01).
- A negative, nearly isotropic susceptibility that excludes more than a small Yb3+ fraction (B-01, B-02).
- Metallic resistivity, RRR about 4, fitted by Bloch-Grüneisen above the low-temperature region (C-01 to C-03).
- A step in C/T at 0.78 K, reported with its origin left open (C-09).
- DFT: N(EF) 5.86 states/eV/f.u. with spin-orbit coupling, Bi the largest share (D-02, D-03); shortest contacts reproduced to about 2% (D-01).
- Symmetry: twofold degeneracy everywhere, five fourfold lines, computed crossings at EF, with an explicit transverse cut showing linear splitting at one (E-01 to E-03, E-05). Testing the dispersion perpendicular to the line is a sound step.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Debye temperature does not match the plotted heat capacity (C-10)

With θD=107.5 K and 15 atoms per formula unit the Debye model gives C/T of 2.31 and 6.08 J mol−1K−2 at 10 and 19.9 K; Fig. 4 shows 1.51 and 3.92. The red curve is reproduced by θD=107.5 K only with about 9.6 atoms per formula unit plus γ≈0.031. Low-temperature values with 15 atoms suggest θD≈125 K. Either the amplitude was free or the molar scale is off; the paper does not say. So the "excellent agreement" with θR=105 K is not shown by the data as plotted: if only the scale is wrong, 107.5 K would stand but the C/T values would not. No γ is reported. **Resolve:** check the molar mass used, refit with n fixed, report γ.

#### I-2: Two abstract statements about the calculation need narrowing (D-04, D-05)

The "within 1%" density of states is 5.46 against 5.41, both without spin-orbit coupling, although the abstract places it in the spin-orbit sentence; the spin-orbit value for Yb is 5.86 and none was computed for Ca. The similarity cannot indicate an inert 4f shell, because that shell was frozen in the core, as II.B and III.E say but the abstract does not. Divalent Yb still rests on the magnetization. **Resolve:** compute Ca with spin-orbit coupling; test the valence with 4f electrons active.

## 4. Minor and cosmetic points

- Table II omits a Bi site (A-05): it lists 12 Bi per cell, which is Yb3Pd4Bi6, and its shortest Bi–Bi contact is 3.264 Å against 3.123 Å in Table III. The Ca analogue's Bi4 [C-001] gives 3.104 Å, and Table I's 47 parameters and the 30-atom cell imply it was used. Restore the row and deposit the CIF; the structure assignment stands.
- The origin of the low-temperature anomalies is not tested (C-06, C-07). ρ drops below about 1.8 K (to 1.8 µΩ cm at 0.85 K) and C/T steps at 0.78 K. On Fig. 4's scale a bulk jump of about 1.43γTc would be about 1% of the axis. Pd–Bi flux phases with suitable Tc exist [C-003], but bulk superconductivity below 1 K is not excluded. The paper hedges in the Fig. 3 caption and III.C and draws no conclusion from it in the abstract or IV.
- EDS composition is asserted without numbers (A-02).
- "Excellent" fit with GoF 5.09 and residuals near 5 e/Å3 (A-04).
- The Bi1 constraint's effect is not shown; the printed Yb1 ADP tensor is not positive definite and U22 is probably 0.0042, not 0.00042 (A-06).
- The Ca susceptibility is −1.57e-4 in the source, not about −2e-4 [C-001] (B-04); no estimate supports the core-electron explanation or the "consistent with closed 4f14" remark (B-05, B-06).
- Electron-phonon scattering does not explain the fall below 6 K (C-04); no onset at 5.4 K is visible (C-05); field suppression is not shown (C-08).
- Geometry does not test the valence (D-08); the origin of the N(EF) increase is not isolated (D-10).
- Four crossings lie on two nodal lines, not four lines (E-04). Along-line slope is node dispersion, not cone anisotropy (E-06). Metallicity alone does not rule out a Z2 index (E-07).
- The YbB12 oscillation study cited attributes them to the bulk, not surface states [C-002] (F-03).

## 6. References

[22] supports the structure prototype and Debye temperatures but its Ca susceptibility is quoted too large. [12] is contrary to the use made of it. [15] and [20] support their numbers; [23] supports the general principle. [21] and [38] were not read (records matched only).

## 7. Methods

Sound: synthesis description, two-orientation magnetometry, the Bloch-Grüneisen fit, converged DFT settings, the PBEsol check and the perpendicular band cut. Gaps: incomplete structure report, no composition numbers or sample list, unexplained heat-capacity normalisation, no test of the low-temperature anomalies, a calculation that fixes the valence, no data statement.

## 8. What would settle the open questions

1. Check the heat-capacity normalisation and refit with n=15 and a γT term (I-1).
2. Run Ca with spin-orbit coupling and a 4f-active Yb calculation (I-2).
3. Measure ρ, χ and C below 1 K on polished crystals (C-06, C-07).
4. Restore Bi4 and deposit the CIF (A-05).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: Ca3Pd4Bi8 structure type, Pbam | established |
| B-01: nearly isotropic diamagnetism | established |
| B-02: divalent, non-magnetic Yb | established |
| C-01: metallic resistivity | established |
| D-03: Bi 6p states dominate at EF | established |
| D-04: DOS within 1% of Ca analogue | established in part |
| D-05: consistent with inert 4f shell | established in part |
| E-02: symmetry-enforced fourfold lines | established |
| E-03: crossings at EF give Dirac points | established |
| F-01: rare-earth analogue with divalent Yb | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Self-flux growth | 1 | Supported | none | High |
| A-02 | EDS stoichiometry | 1 | Unsupported | Minor | High |
| A-03 | Structure type | 2 | Supported | none | Medium |
| A-04 | Quality of refinement | 1 | Partially Supported | Minor | Medium |
| A-05 | Table II as the refined model | 2 | Contradicted | Minor | High |
| A-06 | ADP constraint | 1 | Unsupported | Minor | High |
| A-07 | Short Pd–Pd contact | 1 | Supported | none | Medium |
| A-08 | Ionic-radius rationale | 1 | Supported | none | Low |
| B-01 | Diamagnetic, nearly isotropic | 1 | Supported | none | High |
| B-02 | Yb is divalent | 2 | Supported | none | High |
| B-03 | Low-temperature upturn | 1 | Supported | none | Medium |
| B-04 | Comparison with analogues | 1 | Partially Supported | Minor | High |
| B-05 | Why the magnitude is larger | 1 | Unsupported | Minor | Medium |
| B-06 | Core term after subtraction | 2 | Unsupported | Minor | Medium |
| C-01 | Metallic resistivity | 1 | Supported | none | High |
| C-02 | RRR | 1 | Supported | none | High |
| C-03 | Bloch-Grüneisen fit | 1 | Supported | none | High |
| C-04 | Electron-phonon over whole range | 1 | Partially Supported | Minor | High |
| C-05 | Onset near 5.4 K | 1 | Unsupported | Minor | Medium |
| C-06 | Transitions not bulk | 2 | Partially Supported | Minor | Medium |
| C-07 | Extrinsic superconductivity | 2 | Unsupported | Minor | High |
| C-08 | Field suppression | 1 | Cannot Evaluate | Minor | High |
| C-09 | Step at 0.78 K | 1 | Supported | none | Medium |
| C-10 | Debye fit and θD | 2 | Contradicted | Major | High |
| C-11 | θR of analogues | 1 | Supported | none | High |
| D-01 | Relaxed geometry | 2 | Supported | none | Medium |
| D-02 | N(EF) with SOC | 1 | Supported | none | Medium |
| D-03 | Bi states at EF | 2 | Supported | none | Medium |
| D-04 | 1% DOS agreement | 2 | Partially Supported | Major | High |
| D-05 | Inert 4f shell | 2 | Partially Supported | Major | High |
| D-06 | Curves above −2 eV | 1 | Supported | none | Medium |
| D-07 | Agreement with literature N(EF) | 1 | Supported | none | Medium |
| D-08 | Geometry confirms Yb2+ | 2 | Partially Supported | Minor | Medium |
| D-09 | p3/2 over-representation | 1 | Supported | none | Medium |
| D-10 | Origin of the N(EF) increase | 2 | Unsupported | Minor | Medium |
| E-01 | Twofold degeneracy, no Weyl | 1 | Supported | none | High |
| E-02 | Five fourfold lines | 2 | Supported | none | Medium |
| E-03 | Crossings at EF | 2 | Supported | none | Medium |
| E-04 | Count of nodal lines | 1 | Partially Supported | Minor | High |
| E-05 | Linear transverse cone | 2 | Supported | none | Medium |
| E-06 | Cone anisotropy | 1 | Partially Supported | Minor | Medium |
| E-07 | No Z2; parity | 1 | Partially Supported | Minor | Low |
| F-01 | Rare-earth analogue | 2 | Supported | none | Medium |
| F-02 | Route to other analogues | 1 | Supported | none | High |
| F-03 | YbB12 oscillations | 1 | Contradicted | Minor | High |
| F-04 | YbPdBi heavy fermion | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. Ovchinnikov and A.-V. Mudring, Flux Growth, Crystal Structures, and Electronic Properties of the Ternary Intermetallic Compounds Ca3Pd4Bi8 and Ca3Pt4Bi8, Inorg. Chem. 61, 9756 (2022) | full_text | confirmed |
| C-002 | Z. Xiang et al., Quantum oscillations of electrical resistivity in an insulator, Science 362, 65 (2018) | full_text | confirmed |
| C-003 | Y. Imai et al., Superconductivity at 5.4 K in beta-Bi2Pd, J. Phys. Soc. Jpn. 81, 113708 (2012) | full_text | confirmed |
| C-004 | R. Pietri et al., Magnetoresistance and low-temperature specific heat of the Yb compounds YbRhSn, YbPdBi, and YbPtSn, Phys. Rev. B 61, 12169 (2000) | abstract | confirmed |
| C-005 | S. M. Young et al., Dirac semimetal in three dimensions, Phys. Rev. Lett. 108, 140405 (2012) | abstract | confirmed |
| C-006 | A. L. Spek, Structure validation in chemical crystallography, Acta Cryst. D65, 148 (2009) | abstract | confirmed |
| C-007 | D. Johrendt and A. Mewis, Ca3Pd4Bi8: Kristall- und elektronische Struktur, Z. anorg. allg. Chem. 628, 2671 (2002) | metadata | unverified |
| C-008 | R. D. Shannon, Revised effective ionic radii, Acta Cryst. A32, 751 (1976) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data, CIF or supplementary material. Plot values were read from page renders; the heat-capacity analysis depends on digitising Fig. 4.
- Refs 21 and 38 were not opened; refs 20 and 23 by abstract only. Most background references were not checked.
- Tabulated ionic core susceptibilities could not be accessed; remarks using them are recollection.
- DFT was not rerun. The symmetry argument was checked by hand.
