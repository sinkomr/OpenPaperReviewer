# Review of "Hydride Cycle Synthesis and SHS Hydrogenation of Ti-Zr-Hf-Sc Alloys: Effect of Sc Addition on Phase Formation"

| | |
|---|---|
| Paper | arXiv:2612.29584, v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports making two Ti-Zr-Hf-Sc compacts (20 and 5 at.% Sc) from metal hydrides by vacuum dehydrogenation-sintering at 1000 °C, then hydrogenating them in a self-propagating (SHS) reaction. The processing route, hydrogen uptake and measured densities are supported: the compacts are predominantly hexagonal (HCP) and absorb about 2 wt.% hydrogen. Two headline claims do not stand. That Sc shifts the α+ω/α boundary rests on one sample compared with an earlier study's result, with no Sc-free control, while the paper's own composition data show the probed matrix of that sample holding almost no Sc. Reversibility on hydrogen cycling is stated with no data. The most important reason for caution is that Sc is not shown to be dissolved in the alloy: it is clustered in the 5 at.% sample, and unassigned diffraction peaks match scandium oxide.

**In plain language.** The authors pressed and heated metal powders to make two new alloys and then loaded them with hydrogen, which worked. They say adding a little scandium changes which crystal form appears, but the scandium appears mostly not to have mixed into the metal. They also say the hydrogen loading can be reversed, but show no measurement of that.

## 2. What the paper establishes

