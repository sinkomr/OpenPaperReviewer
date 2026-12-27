# Review of "First-order magnetostructural transition in Ni-Mn-Sn powder - A matter of particle and grain size"

| | |
|---|---|
| Paper | arXiv:2610.33556v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. All cited outside sources were read as abstracts only.

## 1. Summary

The paper studies how particle size changes the first-order magnetostructural transition in annealed, gas-atomized Ni-Mn-Sn powder, using XRD, DSC, powder magnetometry and 28 single particles. The main experimental trends hold: smaller particles transform over narrower temperature ranges with larger thermal hysteresis, the smallest single particles jump in one step, and mean transition temperature and entropy change show no clear size dependence. What is weaker is the explanation. Particle size and number of grains per particle change together, the measured particles have no grain data, and no grain boundary is observed blocking or seeding a transformation. The claim that the grain transition primarily governs the size effect is therefore a plausible reading of a correlation, not a demonstrated cause. Several numbers also disagree between text and figures.

**In plain language.** Tiny powder particles of this alloy switch their crystal structure abruptly, and larger ones switch gradually; small ones also need more over-cooling and over-heating. The measurements show this well. The reason offered (boundaries between crystals inside the larger grains) fits but has not been tested directly.

## 2. What the paper establishes

- Particles go from many grains to few or one as they get smaller, while grain size stays roughly constant above 20 µm (A-05; Fig. 2).
- Transition ranges narrow with decreasing size, seen by XRD, magnetometry, DSC and single particles (C-12, C-02, B-08, B-09).
- Thermal hysteresis falls with increasing size, from 26 K to 17 K in the powders (C-14; Fig. 8b).
- Single particles of 30 µm and below transform in one step within the sampling resolution, repeatably over thermal cycles (C-07, D-01); in one 19 µm particle the field needed varies from run to run (D-02).
- The spread of single-particle transition temperatures is large enough to account for the finite powder width (C-08).
- No clear size dependence of Δst, Tt, TcA or the lattice parameter (B-10, C-04, B-02).
- Methods done well: gas atomization with post-sieving anneal avoids milling damage; composition is measured per fraction; single particles are compared directly with their powders; three independent powder techniques agree on the trends.

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: Particle size and grain content are not separated, and the measured particles have no grain data (C-13, F-02, F-03)

With roughly constant grain size, grains per particle, particle volume and surface-to-volume ratio change together (Fig. 2, Table S1). No comparison holds one fixed. The 28 magnetically measured particles have no EBSD or diffraction data tied to them; the one small particle checked (about 20 µm) has three crystallites (Fig. S6). Near-zero widths reach 54 µm; the paper attributes this to some larger particles being single-crystalline (p. 10), which cannot be checked. Cited work shows size effects not tied to grain size: thin films where hysteresis follows thickness, attributed to substrate friction [C-004], and particle hysteresis [C-001], for particles the paper calls single crystals (the abstract does not say so). Established: size, grain content and transformation behaviour change together. Not established: that the grain transition is the primary cause, or that the two were disentangled. Resolution: vary grain size at fixed particle size, and map grains in the measured particles.

#### I-2: The grain-boundary and nucleation-site mechanism is inferred, not observed (F-04, F-05, F-06)

No transformation front is shown stopping at a grain boundary and no nucleus is shown at one; the in-situ sections show martensite starting at surfaces and edges (supplement S5). Site density or potency is not measured. The discussion hedges ("seems to", "may"), but the abstract and conclusion do not. The conclusion states as fact what the discussion (p. 14) offers as "may". Gradual transformation in large particles and larger hysteresis in small ones are established. Resolution: in-situ imaging registered to EBSD maps, and undercooling statistics for particles of known grain number.

#### I-3: A 17 K lower limit is not demonstrated (C-15)

Only two particles exceed 100 µm (18 and 17 K); the 150-75 µm powder gives 17 K. The discussion says "approaching a minimum of approximately 17 K" (p. 13) and particles of 81-127 µm lie at 17-19 K, so about 17 K at the largest sizes measured is shown; a lower limit, as the abstract says, is not. The paper's own line in Fig. 9b extrapolates at infinite size to about 260 J/kg, roughly 9-12 K (reviewer's reading), which is too long an extrapolation to prove a lower value but shows that no floor is built into the fit. Resolution: larger particles or bulk material of the same composition.

## 4. Minor and cosmetic points

