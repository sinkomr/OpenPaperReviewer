# Review of "Mapping Nanodomains with Weak Reflections in Low-Dose 4D-SCED of Organic Solar-Cell Blends by Energy Filtering and Noise-Normalized Methods"

| | |
|---|---|
| Paper | arXiv:2612.34810v1 (21 Dec 2026), with supplementary material |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper records zero-loss filtered 4D scanning confocal electron diffraction of P3HT:PC71BM films, builds two noise-calibrated detectors for oriented arcs (a two-fold harmonic and a likelihood-ratio template test), and compares them with sector dark field and peak finding. The measured filter gain, the near-equality of noise-normalized sectors and harmonics, and the 20–40% gain of the likelihood-ratio test are supported by the tables. Two abstract statements need narrowing. "Several times more than other established methods" holds at (100), including the as-cast film, and at (010), but not for the annealed (200) and (300) reflections, where sector scores gain only 1.4–1.7× over the median-deviation version. "Detection fractions are lower bounds" is not shown, because detection is made on spatially pooled patterns, which can spread one strong crystallite over several probe positions.

**In plain language.** The authors use an electron microscope to find tiny ordered patches in a plastic solar-cell film, and show that removing energy-loss electrons and judging signals against measured noise finds more of them. Most of the numbers check out. The claim that the reported share of patches is certainly an undercount has not been shown, and one comparison is stated more broadly than the data allow.

## 2. What the paper establishes

