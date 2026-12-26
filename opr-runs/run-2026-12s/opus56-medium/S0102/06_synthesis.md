# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by µSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726, version 1 (8 October 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Opus 5.6 (claude-opus-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero-field and longitudinal-field muSR on Ba3HoRu2O9 and zero-field muSR on Ba3GdRu2O9, and concludes that replacing Gd by Ho turns a homogeneous antiferromagnet into a multi-scale inhomogeneous one. The measurements establish bulk magnetic order near 10 K (Ho) and 14.5 K (Gd), and spin dynamics in the Ho compound that persist to at least 2 K. They do not establish the contrast in homogeneity. The most important reason is quantitative: the Redfield fields of 0.8-1.5 kG in Table I would give relaxation rates 170 to 1100 times larger than those plotted in Fig. 7, and the Gaussian width that is said to show a narrow static field distribution in the Gd compound corresponds to 1.6-3 G, a thousand times less than the fields the paper calculates there. The agreement claimed between experiment and the muon-site calculation depends on these numbers.

**In plain language.** Muons act as tiny magnetometers inside a crystal. This study used them to compare two related materials and shows clearly when each becomes magnetic on cooling, and that one keeps fluctuating magnetically even when very cold. The further claim, that one material is magnetically uniform and the other patchy, rests on field strengths that do not match the paper's own graphs. The patchiness may be real, since earlier neutron work points that way, but these data do not show it.

## 2. What the paper establishes

- **Bulk order in both compounds.** The Ho compound loses about 78 % of its asymmetry on cooling through 10 K (B-02) with peaks in both relaxation rates (B-03). The Gd compound loses about 70 %, with a peak in the relaxation rate at 15 K (C-01) that matches the known 14.8 K transition. Losses near two thirds show that essentially the whole sample orders.
- **Persistent dynamics in Ba3HoRu2O9.** Decoupling is incomplete at 3000 G (D-01) and the residual signal still relaxes at 2 K (D-02).
- **Descriptions of the data.** The two-exponential form fits the Ho spectra (B-01), the Gaussian fraction grows below 14.5 K in the Gd compound (C-03), and the rates at 2000 G peak at 4-8 K (D-08).
- **Prior work correctly reported.** Coexisting K1 and K2 structures below 10 K (A-03), the alpha-NaMnO2 precedent (F-04), and the synthesis route (A-01).
- **Practice worth noting.** LF scans were made at five temperatures with a separate fixed-field scan, error bars are shown on nearly all fitted parameters, and muon coordinates and calculation settings are given in full. This is what makes the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: Redfield local fields contradict the plotted rates (D-05, D-06, D-11, E-03)

Eq. (4) with the Table I values gives zero-field slow rates of 690, 362, 108, 57 and 47 per microsecond at 5, 10, 30, 50 and 60 K. The fitted curves in Fig. 7 start at 0.61, 0.84, 0.39, 0.31 and 0.28. The mismatch ranges from 170 to 1130, so it is not one unit error. Inverting the relation gives 44-68 G, or 54-75 G with the correlation times read from the curves. With the Table I values the relation would also be used outside its range at 5 and 10 K, since it requires fast fluctuations [C-004]. Three conclusions fall with these numbers: strong local fields (D-05), correlations far above the ordering temperature inferred from them (D-11), and the "excellent quantitative agreement" with calculated fields of 776-1678 G (E-03). The correlation times (D-06) depend only on the curve shape and fare better, though the 5 K value of 0.0215 µs does not reproduce its curve, which needs about 0.0125 µs. To resolve it: publish the fit with units and refit with uncertainties.

#### I-2: A single-timescale fit cannot show a distribution (D-07)

The abstract says the Redfield analysis demonstrates "distributed spin fluctuation timescales, confirming the presence of magnetic inhomogeneity". Eq. (4) has one field and one correlation time and was fitted to one of two components. It describes uniform dynamics equally well, and is used that way in the literature [C-004]. The different behaviour of the fast component is an argument from the two-component fit (I-5), not from this analysis. A comparison with a distributed-time model would settle it.

#### I-3: The Gd Gaussian is not the ordered state's static field distribution (C-02, E-06)