- Powder hysteresis is given as 19-28 K in the text; Figs. 5 and 8b show 17-26 K (C-03).
- Widths quoted for the 127 µm particle (20.3, 17.8 K) are plotted at 105 µm; Fig. 8 gives 20.1 and 19.2 K at 127 µm (C-06).
- 58 µm hysteresis: 19 K in text, 20 K in Fig. 8b (C-09).
- "Fully transform" below 200 K conflicts with residual austenite at 150 K (B-05, C-01).
- Eq. 1 lacks 1/T and as printed gives J/kg (B-11).
- Eq. 4 has the size of full-cycle dissipation, twice the one-branch value (own derivation; the source [C-006] is unverified for these equations) (E-01).
- One Fig. 9a point (about 930 J/kg at 30 µm) does not follow from the 22 K hysteresis plotted there (E-03).
- Fig. 9b is linear only above about 30 µm, with a non-zero intercept and no fit report (E-04); surface pinning is asserted (E-05); zero-field extrapolation is not described (E-02).
- Single-particle diffraction is for 20 and 105 µm particles, not the 19 and 127 µm ones of Fig. 5 (C-10).
- Fig. S3 shows no "other particles" (D-03); stochastic nucleation rests on one particle (D-04); field and thermal paths are not compared on a common variable (D-05).
- In situ: surface nucleation is seen in polished sections only (D-06); the small particle shows growth before its jump (D-07).
- Grain size is half as large in the <20 µm fraction (A-04, A-03); grain counts are not given (A-02); particle-level homogeneity is not shown (A-01).
- XRD line-shape and stress statements are not quantified (B-03, B-06, B-07).
- The 38-49 µm particles all lie below their powder's hysteresis (C-16).
- "Decoupled from processing" holds for milling damage (F-01); "saturation magnetization" was not measured (F-07).
- Outside the claim registry: the p. 5 text calls grain size blue and particle size red; Fig. 2 plots them the other way round.
- The 1/D law and sub-10 µm regime attributed to Ueland and Schuh could not be checked; the abstract does not mention them (G-01).

## 6. References

Abstracts support the uses of Zhang et al. 2021 [C-001] and the thin-film study [C-004]; Lago et al. [C-002] and Chen and Schuh [C-005] support in part. Ueland and Schuh [C-003] (p. 15 use) and Shamberger and Ohuchi [C-006] (equations) could not be settled from abstracts. All 47 extracted DOIs match the cited records.

## 7. Methods

Preparation and composition: sound for fraction means. Microstructure: gap (no counts, thresholds or per-particle data). Magnetometry: sound design; selection rule and large sizes thin. XRD and DSC: phase and lattice results sound; line-shape reading by eye; Eq. 1 wrong. In situ: informative but without grain maps. Processing: extrapolation and fits unspecified. No data availability statement.

## 8. What would settle the open questions

1. EBSD or 3D diffraction on the magnetically measured particles (I-1).
2. Different grain sizes at equal particle size through heat treatment (I-1).
3. In-situ imaging registered to grain maps (I-2).
4. Larger particles or bulk of the same melt (I-3).
5. A per-particle data table with Ms, Mf, As, Af, Δst, Eirr and the fit (minor points).

