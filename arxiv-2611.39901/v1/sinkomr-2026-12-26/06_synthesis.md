# Review of "Study of induced defects of Ascorbic Acid incorporated in Graphene Oxide"

| | |
|---|---|
| Paper | arXiv:2611.39901v1 (same text as J. Phys.: Conf. Ser. 3260, 012004) |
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
The paper heats graphene oxide (GO) with L-ascorbic acid at 65 °C for 15 to 120 min and concludes from FTIR, Raman and SEM that the acid attaches to GO and creates defects in a time-controllable way. The spectra do change. The conclusions are not established. The most important reason: no washing of the product is described, so the infrared features may come from leftover acid; and the Raman D band becomes much narrower while the D/G area ratio does not rise, which does not show more disorder. Separately, the reported crystallite sizes and defect densities do not follow from the stated 532 nm laser; they match 457 nm exactly.

**In plain language.** The authors mixed a carbon material with vitamin C and looked for damage in it. Much of what they saw could be the vitamin C left in the sample. One measurement used as proof of damage can also be read the other way. Two of the reported sets of numbers are miscalculated by a factor of about 1.8.

## 2. What the paper establishes
- The preparation is described with masses, temperature and times (A-01, A-02).
- Treated and untreated GO differ spectroscopically: a higher C=O maximum (B-09), extra absorption at 1070-1130 cm-1 as shoulders (B-05), and a higher D/G peak-height ratio in all five treated samples than in GO (part of C-06).
- Raman spectra were taken at three spots and fitted with components shown (C-01), with a D′ shoulder throughout (C-03). The listed FTIR bands are present (B-01).
- GO is wrinkled in SEM (E-01). Ascorbic acid is reported elsewhere to reduce GO (A-04).

## 3. Main problems

### 3.1 Critical

#### I-1: Attachment of ascorbic acid is not separated from leftover acid (F-01, B-06, B-14, A-03, F-03)
106 mg of acid went into 11.6 mg of GO (9 to 1 by mass) and aliquots were dried to a paste with no washing described (Sec. 2.1.A mentions washing of 'all nanostructures', but the GO-AA procedure in Sec. 2.2 has no such step). Lactone and ether absorption, extra C=O and a high oxygen-band ratio are all expected from that residue or its oxidation products. So neither functionalization (F-01) nor the lactone/dioxan assignment (B-06), nor the absence of reduction (B-14, A-03), nor the proposed change of view (F-03) follows. The authors could reply that the treated spectra lack the sharp bands of pure ascorbic acid powder (Fig. 2a); but no step removes the acid (drying takes off water only), and dissolved or oxidised acid need not show those bands. Wash the product, repeat FTIR and add XPS, with an unheated mixture as reference.

#### I-2: More disorder is not shown by the Raman data (C-07, F-02)
Widths read from Fig. 3 (±5 cm-1, independent readings agree within that): D falls from 136-141 to 71-88 cm-1 and G from 63-66 to 48-56 cm-1. Multiplying height ratios by width ratios gives D/G area ratios of 1.9-2.05 for GO and 1.7-2.2 for treated samples (each about ±10 %). Narrowing is what ordering, such as mild reduction, would tend to produce. There is also no GO heated without acid. This estimate is the review's, digitized from the figure; refitting the raw spectra would test it.

#### I-3: Table 2 La and nD are miscalculated (D-02, D-03)
Eq. 2 at 532 nm gives La = 19.2 nm / ratio: 20.9 nm for GO and 13.4 nm for GO-AA 5, not 11.38 and 7.32. Eq. 4 gives nD = 2.25e11 × ratio: 2.07e11 and 3.21e11 cm-2, not 3.80e11 and 5.90e11. All twelve entries are reproduced exactly with 457 nm, while the LD column uses 532 nm; nD also differs from 1e14/(π LD^2). The ratio of nD between samples does not depend on the wavelength, but the corrected numbers are still outside the relations' validity (I-5), so no narrower value stands.

#### I-4: No time control of defects is shown (F-04, C-06)
All treated samples exceed GO, but the rise is not continuous (it falls from 30 to 45 min). The ratio series is 1.29, 1.40, 1.32, 1.37, 1.43, from apparently one batch, without error bars, with unexplained dashed curves in Fig. 4. Replicate series would settle it.

### 3.2 Major

#### I-5: Defect relations applied outside their regime (D-01, D-04, D-05)
The relations of ref. [22] hold for defect spacings of at least 10 nm, where the G width is near 14 cm-1 [C-001]. Table 2's LD values exceed 10 nm only because the formula assumes this regime; the same ratio also occurs at much higher defect density. The widths here are about 50-66 cm-1, and Hummers-type GO is described with defects 1-2 nm apart [C-002]. The "low-defect-density regime" is therefore contradicted, and La, LD and nD, all functions of one ratio, cannot show two kinds of defect.

