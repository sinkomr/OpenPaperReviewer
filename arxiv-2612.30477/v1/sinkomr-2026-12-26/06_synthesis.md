# Review of "Thickness-Dependent Oxidation of 1T-TaS2"

| | |
|---|---|
| Paper | arXiv:2612.30477v1 (main text and SI, one PDF) |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows exfoliated 1T-TaS2 flakes, one to several layers thick, on bilayer graphene for up to 485 days in air (and one sample for 2 years 10 months), adds bulk XPS, STXM, STM and DFT, and proposes that the monolayer oxidizes by a different route from thicker flakes. The measured thickness dependence holds: islands grow with layer number, the monolayer develops none, and its surface potential rises and then falls from the edges inward. STM scraping of the oxide also holds. What is not shown is why the monolayer differs. No chemical measurement of the monolayer exists, no experiment varies the substrate, and the cited calculation finds the sulfur-release step of the proposed substitution to be unfavourable and rate-limiting. The monolayer is stable in morphology, but its plotted AFM height varies from 0.9 to 3.2 nm and should not be read as a measurement of change in the flake.

**In plain language.** The researchers watched very thin flakes of a layered material age in air. Thick flakes grew bumps of oxide, while flakes one layer thick (a "monolayer") stayed smooth but changed electrically. That difference is well documented. The explanation offered for it is a reasonable guess that has not yet been tested.

## 2. What the paper establishes

- **Thickness dependence (G-01, A-03, G-08).** At late times roughness rises with layer number at two locations and on a third sample: for example 0.61, 1.83 and 3.18 nm RMS for 2L, 3L and 6L after 2 years 10 months (Fig. S4c).
- **Timeline of island growth on few-layer flakes (A-01, A-02).** No visible change up to day 50; islands at day 105.
- **Chemistry of bulk crystals (D-01, D-02, D-05, G-02).** Oxidized Ta appears within a day, dominates after a year, and the split Ta 4f signature of the charge density wave survives underneath.
- **Monolayer surface potential (B-04, B-05, B-03).** A rise followed by a fall of about 0.15 V, entering from the edges, seen at two locations and also as a 1L-minus-thick-flake difference, which removes a common reference drift. This is the most distinctive result.
- **Monolayer morphology (A-05).** No islands, holes or roughening resolvable by this AFM (1L RMS 0.15-0.36 nm).
- **Work functions (G-04).** The calculated TaSO and TaO2 values are compatible with the monolayer's rise and fall in sign and rough size.
- **Graphene (C-01, C-03).** Pits, islands and a potential halo develop on graphene around the thick flake after long exposure.
- **Tip removal of oxide (E-01, E-02).** Shown by successive STM scans, AFM depth and pile-up, and KPFM contrast.
- **Methods done well.** Long duration with repeated imaging of the same areas, several thicknesses in one frame, an open statement that the graphene reference fails after 202 days, and an SI that labels the graphene-degradation chemistry as a working interpretation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The monolayer oxidation pathway has no chemical measurement behind it (G-03)

XPS is on bulk crystals, the STXM flakes are 4L and thicker, and the monolayer imaged by STM had been buried until the tip thinned the flake. The route "S replaced by O, TaSO then TaO2" rests on calculated work functions, which agree with the observed changes in sign and rough size (predicted +0.16 and -0.06 V against pristine; observed about +0.08 and -0.085 V against day 1). The paper states that graphene and the charge density wave are omitted; no formation energy from TaS2 in air is computed. The paper also cites ref. 39 for substitution of S by O with release of sulfur oxides. Its abstract says further oxidation needs this step but that its rate on 1T-TaS2 is limited because SO2 detachment is disfavoured by 1.2 eV [C-001] (abstract only). Water or O2 adsorption, or water entering between flake and graphene from the edges, could give the same signs and is not tested. The paper words the route as a proposal, and as a proposal it stands; the DFT support amounts to compatibility. Spatially resolved O 1s, S 2p and Ta 4f on 1L at about days 1, 14 and 100 would decide it.

#### I-2: The role of the graphene substrate is untested (F-04, F-06, G-05)

