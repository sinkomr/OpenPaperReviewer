# Review of "Growth Phase Map of α- and β-Tantalum as a Function of Growth Temperature and Oxygen Partial Pressure"

| | |
|---|---|
| Paper | arXiv:2610.35768v1 |
| Notices on the paper | none found on the arXiv abstract page (2026-12-22) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper maps the out-of-plane orientation and phase of 100 nm sputtered Ta on c-plane sapphire over four temperatures and six O₂ doses (24 films). The raw scans and bar chart show clear effects: (110) without added O₂, (111) appearing with dosing, β-Ta at a high dose at low temperature and none at 900 °C. The numbers built on them are not secure. The bar chart of texture coefficients (Fig. 4) disagrees with the maps (Figs 5, 6), the Arrhenius plot (Fig. 8) and the text at several films. In particular, Fig. 4 puts β-Ta at 58 % of the weight at 700 °C where the text says 7 %, which changes the headline energy of 1.07 eV to about 0.3 eV. It also gives 72 % (111) and 24 % β at 300 °C where the abstract says 98–99 % (111). The figures must be regenerated from one data set before the quantitative conclusions can be used.

**In plain language.** The authors grew thin tantalum films while letting in small amounts of oxygen, and the crystal structure of the films changed. That broad result is visible. But the paper's own graphs disagree with each other about how much of each crystal form is present in some films. The headline energy value rests on one of the disputed numbers.

## 2. What the paper establishes

- α(110) dominates the undosed films at all four temperatures (C-01).
- β-Ta dominates at 300 °C and is absent at 900 °C at the highest dose (C-05, B-04).
- α(111) is the dominant orientation at 2.5×10⁻⁹ Torr at 500 and 700 °C (part of C-02).
- The oxygen and Ta flux arithmetic, the upper-bound argument for dosed O₂, the pre-exposure estimate, diffusion lengths, d-spacings, and the elastic-modulus and lattice-match estimates recompute (A-01, A-02, A-04, B-05, E-04, F-02, F-03).
- Ratios of coefficients within one film are independent of the normalisation (C-11).
- Methods done well: absorption-corrected coefficients on a common α/β reference, a measured instrument function, and explicit statements that film oxygen was not measured.

## 3. Main problems

### 3.1 Critical

#### I-1: The headline selection energy and its interpretation rest on values the paper's own figures dispute (C-07, E-01, E-02, E-03)

ΔE is a line through two films (500 and 700 °C, one each). The text's 700 °C β weight of 0.07 and ln ratio −2.63 conflict with Fig. 4c, which gives 0.58 and +0.34; the raw scan (Fig. 2c) shows β peaks comparable to the α peaks. With Fig. 4 values ΔE ≈ 0.30 eV; with Fig. 5 single-line values ≈ 0.9 eV; with the text's 500 °C value and Fig. 4c at 700 °C ≈ 0.1 eV; with the text's values 1.07 eV. The agreement with the 1.10 eV diffusion energy [C-006], and the kinetic picture built on it, therefore have no determined number to stand on. C-07 is not an abstract claim; it is rated Critical because, if Fig. 4c is right, E-01 does not stand. Resolution: publish the fitted areas and add replicated temperatures between 500 and 700 °C.

### 3.2 Major

#### I-2: Figures give different phase fractions for the same films (C-02, C-03, C-04, C-08, E-06; C-09 is Minor)

At 300 °C and 2.5×10⁻⁹ Torr, Fig. 4a gives α(111) 0.72 and β 0.24 (β 0.17 at 4×10⁻⁸ Torr), against 98–99 % and "trace" in the abstract, text and Fig. 5. At 300 °C and 2.2×10⁻⁷ Torr, Fig. 4a shows 100 % (111) while Figs 5 and 6 and the text show (110). At 900 °C and the trace dose, Fig. 4d gives 47 %, not 65 %. The ratio quoted as 130–200 comes out near 19–76 from Fig. 4. Narrower statements survive: (111) dominates at 500–700 °C at the trace dose, decreases at 900 °C, and β is the majority only at the highest dose. These figures cannot all be right; this review cannot say which data set is correct.

#### I-3: The quoted coefficient uncertainty does not match Fig. 4 (C-10)

The two orders of the α{110} family should agree; the paper quotes 1.03 ± 0.25. Fifteen films read from Fig. 4 average about 0.6 (0.2–1.5). Error bars on coefficients and ΔE are therefore not established.

#### I-4: Oxygen supply during growth is not bounded (A-03)

The undosed bound of 4.8×10⁻⁶ uses the pre-Ar residual O₂. Growth runs in 3.2×10⁻² Torr of Ar; 1 ppm of impurity there is 3.2×10⁻⁸ Torr, thirteen times the "trace" dose. The check at 1×10⁻⁵ Torr Ar could not see this (1 ppm = 1×10⁻¹¹ Torr). This is a calculation with an assumed impurity level: the actual level is not stated, and Ta gettering acts in the other direction. The substrate also receives more O before growth than during it. In the authors' favour, the orientation change on adding 2.5×10⁻⁹ Torr argues against a much larger background, but the pre-growth dose could produce it too, so it sets no bound.

