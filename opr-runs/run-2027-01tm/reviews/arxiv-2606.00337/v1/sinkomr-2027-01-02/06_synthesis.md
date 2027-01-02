# Review of "Imaging the Magnetically Driven Reconstruction of the Electronic States in the Antiferromagnetic Topological Insulator EuSn2As2"

| | |
|---|---|
| Paper | arXiv:2606.00337 v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports STM/STS on cleaved EuSn2As2 at 9, 17 and 25 K, with DFT. It shows an atomically resolved, defective Sn surface and a dip near the Fermi level that weakens strongly on warming. It does not establish the second headline result, a magnetically driven 50 meV gap at the Dirac point: the 9 K feature is a V-shaped minimum with no stated gap criterion, and the 25 K spectrum still has a minimum, moved from about 423 to 360 meV. The proposed mechanism, vacancies lifting mirror protection, is therefore untested. The attribution of the Fermi-level dip to zone folding is a candidate explanation rather than a demonstrated one.

**In plain language.** The authors looked at a magnetic crystal with a very sharp probe, above and below the temperature where its magnetism orders. One small dip in the measured signal does fade on warming. A second, more important "gap" is not clearly a gap, and does not simply disappear on warming. The explanation offered for it has not been tested.

## 2. What the paper establishes

- A reproducible surface with 8.8 Å steps and atomic corrugation, consistent with an Sn termination (A-02, A-03).
- Point-like depressions consistent with Sn vacancies, at a density of order 2% (A-04, A-05); the 12 vacancies marked in Fig. 2d are of the same order.
- Clear spectral features, including a low-conductance window whose steep edge stays at 287 meV (±5) from 9 to 25 K (B-01, B-05).
- Nanometre-scale electronic variation that does not follow individual vacancy positions (B-07).
- Bulk DFT showing an inverted gap at Γ, and states near M overlapping it in this functional (C-01, C-03).
- A gap at Γ in the surface calculation that appears with AFM order, near the Fermi level once shifted for hole doping (C-02).
- The ideal-case mirror protection in the AFM-b phase, as established earlier (D-04), and the material's standing as an axion-insulator candidate (E-05).
- No earlier STM study was found (E-02, low confidence).

## 3. Main problems

### 3.1 Critical

#### I-1: The 50 meV gap and its closing are not established (B-04)

At 9 K, Fig. 3b shows a V-shaped minimum at 423 meV with a finite floor. No criterion turns it into a 50 meV gap, and a gapless Dirac crossing would also give a V-shaped minimum. At 25 K the spectrum has its minimum at 360 meV (also the dark band in Fig. 3f). The steep edge below 300 meV does not move, so this is not a simple rigid shift. The paper's line cuts show the 9 K minimum along a 10 nm line within one field of view, which argues against a single-point accident but not for a gap. The data show a change of line shape, on one averaged area per temperature, not a gap filling in.

![Fig. 3b of the paper: 325 to 500 meV at 9, 17 and 25 K](figures/fig3b_paper.png)

*What to look at: blue (9 K) has a V at 423 meV, red (17 K) is flat-bottomed, yellow (25 K) has its minimum near 360 meV. Traces appear vertically offset. From Fig. 3(b) of Khizanishvili et al., arXiv:2606.00337v1; embedded panel extracted and downscaled, otherwise unchanged.*

Resolution: spectra on the same atoms at several temperatures, cooled and warmed, with a stated gap criterion.

#### I-2: The mass-gap mechanism is untested and the argument from ARPES does not discriminate (D-06, D-07)

No data vary the vacancy density or moment direction, and no calculation contains vacancies. The mirror in question protects only for moments normal to it; bulk neutron work reports three in-plane domains [C-003], and the direction under the tip is unknown. A single vacancy on a 3m site keeps the mirrors through it. Calculated exchange gapping of these states is below 1 meV even with all vertical mirrors broken by out-of-plane moments [C-001]; that is a different orientation, but 50 meV would need an explanation of scale. The SnTe precedent concerns non-magnetic 1D edge states and another mirror [C-002].

The paper's symmetry argument (p. 10) against folding of surface states along c is reasonable, but does not exclude hybridization with folded bulk bands, which the paper concedes. It also argues against folding because ARPES shows no splitting. The same study says it could not identify folding because of low intensity, and it saw no gap or change in the Dirac states either [C-001]. The paper's hedge that hybridization cannot be excluded is stated, but the summary calls the evidence "strong".