The Gaussian rate of 0.13-0.26 per microsecond means a width of 1.6-3.1 G. The calculated static fields are 3248 and 5095 G, which would precess at 44 and 69 MHz, far above the ISIS limit of about 6 MHz [C-002]. A small spread about a large mean field would show that precession, and Eq. (3) has no oscillating term. The rate also halves on cooling from 15 to 5 K, where a static field would grow, and the Gaussian component is present above the transition. What is fitted is the roughly 30 % of signal left after the ordered part is lost, the expected one-third tail of a powder [C-011]. The statement that the calculated scale "aligns perfectly" with the Gaussian is off by a factor of a thousand. ZF data at a continuous source, and LF data on the Gd compound, would settle it.

### 3.2 Major

#### I-4: The amplitude-ratio test has no valid expectation (C-06, C-07, C-08)

The paper takes 2:1 (Ho) and 1:2 (Gd) as the ratios for a static state fixed by geometry. For Gd, its own calculation places both sites on 24l positions (p. 9), which gives 1:1 for equal occupation. (One of them lies 0.15 Å from a mirror plane, which could turn 1:1 into 1:2, but the paper does not argue this.) No derivation is offered, and in a powder each site's signal splits into 2/3 and 1/3 by itself [C-011]. The strong temperature dependence called proof of phase coexistence in the Ho compound occurs also at 35-60 K, where neutrons see one phase or none [C-001], and in the Gd compound, where the ratio changes by a factor of five.

#### I-5: The two components are not uniquely determined (B-04, B-07, D-09, D-10)

At 60 K the split is 13.6/8.0 % in zero field and 3.1/18.1 % in 25 G, with the same total. The slow rate in 2000 G is 0.87-0.98 per microsecond at 4-10 K in Fig. 8c, against 0.10-0.18 on the curves of Fig. 7, and is above its zero-field value. Different fixed backgrounds (0.9, 1.5 and 2.4 %) are a likely cause. The 46 K energy scale rests on one point where the two amplitudes swap by about 5 %. The paper notes the covariance on p. 8 and calls it harmless without a test. A global fit with shared amplitudes and one background would settle it.

#### I-6: Missing oscillations say nothing about field width (B-06)

The paper concedes on p. 3 that oscillations may be too fast for ISIS, then lists their absence as evidence for a broad distribution in Sec. IV. All its calculated Ho fields give 10.5-22.7 MHz, above the limit [C-002]. The Gd compound shows no oscillation either.

#### I-7: Muon-site calculations do not confirm coexisting domains (E-01, E-04, E-05)

The two Ho sites lie about 1.0 Å apart, with no energies or barrier, so they may be one site. The method paper lists the present paper as the literature reference for these compounds [C-003], so the two do not validate each other. K1 and K2 enter as inputs, so the calculation cannot confirm them. The statement that their coexistence explains the data up to 46 K contradicts Ref. [18], which finds K2 only below about 10 K [C-001].

#### I-8: The inhomogeneous state and the contrast with Gd are inferred (D-03, F-01, C-05, C-09, F-02)

Static and fluctuating fields are both present in the Ho compound, but a uniform ordered state with fluctuating Ho moments would look the same, and the near-complete loss of signal argues against large separate dynamic regions. For Gd, volume-filling order is shown and homogeneity is not. LF muSR, the probe of dynamics, was applied only to the Ho compound, although the abstract attributes ZF and LF evidence to both. The series-wide conclusion rests on these two halves.

#### I-9: Mechanism is asserted, and stated two ways (F-03)

Page 10 says the inhomogeneity is not simply a result of Ho anisotropy but of competing 4d-4f exchange. Sec. IV opens by crediting rare-earth anisotropy with controlling the ground state. Changing Gd to Ho alters both, so this comparison cannot decide.

#### I-10: The novelty statement is contradicted (F-05)

A 2017 muSR study of TbMnO3 reports a two-phase state with short-range ordered domains in a strongly frustrated 3d-4f oxide [C-005], read here as an abstract. The statement could be narrowed to 4d-4f oxides.

## 4. Minor and cosmetic points