#### I-5: Windows and reproducibility are stated more strongly than single films allow (C-14, C-15)

One film per condition, orientation alternating between neighbouring doses, and the conflicts above. The results indicate where to look; they do not yet establish windows or reproducibility.

#### I-6: Size and strain contrast rests on one film (D-01)

The contrast at 300 °C, 1×10⁻⁶ Torr is visible in Fig. 7, but its (110) peak is very weak in Figs 4 and 5, and most other differences are inside the stated uncertainties.

#### I-7: Three in-plane directions are not resolved (D-06)

The conclusion of three preferred directions for α(110) is not resolved in Fig. 9h (one broad maximum, bumps at counting-noise level). Relatedly (D-07, Minor), the β histogram, said to lack peaks, has the sharpest single maximum (Fig. 9d). A single direction can be a scan artefact; a rotated scan and XRD φ scans would decide.

## 4. Minor and cosmetic points

- α(222) is present without added O₂ and at the highest dose, against the text (B-02, B-03).
- The statement that no growth variable has been shown to switch (110)/(111) needs comparison with prior work: a 2010 sputtering study reports an effect of base pressure [C-001], and ref. 12 reports (111) at 900 °C and (110) above 1050 °C [C-002]; neither shows replicates (F-04).
- The flux axis is said to transfer to other systems without a test at a second rate or system (C-13).
- At 300 °C and 2.2×10⁻⁷ Torr the stated reversal to (110) conflicts with Figs 2a and 4a; other reversals hold (C-09).
- The top pressure axes of Figs 3, 5, 6 and 7 are reversed; the Fig. 6 caption mentions symbols that are absent (C-12).
- "ε = 93×10⁻³" should be near 5×10⁻³ by Fig. 7c (D-02); the ~70 nm domain at 500 °C is the undosed film (D-03).
- β(002) in the 500 °C highest-dose bar is almost zero, giving c = 0.78 rather than 0.66 (C-06).
- By the quoted axes β grains are more elongated than α (D-05); columnar growth is weakly supported (D-08).
- Ref. 29 is a-plane MBE at 500–800 °C, not c-plane below 20 K (F-06). Ref. 36 is not on sapphire (F-07). The 1150 °C film is cited to [1] on p.3 where [12] is the source. Scherrer relations are cited to device papers.
- Cosmetic: "Error! Reference source not found" throughout; Fig. 9 caption letters do not match panels; Fig. 1 caption gives a = 1.00211 nm (text 1.0211); base pressure given as both 1.0×10⁻¹⁰ and 5.5×10⁻¹¹ Torr; [68] repeats [34], [78] repeats [5].
- Other points: unassigned weak features (B-01); films as "not oxides" rests on XRD only (A-05); preferential O retention and nucleation-stage selection are hypotheses (D-04, F-01, F-05); one-sided bounds are a weak test (E-05); enhancement factors cannot be checked (E-07).

## 6. References

Ref. 47 supports the 1.10 eV value (abstract). Refs 10, 12 and 33 support their uses; ref. 12 also reports a (111) result bearing on the novelty statement. Ref. 29 does not support the MBE statement. Ref. 36 does not support the 500 °C statement. Gnanarajan et al. 2010 is relevant and uncited (abstract only; its wording does not settle which vacuum gave which orientation). Background references were checked for existence by title search only.

## 7. Methods

Oxygen supply: arithmetic sound, process-gas impurities unbounded. Texture analysis: sound construction, pair check fails against Fig. 4, no tabulated areas. Figures: mutually inconsistent. Line profiles: instrument function measured, single-line model, large uncertainties stated. AFM: no rotated scan or φ scan. Sampling: one film per condition. Data: on request only.

## 8. What would settle the open questions