Resolution: local gap against local vacancy density, measured moment direction, and slab DFT with vacancies. No dependence, or a calculated gap near 1 meV, would falsify the mechanism.

### 3.2 Major

#### I-3: Temperature dependence supports a narrower statement about magnetism (B-02, B-06, E-04)

The dip near −15 meV weakens from about 0.75 to 0.35 to 0.1 units below the neighbouring peak at 9, 17 and 25 K. This is the clearest temperature effect in the paper. It rests on one area, one temperature 1 K above T_N, and no cycling. Spin fluctuations persist well above T_N [C-003]. The paper assigns this feature to bulk folding, so it does not by itself show coupling to topological surface states.

#### I-4: The folding origin of the Fermi-level dip is not demonstrated (D-03)

The calculated AFM gap near −140 meV is a gap at Γ, not in the momentum-integrated density of states. Shifted by the roughly 180 meV the paper quotes for hole doping, it lands near +40 meV, close to the measured dip at −15 meV, so the attribution is plausible; but no integrated spectrum shows a dip there, and the same shift puts the calculated surface crossing near 280 meV rather than 420 meV. Resolution: integrated surface DOS with one stated shift.

#### I-5: Vacancies as the source of inhomogeneity and doping is inferred, not shown (B-10)

The surface is inhomogeneous and ARPES finds the crystals hole doped [C-001]. The clusters do not follow vacancies, and no comparison of regions with different vacancy density is given. Other defects [C-009] or cleavage damage are not tested.

## 4. Minor and cosmetic points

- A-01, B-09, D-09, E-03 rest on a supplement that was not supplied.
- B-03: the "100 meV" width has no definition.
- B-08: the 420 meV map looks noise-dominated.
- C-04: the van Hove correspondence is not shown; the paper's quoted shift leaves it about 80 meV off.
- D-01, D-02: energy overlap with ARPES is reasonable but not exact proof.
- D-05: the SnTe analogy is to a different symmetry.
- D-08: STS is weakly sensitive to M-point states. With an assumed 4.5 eV work function, relative weight is about 0.09 to 0.015 for tip heights of 4 to 7 Å (WKB estimate).
- E-01: bulk band changes with the magnetic order have been reported by ARPES [C-005][C-006].
- The text (p. 8) and the Fig. 3 caption disagree on which of panels (c) and (d) spans several clusters.
- The Fig. 4 caption's "AFM (b)" should read (c).
- The modulation amplitude and any data statement are missing.

## 6. References

[12] supports the Dirac energy and the surface-state null, but not the argument from absent folding. [17] supports its own SnTe statement and only by analogy the mechanism. [27] and [42] support their uses. [42] concerns a ferromagnetic configuration, which the paper does not say. Relevant uncited ARPES work reports bulk bands changing across T_N [C-005] and broadened bands in the AFM state [C-006].

## 7. Methods

