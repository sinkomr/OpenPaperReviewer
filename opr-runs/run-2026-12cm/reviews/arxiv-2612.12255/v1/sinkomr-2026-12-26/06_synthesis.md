# Review of "Molecular Gating in Clay-Water Interaction"

| | |
|---|---|
| Paper | arXiv:2612.12255v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary figures, tables and movies were not available.

## 1. Summary

The paper reports that bentonite slurried in CO2-nanobubble water (NB) or CO2-saturated water (SA) is far less viscous than in deionized water (DI), swells differently when watched by liquid-phase electron microscopy, keeps smaller layer spacings after ageing, and that a "molecular gating" by protons and carbon species explains this. The measured viscosity difference at low shear and the extra carbon in NB-treated clay are well shown. The mechanism is not: no experiment probes it, no calculation contains a CO2 molecule, the modelled proton coverage is far above what CO2 water would be expected to give, and the calcite in the clay offers an untested ordinary route (calcium exchange) to the same observations. The viscosity, spacing and in situ effects also occur without nanobubbles (viscosity and spacing more strongly); only the small carbon excess is specific to the nanobubble water.

**In plain language.** Adding carbon dioxide to the water makes this clay paste much runnier, and the microscope images suggest the clay layers come apart less. The paper's explanation of why has not been tested. A simpler explanation, that the acidic water frees calcium from a mineral impurity and the calcium holds the clay layers together, was not checked. The effect does not need the tiny gas bubbles.

## 2. What the paper establishes