1. Table of fitted areas, I₀, G and C for all 24 films, and figures regenerated from it (resolves which values are right; part of the smallest set for I-1).
2. Replicate and intermediate-temperature films at the highest dose, 500–700 °C (completes the smallest set for I-1).
3. Replicates of the trace-dose and undosed films at 300–900 °C.
4. Ar purity or process-pressure RGA, and SIMS oxygen profiles.
5. XRD φ scans, and AFM at two scan angles.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: α(110) without added O₂ | established |
| C-02: α(111) 98–99 % at 300–700 °C | established in part |
| C-03: 65 % at 900 °C | established in part |
| C-04: β only at highest dose | established in part |
| C-05: β dominant at 300, gone at 900 | established |
| C-14: Processing windows | established in part |
| D-01: Orientation-dependent size and strain | established in part |
| E-01: Selection energy | not established |
| E-02: Link to oxygen diffusion | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Thickness and rate | 1 | Supported | none | Medium |
| A-02 | Incident flux ratios | 1 | Supported | none | High |
| A-03 | Background upper bound | 2 | Unsupported | Major | Medium |
| A-04 | Flux ratio as upper bound | 1 | Supported | none | High |
| A-05 | Films are not oxides | 1 | Partially Supported | Minor | Medium |
| B-01 | Only five Ta reflections | 1 | Partially Supported | Minor | Medium |
| B-02 | No (222) without added O₂ | 2 | Contradicted | Minor | High |
| B-03 | No (222) at highest dose | 2 | Contradicted | Minor | High |
| B-04 | No β at 900 °C | 1 | Supported | none | High |
| B-05 | d-spacings | 1 | Supported | none | Medium |
| C-01 | α(110) without added O₂ | 2 | Supported | none | Medium |
| C-02 | α(111) 98–99 % at 300–700 °C | 3 | Partially Supported | Major | High |
| C-03 | 65 % at 900 °C | 2 | Partially Supported | Major | Medium |
| C-04 | β only at highest dose | 2 | Partially Supported | Major | High |
| C-05 | β dominant at 300, gone at 900 | 2 | Supported | none | High |
| C-06 | β weight at 500 °C | 2 | Partially Supported | Minor | Medium |
| C-07 | β weight at 700 °C | 2 | Contradicted | Critical | High |
| C-08 | β trace at low doses | 2 | Contradicted | Major | High |
| C-09 | Local reversals to (110) | 2 | Contradicted | Minor | High |
| C-10 | Pole-family consistency and ±25 % | 2 | Contradicted | Major | High |
| C-11 | Ratios independent of N | 1 | Supported | none | High |
| C-12 | Top axis of the maps | 1 | Contradicted | Minor | High |
| C-13 | Flux axis transfers | 3 | Unsupported | Minor | Medium |
| C-14 | Processing windows | 3 | Partially Supported | Major | Medium |
| C-15 | Reproducible films | 2 | Unsupported | Major | High |
| D-01 | Orientation-dependent size and strain | 2 | Partially Supported | Major | Medium |
| D-02 | α(111) maximum microstrain | 2 | Contradicted | Minor | High |
| D-03 | Largest α(111) domains | 2 | Contradicted | Minor | Medium |
| D-04 | Preferential O retention | 3 | Unsupported | Minor | Medium |
| D-05 | AFM grain shape comparison | 1 | Partially Supported | Minor | High |
| D-06 | Three in-plane directions for α(110) | 2 | Unsupported | Major | High |
| D-07 | β has no in-plane preference | 2 | Contradicted | Minor | High |
| D-08 | Columnar growth | 1 | Partially Supported | Minor | Medium |
| E-01 | Selection energy | 3 | Unsupported | Critical | High |
| E-02 | Link to oxygen diffusion | 3 | Unsupported | Critical | Medium |
| E-03 | Kinetic interpretation | 3 | Unsupported | Major | Medium |
| E-04 | Diffusion lengths | 1 | Supported | none | Medium |
| E-05 | Bounds agree with fit | 2 | Partially Supported | Minor | Medium |
| E-06 | Trace-dose ratio flat in temperature | 2 | Contradicted | Major | Medium |
| E-07 | Enhancement factors | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Nucleation-stage selection | 2 | Partially Supported | Minor | Medium |
| F-02 | Pre-deposition exposure | 1 | Supported | none | High |
| F-03 | Elastic energy and epitaxy | 1 | Supported | none | Medium |
| F-04 | Novelty of orientation switch | 2 | Partially Supported | Minor | Medium |
| F-05 | Source of variability in literature | 2 | Partially Supported | Minor | Medium |
| F-06 | Cited MBE result | 2 | Contradicted | Minor | High |
| F-07 | Cited 500 °C (110) films | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gnanarajan et al. 2010 | abstract | corrected |
| C-002 | Majer et al. 2024 | full text | confirmed |
| C-003 | Jia et al. 2023 | full text | confirmed |
| C-004 | Ino et al. 1997 | abstract | confirmed |
| C-005 | α-Ta(111) thickness study (arXiv:2504.01130) | full text | confirmed |
| C-006 | de Almeida et al. 2005 | abstract | confirmed |
| C-007 | Knepper et al. 2006 | abstract | confirmed |
| C-010 | Petrov et al. 2003 | abstract | confirmed |
| C-011 | Harris 1952 | metadata | unverified |

## Appendix C: Limits of this review

- Figure values were read from embedded images by pixel colour; Figs 5 and 7 assume linear colour bars. No numerical data were available.
- The Fig. 4 segment widths and the Fig. 9 histograms were read again in verification and agree with the values used here.
- Which of the conflicting figure data sets is correct cannot be determined from the paper.
- Several sources were read as abstracts only; the publisher host for ref. 47 was not reachable, so D₀ was not checked.
- Background references were not read; [61] and [64] were not record-checked.
- A page-fetch helper agent (model not reported) retrieved pages early in the reference check; every source relied on here was re-read directly from arXiv, Crossref or OpenAlex.
- Ad hoc checklist items P-11, P-12 and P-14 are unverified judgement.
