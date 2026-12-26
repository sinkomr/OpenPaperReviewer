# Review of "Failure of Conventional Roughness Metrics in Assessing Field-Limiting Mesoscopic Topography in SRF Nb Films on Cu"

| | |
|---|---|
| Paper | arXiv:2609.21835v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images one Nb film on Cu by AFM, finds a corrugated surface with low average roughness, and models field enhancement, barrier suppression and impurity diffusion on it. The geometric point holds: average height roughness cannot see slope, and London theory gives a modest local field enhancement (up to about 1.2) that shallow impurities reduce; the field calculations reproduce independently. The stronger conclusions do not yet follow. The headline barrier suppression, η ≈ 0.65, is the extreme tail of a map made with an isolated-groove model on a periodic surface, using a theory that assumes λ much larger than ξ while clean Nb has λ < ξ. No RF or penetration-field measurement connects the topography to cavity performance.

**In plain language.** The inside surface of a superconducting accelerator cavity must be very smooth, and the usual "average roughness" number can miss steep little grooves. The paper shows such grooves on one coated sample and estimates, by calculation, how much they weaken the surface. The point that grooves can matter is reasonable. How much they matter, and whether they are what limits real cavities, has not been shown.

## 2. What the paper establishes

- Corrugations with about a 150 nm period are present on the imaged film, with Ra = 6.7 nm (A-01, A-02, A-03); some slopes reach about 34° (A-05).
- For a triangle wave, Ra, Rq, Rz, skew and kurtosis do not depend on slope while β and η do (B-01, B-03). This is correct and clearly shown.
- Within London theory, β depends on δ/λ and θ and reaches about 1.2 on the mapped surface (D-01, D-02).
- Finite-source diffusion enriches crests; the dosed β values and the minimum against diffusion length reproduce (E-01, F-01, F-02, F-04). An impurity-induced change of λ does change β without changing geometry (F-05).
- In the model, shallow impurities remove a third or more of the excess enhancement β − 1 (F-03). The gain in peak field is smaller, about 3–6 % at 3.5 at.% nm for 16–30 nm grooves.
- The isolated-groove code agrees with Kubo's formula where expected (C-02); my recomputation reproduces Figs. 3 and 4.

## 3. Main problems

### 3.1 Critical

None. Every headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The barrier model is used outside its stated range (C-01, C-03, D-03)

The model assumes extreme type II and, in its source, ξ ≪ δ ≪ λ [C-001]. The paper uses ξ = 40 nm and λ = 30 nm, and its own source gives κ = 0.70 for clean Nb [C-003]; δ is 15–30 nm. The η values for clean Nb are therefore extrapolations of unknown error, and the statement that they are conservative is not established. "Conservative" is also used in two opposite senses (London as a lower bound on severity, isolated groove as an upper bound). So the field-enhancement half of the abstract's claim holds within London theory, but the size of the barrier suppression does not (D-03). A GL or Eilenberger calculation at κ ≈ 0.7 would settle it.

#### I-2: η ≈ 0.65 and the comparison with bulk EP Nb rest on the worst case (B-05, C-05, C-08)

Fig. 5 uses the isolated-groove model, which the paper chooses openly as the conservative limit, although the surface is periodic. 0.65 is the end of its colour scale. From the pixel colours the median is about 0.89 and under 1 % of the area lies below 0.75. My recomputation at ξ = 40 nm (same image-vortex model, so subject to I-1):

| δ (nm), θ | periodic groove | isolated groove | sloped step (EP-like) |
|---|---|---|---|
| 16, 13° | 0.87 | 0.81 | 0.90 |
| 30, 22° | 0.79 | 0.71 | 0.84 |
| 30, 30° | 0.80 | 0.68 | 0.82 |
| 30, 45° | 0.83 | 0.66 | 0.81 |

With the film's own periodic geometry, typical grooves are comparable to EP steps (η ≈ 0.8 [C-002]), not "much" worse. EP steps are isolated defects; the film's grooves are not. Comparing both surfaces through one pipeline, by percentiles, would settle it.