#### I-6: FTIR trends stated that the figure does not show (B-04, B-03, B-10)
The alcohol C-O band does not fall progressively (GO-AA 1 and 2 exceed GO). Epoxide opening by the acid is not isolated from heating in water. The C=O maxima of all treated samples are equal, which looks like normalisation, so "stabilization" is not shown.

#### I-7: Morphology trends (E-03, E-04, E-05)
The abstract says smooth GO becomes crumpled; Fig. 5a and Sec. 3.3 show the reverse for GO. Porosity does not follow time (GO-AA 4 is compact). Oxygen removal and restacking are asserted only.

#### I-8: D* band and vacancy clusters (C-04)
D* is barely visible, pinned at 1199.99 cm-1 in all samples, and the cited work does not connect it to vacancy clusters.

## 4. Minor and cosmetic points
- B-02: the 980 cm-1 decrease is clear only for GO-AA 3-5.
- B-07, B-08: the 1410 cm-1 loss is immediate, not gradual.
- B-11: the 1630 cm-1 rise, labelled water bending in Fig. 2c, does not show restored sp2 carbon; the paper's Conclusions already deny such restoration.
- B-12: the 1630 cm-1 band is largest at 45 min.
- B-13: Fig. 2d's time axis (0-50 min) and "After 20 minutes ... (GO-AA 2)" disagree with 15-120 min sampling.
- C-02: D″ does not dominate the GO spectrum.
- C-05: positions identical across samples; GO ratio 0.92 in Table 1, 0.94 in Fig. 3.
- E-02: no progressive compaction.
- Fig. 2a labels treated samples rGO; FTIR axes read "Transmittance" with upward bands; Fig. 2c carries presentation-viewer icons; the listed DOI of ref. [9] is a corrigendum (bibliographic record only); ref. [17] lacks a journal name.
- A 45 mW laser setting is stated; if that was at the sample, laser heating of GO should be excluded.

## 6. References
[22] matches its own equations but not their use here. [16] supports only the link of D* to sp3 carbon. [4] and [14] support narrower statements (abstracts). [3], [13] and [19] could not be read; nothing Critical rests on them.

## 7. Methods
The synthesis is described well enough to repeat and Raman was sampled at several spots. Gaps: no washing, no pH, no no-acid control, no replicates or error bars, no FTIR processing or fit constraints, one SEM field per sample, no data statement.

## 8. What would settle the open questions
Smallest set for the Critical findings (items 1-4):
1. Wash GO-AA to a tested end point; repeat FTIR, add XPS; compare with an unheated GO + acid mixture.
2. Run GO in water at 65 °C for the same times; report D and G widths and areas with uncertainties.
3. Recompute Table 2 with the wavelength used, or remove it.
4. Repeat the time series at least three times.
5. Publish raw spectra and fit constraints; image several SEM fields at one magnification.

## 9. Assessment of the headline claims
| Headline claim | Assessment |
|---|---|
| F-01: AA functionalized with GO | not established |
| F-02: AA induces structural defects | not established |
| F-04: time controls disorder | not established |
| C-06: ID/IG rises continuously | established in part |
| C-07: defects progressively inserted | not established |
| D-02: nD 3.80 to 5.90e11 cm-2 | contradicted |
| D-03: La 11.38 to 7.32 nm | contradicted |
| B-10: C=O stabilises | established in part |
| E-03: morphology changes | established in part |

