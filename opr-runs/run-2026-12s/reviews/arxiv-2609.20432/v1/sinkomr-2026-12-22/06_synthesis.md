# Review of "Emergent Surface Kondo Flat Band Driven by Competing Interactions in a Topological Ferromagnet"

| | |
|---|---|
| Paper | arXiv:2609.20432v1 |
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

The paper reports that UAsS is a bulk ferromagnet with a topological band structure and that a Kondo state with heavy quasiparticles appears only at its surface. The bulk ferromagnetism and a reproducible narrow peak near the Fermi level in tunneling spectra are well shown. A Kondo origin is compatible with the data but is not singled out; the surface species is not identified by the argument given; the ARPES peak lies below the Fermi level and the tunneling peak above it, and they are not shown to be one feature; and the model offered as the mechanism shows a gap, not a resonance, in its boundary spectrum (B-03, D-08, E-03). The abstract also says ARPES resolves Weyl crossings, and no data show one. The single most important reason for caution is that the steps linking the observed peak to heavy fermions confined to the surface by weakened magnetism are not each demonstrated.

**In plain language.** The material is clearly a magnet, and a sharp electronic feature shows up when its surface is probed. The paper reads this as a special surface state that magnetism keeps out of the interior. That reading may be right, but the measurements and the model shown do not yet rule out simpler ones.

## 2. What the paper establishes

- A PbClF-type crystal (A-01) that is a metallic ferromagnet in the bulk, shown by several independent probes (A-02), whose transition rises with pressure to 1.4 GPa (A-06).
- No sharp bulk anomaly near 50 K (A-09).
- LSDA with spin-orbit coupling gives nodal lines, Weyl nodes and drumhead states (B-01, B-04).
- A peak near the Fermi level on the common square surface, reproduced along a line and across temperature, and absent on the neighbouring As terrace (D-04, D-06); a narrow near-EF feature in laser ARPES (C-03).
- Two temperature series of the tunneling width give similar scales (about 50-54 K) on refit, if the Kondo formula applies (D-11).

## 3. Main problems

### 3.1 Critical

#### I-1: No Weyl crossing is shown (B-03)

The abstract says ARPES resolves "nodal lines and Weyl crossings". No figure or passage shows a measured Weyl crossing. The nodes exist only in the calculation (Supp. H, Fig. S10), and one family is at +51 meV, above the Fermi level, where 20 K photoemission sees essentially nothing. Removing the words or showing cuts through the node positions would resolve it. The Kondo findings below do not depend on this one.

### 3.2 Major

#### I-2: The Kondo and heavy-fermion reading is compatible, not established (C-02, D-12, D-13, F-01)

The bulk LSDA comparison does not exclude a renormalized 5f band: the calculation itself has dense 5f bands near EF and the paper reports narrowing by about three. No mass, gap or dispersion is measured at the surface, and "pinned at the Fermi level" is loose (maximum near +5 mV, near +12 mV by 55 K, Fig. S15a). Slab DFT with correlations, quasiparticle interference and multi-site statistics would decide.

#### I-3: The surface species is not identified (D-01, D-02)

All candidate faces of the U-S block have period a. The bonding argument names an S-S cleavage plane as well as U/As, and rarity of As terraces favours a plane other than U/As. In the isostructural ZrSiS, cleavage normally occurs between the chalcogen layers, though other faces occur [C-002, C-003]. The exclusion of S rests on an unpublished manuscript. This is an inference from structure and statistics, not proof that the surface is S.

#### I-4: ARPES and tunneling features are not shown to be one state (D-08)

The tunneling peak is at about +5 mV; the ARPES peak is at -4 meV. A resonance above EF would be expected to give photoemission weight rising towards the Fermi cutoff; whether the finite resolution (not stated for the laser data) turns that into the observed maximum at -4 meV is not shown, so the two are not established as one state.

#### I-5: The model does not show the resonance (E-02, E-03)

The mean-field model does produce boundary-only hybridization in narrow coupling windows. But its boundary spectrum at half filling is gapped at EF (Fig. S18, Supp. J), and no other boundary spectrum is shown. It supports surface-enhanced screening as a possibility, not the mechanism of the observed peak.

#### I-6: "Resolving" nodal lines overstates the data (B-02)

The body says resolving them is challenging and reports signatures only.

#### I-7: Arguments used for surface character and for a bulk without heavy fermions (C-01, C-04, A-08)

