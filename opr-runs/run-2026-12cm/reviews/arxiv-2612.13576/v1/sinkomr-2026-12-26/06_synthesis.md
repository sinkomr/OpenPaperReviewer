# Review of "Spontaneous Lipid Vesicle Formation Inside a Droplet Through an Evaporation–Hydration Cycle"

| | |
|---|---|
| Paper | arXiv:2612.13576v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper dries small chloroform droplets of POPC/DOPS on polymer-coated glass, rehydrates the films with sucrose droplets, and reports bilayer stacking (by GISAXS), buds, myelin figures and vesicle-like objects. It attributes the tubular growth to an inward solutal Marangoni flow created by evaporation. The observations of film patterns and of lipid assemblies on rehydration largely stand. The flow mechanism does not: the estimated shear is far below the forces the cited work needed, no experiment separates flow from ordinary hydration-driven growth, the surface-tension slope assumed for sucrose has the wrong sign and is about 140 times too large, and the tracer data do not establish the speed, depth or origin of the inward motion.

**In plain language.** Drying a drop of fat molecules leaves a film, and adding water makes it sprout tiny tubes and bubbles; that part is visible in the images. The paper's explanation, that currents in the drying water drop pull these tubes out, has not been shown. The forces estimated are very small, and tubes like these can grow just because dry fats take up water.

## 2. What the paper establishes

- Dried films show a single rim with a central cluster at 54.5 mM and concentric rings at 5.5 mM on the coated glass (A-02, A-03).
- The dried 5.5 mM film has a sharp out-of-plane scattering peak at 1.11 nm⁻¹, 5.66 nm spacing (B-01), consistent with stacked bilayers (the narrower form of B-02). The GISAXS geometry and instrument are clearly documented.
- Rehydration gives buds in the centre and long myelin figures near the rim, which grow with time (C-01, C-02, C-03). A matched pure-POPC film behaves the same way, so the anionic lipid is not needed (C-05, narrower form).
- Late in drying, tubules become wavy (F-02) and, in the example shown, shorten into a basal bud (F-01, narrower form).
- Tracer beads move coherently both inward and outward in the hydration droplet (D-02, narrower form).
- Vesicle-like objects with a broad size range are obtained (G-04), and the drying–rehydration sequence can produce vesicular assemblies (H-01).

## 3. Main problems

### 3.1 Critical

#### I-1: That flow forms the tubules, with evaporation as the critical driver, is not shown (D-07, E-01, E-02)

- Force (D-07): the text compares a µPa stress with no threshold. The cited study pulled tubes from vesicles with about 7 pN using flows of roughly 60–180 µm/s [C-005]. Even 10 µPa over a whole 100 µm tubule is about 0.02 pN. A hydrated stack may yield more easily than a vesicle, but that is not measured.
- Flow can grow myelins: the flow-driven example in ref [55] used about 1 cm/s [C-003], some 10⁵ times the speed here.
- Necessity (E-02): myelin figures form on contact with water and grow by hydration stress without evaporation [C-003, C-004]. Ref [55] also saw growth in a drying drop stop when evaporation was halted [C-003]; that supports a role for evaporation in one setting, without Marangoni flow, not its necessity. No sessile droplet held at saturation is compared with an evaporating one.

What would resolve it: matched droplets at about 100 % humidity and ambient; flow imposed or removed at fixed water activity.

### 3.2 Major

#### I-2: The sucrose surface-tension slope has the wrong sign and size (D-04, D-05, C-07)

SI Table 1 takes dγ/dc = −2×10⁻⁴ N·m⁻¹/(mol·m⁻³) for sucrose. Taken linearly this would put 0.2 M sucrose near 32 mN/m. Sucrose raises the surface tension of water, by about 1.4 mN/m per osmolal [C-001]; the paper's own SI reference states the same direction [C-002]. The estimate for 0.2 M is about +0.3 mN/m. The surface flow would then run outward, and the Marangoni number drops from 2000 to about 14. A positive slope still gives an inward return flow along the substrate, so an inward flow at the film is not excluded; its speed then rests on the concentration difference ∆c, which is assumed. The paper's own ∆γ implies speeds of order 100 µm/s, about 1000 times the measured 0.1 µm/s; with the literature slope the estimate is about 1 µm/s. The cited inward surface-flow mechanism needs the enriched component to lower surface tension [C-006]. What would resolve it: measured γ(c) of the buffers and a measured or modelled ∆c.

