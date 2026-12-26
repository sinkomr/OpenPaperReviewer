# Review of "Pure-Shear Elastomeric Fracture Testing Simplified: Do We Really Need a Pristine Sample?"

| | |
|---|---|
| Paper | arXiv:2612.03486, v1 |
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

The paper asks whether pure-shear toughness of an elastomer can be obtained from the notched specimen alone, and compares four single-specimen estimates with the two-specimen result for three silicones. The relative performance figures in the abstract (within 11 %, 9 % and 20 %) agree with what Fig. 3 plots. Two things need attention. The PDMS numbers are inconsistent with the paper's own data: the stated 5 mm gauge height and 0.265 kJ/m² reference toughness do not match Fig. S1, which implies 4 mm and about 0.21 kJ/m². And the two "critical-stress" methods still need the strain-stiffening exponent α, which in the plotted results appears to come from the same curve fit that also gives the shear modulus. Neither point changes the paper's comparisons between methods, so both are rated Minor; no finding is Critical or Major.

**In plain language.** Testing how tough a rubber is usually takes two samples, one cut and one uncut. The paper shows that for three silicones the cut sample alone gives nearly the same answer. For one of the three materials, the absolute toughness value may be about a quarter too high, and this should be checked against the original data.

## 2. What the paper establishes

- Up to most of the critical extension, the notched-ligament stress follows the pristine stress; near the peak it falls below (A-02).
- Integrating the notched curve (method 1) or fitting it over its first half (method 2) reproduces the two-specimen result to about 11 % and 9 % (C-01); method 1 is biased low (C-02) and method 2 usually reduces that bias (C-03).
- The stress-based formulas stay within the stated 20 % for the materials they apply to (C-04, C-05), and the large-stretch form does not apply to PDMS (C-07).
- For PDMS, the modulus alone with a small-stretch formula is within about 5 % (C-08).
- The algebra of Eqs. (12)-(13) and the series of Eqs. (16)-(17) are correct (A-03, A-04).
- Recomputation from the plotted curves and Table S1 reproduces the Ecoflex and Mold Star reference values (B-02), a useful property of how the data are presented.

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

None found. The two points that most need the authors' attention are listed first in section 4: each calls for a correction or a disclosure after which the paper's conclusions stand.

## 4. Minor and cosmetic points

**PDMS gauge height and reference toughness disagree with the plotted data (B-01, B-03).** The text gives H = 5 mm for PDMS (p. 7). Fig. S1 puts the critical point at δ = 1.40 mm and λ = 1.35, so H = δ/(λ - 1) = 4.0 mm; the ends of the curves give the same. The two-specimen toughness is the area ∫ S dδ under the pristine curve up to δc, which needs no H. Digitised, it is 0.21 ± 0.01 kJ/m², while Fig. 3 reports a mean of 0.265 kJ/m² (0.262 at a = 10 mm), a ratio of 1.25 ± 0.06. The same digitisation reproduces the Ecoflex (0.73 against 0.72) and Mold Star (3.24 to 3.34 against 3.24) values. Eq. (18) with the Table S1 modulus gives 0.256 kJ/m² for H = 5 mm and 0.205 for H = 4 mm. Either H was 4 mm and the PDMS toughness values are 25 % high, or H was 5 mm and the PDMS displacement axis of Fig. S1 is wrong; the paper does not let a reader decide. The relative deviations in Fig. 3, on which the conclusions rest, are unaffected by a common factor. The raw files and the measured grip separation would settle it.

![PDMS 15:1 row of Fig. S1](figures/figS1_pdms.png)

*What to look at: the critical point is at δ = 1.4 mm (left) and λ = 1.35 (right), which implies H = 4 mm. From Fig. S1 of Shojaeifard and Bacca, arXiv:2612.03486v1; cropped to the PDMS row.*

**Methods (3) and (4) still need α (C-10).** Eqs. (13) and (15) remove μ but keep α. The paper says α may be known from other tests or from a log-log slope (p. 4) but does not say which value produced Fig. 3. The plotted points are reproduced with the pure-shear fitted α of Table S1 (2.33, 2.71), extracted from the early notched response (p. 11). These are therefore single-specimen estimates, but they come from the same fit that yields μ, so as tested they save no step over method (2). With literature α, Eq. (15) for Mold Star would shift by about -13 to -15 %, and method (3) there would be about -14 to -20 %. Stating the α used, and repeating with α from the notched log-log slope alone, would settle it. The small-stretch Eq. (19) needs no constant.

**Other points.**

- λc is defined at the force peak without independent observation of crack onset (A-01).
- The order-of-expansion argument for weak α sensitivity (p. 6) compares terms relative to different leading orders; the energy is about half as sensitive as the stress, a few per cent here (A-05).
- The 50 % fitting window is not varied (C-11).
- Literature PDMS modulus comes from material cured at 90 °C for 2 h, not 60 °C for 8 h, so Table S1 errors mix method and material differences (D-03).
- The statements taken from Kim and Joe and from Shahani et al. could not be checked (E-02, E-03).
- Method (4) does better than method (3) for two materials because its approximation adds about +10 %, offsetting the low stress (C-06, judged Supported; worth stating in the paper).
- The number of specimens and the meaning of the Fig. 3 error bars are not stated (Topic 3).

## 6. References

