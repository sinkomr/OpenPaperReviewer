# Review of "Observation of Flat Bands in Type-II Weyl Semimetal TaRhTe4"

| | |
|---|---|
| Paper | arXiv:2607.01186v1 |
| Notices on the paper | none found (arXiv listing, checked 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports laser ARPES on both cleaved surfaces of TaRhTe4 and DFT calculations, and states that flat bands lie near the chemical potential in a type-II Weyl semimetal. The data do show a narrow spectral peak a few meV below E_F on one surface, and its energy is nearly constant along kx where it was measured (D-02). The broader statement is shown only in part. Flatness along ky, bulk origin and the contrast with the other surface are not demonstrated; the outlined region covers about 2 % of the Brillouin zone, not "most" of it; and the Weyl character rests on calculations. The most important reason is that the momentum extent and distinctness of the feature, which make it a "flat band" of consequence, are not measured quantitatively.

**In plain language.** The authors shine ultraviolet laser light on a crystal and map the energies of the electrons that come out. On one face of the crystal they see electrons whose energy hardly changes as their sideways motion changes. That is seen in a small region and in one direction; whether it is special to that face, and whether it is connected to the crystal's unusual "topological" character, is not yet shown.

## 2. What the paper establishes

- The two cleaved surfaces give clearly different spectra (C-01), and the calculated surface spectra differ too (B-01). The assignment of data to terminations is a reasonable best match (C-02), with good overall agreement of the main bands below -0.05 eV (C-04).
- On termination A, EDCs at ky about -0.155 1/Å peak at -4.0 to -4.7 meV over the kx range where the peak is strong (D-02). The curve coordinates in Fig. 4f give -4.7 meV for 14 of 19 curves.
- The calculation gives eight Weyl points (B-02), and those above E_F are correctly said to be out of reach of equilibrium ARPES (B-03).
- The material is consistent with the stated phase (A-06), and the cited transport work found no superconductivity above 8 K (A-07).
- Measurements at 5 K with a narrow-linewidth laser source, calculations for both terminations, and EDCs shown with and without offset are strengths of the work.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The flat band is shown over a narrow range, in one direction, without a quantitative control (D-01, D-04)

Flatness is quantified only along kx at one ky (Fig. 4e,f). The peak is strong over about 0.024 1/Å; over that window even a free-electron band bottom would vary by only about 0.55 meV, below the 0.7 meV spacing of the plotted points. Over the wider range with any peak the position moves between -4.0 and -6.9 meV. No E-ky cut is shown, although the marked regions are long in ky; near-E_F weight recurs in cuts at several ky, but peak positions are given for one cut only. Only one photon energy is used, so surface and bulk origin are not separated, although the cited instrument paper describes a tunable source [C-001]. Termination B, said to show no flat bands, has similar near-E_F patches in cuts i and ii of Fig. 5b, and no EDCs are given for it. A rough reconstruction from the embedded panels (about ±2 meV) does not separate them: on the panels' energy axes the maxima sit at about -2 meV on B and -4 to -6 meV on A, but measured from each panel's own intensity edge both lie 3 to 6 meV below it. The paper's reading of the B features as an electron-band bottom, argued from their fading in cuts iii and iv, is not backed by peak positions. To resolve: EDC peak positions versus kx and ky on both terminations, photon-energy dependence, and more than one cleave.

![Near-Fermi-level cuts of both terminations](figures/fig5_terminations.png)

*Compare the patches just below 0 eV at |kx| about 0.02-0.05 1/Å in the top row (termination B) and bottom row (termination A). From Fig. 5 of Rankin et al., arXiv:2607.01186v1; CC BY 4.0; cropped to panels i and ii, rearranged, row titles added. Horizontal axis: kx from -0.1 to 0.1 1/Å (tick labels cropped).*

#### I-2: The flat bands do not extend over most of the Brillouin zone (D-03)

The Fig. 4 caption says they do. With the paper's lattice constants the zone is 1.662 × 0.496 = 0.825 Å⁻². The four outlined strips in Fig. 4a, about 0.018 1/Å wide and within |kx| < 0.058 (zone edge 0.831), cover about 0.013 Å⁻², 1.5 %; a generous enclosing box covers 5 %. They do run along most of the zone in ky (about 70 %), but are very narrow in kx. The statement should be replaced by the measured extent. This also limits what can be expected for transport (E-04).

#### I-3: Absence from DFT is not shown at the momenta where the bands are seen (B-04)

The calculated E-kx cuts of Fig. 3 are at ky = 0, 0.087 and 0.2 1/Å. The flat bands are shown at ky about -0.105, -0.155 and -0.255 1/Å (Fig. 4) and -0.15 to -0.22 (Fig. 5d). The calculated Fermi-surface map lacks the feature, but is at E_F only. One structural model is used, with lattice constants that could not be checked against their source (A-05). A later preprint on NbIrTe4 reports a surface flat band that slab DFT reproduces and that depends on surface stacking [C-006]. To resolve: calculated cuts at the measured ky, for both lattice-constant sets and plausible surface stackings.

#### I-4: Topology comes from calculation, not from these measurements (A-01, E-01, C-06)

No data show a Weyl cone or a tilt. The paper says the points above E_F are unresolvable and those below are hard to resolve. The Fermi-arc identification rests on resemblance to one calculation, and other published calculations place the Weyl points elsewhere [C-004]. The narrower statement that stands: a material predicted by DFT to host Weyl points shows a narrow near-E_F feature at a surface. To resolve: photon-energy dependence and arc connectivity, or pump-probe ARPES above E_F.

## 4. Minor and cosmetic points

- A-02 (Contradicted): "only twisted layered materials have enabled tuning" is contradicted by doping of kagome CoSn, where the shift of the flat bands is inferred from thermodynamic data [C-003].
- A-03: of the four references for kagome and Lieb observations, one is a calculation, one a magnetism synthesis, and none shows a Lieb lattice.
- A-04: the cited source speaks of correlation-induced flat bands in Weyl semimetals, not of nonmagnetic or bulk ones.
- A-05: the TaRhTe4 lattice constants attributed to [33] could not be verified; its title names other compounds.
- C-03: "excellent agreement" is qualitative; positions differ and extra features exist.
- C-05: momentum distribution curves are cited but not shown.
- D-05: the EDC edge at E_F is about 6 meV wide, against about 1.8 meV expected for 0.7 meV resolution at 5.5 K (the edge includes the falling side of the peak, so this is not itself a resolution measurement).
- E-02, E-03, E-04: tunability, rarity and platform statements are prospects without support in the paper.
- E-05: the data DOI resolves to a Dataverse record that could not be opened.
- Cosmetic (methods Topic 5): the Fig. 3 caption calls panels g-l termination B while the labels say A; "previously mentioned" D surface states were not mentioned; reference titles print Co3So2S2 and CSTI3BI5.

## 6. References

Background and instrument references resolve. Of those read for their use: [10] and [51] support it; [28], [29], [30], [31] support it; [8] and [22] support it in part; [9] and [33] could not be judged (abstract or title only).

## 7. Methods

Sound: low-temperature, fine-momentum laser ARPES on both terminations; surface calculations for each. Gaps: no energy reference or smoothing statement; no ky dispersion or criterion for the Fig. 4a outlines; no quantitative control, kz test or number of cleaves; DFT not compared at the flat-band momenta; no analysis code.

## 8. What would settle the open questions

1. EDC peak maps versus (kx, ky) on both terminations, with fitted positions and uncertainties (with item 2, settles I-1 and I-2).
2. Photon-energy dependence and repeat cleaves.
3. DFT cuts at the measured ky, with tests of lattice constants and surface stacking (I-3).
4. Evidence for Weyl cones or arc connectivity (I-4).
5. A reference Fermi edge.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: type-II Weyl semimetal | established in part |
| D-01: flat bands near the chemical potential in bulk TaRhTe4 | established in part |
| D-02: peak about 4 meV below E_F, independent of kx | established |
| B-04: not predicted by DFT | established in part |
| E-01: topology coexists with flat bands, evidenced by ARPES | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TaRhTe4 as a type-II Weyl semimetal | 1 | Partially Supported | Major | Medium |
| A-02 | Only twisted materials enable tuning | 1 | Contradicted | Minor | Medium |
| A-03 | Flat bands observed in kagome and Lieb lattices | 1 | Partially Supported | Minor | Medium |
| A-04 | Rarity in nonmagnetic Weyl semimetals | 1 | Partially Supported | Minor | Medium |
| A-05 | Lattice constants attributed to Mar et al. | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Crystals obtained | 1 | Supported | none | Medium |
| A-07 | No superconductivity down to 8 K | 1 | Supported | none | Medium |
| B-01 | Two calculated Fermi surfaces | 1 | Supported | none | High |
| B-02 | Eight Weyl points in the calculation | 2 | Supported | none | Medium |
| B-03 | Points above E_F unresolvable | 1 | Supported | none | High |
| B-04 | Flat bands absent from DFT | 2 | Partially Supported | Major | Medium |
| C-01 | Two distinct measured structures | 1 | Supported | none | High |
| C-02 | Assignment of terminations | 2 | Supported | none | Medium |
| C-03 | Excellent agreement for termination A | 1 | Partially Supported | Minor | Medium |
| C-04 | Agreement below -0.05 eV | 1 | Supported | none | Medium |
| C-05 | Single MDC peak | 1 | Cannot Evaluate | Minor | High |
| C-06 | Fermi arcs seen | 2 | Unsupported | Major | Medium |
| D-01 | Flat bands in bulk TaRhTe4 | 2 | Partially Supported | Major | Medium |
| D-02 | Peak at about 4 meV, independent of kx | 1 | Supported | none | High |
| D-03 | Flat bands extend over most of the zone | 1 | Contradicted | Major | High |
| D-04 | No flat bands on termination B | 2 | Unsupported | Major | Medium |
| D-05 | Stated resolution | 1 | Unsupported | Minor | Medium |
| E-01 | Topology coexisting with flat bands | 2 | Partially Supported | Major | Medium |
| E-02 | Tuning to the Fermi energy | 2 | Unsupported | Minor | Medium |
| E-03 | Rare combination | 2 | Unsupported | Minor | Low |
| E-04 | Promising platform | 2 | Unsupported | Minor | Medium |
| E-05 | Raw data available | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiang et al. | full_text | confirmed |
| C-002 | Kang et al. | full_text | confirmed |
| C-003 | Sales et al. | full_text | confirmed |
| C-004 | Zhang et al. | full_text | confirmed |
| C-005 | Liu et al. | full_text | confirmed |
| C-006 | Yu et al. | full_text | confirmed |
| C-007 | Shipunov et al. | full_text | confirmed |
| C-009 | Mar et al. | metadata | unverified |
| C-010 | Nytko et al. | abstract | confirmed |
| C-011 | Ochi et al. | full_text | confirmed |
| C-012 | Behnami et al. | full_text | confirmed |
| C-014 | Xu et al. | full_text | confirmed |
| C-015 | Harvard Dataverse record for the paper's data | metadata | unverified |

## Appendix C: Limits of this review

- Not opened: Mar et al. [C-009] (title only) and the Dataverse record [C-015]. Nytko et al. read as abstract only.
- Other sources read as arXiv preprints; published versions not opened. The Major findings rest mainly on the paper itself.
- The raw data were not examined. Peak positions in Fig. 4e,f come from vector curve coordinates. The termination comparison uses an approximate colour-scale inversion of raster panels (about ±2 meV); it does not separate the two surfaces and is not a substitute for the EDCs.
- Momentum values read from figures carry about ±0.005 1/Å.
- References not needed for any verdict were checked by record only; [37] (a web page) was not checked.
- No supplementary material exists for this version.