- Compacts made from hydride powders without melting (A-02, A-03), predominantly HCP (narrower form of B-01).
- Compacts hydrogenate directly in SHS mode, to stoichiometries consistent with 2.10 and 1.95 wt.% H (E-01, E-02). Thermograms and DTA curves are shown.
- Density data recompute from the stated cell volumes; the maximum relative density is 97.1% (C-01, C-03).
- The paper shows its segregation openly, with maps and spot analyses, and calls them qualitative (B-03, B-04). It reports the µ-CT versus Archimedes discrepancy itself and finds no significant hardness difference (C-08).
- Pore size and count differ clearly between the two scanned pieces (C-05).
- No earlier Hydride Cycle synthesis of these compositions was found by search (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: The Sc effect on ω formation is not demonstrated (D-02, D-01)

The abstract says replacing 5 at.% Hf by Sc gave α "without detectable ω", and the conclusions that this shifts the α+ω/α boundary. (i) Fig. 5 marks the Sc-free Ti0.33Zr0.33Hf0.34 point of an earlier study (point 15) as α+ω, which is the authors' best support. No such sample was made here, and the point lies on the boundary line. (ii) In Fig. 2 the dark matrix spots of the 5 at.% Sc alloy read about 0 at.% Sc (mean about Ti 36, Zr 32, Hf 31) and Sc appears as isolated clusters, so the phase being discussed is close to the Sc-free alloy. The paper calls the spot values qualitative; the maps show the same. (iii) Fig. 1b has broad overlapping peaks; no fit including ω and no detection limit are given. (iv) The abstract of the earlier study says that observing ω in these alloys may signal interstitial oxygen [C-001]. Scandium taking up oxygen as Sc2O3 (see I-3) would suppress ω without any change in the alloy's intrinsic boundary. This last point is a hypothesis; an oxygen-matched Sc-free twin would test it. The phase content of point 15 could not be checked in that study, because only its abstract was reached.

What would resolve it: Ti0.33Zr0.33Hf0.34 and the 5 at.% Sc alloy made together, oxygen measured, both refined with ω included.

#### I-2: Reversibility is asserted without data (E-08)

The abstract and conclusions say hydrogenation-dehydrogenation cycling restored the single-phase α structure. No diffraction pattern of a dehydrogenated sample, cycle number, dehydrogenation condition or capacity after cycling appears anywhere. What would resolve it: those data.

### 3.2 Major

#### I-3: Not single-phase, and Sc not uniformly alloyed (B-01, B-02, F-01)

Figs. 1 and 6 contain sharp lines at about 21.9, 31.4, 43.0, 47.0, 52.5 and 62.5°. Cubic Sc2O3 with a = 9.846 Å [C-002] gives (211) 22.1, (222) 31.45, (332) 43.1, (431) 47.0, (440) 52.5 and (622) 62.5° for Cu Kα1 (computed for this review; positions read from the embedded images, about ±0.3°). Fig. 1b also has lines near 33.6, 56.3 and 67.2°, which fit an FCC cell with a ≈ 0.462 nm, possibly retained hydride (hypothesis). Sc and Ti have a two-phase hcp + hcp region in their binary system [C-003], so segregation is not surprising. "Predominantly HCP", the paper's own wording in the body, stands; "single-phase solid solutions" does not. The general statement that the route applies to these medium-entropy alloys holds only for making hydrogenatable compacts. What would resolve it: full Rietveld refinement with fractions, oxygen analysis, EPMA/WDS maps.

#### I-4: Hydride phase assignment in Fig. 6 conflicts with Table 3 (E-03)

With the paper's own Table 3 cells, several peaks marked FCC fit a body-centred tetragonal line and miss the FCC one by 1-2.5°: about 37.9, 54.6 and 65° in Fig. 6a, and 37.3, 40.5 and 64.6° in 6b. The markers labelled BCT at 52.5 and 62.5° sit on the lines that match Sc2O3, and those near 36° fit neither cell. An FCC phase is still indicated: clearly by the 33.7° peak in 6a, less securely in 6b (a shoulder near 34°, weak bumps near 39 and 67°, and a 56.3° peak that fits both cells). Both structures are thus established for the 20 at.% Sc hydride and less firmly for the 5 at.% one. What would resolve it: fitted patterns with tick marks for each phase.

## 4. Minor and cosmetic points

- Lower energy use than melting is not quantified (A-04).
- HfH2.13 lattice parameters are for a face-centred tetragonal cell though labelled BCT (A-05).
- No data for minimum hydrogen pressures, processing-condition series, annealing, or the 2 MPa saturation (A-06, B-06, B-07, E-06).
- µ-CT porosity (14.4% for 5 at.% Sc) is about twice the Archimedes value; segmentation and sample history are not given (C-04).
- The Sc-radius explanation of the lattice expansion is consistent in sign but comparable to scatter (C-06).
- Comparing c/a of HCP and BCT cells does not measure distortion (E-04); the cause of BCT/FCC lattice differences is not shown (E-05).
- The lower DTA event of the alloy hydrides lies below every binary hydride (E-07).
- The arXiv listing abstract says both alloys reach about 97% density; the 5 at.% Sc alloy reaches 94.0% (C-02, cosmetic).
- The ordering/entropy interpretation is a conjecture (D-03).
- Advantages of the Hydride Cycle could not be checked in the cited works (F-02).
- About 50 at.% Zr in every 20 at.% Sc spot against 30 nominal; no bulk composition is reported.
- Eqs. (1), (2), (4), (5) are unbalanced; uncertainty notation is inconsistent (for example 2.1(4) wt.%); the 5 at.% Sc lattice range quoted in Sect. 3.3 omits the 250 kN point.

## 6. References

All references with identifiers match their records (DOI lookup). The one that matters most, Swainson et al. (2010), was read as abstract only; its accepted manuscript is on a host this session could not reach. It supports the introduction's statement about ω; its oxygen caveat is not mentioned by the paper. Refs. 15, 18, 23 and 25 were reached only as records (unverified). Not cited: the Sc-Ti hcp miscibility gap, as reported by Rogal et al. [C-003].

## 7. Methods

- XRD: strong HCP positions agree with Table 2; no fits, residuals or phase fractions, and several lines unassigned.
- SEM/EDS: shown openly and treated qualitatively; no bulk or oxygen analysis.
- Controls: none for the Sc effect.
- Density: arithmetic sound; µ-CT processing undescribed.
- Hydrogen: uptake shown; cycling and pressure series absent.
- Uncertainties are undefined and replicate numbers mostly not given; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) paired Sc-free and 5 at.% Sc synthesis with oxygen analysis and Rietveld fits including ω; (2) cycle data (XRD, H content, conditions). Then: (3) refinement with Sc2O3 and FCC phases for all patterns; (4) bulk composition (ICP, inert-gas fusion) and EPMA maps; (5) fitted hydride patterns with phase fractions; (6) the processing, annealing and pressure series.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: first Hydride Cycle synthesis | established |
| B-01: single-phase α | established in part |
| C-01: relative density about 97% | established |
| D-01: no detectable ω with 5 at.% Sc | established in part |
| D-02: Sc shifts the α+ω/α boundary | not established |
| E-01: direct SHS hydrogenation | established |
| E-02: 2.10 and 1.95 wt.% H | established |
| E-03: FCC and BCT hydrides | established in part |
| E-08: reversible on cycling | not established |
| F-01: applicability of the Hydride Cycle | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | first synthesis by the Hydride Cycle | 1 | Supported | none | Medium |
| A-02 | sintering temperature above all dissociation temperatures | 1 | Supported | none | High |
| A-03 | solid-state formation without melting | 1 | Supported | none | High |
| A-04 | lower energy requirements | 1 | Unsupported | Minor | Medium |
| A-05 | precursor hydride structures | 1 | Partially Supported | Minor | High |
| A-06 | minimum hydrogen pressures | 1 | Unsupported | Minor | High |
| B-01 | both alloys single-phase α | 2 | Partially Supported | Major | High |
| B-02 | weak peaks cannot be assigned | 1 | Partially Supported | Major | Medium |
| B-03 | compositional inhomogeneities | 1 | Supported | none | High |
| B-04 | Sc non-uniform in the 5 at.% Sc alloy | 1 | Supported | none | High |
| B-05 | configurational entropies | 1 | Supported | none | High |
| B-06 | thermal conditions control phase formation | 2 | Unsupported | Minor | High |
| B-07 | stability on annealing | 2 | Unsupported | Minor | High |
| C-01 | relative density reaching about 97% | 1 | Supported | none | Medium |
| C-02 | listing abstract applies 97% to both alloys | 1 | Contradicted | Cosmetic | High |
| C-03 | density gain with pressing force | 1 | Supported | none | High |
| C-04 | µ-CT pore fractions | 1 | Partially Supported | Minor | Medium |
| C-05 | smaller, more spherical pores | 1 | Supported | none | Medium |
| C-06 | lattice expansion and Sc radius | 1 | Partially Supported | Minor | Medium |
| C-07 | small lattice changes with pressing force | 1 | Supported | none | High |
| C-08 | comparable hardness | 1 | Supported | none | High |
| D-01 | no detectable ω with 5 at.% Sc | 2 | Partially Supported | Major | Medium |
| D-02 | Sc shifts the phase boundary | 2 | Unsupported | Critical | Medium |
| D-03 | ordering and configurational entropy | 2 | Unsupported | Minor | Medium |
| E-01 | direct SHS hydrogenation of compacts | 1 | Supported | none | High |
| E-02 | hydrogen contents | 1 | Supported | none | Medium |
| E-03 | FCC and BCT hydrides | 1 | Partially Supported | Major | Medium |
| E-04 | c/a falls on hydrogenation | 1 | Partially Supported | Minor | High |
| E-05 | Sc affects BCT more than FCC | 2 | Partially Supported | Minor | Medium |
| E-06 | 2 MPa sufficient | 1 | Unsupported | Minor | High |
| E-07 | decomposition temperatures comparable | 1 | Partially Supported | Minor | High |
| E-08 | reversibility on cycling | 2 | Unsupported | Critical | High |
| F-01 | applicability of the Hydride Cycle | 1 | Partially Supported | Major | High |
| F-02 | advantages of the Hydride Cycle | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Swainson et al. 2010, doi:10.1139/P10-025 | abstract | confirmed |
| C-002 | Kränkel et al. 2021, doi:10.1107/S2052520621005321 | full_text | confirmed |
| C-003 | Rogal et al. 2017, doi:10.1038/s41598-017-02385-w | full_text | confirmed |
| C-004 | Aleksanyan et al. 2010, doi:10.3103/S1061386210010061 | metadata | unverified |
| C-005 | Dolukhanyan et al. 2008, doi:10.1007/978-1-4020-8898-8_92 | metadata | unverified |
| C-006 | Uporov et al. 2020, doi:10.1016/j.intermet.2020.106802 | metadata | unverified |
| C-007 | Huang et al. 2019, doi:10.1007/s00339-019-2484-1 | metadata | unverified |

## Appendix C: Limits of this review

- Swainson et al. read as abstract only; point-15 phase content unchecked. Refs. 15, 18, 23, 25 not read.
- C-002 and C-003 were read through a page-fetching tool; for C-002 only the first part of the page was returned verbatim.
- Peak positions were read from embedded raster images (about ±0.3°); no raw XRD data were available. Phase identifications (Sc2O3, FCC) rest on positions only, not refinement.
- No supplementary material exists; data are on request and were not requested.
- Checklist items P-12, P-14, P-15 are unverified judgement rather than a cited standard.