No monolayer on another substrate is aged, and no reaction is calculated with graphene present. The conditions of the 3L and 4L STM images compared with the 1L image (78 K, 0.9 V) are not stated (F-04). Fig. 4g is a map of calculated sulfur heights, not a simulated STM image, although STM follows the local density of states [C-009] (F-06). The same method without graphene matches bulk images well, which is in its favour, but the match of Fig. 4g to Fig. 4e is judged by eye. The step from "graphene distorts the lattice" to "graphene changes the reactivity" is stated as an expectation (p. 23). What stands: DFT predicts a distortion for one commensurate registry, the pattern resembles one image, and a substrate contribution is a plausible hypothesis. Needed: simulated STM images with and without graphene, matched-condition 1L and 3L images, and 1L ageing on SiO2 or hBN.

#### I-3: "Only near few-layer flakes" is stronger than the images show (C-02)

The potential halo around the thick flake and not the monolayer (Fig. 1l,m) supports the contrast for that pair. But the graphene strip between the monolayer and the 2L/3L flakes carries bright bumps at day 485 (Fig. S3g). That strip borders thicker regions too, so the source cannot be assigned, and no distance-resolved comparison near 1L edges, near thick edges and far away is given. What stands: no halo around the 1L comparable to the one around the thick flake. The monolayer also holds less material, which the SI itself offers as a reason (so C-04, using the contrast as evidence of a different mechanism, is Unsupported).

#### I-4: Control of the thinning is not demonstrated (E-06)

Progressive removal (Fig. S9), one image with 1L-5L terraces (Fig. 4a) and an atomic image of a larger 1L area (Fig. 4e) are shown. No depth-versus-scan recipe or repeat is given. The "1L" step is 0.3 nm against a 0.59 nm layer spacing [C-011]; the paper attributes this partly to an electronic effect of graphene, which is not tested. What stands: the tip thins the flake locally and leaves thin terraces, including one assigned as monolayer.

## 4. Minor and cosmetic points

- A-04: earlier onset on 2L rests on dots that the supplied images do not resolve; 2L RMS does not rise (Fig. S3a).
- A-06: a height change largely common to all thicknesses cannot be assigned to the monolayer. Fig. S7a gives the 1L height as 0.9 nm on day 1, 2.9 nm on day 14, 1.5 nm on day 105 and 3.2 nm on day 345 (read to +/-0.1 nm), a span of about four layer spacings of 0.59 nm [C-011]. Tapping-mode offsets of up to about 1 nm are documented for few-layer graphene [C-007]; an adsorbate or water layer is another possibility (speculation).

![Apparent AFM height versus time for 1L to 6L regions](figures/fig_s7a.png)

*What to look at: the dark-blue 1L points, and how the colours mostly move together. From Fig. S7a of Lutsyk et al., arXiv:2612.30477v1; cropped and enlarged, reproduced for comment.*