## Appendix A: Verdict for every claim
| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The functionalization was carried out at 65 °C,... | 1 | Supported | none | High |
| A-02 | this work did not use hydroxides, or other... | 1 | Supported | none | High |
| A-03 | in an acidic medium, the presence of ascorbic... | 2 | Unsupported | Major | Medium |
| A-04 | Studies demonstrate that AA is effective in removing... | 1 | Supported | none | Medium |
| B-01 | This graph displays the characteristic oxygenated vibrational modes... | 1 | Supported | none | High |
| B-02 | The peak, near 980 cm⁻¹, decreases significantly after... | 2 | Partially Supported | Minor | Medium |
| B-03 | indicating the effective opening of epoxide rings by... | 2 | Unsupported | Major | Medium |
| B-04 | the tertiary alcohol C-O stretching (1030–1050 cm⁻¹) also... | 2 | Contradicted | Major | Medium |
| B-05 | Two new peaks emerge in the region between... | 1 | Partially Supported | Minor | High |
| B-06 | C-O 𝛾-lactone and dioxan structures, which have been... | 2 | Unsupported | Major | Medium |
| B-07 | In samples subjected to longer interaction times (GO-AA... | 1 | Contradicted | Minor | Medium |
| B-08 | This trend suggests the gradual elimination of sulfate-containing... | 1 | Partially Supported | Minor | Medium |
| B-09 | The band at ~1720 cm⁻¹, attributed to the... | 1 | Supported | none | Medium |
| B-10 | the C=O band stabilizes rather than decreases with... | 2 | Partially Supported | Major | Medium |
| B-11 | From GO-AA 3 onward, however, a marked increase... | 2 | Unsupported | Minor | Medium |
| B-12 | This trend becomes more pronounced in GO-AA 4... | 1 | Contradicted | Minor | High |
| B-13 | The GO sample exhibits the lowest relative contribution... | 2 | Partially Supported | Minor | Medium |
| B-14 | this demonstrates that there was no graphene oxide... | 2 | Unsupported | Major | Medium |
| C-01 | the raw spectral data were obtained three times... | 1 | Supported | none | Medium |
| C-02 | GO exhibits a broad spectrum dominated by a... | 1 | Contradicted | Minor | High |
| C-03 | In all GO-AA samples, the D′ band appears... | 1 | Supported | none | Medium |
| C-04 | in GO-AA 5 (120 min), D* becomes broader... | 2 | Unsupported | Major | Medium |
| C-05 | The characteristic band positions (D, G, D’, D’’,... | 1 | Partially Supported | Minor | High |
| C-06 | As the exposure time increases, a continuous rise... | 2 | Partially Supported | Major | High |
| C-07 | indicating the progressive insertion of defects and/or oxygen... | 2 | Unsupported | Critical | Medium |
| D-01 | these parameters can be determined for graphene-based materials... | 2 | Contradicted | Major | High |
| D-02 | increases from 3.80 × 10¹¹ cm⁻² for GO... | 2 | Contradicted | Critical | High |
| D-03 | the crystallite size (La) decreases from 11.38 nm... | 2 | Contradicted | Critical | High |
| D-04 | The observed increase in ID/IG (from approximately 0.9... | 2 | Contradicted | Major | High |
| D-05 | The simultaneous decrease in La and LD, along... | 2 | Unsupported | Major | High |
| E-01 | Figure 5 (a) shows the surface of graphene... | 1 | Supported | none | Medium |
| E-02 | GO-AA samples (1–5) display progressively more compact and... | 1 | Partially Supported | Minor | Medium |
| E-03 | SEM images reveal morphological changes from smooth GO... | 1 | Partially Supported | Major | High |
| E-04 | resulting from the partial removal of oxygen groups... | 2 | Unsupported | Major | Medium |
| E-05 | The surface porosity of this new architecture varies... | 2 | Contradicted | Major | High |
| F-01 | L-ascorbic acid was functionalized with GO, as evidenced... | 2 | Unsupported | Critical | Medium |
| F-02 | interaction with L-ascorbic acid induces structural defects in... | 2 | Unsupported | Critical | Medium |
| F-03 | This shifts the perspective from a standard reduction... | 2 | Unsupported | Major | Medium |
| F-04 | By simply adjusting the exposure time, we can... | 2 | Unsupported | Critical | Medium |

## Appendix B: Sources
| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cançado et al. 2011 | full_text | confirmed |
| C-002 | Eigler et al. 2014 | full_text | confirmed |
| C-003 | Zhang et al. 2010 | abstract | confirmed |
| C-004 | Fernández-Merino et al. 2010 | abstract | confirmed |
| C-005 | Cançado et al. 2006 | abstract | confirmed |
| C-006 | Eigler et al. 2013 | abstract | confirmed |
| C-007 | Pinheiro et al. 2025 | full_text | confirmed |
| C-008 | De Silva et al. 2018 | metadata | unverified |
| C-009 | Bichara et al. 2011 | none | unverified |
| C-010 | Brusko et al. 2024 | metadata | unverified |
| C-011 | Guerrero-Contreras and Caballero-Briones 2015 | metadata | unverified |
| C-012 | Ferrari and Robertson 2000 | abstract | confirmed |
| C-013 | Rivera et al. 2025, corrigendum | metadata | unverified |
| C-014 | Palomba et al. 2022 | abstract | confirmed |
| C-015 | Published version of the paper | full_text | confirmed |

## Appendix C: Limits of this review
- Neither the text nor an abstract of [3], [13], [19] or [20] was read; [5] was read as an abstract only. OpenAlex and arXiv searches found no open copy of [3], [13] or [20]; mdpi.com, the CNR repository and PubMed Central refused access to the full text of [5]; [19] has no identifier.
- Cançado 2011, Eigler 2014 and ref. [16] were read as arXiv versions.
- Peak widths, area ratios and bar values were read from embedded figure images; raw data are not available.
- The D/G area estimate assumes Lorentzian components as drawn.
- No supplementary material exists for the paper.