A narrow line does not show a surface state. kz independence rests on two photon-energy planes and one laser energy. A gamma of 22 mJ/K2 mol excludes very heavy bulk carriers, not bulk Kondo correlations: isostructural USbTe, with gamma = 40, is reported as a bulk Kondo-lattice ferromagnet with flat bands [C-001], and the UAsS resistivity rises on cooling above TC without discussion.

#### I-8: Zero-bias peak "not expected" from calculation (D-05)

Only bulk bands are compared, so the statement holds for the bulk calculation alone; no slab density of states is shown.

## 4. Minor and cosmetic points

- The calculated 2.18 muB is compared with the Curie-Weiss effective moment, not the ordered one (0.92 muB from Fig. 1c, 1.24 muB from neutrons); whether it is a spin or total moment is not stated (A-05).
- The TK of 52 K and the ARPES fading temperature are of the same order, but the latter does not measure TK (C-06).
- TC ranges from about 115 to 130 K across the paper (A-03).
- Effective and ordered moments are called consistent; the smaller saturation moment is not discussed (A-04).
- V1 and C1 energies differ from Fig. 3b (D-03); positive bias is called "filled states".
- The 25 meV width is undefined; fits give 2Gamma of about 9 meV (D-07). Fano fits miss the negative-bias side (D-10).
- Field insensitivity to 11 T does not discriminate (D-09).
- The renormalization factor is by eye (B-05); the ARPES peak fades between 25 and 50 K (C-05).
- The point-contact regime is not established (A-10); no termination energies are computed (A-11).
- UAs2 is an antiferromagnet, not a ferromagnetic example, and the pressure range is 1.4 GPa (A-07). Ref. 19 does not support its sentence (F-02).
- The model window is narrow (E-01); the place of UAsS in Fig. 4c is illustrative (E-04).
- Ref. 36 carries the volume and article number of ref. 37; its title belongs to Phys. Rev. B 91, 140506 [C-008].
- Table S1 prints P42/nmm; Fig. 2f,g labels say EF-0.03 eV against 0.3 eV in the text; JK = 6.2 against 6.10 (Fig. S18); specific heat range stated as 0.4-10 K but plotted to 300 K.

## 6. References

Deep-dives: ref. 34 (USbTe) supports its topological citation and also reports bulk Kondo ferromagnetism that the paper does not use; ref. 19 does not support its sentence; ref. 67 supports the width formula for single impurities; ref. 47 does not support its use as a ferromagnetic example; ref. 54 is unpublished; ref. 8 (preprint abstract) reports strong mass enhancement in SmAsS. A relevant uncited work: surface coordination changing Kondo screening was analysed for SmB6, where it suppresses screening [C-004].

## 7. Methods

Sound: structure refinement and STEM; multi-probe bulk magnetism; photon-energy identification of high-symmetry planes; replicated cleaves and a same-tip As-terrace control; thermally convolved line-shape fits on two series. Gaps: termination identification; no fitted kz analysis of the flat feature; fit parameters and spatial statistics; LSDA without correlation or slab; a model spectrum unlike the data; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: ARPES cuts through the predicted Weyl positions, or withdrawal of that statement.

