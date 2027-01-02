# Review of "Winding feature and thermal evolution of the Dirac magnons in CrI3"

| | |
|---|---|
| Paper | arXiv:2605.06291v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports inelastic neutron scattering on coaligned CrI3 crystals: an intensity pattern that rotates around the zone-corner (K) points between energies below and above the Dirac gap, and magnon softening on warming. The winding is clearly visible and holds. Three things need narrowing. The winding does not test whether the gapped bands are topological. The temperature data are compatible with T^2 but do not single it out. The stated gap, "always ~2 meV", disagrees with the paper's own Fig. 2(b), where the splitting is about 2.6 to 3.6 meV and grows with integration width. Figure 2 also carries exchanged energy labels on panels (f) and (g).

**In plain language.** Magnets carry ripples of spin, and in this material's honeycomb lattice they behave a little like electrons in graphene. The experiment sees the expected twist in how neutrons scatter off these ripples. It does not by itself show the "topological" property, and the quoted energy gap does not match the plotted curves.

## 2. What the paper establishes

- At 10 and 14 meV the scattering around the K points sits on opposite sides (C-01, C-08), the signature of the two-sublattice Dirac-cone phase (C-07), roughly cosine-shaped (C-05), and expected with or without a gap (C-11).
- A dip at K near 12 meV that survives narrow integration, in agreement with earlier work (B-01, B-03).
- Magnons soften and broaden on warming (D-01, D-02, D-03); the shifts are consistent with interaction theory (D-06).
- A crystal assembly with a 3.8 degree rocking width, with Bragg widths, Tc and exponent that check out (A-02, A-03, A-04).
- Done well: constant-energy maps on both sides of the crossing act as an internal control, and the gap was tested against integration width.
- The literature statements checked hold (C-12, C-13, D-09), and no earlier CrI3 winding analysis was found (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The winding does not establish the topological nature (C-09)

The abstract says the results "further consolidate the topological nature of its spin excitations". Near K, a two-level model gives intensity 1 ± (v q/E) cos(phi - phi0), with E = sqrt(v²q² + D²) (derivation, 05_methods.md Topic 3). The sign of the gap term D does not appear, so a topological gap (mass of opposite sign at K and K') and a trivial one (same sign at both) give the same pattern. Symmetry arguments against the trivial case exist, but they are not these data. The authors can fairly say that the winding probes the wavefunction topology around a Dirac node, as Elliot et al. do [C-009]. What would resolve it: limit the claim to that, or add a measurement or fitted model that fixes the Chern number.

#### I-2: T^2 behaviour is compatible, not demonstrated (D-05)

Quoted exponents are 2.1(4), 2.4(3), 2.0(5). Energies are shown only for the 8 meV mode (Fig. 4(c)); the others appear only as fitted curves on colour maps, and no fit range is stated. Refitting the digitised 8 meV peaks gives 2.3, but fixed exponents 1.5 to 3 and a magnetization-like form leave residuals of 0.038 to 0.066 meV against 0.036 for the best fit (calculation). The range reaches 0.8 Tc. What would resolve it: E(T) with errors, more low-temperature points and a fit-window test.

#### I-3: The gap value does not follow from Fig. 2(b) (B-02)

The text says the gap "is always ∼2 meV, regardless of the integration range". Two-Gaussian fits to the digitised cuts give 2.65, 2.90 and 3.6 meV for ±0.02, ±0.04 and ±0.06 r.l.u. (reading uncertainty about ±0.2 meV). In the narrowest cut the highest points are about 2 meV apart, but this does not hold for the widest cut under any line shape tried. Growth with integration width is the signature of extrinsic broadening [C-005]. Earlier CrI3 values were about 4 and 2.8 meV [C-001, C-002], which the paper does not set against its own number. The existence of a gap is not in question here (B-03). What would resolve it: fitted splittings with errors against window, with resolution convolution.

![Three energy cuts at K with different integration widths](figures/fig2b.png)

*What to look at: the two peaks move apart from the bottom (red) to the top (blue) curve. From Fig. 2(b) of Yao et al., arXiv:2605.06291v1; cropped, with parts of neighbouring panels visible.*

## 4. Minor and cosmetic points

- **Energy labels (C-03).** Fig. 2(f), labelled 10 meV, is the same data as the 14 meV map 2(c); 2(g) is the same as the 10 meV map 2(e). The winding conclusion stands on 2(c, e).

![Corner regions of panels c and e beside panels f and g](figures/fig2_panels.png)

*What to look at: top row, panel (c) "14 meV" (left) and panel (f) "10 meV" (right) match to within resampling; bottom row, panel (e) "10 meV" and panel (g) "14 meV" match. From Fig. 2 of Yao et al., arXiv:2605.06291v1; regions cropped, enlarged and placed side by side.*

- **Angle convention (C-06).** Fig. 2(h) does not follow the origin and sense of theta drawn in 2(f).
- **Axis units (C-04, noted under C-01).** The [H,H] axis of Fig. 2(c-g) appears scaled by sqrt(3).
- **Text (C-02).** "12 meV and 10 meV" should read 14 and 10 meV.
- **Symmetry (A-01).** CrI3 has no six-fold axis in either structure [C-003].
- **Formula (A-05).** (T - Tc) should be (Tc - T).
- **Strain (A-06, B-04).** Neither the 1 % strain nor its null effect is demonstrated.
- **Sample quality (C-10).** Not shown to be necessary; an estimate suggests 8 degree mosaic would keep most of the modulation.
- **Exponents (D-04), damping (D-07), branch comparison (D-08).** Show E(T); overdamping is not quantified; only the fractional softening is larger for the lower branch.

## 6. References

The deep-dives (04_references/) found the cited works used broadly correctly. Refs. 15 and 17 support the gap's position but report different sizes. Ref. 9 supports T^2 for a gapless model at low temperature, not the gapped case up to 50 K. Ref. 16 gives beta = 0.249(14). Background references were checked by record only. Ref. 4 carries a publisher correction (14 September 2026); no claim rests on it.

## 7. Methods

Sound: stated instrument settings and resolutions, good-statistics maps, two-sided energy comparison, integration-width test. Gaps: no resolution convolution; integration windows and backgrounds of most figures unstated; full-L integration although interlayer dispersion is not negligible; strain unverified; no data or code statement.

## 8. What would settle the open questions

1. Fitted K-point splitting against integration width, with resolution and mosaic convolution (smallest set for I-3).
2. Extracted energies and widths against temperature for all three modes, with fit-window tests (I-2).
3. Restate the topology claim, or add a test that fixes the sign structure of the gap (I-1).
4. Correct the panel labels, angle definition and axis units.
5. Measure the lattice change under strain; deposit reduced data and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-08: the winding is resolved | established |
| C-07: direct evidence of Dirac character | established |
| C-09: consolidates topological nature | established in part |
| D-05: T^2 renormalization | established in part |
| D-06: consistent with magnon-magnon interactions | established |
| E-01: previously missing information | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Laue confirms six-fold symmetry | 1 | Contradicted | Minor | High |
| A-02 | Mosaic 3.82 deg, better than before | 1 | Supported | — | Medium |
| A-03 | Bragg widths | 1 | Supported | — | High |
| A-04 | Tc and beta | 1 | Supported | — | Medium |
| A-05 | Order-parameter formula | 1 | Contradicted | Cosmetic | High |
| A-06 | About 1 % strain applied | 1 | Unsupported | Minor | Medium |
| B-01 | Gap near 12 meV | 1 | Supported | — | High |
| B-02 | Gap always about 2 meV | 2 | Contradicted | Major | High |
| B-03 | A Dirac gap exists | 2 | Supported | — | Medium |
| B-04 | Strain does not affect gap | 2 | Unsupported | Minor | High |
| C-01 | Intensity switches sides | 2 | Supported | — | High |
| C-02 | "12 and 10 meV" opposite | 1 | Contradicted | Cosmetic | High |
| C-03 | Energy labels of Fig. 2(f,g) | 1 | Contradicted | Minor | High |
| C-04 | Panels at (-1/3,2/3) | 1 | Partially Supported | Cosmetic | Medium |
| C-05 | Cosine profiles, phase shift | 2 | Supported | — | Medium |
| C-06 | Angle as defined in (f) | 1 | Partially Supported | Minor | Medium |
| C-07 | Direct evidence of Dirac character | 2 | Supported | — | High |
| C-08 | Winding resolved | 2 | Supported | — | High |
| C-09 | Consolidates topological nature | 2 | Partially Supported | Major | Medium |
| C-10 | Sample quality crucial | 2 | Unsupported | Minor | Medium |
| C-11 | Winding survives a gap | 1 | Supported | — | High |
| C-12 | Winding seen elsewhere | 1 | Supported | — | High |
| C-13 | Gap debate in CrCl3, CrBr3 | 1 | Supported | — | High |
| D-01 | Broadening at 55 K | 1 | Supported | — | High |
| D-02 | Modes soften | 1 | Supported | — | High |
| D-03 | Peak shifts and widens | 1 | Supported | — | Medium |
| D-04 | Fitted exponents | 2 | Partially Supported | Minor | Medium |
| D-05 | T^2 renormalization | 2 | Partially Supported | Major | Medium |
| D-06 | Consistent with interactions | 1 | Supported | — | Medium |
| D-07 | Overdamped above Tc | 1 | Partially Supported | Minor | Medium |
| D-08 | Lower branch renormalizes more | 2 | Partially Supported | Minor | Medium |
| D-09 | CrBr3 comparison | 1 | Supported | — | High |
| E-01 | Fills a missing piece | 2 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Chen et al., Topological spin excitations in honeycomb ferromagnet CrI3, Phys. Rev. X 8, 041028 (2018) (doi:10.1103/PhysRevX.8.041028) | full_text | confirmed |
| C-002 | L. Chen et al., Magnetic field effect on topological spin excitations in CrI3, Phys. Rev. X 11, 031047 (2021) (doi:10.1103/PhysRevX.11.031047) | full_text | confirmed |
| C-003 | M. A. McGuire et al., Coupling of crystal structure and magnetism in the layered, ferromagnetic insulator CrI3, Chem. Mater. 27, 612 (2015) (doi:10.1021/cm504242t) | full_text | confirmed |
| C-004 | S. Shivam et al., Neutron scattering signatures of magnon Weyl points, arXiv:1712.08535 (2017) (arXiv:1712.08535) | full_text | confirmed |
| C-005 | S.-H. Do et al., Gaps in topological magnon spectra: intrinsic versus extrinsic effects, Phys. Rev. B 106, L060408 (2022) (doi:10.1103/PhysRevB.106.L060408) | full_text | confirmed |
| C-006 | S. S. Pershoguba et al., Dirac magnons in honeycomb ferromagnets, Phys. Rev. X 8, 011010 (2018) (doi:10.1103/PhysRevX.8.011010) | full_text | confirmed |
| C-007 | S. E. Nikitin et al., Thermal evolution of Dirac magnons in the honeycomb ferromagnet CrBr3, Phys. Rev. Lett. 129, 127201 (2022) (doi:10.1103/PhysRevLett.129.127201) | full_text | confirmed |
| C-008 | R. Eto et al., Fate of topological Dirac magnons in van der Waals ferromagnets at finite temperature (arXiv:2509.13900) | full_text | confirmed |
| C-009 | M. Elliot et al., Order-by-disorder from bond-dependent exchange and intensity signature of nodal quasiparticles in a honeycomb cobaltate, Nat. Commun. 12, 3936 (2021) (doi:10.1038/s41467-021-23851-0) | full_text | confirmed |
| C-010 | L. Chen et al., Magnetic anisotropy in ferromagnetic CrI3, Phys. Rev. B 101, 134418 (2020) (doi:10.1103/PhysRevB.101.134418) | full_text | confirmed |
| C-011 | A. Scheie et al., Dirac magnons, nodal lines, and nodal plane in elemental gadolinium, Phys. Rev. Lett. 128, 097201 (2022) (doi:10.1103/PhysRevLett.128.097201) | full_text | confirmed |
| C-012 | Z. Cai et al., Topological magnon insulator spin excitations in the two-dimensional ferromagnet CrBr3, Phys. Rev. B 104, L020402 (2021) (doi:10.1103/PhysRevB.104.L020402) | full_text | confirmed |

## Appendix C: Limits of this review

- Most published versions were not opened; the preprint or repository copies named in citations.json were read, by searching for the relevant passages.
- Raw and reduced data are not available. Values from figures were digitised from the raster images; colour-scale inversion saturates at the top of the scale.
- No resolution-convolved simulation was run.
- Refs. 24-26 and other background references were not opened.
- Novelty was checked against the cited CrI3 papers and one web search.
