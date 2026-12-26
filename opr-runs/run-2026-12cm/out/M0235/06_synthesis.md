# Review of "Mechanical and Structural Properties of Ultra-Low-Density Silica Aerogels Prepared by a Thermally Assisted One-Step TMOS Route"

| | |
|---|---|
| Paper | arXiv:2612.16396v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports silica aerogels of 99.05-99.79 % porosity made by a heated one-step TMOS route, with compression, nitrogen adsorption, SAXS and SEM data on 11 batches. The preparation, the tabulated densities, the fall of apparent modulus with density and the absence of a consistent structure-property correlation stand. The statements that synthesis variables change the modulus hold only in a weaker form: there is one batch per condition. The fractal dimensions depend on the fit window by more than the quoted 0.01, and one literature series in Fig. 3a is assigned to the wrong source.

**In plain language.** The researchers made extremely light silica foams, more than 99 % empty space, and measured how stiff they are. The foams exist and the lighter ones are softer. Each recipe was made only once, so how reliably a recipe change alters the stiffness is not yet known. One structural number is less precise than stated.

## 2. What the paper establishes

- Monoliths up to 99.79 % porosity by the one-step route, with densities from mass and volume (A-01; the densest-porosity sample is one batch, as the paper says).
- Heating shortens vial gelation from days to hours (A-02, A-03).
- For the density series, apparent modulus falls from 3.51 to 0.16 kPa (B-01), with a fitted slope 2.12 ± 0.27 that recomputes (B-03). Apparatus compliance was measured and is small (B-02).
- BET area falls with density in that series (C-02); SEM shows larger voids at the lowest densities (C-01); low-q SAXS is fractal-like (C-05, C-08).
- Density differences cannot account for the 8.4-fold modulus spread at 99.07 % porosity (E-01); SBET does not predict it (E-03).
- The table arithmetic for porosity, pore volume and pore diameter is correct (C-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Synthesis effects rest on one batch per condition (D-01, D-09)

The paper states that each condition is one batch (Sec. II) and that its errors are within-batch (Sec. III.A). The abstract and conclusion nevertheless say without that caveat that changing B, D or T changed the modulus. The measured batches differ, from 3.51 to 29.5 kPa, and the B and T series are ordered, so real effects are likely; their size and reproducibility are not shown. The D series has three points, for which a random ordering is monotonic one time in three. Replicate batches would resolve it.

## 4. Minor and cosmetic points

- Dm precision: the quoted uncertainty below 0.01 is credible only as a statistical fit error for the Fig. 4 samples. The fit window moves slopes read from the vector curves by 0.09-0.23 there and by 0.1-0.5 in the synthesis series, and batch 1 is 2.11 in Table V but 2.17 in Figs. 5c and 7b (C-06). The ordering with B and the lower value at 22 C survive.
- Fig. 3a: the series labelled "Gross" matches Tillotson and Hrubesh's uniaxial data; check all assignments (B-07).
- "About one order of magnitude below literature": plotted ratios run 5-66, median about 22 (B-06).
- The exponent is not resolved from 3 at 95 % confidence (B-05).
- The 2.2 benchmark could not be checked in its source (B-04).
- Larger voids do not by themselves lower area per mass (C-03).
- The cited review gives 1.8, not 1.8-2.0, for base catalysis (C-09).
- The catalyst-stiffening sources could not be opened (F-04).
- The novelty of the heated one-step route could not be judged (F-05).
- The stated SAXS fit window does not reproduce the tabulated Dm (C-07); Dm trends with D and T are partly unresolved (D-06, D-08).
- Fig. 3b plots the 99.05 % batch near 20.1 mg/cm3 (C-02); Fig. 5 plots D = 5 and 8 d at 4.8 and 8.1 d (D-04).

## 5. Concerns raised at intake

None: standard review; the question could not be asked in an automated run.

## 6. References

Supported: Savich (C-005), Woignier 1989 (C-003), Nomura (C-008), Choi (C-009), Marszewski (C-007, abstract). In part: Tillotson (C-001; series mislabelled), the 2021 review (C-006), Gross (C-004, abstract). Not readable: Kucheyev's exponent (C-002), Zimmerman (C-010), Babiarczuk (C-011). No retraction or correction notice was reported for the records checked. Many background references were checked as records only.

## 7. Methods

Sound: density and porosity bookkeeping, compliance check, stated exclusion of the seating strain, SEM used only qualitatively. Gaps: no replicate batches; no specimen diameters, coverslip mass or stress-strain curve; SAXS windows and weighting not reproducible; no isotherms or BET constant; no data statement. The P99.3 density (12.2 mg/cm3) is well below what its listed composition implies (about 15) and is not discussed.

## 8. What would settle the open questions

1. Replicate batches at the ends of the B, D and T series (I-1).
2. A common-window or form-factor SAXS analysis with window spread as the error, and the I(q) data (C-06, C-07).
3. Stress-strain curves, specimen geometry, coverslip mass and a reference specimen (B-01, B-06).
4. Figs. 3, 5 and 7 regenerated from the tables with checked literature assignments.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Monoliths to 99.79 % | established |
| A-02: Heating shortens gelation | established |
| B-01: Modulus falls with density | established |
| C-01: SEM coarsening | established |
| C-02: Surface area falls | established |
| C-05: Mass-fractal networks | established |
| D-01: Synthesis variables change E | established in part |
| D-09: Conclusion: variable effects | established in part |
| E-02: No consistent correlation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Monoliths to 99.79 % | 2 | Supported | none | High |
| A-02 | Heating shortens gelation | 1 | Supported | none | High |
| A-03 | Effect of B on gel time | 1 | Supported | none | High |
| A-04 | Gelation early in all batches | 1 | Supported | none | Medium |
| A-05 | Intact cylinders | 1 | Supported | none | Medium |
| B-01 | Modulus falls with density | 2 | Supported | none | Medium |
| B-02 | Compliance negligible | 1 | Supported | none | High |
| B-03 | Power-law fit | 2 | Supported | none | High |
| B-04 | Agreement with 2.2 | 2 | Cannot Evaluate | Minor | Low |
| B-05 | Weaker than 3-4 | 2 | Partially Supported | Minor | Medium |
| B-06 | Order of magnitude below literature | 2 | Partially Supported | Minor | High |
| B-07 | Attribution of literature data | 1 | Contradicted | Minor | Medium |
| B-08 | Similar trends elsewhere | 1 | Supported | none | Medium |
| C-01 | SEM coarsening | 1 | Supported | none | Medium |
| C-02 | Surface area falls | 1 | Supported | none | Medium |
| C-03 | Coarsening lowers SBET | 2 | Unsupported | Minor | Medium |
| C-04 | Effective pore diameter | 1 | Supported | none | High |
| C-05 | Mass-fractal networks | 1 | Supported | none | Medium |
| C-06 | Dm uncertainty | 2 | Partially Supported | Minor | Medium |
| C-07 | Stated fit window | 1 | Partially Supported | Minor | Medium |
| C-08 | Dm range of density series | 1 | Supported | none | Medium |
| C-09 | Typical base-catalysed Dm | 1 | Partially Supported | Minor | High |
| D-01 | Synthesis variables change E | 2 | Partially Supported | Major | Medium |
| D-02 | E rises with B | 2 | Supported | none | High |
| D-03 | Dm falls with B | 2 | Supported | none | Medium |
| D-04 | E rises with D | 2 | Supported | none | Medium |
| D-05 | SBET non-monotonic in D | 2 | Supported | none | Medium |
| D-06 | Dm dip in D | 2 | Partially Supported | Minor | Medium |
| D-07 | E falls with T | 2 | Supported | none | High |
| D-08 | Dm rises with T | 2 | Partially Supported | Minor | High |
| D-09 | Conclusion: variable effects | 2 | Partially Supported | Major | Medium |
| E-01 | Density cannot explain range | 1 | Supported | none | High |
| E-02 | No consistent correlation | 2 | Supported | none | Medium |
| E-03 | Same SBET, different E | 1 | Supported | none | High |
| E-04 | E decreases with Dm | 2 | Supported | none | Medium |
| E-05 | Connectivity suggested | 2 | Supported | none | Medium |
| E-06 | Comparison with Marszewski | 1 | Supported | none | Medium |
| F-01 | No collective-mode peak | 1 | Supported | none | High |
| F-02 | Room-temperature one-step gelation | 1 | Supported | none | Medium |
| F-03 | Small inaccessible pores | 1 | Supported | none | Medium |
| F-04 | Catalyst stiffening elsewhere | 1 | Cannot Evaluate | Minor | Low |
| F-05 | Novelty of thermal one-step route | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tillotson and Hrubesh, J. Non-Cryst. Solids 145, 44 (1992) | full_text (OSTI manuscript) | confirmed |
| C-002 | Kucheyev et al., Adv. Mater. 24, 776 (2012) | abstract | confirmed |
| C-003 | Woignier et al., J. Mater. Res. 4, 688 (1989) | abstract | confirmed |
| C-004 | Gross et al., Phys. Rev. B 45, 12774 (1992) | abstract | confirmed |
| C-005 | Pechersky Savich et al., Gels 12, 796 (2026) | full_text | confirmed |
| C-006 | Woignier et al., Gels 7, 1 (2021) | full_text | confirmed |
| C-007 | Marszewski et al., Micropor. Mesopor. Mater. 330, 111569 (2022) | abstract | confirmed |
| C-008 | Nomura et al., Phys. Rev. Lett. 85, 4325 (2000) | abstract | confirmed |
| C-009 | Choi et al., Phys. Rev. Lett. 98, 225301 (2007) | full_text (arXiv) | confirmed |
| C-010 | Zimmerman et al., J. Low Temp. Phys. 171, 745 (2013) | none | unverified |
| C-011 | Babiarczuk et al., J. Non-Cryst. Solids 606, 122171 (2023) | none | unverified |

## Appendix C: Limits of this review

- Kucheyev and Gross were read as abstracts; Zimmerman and Babiarczuk not at all; other low-priority references only as records. Tillotson was read as the OSTI manuscript, so the Fig. 3a finding rests on that version's figure.
- Values read from figures come from the PDF's vector paths; SAXS slopes assume the plotted curves are the fitted data apart from a vertical shift.
- No raw data are available. The novelty statement (F-05) could not be judged: only two index searches were made.