- At low shear rate the CO2-water slurries are more than ten times less viscous than the DI slurry, and all three thin under shear (B-01, B-03). The drip experiments give the same ordering independently of the rheometer (B-02).
- The plotted DI particle opens at one interlayer while its neighbours stay put (C-04). Imaging wetting with clay and liquid on separate grids is a useful design, and the paper says that radiolysis is not excluded.
- Aged clay has mean cryo-EM spacings of 2.03 (DI), 1.65 (NB) and 1.49 nm (SA), against 1.03 nm dry (C-01, D-01). The spread bars are wide and undefined.
- NB-treated clay holds about 0.1 wt% more carbon than pristine, DI or SA samples, in all four batches of each (E-02).
- In the model cells, the H+/HCO3− pair gives wider spacing than water at low solvent content and narrower at high content (F-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The molecular gating mechanism is not tested and an ordinary alternative is open (G-02, F-02, F-03, F-04, F-05)

*Calculations.* No model contains CO2 (Fig. 5a–c); the only neutral species is carbonic acid, so "aqueous CO2 favor water-intercalation" was not computed. The bicarbonate result is for an H+/HCO3− pair, holds only at 9 and 17 solvent molecules and reverses above 19, and is a spacing at fixed water count, not an uptake energy. The cells carry one H+ per 8 to 24 waters, about 2–7 mol/L (calculation), against about 10^-4 mol/L in water saturated with CO2 at 1 atm and an estimated 1 % of clay exchange sites (estimate; assumes exchange capacity 0.8 meq/g and selectivity near 1; textbook constants from recollection). The potential difference of about 0.6 V is the same at loadings where the spacing difference has opposite signs; the paper attributes the low-loading sign to sodium solvation by bicarbonate, which is not analysed.

*Experiments.* No measurement follows protons or carbon species into the interlayer or in time.

*Alternative (speculation).* The paper's XRD finds calcite. CO2 water dissolves it, and Ca2+ can replace Na+. Ca-montmorillonite keeps stacks with 2 nm spacing where Na-montmorillonite disperses [C-002]. An equilibrium estimate gives about 6 mmol/L Ca2+ and, if most of the clay's 0.21 wt% carbon were calcite, a sizeable share of exchange sites (at most roughly 45 %, the calcite supply ceiling). The calcite fraction is the sensitive input; with little calcite the route weakens, while pH would still differ between waters. In a bentonite drilling fluid, CO2 acidification lowered surface charge but raised viscosity [C-007], so the direction of each effect on viscosity depends on conditions and needs to be measured. The paper reports no pH, conductivity or cations.

*What would resolve it:* repeat with calcite-free, Na-saturated montmorillonite; measure pH, dissolved carbon and exchangeable cations; add HCl and CaCl2/NaHCO3 controls. Survival of the difference would falsify the exchange explanation.

### 3.2 Major

#### I-2: Effects attributed to nanobubbles are not shown to involve them (G-01, A-02, E-06, G-03, G-04)

SA water, without bubbles, gives lower viscosity, smaller mean spacing and the same in situ pattern as NB. The persistence of the bubbles rests on unsupplied figures, and bulk nanobubbles are disputed [C-005, C-006]. For the extra carbon, a mass balance (calculation) needs about 0.63 g of CO2 per litre to end up in the clay; as gas in 14 nm bubbles that is about 4 × 10^14 bubbles per mL even at a liquid-like density, against about 10^9 per mL reported for a different bubble preparation [C-004]. The source of the carbon (organics from the generator, dissolved CO2 retained as solid, or other) is untested: there is no water or generator blank, and SA preparation and both waters' CO2 content are not reported. *Resolve with:* NB and SA matched in dissolved carbon and pH, a no-gas generator blank, TOC, and 13CO2 labelling.

#### I-3: The viscosity gap is not tenfold across the measured range (B-05)

Near 4000 1/s, DI exceeds NB by only about 2–8 times. The figure's perspective, with DI drawn at the back, makes the gap look larger. The abstract's "over an order of magnitude" holds at low shear.

![Fig. 1d of the paper: viscosity against shear rate](figures/fig1d_viscosity.png)

*What to look at: the right-hand ends of the curves, read against each series' own depth in the cube, not by height on the page. From Fig. 1d of Cheng et al., arXiv:2612.12255v1; cropped and enlarged.*

#### I-4: The in situ contrast rests on unmatched single examples (C-06, C-02)

One particle per water is plotted, differing in thickness and shape and watched for different times. The DI interlayer that opens is already 2.75 nm at the first frame, against 1.03 nm dry, so onset was not captured. Replicates are in movies that were not supplied. *Resolve with:* counts over all particles, with thickness, dose and pre-contact spacing.

#### I-5: The aged-structure correlation is weaker than the abstract states (D-04, D-02)

Only cryo-EM measures spacing. Delamination is inferred from diffuse contrast that the SA image also shows. EELS and IRMS measure carbon, and SA clay, with the smallest spacing and lowest viscosity, gains none. *Resolve with:* SAXS or wet XRD on the three slurries and layers-per-stack counts.

## 4. Minor and cosmetic points

- A-01: the printed MMT formula is not charge neutral (net about +0.75); Na should be near 0.75.
- E-03: the 1.1 % CO2 ratio counts carbon present before treatment (excess about 0.36 %); the printed means give a 49 % increase, not 53.4 %.
- E-04: the unmentioned 287 eV peak is assigned to C–H by the paper's own reference [C-001]; carbonate would show a line at 290.3 eV [C-003].
- E-01: calcite, not only organic matter, can supply the pristine carbon.
- E-05: "no detectable carbon" in DI clay, which holds 0.20 wt% C, needs the unsupplied fig. S12 and quantification.
- B-04, B-06: the SA ageing series is not monotonic; SA is several times, not slightly, less viscous than NB at low shear.
- B-08: simulations with fitted rheology cannot show what causes it.
- C-05: NB interlayer changes differ about five-fold; SA changes are near the error bars.
- D-03: round "nanobubble" features are not distinguished from beam-made bubbles, and are larger than the stated 8–20 nm.
- A-03, B-07, C-03: not evaluable without the supplement.
- G-05: spacings are imaged directly; the link to chemistry is inferred.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. 32 [C-001] supports 291 eV as C=O only in an organic carbonate solvent, and assigns 287 eV to C–H: support in part. Ref. 16 [C-002] supports its use (abstract) and also supplies the main alternative explanation. Refs. 24 [C-009] and 27 [C-010] could not be judged. Records of the other references checked matched; refs. 1 and 8 carry an erratum and a correction that bear on no claim here. Many references were not checked (no identifier).

## 7. Methods

Sound: rheometry cross-checked by drip imaging, with drip data used only comparatively; four batches per sample in IRMS; a wetting-on-demand liquid cell; a fixed-solvent-count comparison in DFT. Gaps: water chemistry unmeasured (the largest), no blanks, no particle statistics, high EELS dose without reference spectra, no CO2 molecule in the models, supplement and data not available.

## 8. What would settle the open questions

1. **(smallest set for the Critical issue)** pH, conductivity, dissolved carbon and cations of each water and slurry; exchangeable cations of the aged clays.
2. **(smallest set)** Repeat rheology and cryo-EM or SAXS with calcite-free Na-montmorillonite, with HCl and salt controls.
3. NB against SA matched in dissolved carbon and pH; no-gas generator blank; nanobubble number concentration.
4. Calculations with molecular CO2 and separate proton and bicarbonate, as free energy against water content.
5. Particle statistics and pre-contact spacings for the liquid-phase EM.
6. 13CO2 labelling to trace the retained carbon.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: viscosity changes over an order of magnitude | established |
| C-06: localized opening in DI, distributed in CO2 waters | established in part |
| D-04: cryo-EM, EELS, IRMS link early dynamics to aged structure | established in part |
| F-02: bicarbonate favours intercalation (calculation) | established in part |
| F-03: aqueous CO2 favours intercalation (calculation) | established in part |
| F-04: protons screen repulsion (calculation) | established in part |
| G-01: CO2 nanobubbles direct swelling pathways | established in part |
| G-02: molecular gating | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | MMT composition | 1 | Contradicted | Minor | High |
| A-02 | Persistent nanobubble population | 2 | Cannot Evaluate | Major | Medium |
| A-03 | Bubble size | 2 | Cannot Evaluate | Minor | Medium |
| B-01 | Viscosity changes by more than tenfold | 2 | Supported | none | Medium |
| B-02 | Neck-thinning rates | 1 | Supported | none | Medium |
| B-03 | Shear thinning | 1 | Supported | none | High |
| B-04 | Viscosity rises with ageing | 1 | Partially Supported | Minor | Medium |
| B-05 | More than tenfold across the whole range | 2 | Contradicted | Major | High |
| B-06 | SA slightly less viscous than NB | 1 | Partially Supported | Minor | Medium |
| B-07 | Simulations reproduce three regimes | 2 | Cannot Evaluate | Minor | Medium |
| B-08 | Simulations corroborate a microscopic cause | 2 | Unsupported | Minor | High |
| C-01 | Pristine structure | 1 | Supported | none | High |
| C-02 | Geometry defines the onset of hydration | 2 | Partially Supported | Major | High |
| C-03 | Only adjacent particles swell | 2 | Cannot Evaluate | Minor | Medium |
| C-04 | One central interlayer opens in the DI particle | 2 | Supported | none | High |
| C-05 | NB interlayers expand at comparable rates | 2 | Partially Supported | Minor | High |
| C-06 | Localized in DI, distributed in CO2 waters | 2 | Partially Supported | Major | Medium |
| D-01 | Mean spacings | 1 | Supported | none | Medium |
| D-02 | Delaminated sheets in DI | 2 | Partially Supported | Major | Medium |
| D-03 | Nanobubbles next to clay | 2 | Unsupported | Minor | Medium |
| D-04 | Cryo-EM, EELS and IRMS link early dynamics to aged structure | 2 | Partially Supported | Major | High |
| E-01 | Pristine carbon is organic matter | 1 | Unsupported | Minor | High |
| E-02 | NB clay holds about 0.1 wt% more carbon | 2 | Supported | none | High |
| E-03 | CO2 mass ratio and percentage increase | 1 | Partially Supported | Minor | High |
| E-04 | 291 eV feature is carbon–oxygen bonding | 2 | Partially Supported | Minor | Medium |
| E-05 | DI clay has no detectable carbon | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | Carbon comes from nanobubble–clay interaction | 2 | Unsupported | Major | Medium |
| F-01 | Model B wider than A at low loading | 1 | Supported | none | High |
| F-02 | Bicarbonate favours water intercalation | 2 | Partially Supported | Major | Medium |
| F-03 | Aqueous CO2 favours water intercalation | 2 | Partially Supported | Major | High |
| F-04 | Adsorbed protons screen repulsion | 2 | Partially Supported | Major | Medium |
| F-05 | ΔΔV shows protons suppress further expansion | 2 | Partially Supported | Major | Medium |
| G-01 | Nanobubbles direct swelling pathways | 2 | Partially Supported | Major | High |
| G-02 | Molecular gating | 3 | Unsupported | Critical | Medium |
| G-03 | Nanobubble reservoir sustains intercalating species | 2 | Unsupported | Major | Medium |
| G-04 | Dissolved gas dominant, reservoirs profound | 2 | Partially Supported | Major | Medium |
| G-05 | Direct evidence of chemistry affecting swelling | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xie, Y. et al., Spatially resolved structural order in low-temperature liquid electrolyte, Science Advances 9, eadc9721 (2023) | full_text | confirmed |
| C-002 | Segad, M. et al., Microstructural and swelling properties of Ca and Na montmorillonite: (in situ) observations with cryo-TEM and SAXS, J. Phys. Chem. C 116, 7596 (2012) | abstract | corrected |
| C-003 | Macías-Sánchez, E. et al., Transformation of ACC into aragonite and the origin of the nanogranular structure of nacre, Scientific Reports (2017) | full_text | confirmed |
| C-004 | Nirmalkar, N., Pacek, A. W., Barigou, M., On the existence and stability of bulk nanobubbles, Langmuir (2018) | abstract | confirmed |
| C-005 | Iqbal, R. et al., Decompression of gas-saturated solutions does not reveal bulk nanobubbles, Cell Reports Physical Science (2025) | abstract | confirmed |
| C-006 | Eklund, F., Alheshibri, M., Swenson, J., Differentiating bulk nanobubbles from nanodroplets and nanoparticles, Current Opinion in Colloid & Interface Science (2021) | abstract | confirmed |
| C-007 | Deng, X.-F. et al., Dual effects and dominant mechanism of CO2 contamination in water-based drilling fluids, Petroleum Science (2026) | abstract | corrected |
| C-008 | Ilett, M. et al., Analysis of complex, beam-sensitive materials by transmission electron microscopy and associated techniques, Phil. Trans. R. Soc. A (2020) | abstract | confirmed |
| C-009 | Cerrón-Calle, G. A. et al., Elucidating CO2 nanobubble interfacial reactivity and impacts on water chemistry, J. Colloid Interface Sci. 607, 720 (2022) | metadata | unverified |
| C-010 | Zheng, H., Imaging, understanding, and control of nanoscale materials transformations, MRS Bulletin 46, 443 (2021) | abstract | confirmed |

## Appendix C: Limits of this review

- Figs. S1–S13, tables S1–S2 and movies S1–S20 were not available.
- Viscosity values were read by eye from a 3D plot and corrected for projection; ratios carry about a factor of 1.5.
- Several outside sources were read as abstracts only [C-002, C-004 to C-008, C-010]; ref. 24 [C-009] was not read. Publisher sites refused or could not be reached.
- CO2 and calcite equilibrium constants and the hydration ratio of CO2 are from recollection, not checked against an opened source. The exchange capacity used is an assumption. The estimates that use them are order-of-magnitude only.
- Phase 7 corrected two source statements: C-007 reports higher, not lower, viscosity after CO2 acidification in a drilling fluid, and C-002 says nothing about viscosity.
- No new data or calculations from the authors were available.
