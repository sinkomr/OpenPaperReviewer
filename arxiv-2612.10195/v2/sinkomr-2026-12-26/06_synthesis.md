# Review of "Spin-resolved cooperative interlayer trions with tenfold-enhanced binding"

| | |
|---|---|
| Paper | arXiv:2612.10195v2 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports gated reflectance spectroscopy of bilayer MoS₂. On electron doping, two weak resonances appear below the higher-energy interlayer exciton; they favour opposite circular polarizations at 9 T. The observation, the assignment of the carriers' layers and the two valley-spin channels are supported, and two independent preprints report similar features. The weaker part is what the energies mean. "Tenfold-enhanced binding" measures the separation from the interlayer exciton. The same three carriers can also separate, without changing layer, into an intralayer exciton and a free electron, which the paper's own numbers place about 69 meV below the measured interlayer exciton (about 74 meV below the corrected one). Referred to that channel, the quoted 69.4 and 57.4 meV correspond to about -4 and -16 meV, that is, no positive binding. The quoted uncertainties also omit a model correction and the choice of extrapolation.

**In plain language.** The experiment sees two new light-absorbing states that involve two electrons and one "hole" spread over two atomic layers. Their energy is far below one particular reference state. That does not show they are hard to pull apart, because there is an easier way to pull them apart than the one used as reference.

## 2. What the paper establishes

