# Review of "Strong Thermal Conductivity Suppression in Isotope Purified Single Crystal Diamond with Phonon Scatterings of Color Centers"

| | |
|---|---|
| Paper | arXiv:2610.24988v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports room-temperature thermal conductivity of about 3200 W m-1 K-1 for one isotopically enriched diamond (B1) and about 2100 W m-1 K-1 for another (B14) with more 13C, nitrogen and NV luminescence, and argues that NV colour centres scatter phonons more strongly than independent nitrogen and vacancy defects would. The two conductivities are well supported by the TDTR controls, and none of the four plotted models follows the B14 temperature dependence. The excess attributed to NV centres is not established: the vacancy concentration was not measured, the paper's own independent-defect models with one vacancy per nitrogen atom already reach or exceed the observed suppression, and the argument for fewer vacancies bounds NV centres, not vacancies.

**In plain language.** Two diamond crystals were measured, and the more defective one carries heat noticeably less well. That part looks solid. The paper does not show that a particular kind of defect, the NV colour centre, is the reason, or that it blocks heat more than expected.

## 2. What the paper establishes

- B1 and B14 conduct about 3200 and 2000-2200 W m-1 K-1 (B-05, B-06). Frequency and spot-size series, matching interface conductance and re-coating (B-01 to B-04) are sound controls.
- Both show NV0 and NV- emission and B14 has about 7e17 cm-3 nitrogen and 0.36% 13C (A-02, A-05, A-04 for B14); the NV0 to Raman ratio at 405 nm is about 7 times larger in B14 (A-06).
- Their Raman and rocking-curve widths match (A-01).
- The point-defect coefficients follow from the stated inputs (C-03), and no plotted model fits B14 from 300 to 550 K (C-07).

## 3. Main problems

### 3.1 Critical

#### I-1: An excess over independent-defect scattering is not shown (D-01)

With cV = cN, Models II and III give 2130 and 1593 against 2100 measured, so independent-defect descriptions do not under-predict (Fig. 3c). An excess appears only if vacancies are fewer than nitrogen atoms, which was not measured (p. 14). Extra vacancy complexes or other defects are not excluded. An irradiation study [C-003, abstract] suggests that vacancies equal in number to N would lower κ by only about 4% (computed in this review, 2600 baseline). Its vacancy numbers are calculated rather than measured, so this is an indication only; it also reports larger resistivity in irradiated N-containing diamond. A 3 ppm N crystal with optical defects showed no room-temperature suppression [C-002, abstract]; its isotopes are natural and its defects may differ. Resolution: the same crystal before and after NV formation, with vacancy-type defects measured.

### 3.2 Major

#### I-2: The NV concentration ratio and the argument built on it (A-07, C-09)

The 7.1 factor assumes equal NV0:NV- fractions, but Fig. 2a,b at 532 nm show very different balances. No standard or absorption measurement is used. Eq. 7 is arithmetically right (3.88) but limits the NV fraction only, and 92 is a lower bound since B1 nitrogen is at background.

#### I-3: The vacancy models do not constrain the concentration (C-04, C-05, C-06)

Only the product cV S^2 is fixed by the room-temperature value: Model II (S = -3.2, 100%) and Model IV (S = -6, 30%) both match. The 30% is fitted, so the match is not a prediction. The paper says the 30% was calibrated and that Models II and IV both match. The value -6 is not in the abstract of ref. 20, and the full text was not reached [C-001], so its first-principles origin is unchecked.

#### I-4: The baseline cannot be checked (C-01, C-08)

Supplementary expressions, parameters and Fig. S6 are missing, the natural-diamond data have no stated source, and B1 is not shown against temperature. The misfit above 450 K therefore cannot be assigned to colour centres.

#### I-5: Attribution to colour centres (D-02)

B14 and B1 differ in 13C, nitrogen, colour and possibly history, so the shortfall cannot be assigned to colour centres. The shortfall itself is also visible against the literature point at 0.5% 13C plotted in Fig. 4a. A 3 ppm N crystal of non-enriched diamond showed no room-temperature suppression [C-002].

## 4. Minor and cosmetic points

- Fig. 4b places comparable literature decreases at about 1e18 to 7e18 cm-3, not 1e19 to 1e21 as the text says; B14 still stands apart (D-03).
- The Model III result shows over-suppression only for S = -6; it cannot say whether concentration or strength is wrong (C-04).
- The suggestion that the Callaway model is limited for colour centres does not follow from the misfit alone (C-08).
- Ref. 2 is cited for low-temperature suppression; its statement that the effect is ineffective at room temperature, in non-enriched diamond, is not mentioned (E-02).
- B1 13C of 3 ppm has no stated SIMS blank, standard or mass resolution (A-04).
- The claim that strain is needed holds only if vacancies do not exceed N (C-02).
- "Stronger NV0 emission" obscuring the Raman line in B14 cannot be checked without Fig. S1; Fig. 2b shows a weak NV0 line (A-03).
- The PL linearity rests on a source that assumes it for a different quantity (E-06).
- Refs. 30, 31 cited for TDTR; ref. 30 is not a TDTR paper (E-05).
- BAs is plotted at 1200 while ref. 3 reports 1300. Fig. S2 is cited for two different things. Fig. 4b's y label renders as "?". Ref. 31 lacks a venue and ref. 41 is incomplete. Model IV's Apd is given as 3.88e-3; a recomputation at 30% gives 4.05e-3, near the plotted value.
- Error bars in Figs. 3 and 4 are not defined.

## 5. Concerns raised at intake

None; standard review.

## 6. References