- A-02: test the Gd fits against the 11 % background.
- A-04: "around 10-15 K" holds for Gd, Tb and Ho [C-007, C-009]; Er, Tm and Yb order at 4.5-8.3 K [C-007].
- B-05: relaxation continues to 100 K; it does not end near 46 K.
- C-04: the text has the fast component dominating at low temperature; Fig. 3c,d show the slow one does.
- D-04: at 5 and 10 K A2 does not decrease with field (Fig. 6a,b).
- E-02: the Ho moments are the 8.1 K values of Ref. [18], which calls them nearly saturated but lists values 18-19 % larger at 1.5 K; 7.94 Bohr magnetons is the effective, not the ordered, Gd moment.
- F-06: correctly worded as a proposal; no energy scale supports it yet.
- F-07: name an application.
- Fig. 4 has no error bars, and its Gd values at 5 and 8 K (0.45, 0.43) differ from the ratios in Fig. 3c (0.40, 0.35).
- "Several kG" (p. 5): the highest field is 3000 G.
- In the LF discussion, "Fig. 6a-e" is cited for the rates and "Fig. 5a" for the amplitudes; these are Figs. 7 and 6. "Fig. 7a-c" for the 2000 G scan is Fig. 8.
- The earlier neutron work gives TN1 of about 50 K; the paper uses 46 K without comment.

## 5. Concerns raised at intake

None (standard review).

## 6. References

- [18]: supports coexistence below 10 K; does not support coexistence up to 46 K; supports in part the use of its 8.1 K moments as saturation values.
- [35]: gives the method and the same numbers; no independent validation for these compounds.
- [31]: correct instrument reference; its frequency limit bears on the interpretation.
- [41]: supports its use.
- [21], [22]: support their use, apart from the 10-15 K range.
- [36], [37], [38] and [42-46] were not opened. No verdict depends on them.

## 7. Methods

- **Zero field:** sound for transitions; the ordered-state field distribution is out of reach of a pulsed source.
- **Fitting:** error bars are shown; alternative models, shared parameters and a common background are missing.
- **Amplitude ratio:** no derivation.
- **Redfield analysis:** the choice of component is explained; parameters do not reproduce the curves and have no uncertainties.
- **LF decoupling:** sound evidence of dynamics; no spatial information.
- **Muon sites:** settings and coordinates are complete; energies, validation and the Gd magnetic structure are missing.
- **Samples and data:** no characterization or data statement.

## 8. What would settle the open questions

