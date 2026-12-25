# Review of "Nitrogen–Defect Coupling in Epitaxial LaFeO3: From Structural Reconstruction to Water Oxidation"

| | |
|---|---|
| Paper | arXiv:2611.20614v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper grows LaFeO3 films in a nitrogen plasma and reports dilute N, a 1.6% c-axis expansion, less oxygen, Fe exsolution, higher conductivity and much higher water-oxidation current that decays on operation. The structural and spectroscopic observations largely stand, as does a large gain in anodic current over the reference film. The attribution to nitrogen does not follow from the design, because nitrogen and low oxygen pressure were introduced together and no nitrogen-free film grown under the same conditions is shown. Several numbers also disagree with the paper's own figures: the size of the activity gain depends on which reference value is taken (about 20 to 150 times), the area-normalized factor of 40 follows only from the literature baseline and not from the paper's own reference film, the Tafel slope is not monotonic, and the supercell series appears to start from the value of the nitrogen-free model.

**In plain language.** Films made with nitrogen gas behave very differently from the ordinary film and pass much more current when splitting water. But they were also made with far less oxygen, so it is not shown which of the two causes the change. Some of the quoted improvement factors are larger or less certain than the plots support.

## 2. What the paper establishes

- N is present in the plasma-grown films and absent in the reference (A-01), and their c-axis is about 1.6% longer, shown by XRD and images (A-02).
- The average Fe valence stays near 3+ (B-01); the lattice stays epitaxial under the particles (B-04); the most reduced film carries Fe-rich surface particles with a metallic XPS component (B-02, B-03); the relative O content is lower in S4 (B-07).
- The measured resistance of the plasma-grown samples is far lower (D-01).
- Their anodic current is much higher (E-01), S4 initially exceeds a published LaNiO3 value (E-04), and Fe0 is not needed to explain the gain in S2 and S3 (E-08).
- S4 loses most of its current and then holds (F-01) with the perovskite framework intact (F-03); Fe0 disappears and N speciation changes (F-04).
- The statement on lattice oxygen is worded as compatibility only and holds as such (F-08). Charge counting in the DFT models is consistent (C-01, C-02, C-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Nitrogen is not separated from oxygen-poor growth (A-07, E-09)

The reference is grown in 0.1 Torr O2 and annealed in 100 Torr O2; S2-S4 see no O2 (pp. 12-13). The c-axis is identical for S2-S4 (Fig. 1c) although their N signals differ, and the N-free LaO2 model expands as much as the N model (Fig. 4a). Oxygen or cation defects alone could produce the expansion, exsolution, conduction and part of the activity. The paper names substrate reduction and the interlayer as confounders (p. 11), not oxygen deficiency without N. Resolution: an Ar or vacuum series at the same pressures.

#### I-2: The structural model is weaker than the abstract's "reproducing" (C-03)

At 2×2×8 the LaON model gives 3.0% against 1.6% measured, and a match is approached only by enlarging the cell, so the magnitude follows the assumed defect density. The extrapolated match needs N/O of 1.1-1.2% against 0.8% measured. The model N has no Fe neighbour, while the main XPS component is assigned to Fe-N. Planar layers every few nanometres are not seen in Fig. 3c or S2. The paper does call the motif plausible and not unique. Resolution: imaging that finds or excludes the layers, and tabulated series for both models.

#### I-3: The activity enhancement factors disagree (E-03)

Fig. 5a puts S1 at 0.04 ± 0.02 mA/cm² at 1.7 V; Fig. 5c plots 0.008; the text uses 6 µA/cm², which is cited to another group's films (C-001): it matches only their 10 nm film, and their 5-6 nm films are more than ten times higher. S4/S1 is therefore about 20 (CV for both), 70 (steady-state points), 115 (Fig. 5c) or 150 (text). Fig. 5c takes S2-S4 from the CV and S1 from a value matching the Tafel points. "Nearly two orders" holds if the Fig. 5a S1 trace is in error, as Figs. 5b and 6d suggest; the paper does not say. A gain of at least about one order stands. Resolution: replicate films, one protocol, and the S1 traces of Figs. 5a and 6d reconciled (they differ about fivefold at 1.8 V).

#### I-4: Surface changes are tied to the fast decay without time resolution (F-06)

N depletion and Fe0 loss are seen after 10 h, while most current is lost within minutes (Fig. 6a). Gas bubbles or hydroxide formation could contribute. Resolution: interrupted holds with a stirred or rotating electrode.

## 4. Minor and cosmetic points

- A-03: Only S1 and S4 maps are shown; S2 and S3 are not.
- A-04: S1 shows no clear fringes or fit and no thickness values are given.
- A-05: Different pass energies and overlapping O species are not addressed; only S4 is quantified.
- A-06: S4 is clearly higher; S2 and S3 nearly coincide within noise.
- A-08: No flux, plume or pressure-series measurement tests it.
- A-09: The equal interface signal is not explained against SIMS matrix effects, and the cited source is about another process.
- B-05: XPS shows little Fe0 in S2 and S3, but no STEM of them is shown.
- B-06: La-Ti overlap is visibly wider in S4, but S1 also shows some and no Ti valence is measured.
- C-04 (Contradicted): the 3.4% given for the 2×2×8 LaON cell is the Fig. 4a value of the N-free LaO2 model; the LaON value is 3.0%. The 10- and 12-cell values fit a 3.0% start, so the fall with size stands; the fits need redoing.
- C-05: Three points and unstated fit forms give a model-dependent crossing.
- C-07 (Unsupported): pp. 8-9 suggest O/N 2p–Fe 3d hybridization without surface calculation or spectroscopy, although p. 7 warns against reading the model states as Fe-N hybridization. No conclusion rests on it.
- D-02: Substrate reduction, which the paper notes, would explain the data and is not excluded.
- E-02 (Contradicted): the plotted S3 points give 109 ± 3 mV/dec, above S2 (93.4); S3 has no printed slope. All nitrogen-grown films remain below S1 (126).
- E-05: The slopes give 0.062 cm2 for S4; S3 is higher still; Table S1 is missing.
- E-06 (Contradicted): the paper's own S1 data give about 26 (Fig. 5c) or 5 (CV) after area normalization, not 40; the text's literature baseline gives 36.
- E-07: Area accounts for a factor of about four; the remaining factor is between about 5 and 36.
- F-02: With k = 1.7 per hour and J0 as the initial current, the model lies far above the data before two hours.
- F-05: The drop is confined to about the first 2 nm and may include surface transient effects.
- F-07: The slopes recompute but rest on three points per film without repeats or ionic-strength control.
- G-01: The changes accompany dilute N, but neither factor was varied independently.
- Dark columns run from the surface particles to the substrate in Fig. 2c and are not discussed. The lattice continues through one (Fig. S3) and Fig. 2d shows La and Fe there; their density and nature are worth reporting (B-04).
- Table S1 is cited and not included.
- Ref. 52 has the wrong authors and page range (C-005, bibliographic record only); ref. 43 is about molybdenum nitride, not N solubility in perovskites (C-003).
- The initial current is 767 µA/cm² in Fig. 6a and 918 in Fig. 5c.

## 6. References

Refs. 15 and 55 support their use. Ref. 53 and ref. 38 support it in part. Ref. 43 does not support it (abstract only). Ref. 52 could not be read beyond its record. Ref. 56 carries an addendum and an erratum; it supports only a general background statement and was not read.

## 7. Methods

Detection of N by two methods and the structural characterisation are sound, and the EELS result is worded with care. The gaps are: no N-free reducing control; no XPS transmission statement; DFT spin, magnetic and correlation settings not stated; no blank substrate for transport; no O2 detection; no replicates or uncertainties on the electrochemistry.

## 8. What would settle the open questions

1. LaFeO3 grown in Ar or vacuum at the S2-S4 pressures, measured the same way (I-1).
2. Three or more films each of S1 and S4 by one protocol, with O2 detection and ECSA-normalised curves (I-3).
3. Imaging of any planar layers, and of the columns under the particles (I-2, B-04).
4. Treated blank substrates for transport and OER.
5. Interrupted-hold surface analysis (I-4).
6. Tables of relaxed cells and complete DFT settings (I-2).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Dilute N is incorporated | established |
| A-02: c-axis expansion of about 1.6% | established |
| A-07: N couples to defects, structure and OER | established in part |
| B-01: Bulk Fe stays 3+ | established |
| B-03: Fe-metal exsolution | established |
| B-07: Reduced oxygen content | established |
| C-03: DFT motif reproduces the expansion | established in part |
| D-01: Resistivity drops by orders of magnitude | established |
| E-03: Nearly two orders higher than LFO | established in part |
| F-01: Decay to a quasi-steady current | established |
| F-06: N depletion and Fe0 loss accompany decay | established in part |
| F-08: Consistent with possible lattice-oxygen role | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dilute N is incorporated | 1 | Supported | none | High |
| A-02 | c-axis expansion of about 1.6% | 1 | Supported | none | High |
| A-03 | All LFON films coherently strained | 1 | Partially Supported | Minor | High |
| A-04 | Thickness about 20 nm confirmed by XRR | 1 | Partially Supported | Minor | Medium |
| A-05 | Maximum N/O ratio 0.8 ± 0.2% | 1 | Partially Supported | Minor | Medium |
| A-06 | Near-surface N rises from S2 to S4 | 1 | Partially Supported | Minor | Medium |
| A-07 | N couples to defects, structure and OER | 2 | Partially Supported | Major | High |
| A-08 | Gas-phase origin of the pressure trend | 1 | Unsupported | Minor | Medium |
| A-09 | Surface-limited N uptake | 1 | Unsupported | Minor | Medium |
| B-01 | Bulk Fe stays 3+ | 1 | Supported | none | High |
| B-02 | Fe0 component in S4 only | 1 | Supported | none | Medium |
| B-03 | Fe-metal exsolution | 2 | Supported | none | Medium |
| B-04 | Film epitaxial beneath the particles | 1 | Supported | none | Medium |
| B-05 | Exsolution only under most reducing growth | 1 | Partially Supported | Minor | Medium |
| B-06 | LaTiO3-like interlayer | 2 | Partially Supported | Minor | Medium |
| B-07 | Reduced oxygen content | 1 | Supported | none | Medium |
| C-01 | O vacancies alone add electrons | 1 | Supported | none | High |
| C-02 | Isolated cation vacancies do not expand c | 1 | Supported | none | Medium |
| C-03 | DFT motif reproduces the expansion | 2 | Partially Supported | Major | High |
| C-04 | Supercell series 3.4 to 1.9% | 1 | Contradicted | Minor | High |
| C-05 | Extrapolation to the experimental value | 1 | Partially Supported | Minor | Medium |
| C-06 | N states near the band edge | 1 | Supported | none | Medium |
| C-07 | Hybridization and DOS enhance OER | 2 | Unsupported | Minor | High |
| D-01 | Resistivity drops by orders of magnitude | 1 | Supported | none | Medium |
| D-02 | Transport reflects film states | 2 | Unsupported | Minor | Medium |
| E-01 | LFON anodic current exceeds LFO | 1 | Supported | none | Medium |
| E-02 | Tafel slope falls systematically | 1 | Contradicted | Minor | High |
| E-03 | Nearly two orders higher than LFO | 2 | Partially Supported | Major | Medium |
| E-04 | S4 exceeds the LaNiO3 reference | 2 | Supported | none | Medium |
| E-05 | ECSA rises 4.3-fold | 1 | Partially Supported | Minor | High |
| E-06 | Roughly 40 times after ECSA normalization | 2 | Contradicted | Minor | Medium |
| E-07 | Enhancement not mainly from area | 2 | Partially Supported | Minor | Medium |
| E-08 | Fe0 alone cannot explain the trend | 2 | Supported | none | Medium |
| E-09 | N-defect reconstruction gives the sustained response | 2 | Unsupported | Major | Medium |
| F-01 | Decay to a quasi-steady current | 1 | Supported | none | Medium |
| F-02 | Single exponential relaxation | 1 | Contradicted | Minor | High |
| F-03 | Framework intact after OER | 1 | Supported | none | High |
| F-04 | Fe0 lost and N speciation changes | 1 | Supported | none | Medium |
| F-05 | Near-surface NO- depleted | 1 | Partially Supported | Minor | Medium |
| F-06 | N depletion and Fe0 loss accompany decay | 2 | Partially Supported | Major | Medium |
| F-07 | Increased pH sensitivity | 1 | Partially Supported | Minor | Medium |
| F-08 | Consistent with possible lattice-oxygen role | 2 | Supported | none | Medium |
| G-01 | Defect environment matters more than dopant level | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Burton et al. 2022 | full_text | confirmed |
| C-002 | Wang et al. 2018 | full_text | confirmed |
| C-003 | Kreider et al. 2020 | abstract | confirmed |
| C-004 | Liu et al. 2020 | full_text | confirmed |
| C-005 | Williams and Paton 1978 | metadata | unverified |
| C-006 | Ouhbi and Aschauer 2019 | full_text | confirmed |
| C-007 | Siemons et al. 2007 | full_text | confirmed |
| C-008 | Kalabukhov et al. 2007 | full_text | corrected |
| C-009 | Shard 2020 | abstract | confirmed |
| C-010 | McCrory et al. 2013 | abstract | confirmed |
| C-011 | Wei et al. 2019 | abstract | confirmed |
| C-012 | Grimaud et al. 2017 | metadata | unverified |
| C-013 | Haberfehlner et al. 2014 | abstract | unverified |
| C-014 | Hill thesis 2025 | none | unverified |

## Appendix C: Limits of this review

- Table S1 was not available. No raw data exist publicly.
- Values read from figures carry the reading uncertainties given; the S1 CV value is small compared with the line width.
- Ref. 43 was read as an abstract only; refs. 52, 56, 51 and 41 were not read in full; other background references were checked for record only.
- The DFT calculations were not rerun.
- The expectation that DFT settings and STEM visibility of planar layers matter rests on the reviewer's judgement, not on a source opened here.