Refs. 21 and 22 support their use (full text). Ref. 2 supports the low-temperature statement (abstract); its room-temperature result is not mentioned in the paper. Ref. 29 supports the linear-PL assumption only in part. Ref. 30 does not support the TDTR pointer. The S = -6 value in ref. 20 and the β value in ref. 12 could not be checked (abstracts only). The irradiation study used by this review (Burgemeister and Ammerlaan) was read as an abstract.

## 7. Methods

TDTR has good internal controls but no published error budget. PL quantification is uncalibrated. SIMS lacks stated standards and limits. The Eq. 3 arithmetic reproduces; the baseline fit is unseen and vacancy content unmeasured. The sample pair does not isolate colour centres. Data are on request only.

## 8. What would settle the open questions

1. One crystal (or a matched set) measured before and after irradiation and annealing, with vacancy-type defects and NV0/NV- concentrations quantified. With item 2, this is the smallest set that resolves I-1.
2. Absorption or positron measurements of vacancy content and NV in B14 and B1.
3. The Supplementary Information: baseline fits, parameters, natural-diamond source, B1 κ(T).
4. The source line for S = -6.
5. TDTR inputs, sensitivities and uncertainty budget; SIMS standards and limits.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: B1 about 3200 | established |
| B-06: B14 about 2100 | established |
| A-07: 7.1-fold NV concentration | established in part |
| C-06: room-temperature match with 30% vacancies | established in part |
| C-07: temperature dependence not reproduced | established |
| C-09: 30% greatly overestimated | established in part |
| D-01: NV centres scatter more than independent defects | not established |
| D-02: colour centres cause the strong suppression | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Comparable crystal quality | 1 | Supported | none | Medium |
| A-02 | NV0 and NV- lines present | 1 | Supported | none | High |
| A-03 | Raman line obscured by stronger NV0 | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | 13C concentrations | 2 | Partially Supported | Minor | Medium |
| A-05 | Nitrogen levels | 1 | Supported | none | Medium |
| A-06 | NV0/Raman ratios | 1 | Supported | none | Medium |
| A-07 | 7.1-fold NV concentration | 2 | Partially Supported | Major | High |
| B-01 | No frequency dependence | 1 | Supported | none | High |
| B-02 | Spot-size dependence | 1 | Supported | none | Medium |
| B-03 | Interface is not the cause | 1 | Supported | none | High |
| B-04 | Re-coating reproducibility | 1 | Supported | none | High |
| B-05 | B1 thermal conductivity | 2 | Supported | none | Medium |
| B-06 | B14 thermal conductivity | 2 | Supported | none | Medium |
| C-01 | Baseline fit to natural diamond and B1 | 1 | Cannot Evaluate | Major | High |
| C-02 | Strain field significant | 2 | Partially Supported | Minor | Medium |
| C-03 | Model II value | 1 | Supported | none | Medium |
| C-04 | Model III shows the 100% assumption is excessive | 2 | Partially Supported | Minor | Medium |
| C-05 | S = -6 taken from first principles | 2 | Cannot Evaluate | Major | Low |
| C-06 | Model IV reproduces room-temperature value | 2 | Partially Supported | Major | Medium |
| C-07 | Temperature dependence not reproduced | 2 | Supported | none | Medium |
| C-08 | Misfit attributed to colour centres | 2 | Unsupported | Minor | Medium |
| C-09 | 30% fraction overestimated | 2 | Partially Supported | Major | Medium |
| D-01 | NV centres scatter more than independent defects | 3 | Unsupported | Critical | Medium |
| D-02 | Suppression confirms colour-centre scattering | 3 | Partially Supported | Major | Medium |
| D-03 | Comparable drops need 1e19-1e21 | 2 | Contradicted | Minor | Medium |
| D-04 | B1 exceeds other materials | 1 | Supported | none | Medium |
| D-05 | Residual defects matter | 1 | Supported | none | Medium |
| E-01 | Isotope enhancement ~50% | 1 | Supported | none | Medium |
| E-02 | Room-temperature effect unclear | 2 | Supported | none | Medium |
| E-03 | B-doped SiC reduction | 1 | Supported | none | High |
| E-04 | Born approximation underestimates | 1 | Supported | none | Medium |
| E-05 | TDTR method references | 1 | Contradicted | Cosmetic | Medium |
| E-06 | Linear PL relation | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Katcho (2014) [doi:10.1103/PhysRevB.90.094117] | abstract | confirmed |
| C-002 | Inyushkin et al. (2023) [doi:10.1063/5.0115623] | abstract | confirmed |
| C-003 | Burgemeister and Ammerlaan (1980) [doi:10.1103/PhysRevB.21.2499] | abstract | corrected |
| C-004 | Huang et al. (2026) [doi:10.1063/5.0304005] | full_text | confirmed |
| C-005 | Katre et al. (2017) [doi:10.1103/PhysRevLett.119.075902] | full_text | confirmed |
| C-006 | Jarmola et al. (2015) [doi:10.1063/1.4937489] | full_text | confirmed |
| C-007 | Mrózek (2021) [doi:10.1016/j.diamond.2021.108689] | abstract | confirmed |
| C-008 | Wei et al. (1993) [doi:10.1103/PhysRevLett.70.3764] | abstract | confirmed |
| C-010 | Kang et al. (2018) [doi:10.1126/science.aat5522] | abstract | confirmed |
| C-011 | Inyushkin et al. (2021) [doi:10.3390/cryst11040322] | abstract | confirmed |
| C-013 | Jiang (2018) [doi:10.1063/1.5046944] | full_text | confirmed |

## Appendix C: Limits of this review

The Supplementary Information was not available. Ref. 20 and several other sources were read as abstracts only, including the two (refs. 2 and the 1980 irradiation study) that carry outside counter-evidence; the irradiation study's vacancy numbers are calculated, not measured. The publisher host for ref. 12 was not reachable. Most background references were not opened. No raw data were available. Plot readings carry the uncertainties given in the extraction.