Growth, cleaving statistics, atomic imaging and a fixed set point are sound. The gaps are in temperature controls (no cycling, one area, one point above T_N), gap definition and modulation amplitude, DFT alignment and momentum integration, defect counting, and availability.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Atom-registered dI/dV at five or more temperatures spanning T_N (including 30–40 K), with cycling, on two or more areas, and a stated gap criterion.
2. Local 420 meV line shape against vacancy density over many areas, and slab DFT with vacancies for the relevant moment directions.
3. Integrated surface DOS, PM and AFM, overlaid on STS with one shift.
4. ARPES across T_N on the same batch.
5. The supplement, with Figs. S2–S5.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: 2.2% vacancy concentration | established |
| B-10: vacancies cause inhomogeneity and p-type doping | established in part |
| B-02: Fermi-level partial gap collapses above T_N | established in part |
| B-04: 50 meV gap at 420 meV closes above T_N | not established |
| D-03: Fermi-level gap from AFM folding | established in part |
| D-06: 50 meV mass gap from vacancy-broken mirror | not established |
| E-04: strong coupling of moments and topological states | established in part |
| E-05: axion-insulator candidate | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | One termination in most cleaves | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Sn termination | 1 | Supported | none | Medium |
| A-03 | Lattice constants | 1 | Supported | none | High |
| A-04 | Defects consistent with Sn vacancies | 1 | Supported | none | Medium |
| A-05 | Vacancy concentration (2.2 ± 0.2)% | 1 | Supported | none | Medium |
| B-01 | Spectral features | 1 | Supported | none | High |
| B-02 | Partial gap at E_F collapses above T_N | 2 | Partially Supported | Major | Medium |
| B-03 | Gap width ~100 meV | 1 | Partially Supported | Minor | High |
| B-04 | Closing of the 50 meV gap at 420 meV | 3 | Unsupported | Critical | Medium |
| B-05 | Large window insensitive to T_N | 2 | Supported | none | High |
| B-06 | Gaps disappear above T_N, coupled to long-range order | 2 | Partially Supported | Major | Medium |
| B-07 | No one-to-one match with vacancies | 1 | Supported | none | Medium |
| B-08 | 420 meV map nearly uniform | 1 | Partially Supported | Minor | Low |
| B-09 | Small-gap position 320 to 420 meV | 2 | Cannot Evaluate | Minor | Medium |
| B-10 | Vacancies cause inhomogeneity and p-type doping | 2 | Partially Supported | Major | Medium |
| C-01 | Spin-orbit gap at Γ in bulk DFT | 1 | Supported | none | High |
| C-02 | AFM order opens a 100 meV gap at Γ in the surface calculation | 2 | Supported | none | Medium |
| C-03 | Bulk M-point states overlap the Γ gap | 2 | Supported | none | Medium |
| C-04 | Van Hove peak corresponds to the dI/dV peak | 1 | Unsupported | Minor | Medium |
| D-01 | STM window is the ARPES spin-orbit gap | 2 | Partially Supported | Minor | Medium |
| D-02 | Feature at 420 meV matches the ARPES Dirac point | 2 | Partially Supported | Minor | Medium |
| D-03 | E_F gap from AFM folding and hybridization | 2 | Partially Supported | Major | Medium |
| D-04 | Mirror protection in ideal AFM-b | 2 | Supported | none | High |
| D-05 | SnTe: atomic defects break a mirror and open an edge-state gap | 2 | Partially Supported | Minor | High |
| D-06 | 50 meV gap from vacancy-lifted mirror protection | 3 | Unsupported | Critical | Medium |
| D-07 | ARPES absence of splitting favours a mass gap | 2 | Unsupported | Major | High |
| D-08 | STS suggests no bulk states in the window | 2 | Unsupported | Minor | Medium |
| D-09 | Inhomogeneity hides the gaps from ARPES | 2 | Cannot Evaluate | Minor | Medium |
| E-01 | ARPES reports no change in states or band structure across T_N | 1 | Contradicted | Minor | Medium |
| E-02 | First STM study | 1 | Supported | none | Low |
| E-03 | Transport behaviour | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Strong coupling of moments and topological states | 3 | Partially Supported | Major | Medium |
| E-05 | Candidate for axion-insulator devices | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., PRX 2019 | full_text | confirmed |
| C-002 | Jing et al., Nat. Commun. 2026 | full_text | confirmed |
| C-003 | Pakhira et al., PRB 2021 | full_text | confirmed |
| C-004 | Cuono et al., PRB 2023 | full_text | corrected |
| C-005 | Sakuragi et al., arXiv 2020 | full_text | confirmed |
| C-006 | Pervakov et al., arXiv 2024 | full_text | corrected |
| C-007 | Gong et al., PRB 2022 | full_text | confirmed |
| C-008 | Hoffman, Rep. Prog. Phys. 2011 | full_text | confirmed |
| C-009 | Levakhova et al., arXiv 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S2–S5 were not available (not in the PDF or arXiv ancillary files; no published version found).
- No raw data; values from figures were digitized or read, about ±5 meV for Fig. 3 and ±30 meV for Fig. 4.
- C-001, C-003, C-004, C-007 and C-008 were read as arXiv versions, and only in the relevant parts for some; published versions were not opened.
- The absence of an earlier STM study (E-02) rests on a web search, not on a citable source.
- Checklist items P-14 and P-15 rest on the reviewer's judgement without a verified benchmark.
- Most of the paper's background references were not checked.
- The WKB and site-symmetry estimates are this review's own calculations, not checked against a dedicated source.