1. Identify the surface: calibrated As-to-majority step heights, slab cleavage energies, STM simulation, core levels.
2. Slab DFT+U or DMFT for both faces, compared with STS and ARPES on a known termination.
3. Fermi-function-divided, temperature-dependent ARPES matched to STS energies.
4. Quasiparticle interference showing a heavy, hybridized dispersion; bulk-sensitive spectroscopy showing its absence inside.
5. Model spectra at metallic filling, with a phase diagram.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: bulk metallic ferromagnet | established |
| A-08: no heavy-fermion physics in bulk | established in part |
| B-01: DFT nodal lines and Weyl points | established |
| B-02: ARPES resolves nodal lines | established in part |
| B-03: ARPES resolves Weyl crossings | not established |
| C-01: kz-independent flat band | established in part |
| C-02: flat band signals Kondo screening | established in part |
| D-04: sharp peak near EF | established |
| D-12: surface Kondo state | established in part |
| D-13: heavy fermions confined to surface | established in part |
| E-02: model consistent with this | established in part |
| E-03: model gives the mechanism | established in part |
| F-01: new phenomenon and mechanism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystal structure | 1 | Supported | none | High |
| A-02 | Bulk metallic ferromagnet | 1 | Supported | none | High |
| A-03 | TC = 126 K | 1 | Partially Supported | Minor | High |
| A-04 | Effective moments consistent with ordered moment | 1 | Partially Supported | Minor | High |
| A-05 | DFT moment consistent with experiment | 2 | Unsupported | Minor | Medium |
| A-06 | Pressure raises TC | 1 | Supported | none | High |
| A-07 | Not a pressure-induced superconductor candidate | 2 | Partially Supported | Minor | Medium |
| A-08 | No heavy-fermion physics in bulk | 2 | Partially Supported | Major | Medium |
| A-09 | No bulk anomaly near 50 K | 1 | Supported | none | Medium |
| A-10 | Point-contact Kondo feature | 2 | Partially Supported | Minor | Medium |
| A-11 | U/S is the most favorable termination | 2 | Unsupported | Minor | High |
| B-01 | DFT nodal lines and Weyl points | 2 | Supported | none | Medium |
| B-02 | ARPES resolves nodal lines | 2 | Partially Supported | Major | High |
| B-03 | ARPES resolves Weyl crossings | 2 | Unsupported | Critical | High |
| B-04 | Drumhead states in the calculation | 2 | Supported | none | Medium |
| B-05 | Renormalization factor of three | 2 | Partially Supported | Minor | Medium |
| C-01 | kz-independent flat band at EF | 2 | Partially Supported | Major | Medium |
| C-02 | Flat band not in DFT, points to Kondo screening | 3 | Partially Supported | Major | Medium |
| C-03 | 6 meV width | 1 | Supported | none | Medium |
| C-04 | Sharpness proves surface state | 2 | Unsupported | Major | High |
| C-05 | Peak disappears above 50 K and returns | 2 | Partially Supported | Minor | High |
| C-06 | TK agrees with disappearance temperature | 2 | Partially Supported | Minor | Medium |
| D-01 | 3.85 Å surface is U-terminated | 2 | Unsupported | Major | Medium |
| D-02 | S plane ruled out by ref. 54 | 2 | Cannot Evaluate | Major | High |
| D-03 | Three resonances and their energies | 1 | Partially Supported | Minor | High |
| D-04 | Peak near EF on the 3.85 Å surface | 2 | Supported | none | High |
| D-05 | ZBA not expected from ab initio | 2 | Partially Supported | Major | High |
| D-06 | No ZBA on As terraces | 2 | Supported | none | Medium |
| D-07 | Width 25 ± 5 meV | 1 | Partially Supported | Minor | High |
| D-08 | STS tail consistent with ARPES flat band | 2 | Unsupported | Major | Medium |
| D-09 | Field insensitivity argues against magnetic origin | 2 | Unsupported | Minor | High |
| D-10 | Fano line shape describes the ZBA | 1 | Partially Supported | Minor | High |
| D-11 | TK = 52 ± 5 K | 2 | Partially Supported | Minor | Medium |
| D-12 | Surface Kondo state on U terminations | 3 | Partially Supported | Major | Medium |
| D-13 | Heavy fermions confined to surface | 3 | Partially Supported | Major | Medium |
| E-01 | Boundary-only Kondo window in MFT | 2 | Partially Supported | Minor | Medium |
| E-02 | Model consistent with surface heavy fermions | 2 | Partially Supported | Major | High |
| E-03 | Model gives mechanism of the narrow resonance | 3 | Partially Supported | Major | High |
| E-04 | UAsS placed in sHF-FM window | 2 | Unsupported | Minor | High |
| F-01 | New phenomenon and mechanism | 3 | Partially Supported | Major | Medium |
| F-02 | Ce compounds resolve competition by modulated phases | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Siddiquee et al., USbTe | full_text | corrected |
| C-002 | He et al., ZrSiS STM, arXiv:2110.11125 | full_text | confirmed |
| C-003 | Su et al., ZrSiS STM, arXiv:1808.08367 | full_text | confirmed |
| C-004 | Alexandrov, Coleman, Erten | full_text | confirmed |
| C-005 | Rai et al., CeIr3Ge7 | full_text | confirmed |
| C-006 | Li et al., UAs2 (arXiv version) | full_text | corrected |
| C-007 | Zhang et al., Kondo width | full_text | confirmed |
| C-008 | Schemm et al., URu2Si2 Kerr effect | abstract | confirmed |
| C-009 | Robredo et al., RAsS (arXiv version of ref. 8) | abstract | confirmed |

## Appendix C: Limits of this review

Ref. 54 is unpublished, and the paper's references that were only record-checked or not opened are not relied on. Refs. 48, 60, 94 and most Fano-line references were not read; no verdict rests on them. The journal versions of the sources read as arXiv preprints were not compared. Plot values were read by eye. The resolution of the laser ARPES and the spin or total character of the calculated moment are not stated, which limits D-08 and A-05. No raw data or code were available. The literature search for prior surface-only Kondo reports was brief.