- B-02: at day 1, 2L and 3L read the same, so 2L is not "intermediate".
- B-06: the neighbour effect could be AM-KPFM averaging [C-008].
- C-04: see I-3.
- D-03: Ta5+ binding energy does not by itself show stoichiometry.
- D-04: the 1.5-2.5 nm thickness is not reproduced by a rough reading (1.1-1.6 nm, which overlaps only its low end; low confidence).
- D-06: neither "amorphous" nor "passivate" is measured here.
- D-07: the oxygen signal rises with thickness (Fig. S8c), but the explanation by available volume is not shown: a rough reading of Fig. 2a gives a day-3 oxide of about 0.2 nm (0.13-0.29 nm) on bulk crystals, less than one layer (reviewer's estimate, blocks D-04 and D-07).
- D-08: no oxidation rate versus thickness is measured.
- D-09: ref. 39 finds the SO2-release step disfavoured and rate-limiting; the paper should say so (abstract only) [C-001].
- D-10: the gate dielectric of ref. 38 is thermal oxide (300 C), not native [C-004].
- E-03: stated depths correspond to about 2-4 layer spacings, not "one or two".
- E-04: about 60% of the convergence in graphene-referenced SP comes from the untouched region's value falling.
- E-05: no potential contrast does not show that the bright features are gas pockets.
- F-01: bulk layer spacing is 0.59 nm, not "~0.5 nm" [C-011].
- F-07: ref. 50 reports proximity effects mainly in graphene, with weak interlayer coupling [C-005].
- G-07: only XPS identifies suboxide intermediates.
- G-09: no repeated oxidation-removal cycle is shown.

## 6. References

Refs. 9 and 10 support the use made of them (read as arXiv preprints). Ref. 39 supports in part (abstract only). Refs. 38 and 50 support in part. Ref. 37 could not be read beyond its abstract; no verdict depends on the unread parts. Ref. 47 has a published erratum (record only, text not read; unverified) [C-013]; no verdict rests on ref. 47. Related work not cited: oxygen substitution in few-layer 2H-TaS2 with thickness-dependent rate [C-010]. Ref. 9 already reports faster degradation of thinner 1T-TaS2 over one week [C-003], worth stating beside the novelty claim, which concerns long-term study and was not contradicted.

## 7. Methods

- **AFM:** sound for morphology; heights lack a stable reference.
- **KPFM:** sound for large-area trends; AM mode, no tip calibration, drifting raw reference [C-008].
- **XPS:** clear for appearance of oxide; no O 1s, S 2p, areas or thickness formula.
- **STXM:** an oxygen edge is shown (Fig. S8c); normalization undefined, no edge jump against measured thickness.
- **STM:** tip removal well shown; comparison conditions unstated.
- **DFT:** several registries and polytypes; no simulated images or reaction energetics.
- **Sampling:** number of flakes and monolayers unstated; no substrate or inert-storage control; no data or code statement.

## 8. What would settle the open questions

No Critical findings. In order of effect on the Major ones:

1. Spatially resolved XPS (or XPEEM) of 1L regions at about days 1, 14 and 100.
2. The ageing series for 1L on SiO2 or hBN beside 1L on graphene, plus an argon-stored control.
3. Tersoff-Hamann images with and without graphene; 1L and 3L STM at matched conditions.
4. O2/H2O adsorption and substitution barriers on the 1L basal plane, with and without graphene.
5. Graphene roughness and SP against distance from 1L and thick-flake edges, with a far-field region.
6. STM depth against scan number, with an independent check of the 1L assignment.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: pronounced thickness dependence | established |
| G-02: few-layer and bulk form Ta2O5 islands | established |
| A-03: island size grows with layer number | established |
| B-04: non-monotonic 1L surface potential | established |
| E-02: STM removes oxide locally | established |
| A-05: long-term topographic stability of 1L | established |
| C-02: graphene modification only near few-layer flakes | established in part |
| E-06: controlled thinning and 1L preparation | established in part |
| F-06: graphene modifies the 1L CDW/PLD | established in part |
| G-03: 1L pathway via TaSO to TaO2 | established in part (as a candidate only) |
| G-05: DFT-supported model in which dimensionality and substrate contribute | established in part (substrate untested) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | from the first day (7 hours after exposure to air) up to 50 days of ai… | 1 | Supported | none | High |
| A-02 | The first visible indications of surface degradation in the FL flakes … | 1 | Supported | none | High |
| A-03 | The island-like protrusions are the largest in 5–6L flakes, smaller in… | 2 | Supported | none | High |
| A-04 | Signs of degradation in the 2L 1T-TaS2 flake were observed significant… | 2 | Unsupported | Minor | Medium |
| A-05 | monolayer 1T-TaS2 exhibits a distinct oxidation response, characterize… | 2 | Supported | none | Medium |
| A-06 | AFM measurements reveal a time-dependent variation in the apparent mon… | 2 | Unsupported | Minor | High |
| A-07 | morphological degradation, including cracks and edge-localized holes, … | 1 | Supported | none | Medium |
| B-01 | an increase in SP corresponds to a decrease in the sample WF… | 1 | Supported | none | High |
| B-02 | The 1L region exhibits the highest SP, whereas the FL regions show the… | 2 | Partially Supported | Minor | Medium |
| B-03 | In the FL regions, the SP increases during the first days of air expos… | 1 | Supported | none | High |
| B-04 | monolayer 1T-TaS2 exhibits a distinct oxidation response, characterize… | 2 | Supported | none | Medium |
| B-05 | the SP reduction initiated at the flake edges and gradually propagated… | 2 | Supported | none | High |
| B-06 | the SP decreased more slowly than in other parts of the flake. This sp… | 2 | Unsupported | Minor | Medium |
| C-01 | the first signs of change of the graphene surface surrounding the 1T-T… | 1 | Supported | none | High |
| C-02 | localized graphene modification was observed only near FL 1T-TaS2 flak… | 2 | Partially Supported | Major | Medium |
| C-03 | we attribute these morphological alterations to oxidation- and degrada… | 2 | Supported | none | Medium |
| C-04 | not in proximity to 1L flakes, providing further evidence that the oxi… | 2 | Unsupported | Minor | High |
| D-01 | For pristine 1T-TaS2 in the nearly commensurate charge density wave (N… | 1 | Supported | none | High |
| D-02 | After just one day of exposure to ambient conditions, XPS spectra reve… | 1 | Supported | none | High |
| D-03 | This indicates the formation of a stoichiometric oxide phase after a f… | 2 | Partially Supported | Minor | Medium |
| D-04 | the effective oxide thickness after one year is estimated to be approx… | 2 | Partially Supported | Minor | Low |
| D-05 | CDW-related electronic order remains detectable in the underlying, inc… | 2 | Supported | none | High |
| D-06 | prolonged exposure leads to the development of amorphous Ta2O5 islands… | 2 | Unsupported | Minor | Medium |
| D-07 | the higher oxygen signal in thicker regions does not imply a faster ox… | 2 | Partially Supported | Minor | Medium |
| D-08 | thinner flakes, despite oxidizing more rapidly, produce a smaller tota… | 2 | Unsupported | Minor | High |
| D-09 | Substitution of sulfur by oxygen at these locations is accompanied by … | 2 | Partially Supported | Minor | Medium |
| D-10 | the naturally formed surface oxide, Ta2O5, is a high-k dielectric38 an… | 1 | Partially Supported | Minor | High |
| E-01 | after several scans, a STM-modified 1T-TaS2 surface exhibiting a well-… | 1 | Supported | none | High |
| E-02 | scanning tunneling microscopy (STM) enables localized reduction of oxi… | 2 | Supported | none | High |
| E-03 | the material removed during STM scanning corresponds approximately to … | 2 | Partially Supported | Minor | Medium |
| E-04 | oxidation of the STM-cleaned multilayer 1T-TaS2 region proceeds over a… | 2 | Partially Supported | Minor | Medium |
| E-05 | These features are not related to oxidation or degradation of 1T-TaS2.… | 2 | Unsupported | Minor | Medium |
| E-06 | controlled thinning, and preparation of monolayer 1T-TaS2/graphene reg… | 2 | Partially Supported | Major | Medium |
| F-01 | The apparent step heights range from ~0.3 nm for 1L, ~0.4 nm for 2L, a… | 1 | Partially Supported | Minor | High |
| F-02 | CDW modulation in 3L and 4L flakes remains essentially unchanged compa… | 1 | Supported | none | Medium |
| F-03 | distinct vertical rows of atoms appear between adjacent CDW clusters. … | 2 | Supported | none | Low |
| F-04 | This modification is most likely induced by the interaction between th… | 3 | Partially Supported | Major | Medium |
| F-05 | the bridge configuration is energetically most favorable, with the top… | 1 | Supported | none | Medium |
| F-06 | The close correspondence between the experimental STM contrast (Figure… | 3 | Partially Supported | Major | Medium |
| F-07 | consistent with earlier reports on strong proximity coupling in graphe… | 2 | Partially Supported | Minor | Medium |
| G-01 | we identify a pronounced thickness dependence in the oxidation behavio… | 2 | Supported | none | High |
| G-02 | Few-layer and bulk-like flakes undergo progressive degradation with th… | 2 | Supported | none | Medium |
| G-03 | In the proposed model, oxidation in 1L 1T-TaS2 proceeds via sulfur-to-… | 3 | Partially Supported | Major | Medium |
| G-04 | the initial SP increase during the first ~14 days is consistent with t… | 2 | Supported | none | Medium |
| G-05 | Supported by DFT modeling, we propose a thickness-dependent oxidation … | 3 | Partially Supported | Major | Medium |
| G-06 | to the best of our knowledge, no systematic long-term investigations o… | 2 | Supported | none | Medium |
| G-07 | This multistep oxidation scenario involving suboxide intermediates is … | 2 | Partially Supported | Minor | Medium |
| G-08 | the size and surface coverage of these islands remain smaller than in … | 1 | Supported | none | High |
| G-09 | enables STM-based nanolithography with nanoscale spatial selectivity t… | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Martincova J, Otyepka M, Lazar P, Oxidation of metallic two-dimensional transition metal dichalcogenides: 1T-MoS2 and 1T-TaS2, 2D Materials 7, 045005 (2020) | abstract | confirmed |
| C-002 | Tsen AW et al., Structure and control of charge density waves in two-dimensional 1T-TaS2, PNAS 112, 15054 (2015) | full_text | confirmed |
| C-003 | Yu Y et al., Gate-tunable phase transitions in thin flakes of 1T-TaS2, Nature Nanotechnology 10, 270 (2015) | full_text | confirmed |
| C-004 | Chamlagain B et al., Thermally oxidized 2D TaS2 as a high-k gate dielectric for MoS2 field-effect transistors, 2D Materials 4, 031002 (2017) | full_text | confirmed |
| C-005 | Tilak N et al., Proximity induced charge density wave in a graphene/1T-TaS2 heterostructure, Nature Communications 15, 8056 (2024) | full_text | confirmed |
| C-006 | Altvater MA et al., Charge density wave vortex lattice observed in graphene-passivated 1T-TaS2 by ambient scanning tunneling microscopy, Nano Letters 21, 6132 (2021) | abstract | confirmed |
| C-007 | Nemes-Incze P, Osvath Z, Kamaras K, Biro LP, Anomalies in thickness measurements of graphene and few layer graphite crystals by tapping mode atomic force microscopy, Carbon 46, 1435 (2008) | full_text | confirmed |
| C-008 | Zerweck U, Loppacher C, Otto T, Grafstrom S, Eng LM, Accuracy and resolution limits of Kelvin probe force microscopy, Physical Review B 71, 125424 (2005) | abstract | confirmed |
| C-009 | Tersoff J, Hamann DR, Theory of the scanning tunneling microscope, Physical Review B 31, 805 (1985) | abstract | confirmed |
| C-010 | Bekaert J et al., Enhanced superconductivity in few-layer TaS2 due to healing by oxygenation, Nano Letters 20, 3808 (2020) | full_text | confirmed |
| C-011 | Darancet P, Millis AJ, Marianetti CA, Three-dimensional metallic and two-dimensional insulating behavior in octahedral tantalum dichalcogenides, Physical Review B 90, 045134 (2014) | full_text | confirmed |
| C-012 | Gao J et al., Aging of transition metal dichalcogenide monolayers, ACS Nano 10, 2628 (2016) | abstract | confirmed |
| C-013 | Lutsyk I et al., Erratum to: Influence of structural defects on charge density waves in 1T-TaS2, Nano Research 17, 2204 (2023) | metadata | unverified |

## Appendix C: Limits of this review

- The erratum C-013 was confirmed as a record only.
- Refs. 37 and 39 and the sources C-008, C-009, C-012 were read as abstracts only; C-002 to C-005, C-007, C-010, C-011 as arXiv preprints.
- The XPS areas and thickness estimates (D-04, D-07) come from reading a small raster panel; the Ta number densities used are recalled, not checked. Treat them as flags.
- Plot values were read from 300 dpi renderings of figures embedded at 150 ppi; raw data are not available.
- Small features in the AFM series (day-3 dots) could not be resolved.
- Most references were not record-checked: the paper prints no DOIs.
- The prior-work search was short; absence of a long-term study is not proven.