- Dual gating gives control of density and field, and the interlayer excitons are resolved with clear Stark shifts (A-01, A-02).
- Two resonances appear only with doping (A-04, A-05), consistent with a hole and a resident electron in one layer and the excited electron in the other (A-06). The neutral map serves as a null control.
- They differ in helicity at 9 T and are consistent with antiparallel and parallel electron spins (B-01, B-04), split by 7-16 meV (B-06). No splitting is resolved for the weak-binding feature (A-07).
- Their separation from the interlayer exciton grows with density (C-07, C-08) and shrinks with field by 1.5-2 times (C-03, C-04).
- Describing the work as a little-explored regime is fair (D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The binding is referred to a level that is not the lowest way to break the state up (C-10, C-11, D-04)

The paper defines binding as the separation from the parent interlayer exciton. For the cooperative state (hole and resident electron in L1, excited electron in L2) a second channel keeps every carrier in its layer: intralayer exciton in L1 plus free electron in L2. At zero field it lies 69 meV below the measured interlayer exciton (p. 6, from ref. [19]; Fig. 2c gives about 68 meV). The quoted values are measured from the corrected, unhybridized exciton, which the paper puts 4.6 meV higher at zero field. On one common level, what remains as binding of the second electron is 69.4 - 73.6 = -4.2 ± 3.5 meV and 57.4 - 73.6 = -16.2 ± 2.1 meV (uncertainties of the density fit only). The sign at zero field depends on the extrapolation (I-2); the finite-field test below does not. The frustrated trion has no such channel with its layer occupation, so the tenfold comparison sets unlike quantities side by side.

Fig. 2d shows the same thing at finite field: both lines run, within about 8 meV, along the intralayer exciton energy plus the interlayer potential step, at a density where the paper says the separation is enlarged by the Fermi sea.

![Fig. 2d with a dashed line at 1.920 eV + 0.52 eV per V/nm times |F|](figures/fig2d_overlay.jpg)

*What to look at: the dashed line, E_A plus eFd, lies along the two weak cooperative lines. From Fig. 2d of Xu et al., arXiv:2612.10195v2, CC BY 4.0; cropped, resized, and the dashed line added by this review.*

The authors can reply that they define the optical binding energy against the parent exciton (p. 4) and state that it comes mainly from the intralayer pair (p. 6). Both are true. Neither passage says that no binding is left against the intralayer channel, and the title, abstract and conclusion call the result tenfold-enhanced binding without naming the reference level. A narrower statement stands: these resonances lie about ten times farther below the interlayer exciton than the frustrated trion does (about 7-8 times with the 8-9 meV read from Fig. 2d). To resolve: a three-body calculation referred to the intralayer channel, or a rewording that names the reference level.

#### I-2: The headline energies depend on model steps that the quoted errors leave out (C-02, C-09)

A calculated hybridization shift of 10.5-16.9 meV is added to each separation where trions are seen, on the untested assumption that the trion line itself is not shifted (p. 6). Zero-field values are then extrapolated from data starting near 0.08 V/nm with a curve proportional to a calculated hole probability, and those are extrapolated to zero density. The arithmetic of the last step reproduces (69.4 ± 3.4, 57.5 ± 1.9 meV). The ± is two standard errors of that step alone, as the Fig. 4c caption says; the abstract quotes it without that limit. At n = 0.76 × 10¹² cm⁻², the zero-field antiparallel value is 81 meV with the model curve or with E = a + bF², and 98 meV with a straight line (points read from Fig. 4a). To resolve: raw and corrected values side by side, model uncertainties, and fits of the line energies.

#### I-3: The field dependence does not by itself show that hole transfer weakens the trion's internal binding (C-06)

The evidence is that a one-parameter curve proportional to the calculated hole probability follows the data (C-05). In Fig. 2d the parent branch bends with field while the trion lines stay nearly straight (about 0.5 eV per V/nm). The separation then shrinks because the parent moves. In the authors' model the parent bends through hole transfer even without B-exciton mixing (solid curve, Fig. 2d), so hole redistribution can well be why the separation shrinks. That it weakens the attraction between resident electron and hole, in proportion to the hole's weight in L1, is not shown. A test is to predict both line positions from one model and compare slopes. A narrower statement stands: hole redistribution plausibly causes much of the field dependence of the separation.

## 4. Minor and cosmetic points

- A-03: the ~6 meV has no uncertainty or stated conditions; Fig. 2d suggests 8-9 meV.
- B-02, B-03, C-01: evidence in unavailable supplementary material or an unopened preprint.
- B-05: the exchange explanation is plausible and not quantified.
- C-05: the model fit does not discriminate between functional forms.
- D-01: ref. [14], cited by the paper, reports 26-28 meV for conventional indirect trions in MoSe₂/WSe₂ (preprint read), so "only ~6 meV" is not general.
- D-02: 4.9 meV is a calculated value in ref. [10]; the ~6 meV of ref. [11] was not found in its preprint.
- No Methods section: temperature, gate calibration, line extraction and device count are not given.
- The registry record of ref. [19] lists a different first author and title wording from the reference list.

## 6. References

The two related preprints [31, 32] support the existence and scale of the resonances; [32] reports 70 and 58 meV and a 12 meV splitting. Ref. [20] supports field-driven hole transfer in WSe₂ (by calculation). Ref. [6] supports Stark-split interlayer excitons. Ref. [10] supports about 5 meV. Ref. [11] could not be judged from its preprint. Of ref. [19], which supplies the hole probability, the hybridization correction and the 69 meV, only the abstract could be read, and it gives none of these: I-1 uses 69 meV and 4.6 meV as the paper states them, the former checked against Fig. 2c.

## 7. Methods

Sound: dual-gate design, neutral-density null, both helicities. Gaps: line positions from second derivatives without stated fits; model correction and extrapolation without uncertainty; no Methods section; one identified device; data on request only.

## 8. What would settle the open questions

1. A three-body calculation giving energies relative to the intralayer exciton plus free electron, for both trions treated alike (I-1). Smallest set for the headline, with item 2.
2. Fitted line energies, raw and corrected, against F and n, with model uncertainties (I-2).
3. Predicted and measured field slopes of parent and trion lines (I-3).
4. The supplementary figures and Section 4, temperature, calibration and a second device.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: cooperative interlayer trion configuration | established |
| B-04: antiparallel and parallel spin trions | established |
| C-04: field reduces the binding nearly twofold | established |
| C-06: caused by hole redistribution | established in part |
| C-09: 69.4 ± 3.5 and 57.4 ± 2.1 meV | established in part |
| C-10: tenfold the frustrated trion | established in part |
| D-04: degrees of freedom for strongly bound complexes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dual gates control n and F | 1 | Supported | none | High |
| A-02 | Interlayer excitons resolved | 1 | Supported | none | High |
| A-03 | Frustrated trion ~6 meV | 1 | Partially Supported | Minor | Medium |
| A-04 | Two new resonances | 2 | Supported | none | High |
| A-05 | Raw binding 24-79 meV | 2 | Supported | none | Medium |
| A-06 | Cooperative configuration | 2 | Supported | none | Medium |
| A-07 | No splitting of frustrated trion | 1 | Supported | none | High |
| B-01 | Helicity selectivity | 2 | Supported | none | High |
| B-02 | Reversal at -9 T | 1 | Cannot Evaluate | Minor | High |
| B-03 | 63% valley share | 2 | Cannot Evaluate | Minor | High |
| B-04 | Two spin configurations | 2 | Supported | none | Medium |
| B-05 | Exchange origin of splitting | 2 | Partially Supported | Minor | Medium |
| B-06 | Splitting 7-16 meV | 1 | Supported | none | High |
| C-01 | Hybridization shift | 2 | Cannot Evaluate | Minor | Medium |
| C-02 | Correction applied to parent | 2 | Partially Supported | Major | Medium |
| C-03 | Field dependence values | 1 | Supported | none | High |
| C-04 | Nearly twofold reduction | 1 | Supported | none | Medium |
| C-05 | Fit to hole probability | 2 | Partially Supported | Minor | Medium |
| C-06 | Hole-redistribution mechanism | 2 | Partially Supported | Major | Medium |
| C-07 | Binding rises with density | 1 | Supported | none | High |
| C-08 | Polaron picture | 1 | Supported | none | Medium |
| C-09 | Zero-density values | 2 | Partially Supported | Major | Medium |
| C-10 | Tenfold enhancement | 3 | Partially Supported | Major | Medium |
| C-11 | Decomposition of binding | 2 | Partially Supported | Major | Medium |
| D-01 | Conventional trions ~6 meV | 1 | Partially Supported | Minor | Medium |
| D-02 | Literature 4.9 and 6 meV | 1 | Partially Supported | Minor | Medium |
| D-03 | Largely unexplored | 1 | Supported | none | Medium |
| D-04 | Degrees of freedom for strong binding | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Liu et al., Nature 594, 46 (2021) | full_text | confirmed |
| C-002 | Liu et al., PRL 127, 037402 (2021), preprint | full_text | unverified |
| C-003 | Calman et al., Nano Lett. 20, 1869 (2020), preprint | full_text | confirmed |
| C-004 | Gim et al., arXiv:2611.41021 | full_text | confirmed |
| C-005 | Duan et al., arXiv:2610.41730 | full_text | confirmed |
| C-006 | Cha et al., Research Square (2025) | metadata | unverified |
| C-007 | Ouyang et al., PRL 136, 096903 (2026), preprint | full_text | confirmed |
| C-008 | Lorchat et al., PRL 126, 037401 (2021), preprint | full_text | confirmed |
| C-009 | Zhao et al., PRB 105, L041411 (2022) | abstract | confirmed |
| C-010 | arXiv:2109.06281 (monolayer MoS₂ trions) | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (Figs. S9, S10, Section 4) was not supplied and not found.
- Only the abstract of ref. [19] was read, from its Crossref record (full-text hosts refused by the network policy; no arXiv copy found). Refs. [23-30] were not opened.
- Refs. [10] (repository manuscript), [11], [14], [20], [6] were read as preprints or manuscripts; D-01 rests on a preprint of ref. [14].
- Line positions were read from embedded raster images (about ±2 meV); no underlying data are available.
- The threshold argument of I-1 is this review's derivation from energy conservation and the paper's numbers, at three-body level; Fermi-sea effects at finite density are not treated.
