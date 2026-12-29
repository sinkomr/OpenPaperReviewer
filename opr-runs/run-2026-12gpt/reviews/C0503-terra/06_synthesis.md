# Review of “Facet-selective ballistic supercurrent in a weak topological insulator”

| | |
|---|---|
| Paper | arXiv:2607.00683v1 |
| Notices on the paper | none found on [arXiv landing page](https://arxiv.org/abs/2607.00683v1) |
| Review | standard; 2026-12-29 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | gpt-6.1-terra (gpt-6.1-terra); effort: medium |
| Tool | Codex CLI 0.180.0 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review; verification was performed in a separate session, but no human has checked it. It assesses the paper’s claims and evidence, not its authors.

## 1. Summary

The main-text figures show proximity supercurrent in three junctions, repeated SQUID-like modulation, distinct field-orientation patterns and local step-edge spectral contrast. Those observations are consistent with facet-selective ballistic transport in a weak topological insulator, but they do not uniquely establish the topology, the 3D facet location, or ballisticity. The essential gap is that distinct current paths and device geometry can produce related interference patterns without proving their topological origin. Several quantitative checks depend on supplementary material absent from the supplied manuscript and the arXiv source archive.

**In plain language.** The junctions carry current without measurable resistance and their response to magnetic fields changes with direction. This suggests that current takes preferred paths through the material. The measurements do not yet show uniquely that those paths are topological surface states or that the current is ballistic. More direct measurements and the missing analysis details would distinguish the possibilities.

## 2. What the paper establishes

The plotted resistivity has a peak (A-01), field-sweep residuals show oscillations (A-03), and the conductance map shows a step-associated enhancement (A-06). Three junctions show finite switching currents (B-01); repeated magnetic-field modulations are visible in two Al devices (C-01), and distinct orientation patterns appear in the NbN device (C-06). Pointed lobes are visible (D-01); the paper explicitly recognizes that interferometry alone cannot separate hinge from surface states (D-03). Imaging and fabrication parameters, device identities and field orientations are stated, and finite-window reconstruction broadening is acknowledged.

## 3. Main problems

### 3.1 Critical

None. No headline observation is shown to fail in every narrower form.

### 3.2 Major

#### I-1: Sample topology, facet assignment and trivial channels remain underdetermined (A-07, B-04, C-04, C-07, C-08, D-05)

The STM gap and step enhancement are compatible with the WTI picture, and previous side-surface ARPES establishes that ZrTe5 can host the expected WTI states [C-003]. However, topology can depend on strain and sample; the paper does not establish matching between spectroscopy and junctions. Edge-localized trivial conduction and geometric anisotropy can produce nonuniform current and orientation-dependent patterns. Neither repeated patterns nor a clean channel alone identifies a bulk invariant. The paper’s conclusion that topology can be directly read out is stronger than these data. Match specimens and measure a topology-sensitive quantity while controlling edge doping and geometry.

#### I-2: Field-period and spatial inversion need calibration and uniqueness tests (C-02, C-04)

The Fig. 4 traces support a spatially nonuniform current interpretation and the published reconstruction shows two peaks, but the inverse problem depends on phase assumptions, CPR and field window. Hui et al. [C-002] caution that precise distribution and topology cannot generally be extracted uniquely from interference spectra. The paper itself acknowledges the width limitation. Its stated flux-quantum period depends on inaccessible Note 5 and Table S1, including effective area and flux focusing. Approximate 300-dpi readings give periods ~0.7±0.1 mT and ~1.0±0.1 mT, corresponding to Φ0/ΔB ~3.0±0.4 and ~2.1±0.2 µm² if one assumes one flux quantum per period. These are plausible effective areas, not independent checks of the assumption. Publish calibration and inversion, and independently map current.

![Figure 4 interference maps and reconstructions](figures/fig4-panels.png)

*Two oscillatory maps and parts of their fitted reconstructions. From Rout et al., arXiv:2607.00683v1, Fig. 4, CC BY 4.0; cropped from a 300-dpi page rendering.*

#### I-3: Temperature and lobe shape are compatible with, but do not uniquely establish, ballistic channels (B-02, D-02)

The selected high-temperature fits and pointed lobes are consistent with the proposed long-junction and sawtooth models. The comparison is qualitative, fit residuals and competing models are missing, and a direct CPR measurement is absent. Borzenets et al. [C-001] also used independently observed cavity interference to constrain ballistic length scales in graphene. Provide the data, measured junction lengths, independently estimated velocity and mean free path, competing fits and a phase-sensitive CPR measurement.

#### I-4: Higher-order superconductivity remains a prospective application (D-04)

The claim is that the material is a platform, not that higher-order superconductivity has already been observed. The platform is plausible, but its topological-channel basis remains incompletely established; a higher-order superconducting invariant and superconducting hinge modes remain future tests. Demonstrate the relevant induced gap and phase-sensitive hinge or topological signatures.

## 4. Minor and cosmetic points

The ~70 meV gap and ellipsoidal fit lack accessible uncertainties and reproducibility details (A-04, A-05). The main-text Hall transition and bulk mean free path calculations cannot be checked without the supplement (A-02, B-03). Device material and orientation are confounded (C-05). A broad first-achievement statement is not assessed through a systematic prior-art search (D-06). Note that these caveats do not negate the clearly displayed measurements.

## 6. References

Full texts were opened for [22], [23], [24], [38], [43] and [44]. They support related observations and theoretical interpretations in their own regimes, but none directly establishes the mechanism in the present junctions. The copies of [38] and [43] are preprints and [24] was checked against the published full text in PubMed Central. Bibliographic/notices triage for the remaining references is incomplete; see Phase 1. The six review sources have been checked in this verification session.

## 7. Methods

The paper specifies fabrication, cryogenic measurements, vector-field directions and STM settings, and it compares several physical signals. Main limitations are unavailable device dimensions and supplement, no direct CPR, missing raw data and reconstruction parameters, limited sample matching and fit uncertainty, and the difficulty of distinguishing phase topology from geometry. Detailed checklist results are in [05_methods.md](05_methods.md).

## 8. What would settle the open questions

1. Supply Table S1 and Notes 2–7, raw current maps, fitting and reconstruction code, and a calibrated field-to-flux model with uncertainty.
2. Independently measure current-phase relation and length/velocity scales, and compare quantitatively to diffusive and ballistic alternatives.
3. Map current spatially and match the junction material to side-facet and topology-sensitive spectroscopy; use controlled edge gating or chemistry and multiple devices in each material/orientation combination.
4. For higher-order superconductivity, directly test superconducting hinge and phase-sensitive signatures.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: strong evidence that ZrTe5 is in the WTI phase | established in part |
| B-01: a well-defined critical current Ic | established |
| B-02: All three junctions exhibit this exponential temperature dependence | established in part |
| B-04: The observed ballistic behavior strongly suggests that the supercurrent is predominantly carried by topological surface states rather than bulk channels | established in part |
| C-01: equally spaced critical current oscillations whose amplitude decays slowly with increasing magnetic field | established |
| C-02: integer flux quantum spacing of these oscillations | not established: necessary evidence unavailable |
| C-03: two pronounced peaks near the junction edges | established in the reconstructed profiles |
| C-04: supercurrent is localized near opposite a–b facets | established in part |
| C-06: distinct difference between the interference patterns for By and Bz | established |
| C-07: a direct consequence of the facet-selectivity of the WTI | established in part |
| D-01: sharp lobes observed in Fig. 5b,c | established |
| D-02: indicate that the supercurrent is carried by ballistic channels | established in part |
| D-04: a platform for facet-resolved superconducting devices and higher-order topological superconductivity | established in part |
| D-05: bulk topology can be read out directly from the spatial distribution | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | a pronounced peak at Tp ≈ 139 K | 2 | Supported | none | High |
| A-02 | a crossover from a hole-type insulating state to an electron-type metallic state | 2 | Cannot Evaluate | Minor | Low |
| A-03 | clear Shubnikov–de Haas (SdH) oscillations | 2 | Supported | none | High |
| A-04 | a three-dimensional ellipsoidal Fermi surface | 2 | Partially Supported | Minor | Medium |
| A-05 | an energy gap of ≈ 70 meV | 2 | Partially Supported | Minor | Medium |
| A-06 | a clear enhancement of the LDOS along the step edge | 2 | Supported | none | High |
| A-07 | strong evidence that ZrTe5 is in the WTI phase | 2 | Partially Supported | Major | Medium |
| B-01 | a well-defined critical current Ic | 2 | Supported | none | High |
| B-02 | All three junctions exhibit this exponential temperature dependence | 2 | Partially Supported | Major | Medium |
| B-03 | the estimated mean free path is too short to support ballistic transport over the junction length | 2 | Cannot Evaluate | Minor | Low |
| B-04 | The observed ballistic behavior strongly suggests that the supercurrent is predominantly carried by topological surface states rather than bulk channels | 2 | Partially Supported | Major | Medium |
| C-01 | equally spaced critical current oscillations whose amplitude decays slowly with increasing magnetic field | 2 | Supported | none | High |
| C-02 | integer flux quantum spacing of these oscillations | 2 | Cannot Evaluate | Major | Low |
| C-03 | two pronounced peaks near the junction edges | 2 | Supported | none | High |
| C-04 | supercurrent is localized near opposite a–b facets | 2 | Partially Supported | Major | Medium |
| C-05 | reproducibility across different superconductors and crystallographic orientations | 2 | Partially Supported | Minor | Medium |
| C-06 | distinct difference between the interference patterns for By and Bz | 2 | Supported | none | High |
| C-07 | a direct consequence of the facet-selectivity of the WTI | 2 | Partially Supported | Major | Medium |
| C-08 | our results are inconsistent with this picture | 2 | Unsupported | Major | Medium |
| D-01 | sharp lobes observed in Fig. 5b,c | 2 | Supported | none | High |
| D-02 | indicate that the supercurrent is carried by ballistic channels | 2 | Partially Supported | Major | Medium |
| D-03 | we cannot unambiguously distinguish between hinge modes and surface states | 2 | Supported | none | High |
| D-04 | a platform for facet-resolved superconducting devices and higher-order topological superconductivity | 2 | Partially Supported | Major | Medium |
| D-05 | bulk topology can be read out directly from the spatial distribution | 2 | Partially Supported | Major | Medium |
| D-06 | spatially separated surface supercurrents confined to selected facets have not yet been achieved | 2 | Cannot Evaluate | Minor | Low |
| D-07 | two Gaussian peaks | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [Borzenets et al., PRL 117, 237002 (2016)](https://arxiv.org/pdf/1604.07320), arXiv v3 | full_text | confirmed |
| C-002 | [Hui et al., PRB 90, 224517 (2014)](https://arxiv.org/pdf/1410.4205), arXiv v1 | full_text | confirmed |
| C-003 | [Zhang et al., Nat. Commun. 12, 406 (2021)](https://pmc.ncbi.nlm.nih.gov/articles/PMC7813838/) | full_text | confirmed |
| C-004 | [Golubov et al., RMP 76, 411 (2004)](https://ris.utwente.nl/ws/files/6702485/current-phase.pdf) | full_text | confirmed |
| C-005 | [Wu et al., PRX 6, 021017 (2016)](https://ex7.iphy.ac.cn/Publications/2016_Wu_PHYSICAL%20REVIEW%20X.pdf) | full_text | confirmed |
| C-006 | [Li et al., PRL 116, 176803 (2016)](https://harvest.aps.org/v2/journals/articles/10.1103/PhysRevLett.116.176803/fulltext) | full_text | confirmed |

## Appendix C: Limits of this review

Supplementary Notes 2–7, Supplementary Fig. S1 and S7, and Table S1 were not supplied or found in the arXiv source archive. Raw data, numerical fit inputs, inversion code, sample-specific bulk topology and direct CPR were unavailable. Published full texts of [38] and [43] were not opened; their cited preprints were read. Not all paper references and notices were checked. The figure inspection is not a forensic data-identity test. No human has checked this draft.