#### I-3: The inward flow is only partly characterised (D-02, D-01)

Fig. S4 shows coherent inward and outward radial tracks, so tracers do move both ways. Their speeds are equal (0.08–0.13 µm/s). Tracer size, frame interval, depth, noise floor and net velocity are absent, and many track segments look longer than 0.1 µm/s allows over 6.5 min (about 39 µm). Tubules do point inward (D-01), but no local flow is measured beside them. Buoyancy-driven circulation is a further candidate in µL binary droplets [C-007].

#### I-4: Abstract-level mechanism statements hold only for hydration (C-10, E-03)

Growth of assemblies on rehydration is shown; induction of solutal Marangoni flow (C-10) and its contribution to the shapes (E-03) are not.

#### I-5: Coffee-ring causation of bilayers is not isolated (B-02)

Bilayer-like order is shown in one film type, which on that substrate is multiringed; no ring-free control tests the stated role of coffee-ring formation.

#### I-6: Controls that carry the argument are missing or confounded (C-06, C-08, C-09)

The pure-water control is one film, at low magnification and of different appearance; the SI notes that the swap changes several properties at once, and the main text draws its conclusion anyway (C-06). No PEG data are shown, and the PEG solutions were made in sucrose buffer (C-08). The well experiment is one sequence in which time, evaporation and the receding front change together (C-09).

#### I-7: Vesicle population is from a different procedure (G-01)

The title places formation inside the droplet. The gallery and size histogram come from films possibly spread rather than dropped, hydrated with 10–15 µL, rinsed, pipetted and stored 3 days.

## 4. Minor and cosmetic points

- The buffer recipe (6.846 g of sucrose in 500 mL) gives 0.040 M, not the 0.2 M used in every calculation and caption; a corrected recipe or osmolality reading would settle it (A-01).
- Fig. 6b lengths (347 to 160 µm) are about twice those measured on Fig. 6a against its 50 µm bar (about 160 to 63 µm); the bud area differs by about 6 if projected, about 1.5 if a sphere's surface. The relative retraction agrees (F-01).
- Retraction on drying is attributed to loss of a flow that is not measured then; p. 13 itself also names dehydration causes (F-03).
- Fig. 3d fits linear growth only with a delayed onset, not the drawn proportional law (B-05). The 3D-growth argument treats a peak at 1.45 nm⁻¹ (4.33 nm if a direct Bragg peak) as 5.66 nm structures through an assignment that is not demonstrated (B-04, B-06).
- Rings are also faintly present on clean glass (A-04); thickness values are single profiles (A-05).
- Stick-slip is an assumption (A-06); the humidity comparison has no data and drying times disagree (A-07).
- P1 intensity mixes position and time (B-03).
- Detachment dynamics rest on videos that are not available (C-04).
- DOPS was about 4.5 mol%, so the control says little about composition robustness in general (C-05).
- Sucrose Π is 496 kPa, not 0.49 kPa (D-03). Fig. 5b curves do not follow Eq. (2), and R is given as 1 mm and 2 mm (D-06).
- Lamellarity versus flow strength is not quantified (E-04); intensity-based lamellarity is uncalibrated (G-02); pearling is not tied to Marangoni stress (G-03).
- Protocell and microfluidics statements are outlooks without tests (H-02, H-03).
- "1 % TR-DHPE" by volume and "1 mol%" are given without the stock concentration.

## 6. References

- [55], [56]: support hydration-driven myelin growth and retraction [C-003, C-004]. Myelins also grow without evaporation there, though in [55]'s drying drop halting evaporation stopped growth.
- [54]: does not support that µPa shear suffices [C-005].
- [45]: its inward-flow condition is not met by sucrose [C-006]. [46]: abstract only [C-009].
- [59]: supports undulation on dehydration [C-008].
- SI [1]: states that sucrose raises surface tension [C-002]; a 0.01 % gradient figure was not found in the preprint read. SI [2] could not be read [C-011]; [57] was not read [C-012].