Shojaeifard and Bacca (2025), Xue et al. (2024), Shrimali and Lopez-Pamies (2023), Elmukashfi (2021) and Zhang and Staples (2025) were read in full text (preprint versions for the first three); they support their use, Zhang and Staples with the cure-schedule caveat. Rivlin and Thomas (1953), Long and Hui, Creton and Ciccotti, and Ogden were read as abstracts, which fit the general statements they are cited for. Kim and Joe, Shahani et al. and Torabizadeh et al. were checked as records only. All records resolve.

## 7. Methods

Sound: stated preparation and cure schedules, one common rate, a two-specimen reference computed at each notch length, and data plotted so that key values can be recomputed. Gaps: no specimen numbers or definition of error bars; no imaging of onset; no load-cell specification; no fit-window scan; α source unstated; no data or code statement; one geometry and three silicones, so transfer to dissipative or filled rubbers is untested.

## 8. What would settle the open questions

No finding is Critical, so there is no set needed to resolve one.

1. Recompute PDMS toughness from raw files with a verified gauge height (B-01, B-03).
2. State the α used in methods (3) and (4) and repeat them with α from a source independent of the fit (C-10).
3. Report specimen numbers and define the error bars.
4. Vary the fit window from 30 to 80 % of δc.
5. Record video of the notch tip to locate onset.
6. Measure literature-type parameters on coupons from the same batches.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: notched and pristine stresses overlap, then depart | established |
| C-01: methods (1), (2) within 11 % and 9 % | established |
| C-04: method (3) within 20 % | established |
| C-05: method (4) within 20 % for extensible elastomers | established |
| C-07: method (4) not applicable to PDMS | established |
| E-05: framework with less material | established |

"Established" means for the three silicones and geometry tested.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Peak force as crack onset | 1 | Partially Supported | Minor | Medium |
| A-02 | Notched and pristine stress overlap | 2 | Supported | none | High |
| A-03 | Stress-based toughness formula | 1 | Supported | none | High |
| A-04 | Order at which alpha enters the stress | 1 | Supported | none | High |
| A-05 | Limited impact of alpha on toughness | 1 | Partially Supported | Minor | High |
| A-06 | Alpha hard to identify at small stretch | 1 | Supported | none | High |
| A-07 | Log-log slope needs large stretch | 1 | Supported | none | High |
| B-01 | PDMS gauge height | 1 | Contradicted | Minor | High |
| B-02 | Reference toughness of Ecoflex and Mold Star | 2 | Supported | none | Medium |
| B-03 | Reference toughness of PDMS | 2 | Contradicted | Minor | High |
| C-01 | Accuracy of methods (1) and (2) | 2 | Supported | none | Medium |
| C-02 | Method (1) biased low | 2 | Supported | none | High |
| C-03 | Method (2) reduces the bias | 2 | Supported | none | Medium |
| C-04 | Accuracy of method (3) | 2 | Supported | none | Medium |
| C-05 | Accuracy of method (4) for extensible elastomers | 2 | Supported | none | Medium |
| C-06 | Method (4) better than method (3) | 2 | Supported | none | High |
| C-07 | Method (4) not applicable to PDMS | 1 | Supported | none | High |
| C-08 | PDMS with method (2) | 2 | Supported | none | Medium |
| C-09 | PDMS with method (3) | 2 | Supported | none | Medium |
| C-10 | Methods (3) and (4) avoid the shear modulus | 2 | Partially Supported | Minor | Medium |
| C-11 | Fitting window choice | 1 | Partially Supported | Minor | Medium |
| D-01 | Spread of literature parameters | 1 | Supported | none | Medium |
| D-02 | Error with independent parameters | 1 | Supported | none | Medium |
| D-03 | Prefer pure-shear parameters | 2 | Partially Supported | Minor | Medium |
| E-01 | Conventional two-specimen procedure | 1 | Supported | none | Medium |
| E-02 | Prior single-specimen work by Kim and Joe | 1 | Cannot Evaluate | Minor | Low |
| E-03 | Shahani geometric factor | 1 | Cannot Evaluate | Minor | Low |
| E-04 | Finite-size effects | 1 | Supported | none | High |
| E-05 | Framework with less material | 2 | Supported | none | Medium |
| E-06 | Reliability without precise constants | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Shojaeifard (2025) | full_text | confirmed |
| C-002 | Zhang (2025) | full_text | confirmed |
| C-003 | Xue (2024) | full_text | confirmed |
| C-004 | Shrimali (2023) | full_text | confirmed |
| C-005 | Elmukashfi (2021) | full_text | confirmed |
| C-006 | Rivlin (1953) | abstract | confirmed |
| C-007 | Long (2016) | abstract | confirmed |
| C-008 | Creton (2016) | abstract | confirmed |
| C-009 | Ogden (1972) | abstract | confirmed |
| C-010 | Kim (1989) | metadata | unverified |
| C-011 | Shahani (2017) | metadata | unverified |
| C-012 | Torabizadeh (2019) | metadata | unverified |

## Appendix C: Limits of this review

No raw data were available; plotted values were read from the figures embedded in the PDF (about 160 to 200 ppi), with about ±3 % uncertainty on areas. Sources C-010 to C-012 were not opened beyond their records and are unverified; C-006 to C-009 were read as abstracts only. The repository copy of Creton and Ciccotti was blocked by the network policy. Preprint versions were read for C-001, C-003 and C-004.