#### I-3: Field limitation of cavities is not shown (B-04, C-06, G-02, G-03)

No cavity, coupon RF or penetration-field data are presented, and no Q is calculated, so the statement about "performance" is model inference. With Bsh ≈ 210 mT [C-002], even η = 0.65 gives about 137 mT, above the 120 mT the paper quotes as the best Nb/Cu result (2018, a quarter-wave resonator [C-004]). Low-Tc surface phases, among other causes, are not excluded [C-005]. The data support "a plausible contributor", not "a key factor limiting gradient and quality factor".

## 4. Minor and cosmetic points

- The text gives a corrugation amplitude of ≈30 nm, but Fig. 1(b) spans about 15 ± 3 nm peak to valley (reading). The slope-map median (≈10°) with a 150 nm period gives about 13 nm. Deeper grooves may exist; a δ histogram would settle it. The maps take δ from the topography, so they do not use this number (A-04).

![Line profile across the corrugations](figures/fig1b.png)

*What to look at: crests near +8 nm and troughs near −8 nm on a ±20 nm axis. From Fig. 1(b) of Lechner et al., arXiv:2609.21835v1; cropped and resampled.*

- "Even metrics that contain some slope information" goes too far: for the paper's own triangle wave, RMS slope with Ra = δ/4 fixes the surface. What is shown is that height-only statistics are insufficient (B-02).
- The corrugations cover the scan, but no area fraction of low-η regions is compared with EP Nb (C-09).
- The larger-internal-angle statement holds only at equal slope (A-06).
- The isolated groove is a bound, not the film's estimate (C-04).
- Vortex avalanche from close trough spacing is asserted only (C-07).
- The near-field microscopy work attributes nucleation to a low-Tc phase in HiPIMS films (C-10).
- The conclusion's "reduced doses at the base" holds only in part of parameter space (E-02).
- Supplement is missing (E-03).
- BCP/EP baking difference and the "primary mechanism" for baking are untested proposals (F-06, F-07).
- The 120 mT record needs its year and cavity type (G-01).
- Fig. 12's dose-independent initial branch did not reproduce; minima did (F-02).
- Conclusion calls the depth an "intergranular step height" although corrugations are not grain-boundary steps. The resistivity coefficient a lacks "per at.%". "A number other studies", "unit" for "unity".

## 6. References

[21] supports its use. [7] supports the EP benchmark. [23] is the right method but is applied outside its range. [18] supports the 120 mT figure as of 2018. [47] supports nucleation, not a topographic cause, and has a registered correction that was not read. [42] supports the impurity treatment for flat geometry. [38] and [39] were read as abstracts only; the 3–9 % and 13 at.% nm figures are unchecked. [36] and [40] were not opened.

## 7. Methods

AFM setup and tip are well described; statistics, levelling and depth distributions are missing. The London field and diffusion numerics reproduce well. The barrier calculation is arithmetically right but outside its validity range for clean Nb. No data, code, uncertainty or supplement is provided.

## 8. What would settle the open questions

1. A GL or microscopic barrier calculation for a representative groove at κ ≈ 0.7 (I-1).
2. Periodic-model η maps, with film and EP Nb compared by percentiles in one pipeline (I-2).
3. Penetration-field or RF measurements on films that differ in corrugation (I-3).
4. Distributions of δ and θ over several scans and films.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: corrugated morphology with mesoscopic features | established |
| B-04: BCP/EP roughness trends do not capture it | established in part |
| C-05: η ≈ 0.65 on the film | established in part |
| D-02: β up to about 1.2 (model) | established |
| D-03: low-Ra surfaces enhance field and suppress barrier significantly | established in part |
| F-03: impurities mitigate enhancement substantially | established (model; in β − 1) |
| G-02: corrugations a key limit on gradient and Q0 | established in part |
| G-03: results explain the Nb/Cu deviation | established in part |