## 7. Methods

Sound: GISAXS set-up documentation, matched pure-POPC control. Gaps: solution recipe and solute constants; position–time confounding in GISAXS; controls that change several variables and lack replicate counts; PTV parameters and noise floor; agreement between plotted measurements and images; no data statement, and videos unavailable.

## 8. What would settle the open questions

Items 2 and 3 address the Critical findings; item 1 addresses the surface-tension and recipe problems.

1. Tensiometry and osmometry of the sucrose and PEG buffers, with a corrected recipe.
2. Matched films hydrated by droplets at saturated humidity versus ambient, several replicates, same magnification, including pure water.
3. Signed radial velocity versus radius and height, with tracking parameters and a noise measurement, beside growing tubules; or imposed flow at fixed water activity.
4. Raw frames behind Fig. 6b.
5. In situ imaging of free vesicles in droplets, or a collection control.
6. GISAXS time series at fixed positions, two incident angles, and a ring-free film.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: coffee ring leads to bilayers | established in part |
| C-10: hydration induces Marangoni flow and growth | established in part |
| E-01: flow forms the tubules | not established |
| E-02: evaporation is the critical driver | not established |
| E-03: flow and hydration stress give the arrangements | established in part |
| G-01: vesicles formed inside the droplet | established in part |
| H-01: the cycle can facilitate vesicle formation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sucrose buffer concentration | 1 | Contradicted | Minor | High |
| A-02 | Ring with central cluster at 54.5 mM | 1 | Supported |  | High |
| A-03 | Multiple rings at 5.5 mM | 1 | Supported |  | High |
| A-04 | Pattern specific to polymer brush | 1 | Partially Supported | Minor | Medium |
| A-05 | Film thickness with concentration | 1 | Partially Supported | Minor | High |
| A-06 | Stick-slip origin of rings | 1 | Unsupported | Minor | Medium |
| A-07 | Humidity has no effect | 1 | Unsupported | Minor | High |
| B-01 | P1 spacing | 1 | Supported |  | High |
| B-02 | Coffee ring leads to bilayers | 1 | Partially Supported | Major | Medium |
| B-03 | P1 intensity reflects deposited mass | 1 | Unsupported | Minor | Medium |
| B-04 | Origin of P2 | 1 | Unsupported | Minor | Medium |
| B-05 | P2 grows linearly | 1 | Partially Supported | Minor | Medium |
| B-06 | 3D growth of 5.66 nm structures | 1 | Unsupported | Minor | Medium |
| C-01 | Buds and myelin figures form | 1 | Supported |  | High |
| C-02 | Spatial organization | 1 | Supported |  | Medium |
| C-03 | Assemblies grow over time | 1 | Supported |  | Medium |
| C-04 | Detached tubules round up | 1 | Cannot Evaluate | Minor | High |
| C-05 | DOPS not required | 1 | Partially Supported | Minor | High |
| C-06 | No myelin figures in pure water | 2 | Unsupported | Major | Medium |
| C-07 | Sucrose needed for Marangoni flow | 2 | Unsupported | Major | High |
| C-08 | PEG solutions also give myelin figures | 1 | Cannot Evaluate | Major | High |
| C-09 | Well immersion versus drying | 2 | Partially Supported | Major | Medium |
| C-10 | Hydration with Marangoni flow gives growth | 2 | Partially Supported | Major | High |
| D-01 | Myelins grow along the flow | 2 | Partially Supported | Major | Medium |
| D-02 | Strong inward flow measured | 2 | Partially Supported | Major | Medium |
| D-03 | Osmotic pressures | 1 | Contradicted | Minor | High |
| D-04 | Surface tension slope of sucrose | 1 | Contradicted | Major | High |
| D-05 | Marangoni numbers | 2 | Unsupported | Major | High |
| D-06 | Shear stress magnitude | 1 | Partially Supported | Minor | Medium |
| D-07 | Stress sufficient to pull tubules | 2 | Unsupported | Critical | High |
| E-01 | Marangoni flow forms the tubules | 2 | Unsupported | Critical | High |
| E-02 | Evaporation is the critical driver | 2 | Unsupported | Critical | Medium |
| E-03 | Flow plus hydration stress give the arrangements | 2 | Partially Supported | Major | High |
| E-04 | Central and peripheral lamellarity and morphology tie to flow strength | 2 | Unsupported | Minor | Medium |
| F-01 | Linear retraction and bud growth | 1 | Partially Supported | Minor | High |
| F-02 | Wrinkling on drying | 1 | Supported |  | Medium |
| F-03 | Retraction once Marangoni removed | 2 | Unsupported | Minor | High |
| G-01 | Vesicles formed in the droplet | 1 | Partially Supported | Major | Medium |
| G-02 | Uni- and multilamellar assignment | 1 | Partially Supported | Minor | Medium |
| G-03 | Pearling under Marangoni stress | 2 | Partially Supported | Minor | Medium |
| G-04 | Wide size range | 1 | Supported |  | Medium |
| H-01 | Cycle facilitates vesicle formation | 1 | Supported |  | Medium |
| H-02 | Protocell relevance | 2 | Unsupported | Minor | Medium |
| H-03 | Microfluidics application | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. M. Pegram and M. T. Record Jr., Using surface tension data to predict differences in surface and bulk concentrations of nonelectrolytes in water, J. Phys. Chem. C 113, 2171 (2009) | full_text | confirmed |
| C-002 | J. Li and J. Hong, Three-dimensional internal flow evolution of an evaporating droplet and its role in particle deposition pattern, Phys. Fluids 36 (2024) | full_text | confirmed |
| C-003 | L.-N. Zou and S. R. Nagel, Stability and growth of single myelin figures, Phys. Rev. Lett. 96, 138301 (2006) | full_text | confirmed |
| C-004 | L.-N. Zou, Myelin figures: the buckling and flow of wet soap, Phys. Rev. E 79, 061502 (2009) | full_text | confirmed |
| C-005 | C. Lor et al., A simple experimental model to investigate force range for membrane nanotube formation, Front. Mater. 3, 6 (2016) | full_text | confirmed |
| C-006 | S. Karpitschka, F. Liebig, H. Riegler, Marangoni contraction of evaporating sessile droplets of binary mixtures, Langmuir 33, 4682 (2017) | full_text | confirmed |
| C-007 | Y. Li, C. Diddens, P. Lv, H. Wijshoff, M. Versluis, D. Lohse, Gravitational effect in evaporating binary microdroplets, Phys. Rev. Lett. 122, 114501 (2019) | full_text | confirmed |
| C-008 | C.-M. Chen, C. F. Schmidt, P. D. Olmsted, F. C. MacKintosh, Instability of myelin tubes under dehydration: deswelling of layered cylindrical structures, Phys. Rev. E 64, 050903 (2001) | full_text | confirmed |
| C-009 | J. Farhadi and V. Bazargan, Marangoni flow and surfactant transport in evaporating sessile droplets: a lattice Boltzmann study, Phys. Fluids 34 (2022) | abstract | confirmed |
| C-011 | C. M. Phan, Dissociation of ionic surfactants at the air/water interface: complete or partial?, J. Phys. Chem. B 120, 7681 (2016) | metadata | unverified |
| C-012 | L. Tayebi et al., Long-range interlayer alignment of intralayer domains in stacked lipid bilayers, Nat. Mater. 11, 1074 (2012) | metadata | unverified |

## Appendix C: Limits of this review

- Videos S1–S3 were not available.
- Phase 7 re-opened the two PubMed Central sources (C-001, C-006) through a fetch tool whose model is not reported.
- SI ref [2] and ref [57] were not read (PubMed host not reachable; no open copy found); refs [19], [22], [30], [31], [38], [47], [49], [52], [53], [62], [63] were not opened and no verdict rests on their content.
- Refs [54], [55], [56], [59] and SI [1] were read as arXiv preprints, not the published versions.
- Raw data were not available. Values read from figures carry the stated reading uncertainty; Fig. 6 and Fig. 3d measurements were made on the figure files of the arXiv source and crops of the PDF.
- Some web pages were read through page-fetch helper agents whose model and effort are not reported; they retrieved text only and made no verdicts.
- The protocell literature was not surveyed.