1. **Smallest set for the Critical findings:** (a) recheck the units and refit Eq. (4), with uncertainties and a comparison with a distributed-time model; (b) ZF muSR on both compounds at a continuous source, where fields of 0.8-5 kG can be resolved; (c) an LF scan on the Gd compound.
2. A global refit of all Ho data with one background and shared amplitudes.
3. DFT+mu relaxation of the proposed sites, with energies.
4. A fine ZF scan from 40 to 55 K.
5. Diffraction on the measured batches.
6. Further members of the series, including a non-magnetic rare earth.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: energy scales near 46 and 10 K | established in part |
| C-01: single Gd transition near 14.5 K | established |
| C-02: Gd Gaussian is a narrow static field distribution | contradicted |
| C-05: Gd compound is comparatively homogeneous | established in part |
| C-09: ZF and LF show fundamentally different behaviour | established in part |
| D-01: decoupling incomplete at the highest field | established |
| D-02: dynamics persist in the ordered phase | established |
| D-05: Redfield local fields of 1.1-1.5 kG | contradicted |
| D-07: Redfield analysis confirms inhomogeneity | not established |
| E-04: calculations confirm coexisting domains as origin | established in part |
| F-01: Ho compound is multi-scale inhomogeneous | established in part |
| F-02: rare earth tunes homogeneous to inhomogeneous | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample synthesis | 1 | Supported | — | Medium |
| A-02 | Large Gd background is harmless | 2 | Unsupported | Minor | Medium |
| A-03 | Two magnetic structures known from neutrons | 1 | Supported | — | High |
| A-04 | Heavier members order at 10-15 K | 1 | Partially Supported | Minor | Medium |
| B-01 | Two-exponential fit describes the Ho spectra | 1 | Supported | — | Medium |
| B-02 | Loss of about 2/3 of the asymmetry at TN2 | 2 | Supported | — | Medium |
| B-03 | Relaxation rates peak near 10 K | 1 | Supported | — | High |
| B-04 | Two energy scales at 46 and 10 K | 2 | Partially Supported | Major | Medium |
| B-05 | Relaxation persists up to 46 K | 1 | Partially Supported | Minor | High |
| B-06 | Absence of oscillations means broad fields | 2 | Unsupported | Major | High |
| B-07 | Two components confirm a wide distribution | 2 | Partially Supported | Major | Medium |
| C-01 | Relaxation peak at the Gd transition | 1 | Supported | — | High |
| C-02 | Gd Gaussian is a narrow static field distribution | 2 | Contradicted | Critical | High |
| C-03 | Gaussian weight dominates at low temperature | 1 | Supported | — | High |
| C-04 | Fast component dominates in ordered Gd compound | 1 | Contradicted | Minor | High |
| C-05 | Gd compound is a homogeneous antiferromagnet | 2 | Partially Supported | Major | Medium |
| C-06 | Ratio must be 2:1 in a static state | 2 | Unsupported | Major | High |
| C-07 | Perfect 1:2 match confirms Gd is homogeneous | 2 | Contradicted | Major | Medium |
| C-08 | Ratio change proves phase coexistence in Ho | 2 | Unsupported | Major | High |
| C-09 | ZF and LF show fundamental difference between compounds | 2 | Partially Supported | Major | High |
| D-01 | Decoupling incomplete at the highest field | 2 | Supported | — | High |
| D-02 | Spin dynamics persist in the ordered phase | 2 | Supported | — | Medium |
| D-03 | Static and fluctuating regions coexist | 3 | Unsupported | Major | Medium |
| D-04 | A2 falls as A1 rises at 5 K | 1 | Contradicted | Minor | High |
| D-05 | Redfield local fields of 1.1-1.5 kG | 2 | Contradicted | Critical | High |
| D-06 | Correlation time shortens steadily on warming | 2 | Partially Supported | Major | Medium |
| D-07 | Redfield analysis demonstrates inhomogeneity | 3 | Unsupported | Critical | High |
| D-08 | Rates peak at 5-8 K in 2000 G | 1 | Supported | — | High |
| D-09 | Slow component decouples systematically | 2 | Contradicted | Major | High |
| D-10 | Amplitude covariance is harmless | 2 | Unsupported | Major | High |
| D-11 | Correlations far above the ordering temperature | 2 | Unsupported | Major | Medium |
| E-01 | Two stable muon sites found | 2 | Partially Supported | Major | Medium |
| E-02 | Saturation moments used | 1 | Partially Supported | Minor | High |
| E-03 | Calculated fields agree with the Redfield field | 2 | Contradicted | Major | High |
| E-04 | Calculations confirm coexisting domains as origin | 2 | Partially Supported | Major | Medium |
| E-05 | K1 and K2 coexistence explains data up to 46 K | 2 | Contradicted | Major | High |
| E-06 | Gd field scale fits the Gaussian relaxation | 2 | Contradicted | Major | High |
| F-01 | Ho compound is multi-scale inhomogeneous | 3 | Partially Supported | Major | Medium |
| F-02 | Changing the rare earth tunes homogeneous to inhomogeneous | 3 | Partially Supported | Major | Medium |
| F-03 | Competing 4d-4f exchange drives the inhomogeneity | 3 | Unsupported | Major | Medium |
| F-04 | Zorko et al. precedent | 1 | Supported | — | High |
| F-05 | Not reported in any d-f system | 3 | Contradicted | Major | Medium |
| F-06 | Delicate balance prevents uniform order | 3 | Unsupported | Minor | Medium |
| F-07 | Relevance to spintronics and quantum applications | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Basu et al., Phys. Rev. B 102, 020409 (2020) | full_text | confirmed |
| C-002 | Giblin et al., Nucl. Instrum. Methods A 751, 70 (2014) | full_text | confirmed |
| C-003 | Pandey et al., arXiv:2609.17063 (2026) | full_text | confirmed |
| C-004 | Arh et al., arXiv:2201.01057 (2022) | full_text | confirmed |
| C-005 | Andrievskii et al., JETP Lett. 106, 295 (2017) | abstract | confirmed |
| C-006 | Zorko et al., Nat. Commun. 5, 3222 (2014) | full_text | confirmed |
| C-007 | Doi and Hinatsu, J. Mater. Chem. 12, 1792 (2002) | abstract | confirmed |
| C-009 | Kumar et al., arXiv:2512.24758 (2025) | full_text | confirmed |
| C-011 | Blundell, arXiv:cond-mat/0207699 (2002) | full_text | confirmed |

## Appendix C: Limits of this review

- Values were read from figures; the raw data were not available and no fit was repeated.
- Two sources (C-005, C-007) were read as abstracts, because the publishers' pages could not be reached.
- The Redfield relation was checked against C-004, not against Ref. [36].
- The calculated dipolar fields were not recomputed, because the moment directions used are not stated.
- Distances between muon sites use approximate cell parameters (5.89 and 14.5 Å).
- No person has checked this review.