No Critical findings exist; items 1-3 address the main Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Poly- to single-crystalline transition | established |
| C-12: Ranges narrow with decreasing size | established |
| C-13: Ranges vanish for small single crystals | established in part |
| C-14: Hysteresis falls with size | established |
| C-15: 17 K lower limit above 100 µm | established in part |
| F-02: Size and crystallinity disentangled | established in part |
| F-03: Grain transition primarily governs | established in part |
| F-04: Grain boundaries as barriers | established in part |
| F-05: Single grains lack nucleation sites | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Same composition, homogeneous | 1 | Partially Supported | Minor | High |
| A-02 | Grains per particle above/below 30 µm | 2 | Partially Supported | Minor | Medium |
| A-03 | Grain and particle sizes coincide <20 µm | 2 | Partially Supported | Minor | High |
| A-04 | Grain size nearly constant | 1 | Partially Supported | Minor | High |
| A-05 | Poly- to single-crystalline transition | 2 | Supported | none | Medium |
| B-01 | Austenite at 300 K | 1 | Supported | none | High |
| B-02 | Lattice parameter independent of size | 1 | Supported | none | High |
| B-03 | (224) broadening in small particles | 1 | Partially Supported | Minor | Medium |
| B-04 | Small residual austenite | 1 | Supported | none | High |
| B-05 | Full martensite below 200 K | 1 | Contradicted | Minor | High |
| B-06 | Sharpness proportional to size decrease | 2 | Partially Supported | Minor | Medium |
| B-07 | Least stress in smallest particles | 2 | Unsupported | Minor | Medium |
| B-08 | XRD widths and hysteresis | 2 | Supported | none | Medium |
| B-09 | DSC peak widths | 1 | Supported | none | Medium |
| B-10 | No size dependence of Δst shown | 1 | Supported | none | High |
| B-11 | Entropy integral (Eq. 1) | 1 | Contradicted | Minor | High |
| C-01 | No residual phases from M(T) | 1 | Partially Supported | Minor | High |
| C-02 | Powder widths decrease | 2 | Supported | none | High |
| C-03 | Powder hysteresis 19 to 28 K | 2 | Contradicted | Minor | High |
| C-04 | Tt, TcA independent of size | 1 | Supported | none | High |
| C-05 | No composition difference between fractions | 1 | Supported | none | Medium |
| C-06 | 127 µm widths 20.3/17.8 K | 1 | Contradicted | Minor | High |
| C-07 | 19 µm jump-like transformation | 2 | Supported | none | High |
| C-08 | Powder width from superposed jumps | 2 | Supported | none | Medium |
| C-09 | 58 µm hysteresis 19 K | 1 | Contradicted | Cosmetic | Medium |
| C-10 | Particle XRD proves Fig. 5 crystallinity | 2 | Unsupported | Minor | High |
| C-11 | Large particles within powder range | 1 | Supported | none | Medium |
| C-12 | Ranges narrow with decreasing size | 2 | Supported | none | High |
| C-13 | Ranges vanish for small single crystals | 2 | Partially Supported | Major | Medium |
| C-14 | Hysteresis falls with size | 2 | Supported | none | High |
| C-15 | 17 K lower limit above 100 µm | 2 | Partially Supported | Major | Medium |
| C-16 | Scatter around powder values | 1 | Partially Supported | Minor | Medium |
| C-17 | Tt spread from composition | 1 | Supported | none | Low |
| D-01 | Thermal cycles reproducible | 1 | Supported | none | High |
| D-02 | Critical field varies | 2 | Supported | none | High |
| D-03 | Confirmed on other particles | 1 | Partially Supported | Minor | High |
| D-04 | Nucleation is stochastic | 2 | Partially Supported | Minor | Medium |
| D-05 | Thermal and field paths alike in large particle | 2 | Partially Supported | Minor | Medium |
| D-06 | Surface nucleation in every case | 2 | Partially Supported | Minor | Medium |
| D-07 | Jump immediately on nucleation | 2 | Partially Supported | Minor | High |
| E-01 | Eqs. 3-4 | 2 | Partially Supported | Minor | Medium |
| E-02 | Zero-field extrapolation | 1 | Cannot Evaluate | Minor | High |
| E-03 | Eirr up to twice | 2 | Partially Supported | Minor | Medium |
| E-04 | Eirr linear in 1/d | 2 | Partially Supported | Minor | High |
| E-05 | Attributed to surface pinning | 2 | Unsupported | Minor | High |
| E-06 | Elastic energy rises with size | 1 | Supported | none | High |
| F-01 | Decoupled from processing | 2 | Partially Supported | Minor | High |
| F-02 | Size and crystallinity disentangled | 2 | Partially Supported | Major | High |
| F-03 | Grain transition primarily governs | 2 | Partially Supported | Major | Medium |
| F-04 | Grain boundaries as barriers | 2 | Partially Supported | Major | Medium |
| F-05 | Single grains lack nucleation sites | 2 | Partially Supported | Major | Medium |
| F-06 | Boundaries as nucleation sites | 2 | Unsupported | Major | Medium |
| F-07 | Δst, Tt, magnetization unaffected | 1 | Partially Supported | Minor | High |
| F-08 | Trends in powder and particles | 2 | Supported | none | High |
| F-09 | Sensing outlook | 1 | Supported | none | Medium |
| G-01 | Ueland 1/D result | 1 | Cannot Evaluate | Minor | Low |
| G-02 | Zhang size dependence | 1 | Supported | none | Medium |
| G-03 | Lago undercooling | 1 | Supported | none | Medium |
| G-04 | Zhang thin films | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., Phys. Rev. Materials 5, 023401 (2021) | abstract | confirmed |
| C-002 | Lago et al., Phys. Rev. Materials 8, 014411 (2024) | abstract | confirmed |
| C-003 | Ueland and Schuh, Acta Mater. 61, 5618 (2013) | abstract | confirmed |
| C-004 | Zhang et al., Acta Mater. 180, 116 (2019) | abstract | confirmed |
| C-005 | Chen and Schuh, Acta Mater. 59, 537 (2011) | abstract | confirmed |
| C-006 | Shamberger and Ohuchi, Phys. Rev. B 79, 144407 (2009) | abstract | unverified |

## Appendix C: Limits of this review

No full text of any cited work was read: publisher pages and the open repository copy of Ueland and Schuh were refused (by the site or the session's network settings). C-006 is unverified for the equations attributed to it, and the 1/D statement attributed to [C-003] stays unchecked. Raw data are not available. Values read from plots carry about ±0.3 K (Fig. 8) and larger errors for Figs. 3c and 9. The ad hoc EBSD, XRD and magnetometry items are reviewer judgement. No human has checked this review.