For G-02 and G-03 "in part" means only that corrugation is a plausible contributor.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | roughness values | 1 | Supported | none | Medium |
| A-02 | corrugated morphology | 2 | Supported | none | Medium |
| A-03 | wavelength | 1 | Supported | none | High |
| A-04 | corrugation depth | 2 | Partially Supported | Minor | Medium |
| A-05 | slope angles | 1 | Supported | none | Medium |
| A-06 | internal angle | 2 | Partially Supported | Minor | High |
| B-01 | height metrics are slope-blind | 1 | Supported | none | High |
| B-02 | slope-containing metrics | 2 | Partially Supported | Minor | High |
| B-03 | equal Ra, different fields | 2 | Supported | none | High |
| B-04 | BCP/EP trends do not transfer | 2 | Partially Supported | Major | Medium |
| B-05 | film versus sloped step | 2 | Unsupported | Major | Medium |
| C-01 | model applied to clean Nb | 2 | Unsupported | Major | High |
| C-02 | agreement with Kubo | 1 | Supported | none | High |
| C-03 | conservative London estimate | 2 | Unsupported | Major | Medium |
| C-04 | isolated groove as metric | 2 | Partially Supported | Minor | High |
| C-05 | η ≈ 0.65 on the film | 2 | Partially Supported | Major | High |
| C-06 | primary degradation | 3 | Unsupported | Major | Medium |
| C-07 | closely spaced troughs | 2 | Unsupported | Minor | Medium |
| C-08 | worse than bulk EP | 2 | Unsupported | Major | Medium |
| C-09 | prevalence | 2 | Partially Supported | Minor | Medium |
| C-10 | link to microscopy | 2 | Unsupported | Minor | High |
| D-01 | geometry dependence | 1 | Supported | none | High |
| D-02 | β ≈ 1.2 on the film | 2 | Supported | none | Medium |
| D-03 | low-Ra surfaces can be severe | 2 | Partially Supported | Major | Medium |
| E-01 | top enriched, trough depleted | 1 | Supported | none | Medium |
| E-02 | reduced dose at troughs | 1 | Partially Supported | Minor | High |
| E-03 | other diffusion scenarios | 1 | Cannot Evaluate | Minor | High |
| F-01 | dosed β values | 2 | Supported | none | High |
| F-02 | minimum versus diffusion length | 2 | Supported | none | High |
| F-03 | substantial mitigation | 2 | Supported | none | Medium |
| F-04 | gradient illustration | 1 | Supported | none | High |
| F-05 | scale dependence of β | 2 | Supported | none | Medium |
| F-06 | BCP versus EP baking | 3 | Unsupported | Minor | Medium |
| F-07 | primary baking mechanism | 3 | Unsupported | Minor | Medium |
| G-01 | best Nb/Cu field | 1 | Partially Supported | Minor | Medium |
| G-02 | key limiting factor | 3 | Partially Supported | Major | High |
| G-03 | explains the Nb/Cu deviation | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kubo, arXiv:1412.4873 | full_text | confirmed |
| C-002 | Hryhorenko et al., arXiv:2509.25423 | full_text | confirmed |
| C-003 | McFadden et al., arXiv:2511.02913 | full_text | confirmed |
| C-004 | Venturini Delsolaro and Miyazaki, LINAC2018 | full_text | confirmed |
| C-005 | Wang et al., arXiv:2305.07746 | full_text | confirmed |
| C-006 | Pathirana and Gurevich 2023 | abstract | confirmed |
| C-007 | Lechner et al. 2024 | abstract | confirmed |
| C-008 | Herrero et al., arXiv:2609.06236 | full_text | confirmed |
| C-009 | Kubo, arXiv:2606.10420 | full_text | confirmed |
| C-010 | Ciovati and co-workers, PRSTAB 10, 062002 (2007) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary material not supplied; no published version.
- [38] and [39] read as abstracts (publisher or repository hosts not reachable). [36], [40] and background references not opened; records without identifiers not checked. The correction to [47] was not read.
- Plot values come from rendered figures; colour-to-value conversion assumes the colour bar is linear.
- Recomputations are my own implementations (conformal-map integrals; a finite-element solver for Eqs. 19–24). They share the paper's model assumptions and do not test them. No AFM raw data were available.
- The statement that no newer Nb/Cu record was found rests on one web search.