- Zero-loss filtered 4D-SCED at conventional speed works (A-01), on films about 45 nm thick (A-02), where about 60% of the unfiltered intensity at (100) is inelastic (C-03).
- Filtering raises harmonic and GLRT detections of (200), (300) and as-cast (100) by about 1.5–2× (C-01); for strong reflections the dose gain lies between about 1 and 2 (C-02). The as-cast result is replicated across areas (C-06), and the MAD-score artefact at (010) is well explained (C-04).
- Noise-normalized sectors match the harmonics (D-01); the GLRT finds 18–40% more than the harmonics (D-03) and needs about a third less dose for arcs matching its template (D-04). Normalization matters at least as much as basis (D-08). Peak thresholds do not transfer between bands (D-09).
- About a fifth of annealed detections carry a second (100) orientation (E-01). The three-fold noise excess is not arc leakage (E-03), thresholds are mostly conservative (E-04) and the (010) band is mainly π–π (E-06).
- Methods done well: thresholds measured on reflection-free bands and re-checked, odd-harmonic and antisymmetric nulls, injection with angle check and width mismatch, block bootstrap, replicate as-cast areas, and deposited raw data with scripts. The noise-factor arithmetic recomputes (B-01, B-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Several times more than other established methods" is band-limited (D-02)

Results p. 14 restricts the comparison to (100) and (010), where Table 2 gives 2.5–10× over MAD-scored sectors. The abstract and the Discussion do not. At annealed (200) and (300) the noise-normalized sectors give 9.1% and 16.3% against 6.3% and 9.8% with the MAD score (1.44 and 1.66×); as-cast (200) and (300) are near the 1% false-alarm level for every method. Against per-pattern polar peaks these reflections still gain 3.3–5.7×, part of which is pooling. Also, the MAD score called "as published" is not in the main text of Wu et al. (2022) [C-003], which takes the maximum over sector images and, for face-on crystallites, uses rotation-invariant template matching that is not among the comparators (B-07; the supplement was not opened). Resolve by naming the bands and comparators, giving the source of the MAD score, and adding that template matching.

#### I-2: Detection fractions are not shown to be lower bounds (F-01)

The argument counts only what detection misses. But detection runs on patterns pooled with σ = 1 probe pitch, and the paper notes that domains smaller than about 17 nm appear at that size. For one ordered position with per-pattern signal-to-noise s, a point-source estimate gives a pooled score of 0.564·s·exp(−d²/2) at d pitches; with a threshold of 3.5 about 3.5 positions are expected to be detected for s = 10 and 8 for s = 20 (calculation, this review). How often domains are that small and strong is not known. The bound can be read as one on the share of ~17 nm resolution elements holding order ("at the given … detection rule"), but the paper does not say so, and the abstract drops the qualifiers. As a fraction of positions or area it is not shown. Volume fraction is a further quantity, which the paper does distinguish. Resolve by defining the fraction at the map resolution, or test with a synthetic map of known domain sizes, or drop "lower bounds".

## 4. Minor and cosmetic points

- A-03: 40–100 nm films with a 100 nm mean free path lose 33–63%, not "a third to a half".
- A-05: the cited Houben abstract reports theory and simulation, not a demonstrated improvement [C-004].
- B-07: see I-1; the source of the MAD score needs a location.
- C-05: the paper's ratios (1.2 against 1.5) suggest about 40% of plasmon-loss signal stays in the arc, not "largely". The 0.05 mrad is a characteristic angle, not a typical deflection.
- C-07: "every noise-normalized method" about doubled as-cast (100), except sectors (1.63×).
- D-05: holds at amplitude 1; at 6° and amplitude 1.5, pooled polar peaks (88.1%) beat the GLRT (82.7%).
- D-06: arc widths are from strong detections; the deposited results show broader, noisier best fits among weak ones [C-005].
- D-07: agreement on joint detections (73–86% within 15° [C-005]) does not test the GLRT-only ones.
- E-02: the as-cast 4–6% second pairs are close to the 3.9% misfit rate seen for 8° arcs, and no control was run on as-cast data.
- E-05: "at most 8%" is a point estimate; the 95% limit is about 10%.
- F-02: "stayed above the nominal 1% (2–18%)" holds on three of four scans, not on as-cast unfiltered (about 0.5–1.4%) [C-005].
- F-03: the 10° arc width is a Gaussian σ; the FWHM is 23.5°, not 10°. This weakens one explanation offered for the denoiser's failure.
- F-04: identification of overlaps with four- and six-fold harmonics is not tested.
- F-05: donor–acceptor mapping is not tested; the Discussion says so.
- F-06: replica and extra-area raw scans are not deposited [C-005].

## 6. References

Records of the reference list match, apart from a year difference for a book-series record (Mardia & Jupp) and one book without an identifier (Kay). Chou & Libera [C-001] and Kraus et al. [C-002] support their use. Wu et al. [C-003] and Houben et al. [C-004] support theirs in part. The DECTRIS application note [C-006] was not reached.

## 7. Methods

Acquisition is dose-matched and ordered to expose drift, but the annealed film has one F/U pair. The noise and false-alarm calibration is a strength. The comparators need a traceable source. The injection benchmark is well designed but does not vary the radial shape. Pooling changes what a detection fraction means. Data and code are deposited for the four main scans.

## 8. What would settle the open questions

1. A synthetic map with known ordered fraction and domain sizes through the full pipeline, or a definition of the fraction at the map resolution (I-2). This is the first of the smallest set.
2. The location of the MAD score in Wu et al. (2022), and their template matching run on these scans, with bands named in the abstract (I-1).
3. Two more annealed F/U pairs with (200) and (300) reported (C-01, C-02).
4. The single-pair two-pair control on as-cast data (E-02).
5. A vacuum or amorphous-film scan to measure the even-order false rate near the beam (C-02).
6. Corrected arc width, transmitted-loss range and the sentences listed in section 4.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: filtered patterns at every probe position | established |
| C-01: weak and as-cast lamellar detections up 1.5–2.3× | established |
| C-02: strong-reflection gain up to about twice the dose | established |
| D-01: noise-normalized sectors match harmonics | established |
| D-02: several times more than other established methods | established in part |
| D-03: GLRT detects 20–40% more | established |
| D-04: about a third less dose for narrow arcs | established |
| E-01: second crystallite in a fifth of annealed detections | established |
| F-01: detection fractions are lower bounds | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We use a fast hybrid-pixel detector behind a post-column… | 1 | Supported | none | High |
| A-02 | the films are about 45 nm… | 1 | Supported | none | High |
| A-03 | The inelastic mean free path of a polymer at typical TEM… | 1 | Contradicted | Minor | High |
| A-04 | gave critical doses of about 5–15 e− Å−2 , with the (100)… | 1 | Supported | none | High |
| A-05 | Zero-loss filtering removes them and has improved low-dose… | 1 | Partially Supported | Minor | Medium |
| A-06 | but it has not been quantified for 4D-STEM of organic… | 2 | Supported | none | Low |
| B-01 | This is consistent with charge sharing in the 450 µm Si… | 2 | Supported | none | Medium |
| B-02 | Without this factor, a fixed Poisson threshold of z = 3.5… | 1 | Supported | none | High |
| B-03 | After this treatment the Bragg vector map of the harmonic… | 1 | Supported | none | Medium |
| B-04 | Without treatment, these anisotropies are detected as… | 1 | Supported | none | Medium |
| B-05 | since it appears in different areas, it is instrumental… | 2 | Supported | none | Medium |
| B-06 | to our knowledge it has not been used for orientation… | 2 | Supported | none | Low |
| B-07 | (i) vDF sectors, as in Wu et al. (2022): the band intensity… | 2 | Cannot Evaluate | Minor | Medium |
| C-01 | energy filtering raised detections of weak higher-order and… | 2 | Supported | none | Medium |
| C-02 | for strong reflections the gain ranged from the variation… | 2 | Supported | none | Medium |
| C-03 | 60% of the unfiltered intensity at the (100) reflection is… | 1 | Supported | none | High |
| C-04 | This is an artifact of the normalization: in the filtered… | 2 | Supported | none | Medium |
| C-05 | electrons that are Bragg-scattered and lose energy to a… | 2 | Partially Supported | Minor | Medium |
| C-06 | the four filtered areas gave 20.0 ± 0.7% (harmonics) and… | 1 | Supported | none | High |
| C-07 | Here filtering about doubled the (100) detections of every… | 2 | Partially Supported | Minor | High |
| D-01 | Normalized by the counting noise, sector dark-field… | 2 | Supported | none | High |
| D-02 | and detected several times more than other established… | 2 | Partially Supported | Major | High |
| D-03 | The likelihood-ratio test detected 20–40%… | 2 | Supported | none | High |
| D-04 | for narrow arcs like the measured ones, needed about a… | 2 | Supported | none | Medium |
| D-05 | For arcs of 6–12°, the GLRT recovered the most… | 2 | Partially Supported | Minor | High |
| D-06 | For the lamellar arcs of these films the template therefore… | 2 | Partially Supported | Minor | Medium |
| D-07 | Where two methods both detected a pattern, their… | 2 | Partially Supported | Minor | Medium |
| D-08 | For detection, normalizing each pattern by the measured… | 2 | Supported | none | Medium |
| D-09 | Peak finding on per-pixel Poisson-normalized maxima, in… | 1 | Supported | none | High |
| E-01 | Its two-pair extension found a second crystallite within… | 2 | Supported | none | Medium |
| E-02 | Two controls show that most of these second pairs are… | 2 | Partially Supported | Minor | Medium |
| E-03 | so the excess is confined to the three-fold harmonic. It is… | 2 | Supported | none | High |
| E-04 | The 1% rule is therefore conservative in most bands and… | 2 | Supported | none | Medium |
| E-05 | the intensity ratio of the two arcs of a strong pair… | 2 | Partially Supported | Minor | High |
| E-06 | The detections in this band, and the internal calibration… | 2 | Supported | none | High |
| F-01 | The detected fraction is therefore a lower bound on the… | 2 | Partially Supported | Major | Medium |
| F-02 | recovered more weak injected pairs than the radial… | 2 | Partially Supported | Minor | High |
| F-03 | A measured (100) arc (median full width at half maximum… | 2 | Contradicted | Minor | High |
| F-04 | the four- and six-fold harmonics can identify such… | 2 | Unsupported | Minor | High |
| F-05 | Energy filtering and noise-normalized statistics are thus a… | 2 | Partially Supported | Minor | Medium |
| F-06 | The raw 4D-SCED data of the filtered and unfiltered scans… | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chou & Libera 2003 | abstract | confirmed |
| C-002 | Kraus et al. 2026 | full_text | confirmed |
| C-003 | Wu et al. 2022 | full_text | confirmed |
| C-004 | Houben et al. 2025 | abstract | confirmed |
| C-005 | Wu et al. 2026, Zenodo data record 25399416 | full_text | confirmed |
| C-006 | DECTRIS 2024 application note | none | unverified |

## Appendix C: Limits of this review

- The raw scans were not reprocessed; no detection number was reproduced from raw data. Deposited scripts and results files were read in part.
- The supplement of Wu et al. (2022) was not opened (network block; HTTP 500), which limits B-07.
- Houben et al. and Chou & Libera were read as abstracts only.
- The DECTRIS note was not reached; the multiplicity 1.51 is unverified.
- Novelty statements rest on one or two web searches.
- The dilation estimate in I-2 is an idealized calculation, not a simulation of the pipeline.
- The DECTRIS note was searched for again in verification, without success.
