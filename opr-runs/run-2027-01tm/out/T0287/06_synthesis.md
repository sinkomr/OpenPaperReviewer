# Review of "Deciphering Majorana Zero Modes in Topological Superconductor FeTe0.55Se0.45 with Machine-Learning-Assisted Spectral Deconvolution"

| | |
|---|---|
| Paper | arXiv:2602.15178, v3 |
| Notices on the paper | none found. A published version exists (Communications Physics, doi:10.1038/s42005-026-02828-9) [C-010]; this review judges v3 |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper's supplementary information could not be opened, so claims that rest only on it are marked Cannot Evaluate.

## 1. Summary

The paper fits each vortex-region tunnelling spectrum of FeTe0.55Se0.45 (40 mK, 2 T) with a sum of Lorentzians, clusters the fitted peaks without supervision, and rebuilds maps from the near-zero cluster. The pipeline works as described, and two of seven vortices keep somewhat more of their zero-bias conductance in that cluster than the other five. The step from there to "Majorana-consistent" versus "trivial" vortices is not established: weak filtered zero-bias weight does not measure topology, and work the paper itself cites shows that coupled topological vortices can also lose a centred peak [C-008]. The reported link to defects is one ordering in one map of seven vortices, and an earlier study with more vortices found no disorder correlation [C-002].

**In plain language.** The authors use pattern-finding software to pick out a particular electrical signal in magnetic whirlpools inside a superconductor. The software sorts the fitted signals, and two whirlpools show more of the sought signal than the others. That does not show that those two hold the exotic particle being searched for, or that the others cannot. Further measurements of each whirlpool would be needed.

## 2. What the paper establishes

- A millikelvin grid-spectroscopy data set with a zero-field reference was acquired and passed through a deconvolution and clustering pipeline (B-01).
- Fitted peaks split into a near-zero group and two off-centre groups; the near-zero group falls at vortex positions although position was not a clustering input (B-04, B-05, B-06).
- Zero-bias peaks and near-zero structure are visible in the line spectra of two vortices (A-08, A-09).
- After filtering, two vortices retain the largest fractions of their zero-bias conductance. Decoding the published colour maps gives about 0.6 to 0.7 against 0.25 to 0.5; the margin at its narrowest is about 0.1, the size of the reading uncertainty (C-02, C-04).
- In this field of view all five weaker vortices lie nearer to a circled zero-field spot than the two stronger ones (D-02): about 1-13 nm against about 20 and 30 nm, measured from Fig. 4h (±3 nm).
- The imported gap and Fermi-energy values and the 0.74 meV spacing are correct (A-01).

## 3. Main problems

### 3.1 Critical

#### I-1: Weak filtered zero-bias weight does not show that a vortex is trivial (C-06)

The five blue-circled vortices are "attributed to trivial in-gap states" (p. 9; the abstract says "of trivial origin"). The main-text evidence is lower or irregular intensity in Fig. 4f and, for some, a nearby zero-field spot. Neither measures topology. A topological vortex whose Majorana mode is shifted by coupling to neighbours would look the same; Chiu et al., reference [18] of the paper, simulate this in disordered vortex arrangements [C-008]. Machida et al. see the fraction of vortices with a zero-bias state fall with field [C-002]. A positive test for an ordinary vortex exists: a half-odd-integer sequence of bound-state levels [C-003]. It is not applied. The paper's best material for a reply is the line cut through vortex 2, with features near ±0.3 mV (Fig. 1d), close to where an ordinary vortex's first level would sit; no level sequence is analysed, a split Majorana pair also appears off zero, and nothing comparable is shown for the other four. The reasoning may be expanded in Supplementary Information 7, which could not be opened; confidence is Medium for that reason. Resolution: level sequences, field dependence and neighbour distances for each vortex.

### 3.2 Major

#### I-2: The Majorana-consistent assignment rests on one signature (C-05)

For the red vortices the paper shows zero-bias weight at the core, and for vortex 1 a line cut with an unsplit peak (Fig. 1c). The signatures established for this material also include persistence with field, temperature and tunnel barrier [C-001] and an integer level sequence [C-003]. None is shown for these vortices. The supported statement is narrower: at 2 T, two vortices have zero-bias weight at their cores, one of the signatures.

#### I-3: "Isotropic" and "distorted" are not measured (C-03)

The distinction is made by eye on Fig. 4f. No anisotropy measure, profile or per-vortex spectrum is given. Some blue cores do look irregular, such as the two-lobed right-hand one (also in the raw map, Fig. 4e), but not all of them do. An intensity difference is established (C-02); a difference in shape is not.

#### I-4: The decomposition and clustering are not shown to be unique or robust (B-03, B-07, B-08)

Many fitted centres fall in the outermost histogram bins (figure below), taken here to be the ±0.75 mV window limits (the histograms carry no tick labels), which also coincide with the expected 0.74 meV level, and the near-zero cluster has edge entries too. In the one example fit the data maximum at −0.08 mV is split into components at 0.00 and −0.15 mV. Zero-bias proximity is a clustering input, so a near-zero cluster is expected; no comparison with a plain energy cut, no variation of settings and no synthetic-data test appears in the main text. The edge pile-up is mostly in C1 and C2, which the filter discards, but those components are fitted jointly with the central ones. Supplementary Information 3 to 6 may address part of this and could not be opened.

![Histograms of fitted peak centres for the three clusters](figures/fig3c_histograms.png)

*Look at the outermost bars of each histogram: they are taken to be fitted centres at the limits of the fit window (the panels carry no tick labels), the tallest bars in C1 and C2 and small but present in C0. From Fig. 3c of Park et al., arXiv:2602.15178v3; cropped and enlarged.*

#### I-5: The defect correlation is marginal and the mechanism is not confirmed (D-03, D-04)

The ordering in D-02 is real in the plotted data. It involves seven vortices in one field of view, with vortex colours and zero-field spots both chosen by eye. A label permutation gives 1 chance in 21. Machida et al. tested zero-bias states against several disorder maps, including zero-field in-gap states at 1 meV, over many vortices and found no correlation [C-002]; the paper does not discuss this. The cited mechanism was calculated for a non-topological s-wave superconductor [C-007]. Proximity therefore does not "confirm" disorder-induced level shifts. Resolution: repeat over several fields of view and fields with a stated spot criterion, and follow one vortex's levels as it moves relative to a defect.

#### I-6: "Objective and reproducible" covers the peak clustering, not the vortex verdicts (E-04)

Clustering is algorithmic. The red/blue assignment and the choice of zero-field spots are visual, analysis parameters are not in the main text, and no validation against known cases is shown. The published version reports a public data repository [C-010], which v3 lacks.

## 4. Minor and cosmetic points

- A-07 (the caption is supported; the scale bar is a cosmetic error): the "5 nm" bar in Fig. 1b implies a 26 nm image; the atomic period gives 9.8 nm, as captioned. The bar is wrong by about 2.6 times.
- A-06: Fig. 1a is smaller than the 80 nm spectroscopy field and is not shown to be it; its bar also implies about 56 nm, not 64 nm.
- A-02, A-10: Yin et al. did not call their zero-energy state trivial [C-004]; the adatom study [C-005] is not about subsurface defects; the line-defect study shows gap filling, not discrete states [C-006].
- A-03: the level-shift calculation is for a trivial s-wave system, not a topological superconductor [C-007].
- A-04 (cosmetic): reference [18] is a simulation, not a point-spectroscopy study [C-008].
- A-05, B-02, C-07: resolution, line-shape justification and exclusion of extrinsic origins are only in the supplement (Cannot Evaluate).
- C-01: "sharp" features at vortex centres are not seen in every core.
- C-08: only one non-zero field is deconvoluted.
- D-01: the threshold for circling spots and the evidence that they are subsurface are not given.
- E-03: necessity of the ML analysis is not shown against a simpler one.
- E-05: code was not inspected.
- Record: reference [26] is cited as McInnes et al.; the record lists Healy first [C-011].
- Fig. 3 caption says black and red lines; the plot is blue and orange. Fig. 4a is "modeled LDOS" in the caption and raw data in the text. Cleave temperature is given as 82 K and 83 K.
- Related work not cited: unsupervised ML used to screen disorder-affected vortices in an Fe-based superconductor [C-009] (E-02 still holds as worded).

## 5. Concerns raised at intake

None; standard review. The run was automated and the intake question was not asked.

## 6. References

Reference [3] supports its use. Reference [9] supports its use (its published correction was not opened). References [7], [12], [13], [15] and [17] support narrower statements than the ones made. Reference [18] does not support being listed as a point-spectroscopy study, and its result bears against C-06. All eight were read as arXiv preprints; published versions were not opened.

## 7. Methods

Sound: millikelvin grid spectroscopy over several vortices with a zero-field reference; positions kept out of the clustering features. Gaps: resolution and acquisition settings not in the main text; one non-zero field; fit bounds, background and residual statistics not stated; no cluster stability or baseline test; vortex and defect selection by eye; seven vortices; figure labelling errors; data on request in v3.

## 8. What would settle the open questions

1. **(Resolves I-1 and I-2.)** For each of the seven vortices, high-resolution spectra across the core: level positions (integer or half-odd-integer), splitting, and behaviour with field and tunnel barrier.
2. Repeat the defect comparison on several fields of view and fields, with the spot and vortex criteria written down beforehand.
3. Refit with a wider window and explicit background; report bound hits and residuals; show C0 maps across peak number and clustering settings.
4. Compare C0 with a plain energy-window selection, and recover injected peaks from synthetic spectra.
5. State the measured energy resolution, modulation and grid settings; correct the Fig. 1 scale bars.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: deconvolution plus ML workflow applied to FTS | established |
| B-07: clustering robustly distinguishes ZBPs | established in part |
| C-02: only a subset of vortices keeps strong ZBP-only signal | established |
| C-03: isotropic versus distorted cores | established in part |
| C-05: red vortices consistent with Majorana signatures | established in part |
| C-06: remaining vortices are trivial | not established |
| D-03: correlation between heterogeneity and ZBP formation | established in part |
| E-04: objective, reproducible, advances reliable detection | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Gap, Fermi energy and CdGM spacing | 1 | Supported |  | High |
| A-02 | Trivial zero states at excess Fe | 1 | Partially Supported | Minor | High |
| A-03 | Impurities shifting CdGM levels in a TSC | 2 | Partially Supported | Minor | High |
| A-04 | Earlier studies used line or point spectroscopy | 1 | Partially Supported | Cosmetic | High |
| A-05 | Energy resolution | 2 | Cannot Evaluate | Minor | Medium |
| A-06 | Clean surface | 1 | Partially Supported | Minor | Medium |
| A-07 | Size of the atomic-resolution image | 1 | Supported |  | High |
| A-08 | ZBP at the core of vortex 1 | 1 | Supported |  | Medium |
| A-09 | Near-zero features in vortex 2 | 1 | Supported |  | Medium |
| A-10 | Subsurface defects giving near-zero states at zero field | 1 | Partially Supported | Minor | Medium |
| B-01 | The workflow | 2 | Supported |  | High |
| B-02 | Lorentzian line shape | 2 | Cannot Evaluate | Minor | Medium |
| B-03 | Quality of the multi-Lorentzian description | 2 | Partially Supported | Major | Medium |
| B-04 | Spatial coordinates excluded | 1 | Supported |  | Medium |
| B-05 | Energy distribution by cluster | 1 | Supported |  | High |
| B-06 | Where C0 peaks lie | 1 | Supported |  | Medium |
| B-07 | Robust separation of ZBPs by clustering | 2 | Partially Supported | Major | Medium |
| B-08 | Isolating and mapping the ZBP contribution | 2 | Partially Supported | Major | Medium |
| C-01 | Filtered map localization | 1 | Partially Supported | Minor | Medium |
| C-02 | Only some vortices keep a strong ZBP-only signal | 2 | Supported |  | Medium |
| C-03 | Isotropic versus distorted cores | 2 | Partially Supported | Major | Medium |
| C-04 | Origin of the difference between the two ZBC maps | 1 | Supported |  | Medium |
| C-05 | Red vortices consistent with Majorana signatures | 3 | Partially Supported | Major | Medium |
| C-06 | The other vortices are trivial | 3 | Unsupported | Critical | Medium |
| C-07 | Extrinsic origins ruled out | 3 | Cannot Evaluate | Minor | Medium |
| C-08 | Examined as a function of field | 1 | Partially Supported | Minor | Medium |
| D-01 | Zero-field spots as subsurface defects | 2 | Partially Supported | Minor | Medium |
| D-02 | Reduced-ZBP vortices lie nearer the spots | 1 | Supported |  | High |
| D-03 | Correlation between heterogeneity and ZBP formation | 2 | Partially Supported | Major | Medium |
| D-04 | Correlation confirms the disorder mechanism | 3 | Unsupported | Major | High |
| E-01 | The identification problem | 1 | Supported |  | High |
| E-02 | Novelty of ML on intrinsic-TSC ZBP data | 2 | Supported |  | Low |
| E-03 | Necessity of the data-driven analysis | 2 | Unsupported | Minor | Medium |
| E-04 | Objective, reproducible and advancing reliable detection | 2 | Partially Supported | Major | Medium |
| E-05 | Code availability | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wang, D. et al., Evidence for Majorana bound states in an iron-based superconductor, Science 362, 333 (2018) | full_text | confirmed |
| C-002 | Machida, T. et al., Zero-energy vortex bound state in the superconducting topological surface state of Fe(Se,Te), Nature Materials 18, 811 (2019) | full_text | confirmed |
| C-003 | Kong, L. et al., Half-integer level shift of vortex bound states in an iron-based superconductor, Nature Physics 15, 1181 (2019) | full_text | confirmed |
| C-004 | Yin, J.X. et al., Observation of a robust zero-energy bound state in iron-based superconductor Fe(Te,Se), Nature Physics 11, 543 (2015) | full_text | confirmed |
| C-005 | Wang, D. et al., Spin-polarized Yu-Shiba-Rusinov states in an iron-based superconductor, Physical Review Letters 126, 076802 (2021) | full_text | confirmed |
| C-006 | Mesaros, A. et al., Topologically trivial gap-filling in superconducting Fe(Se,Te) by one-dimensional defects, Nature Communications 15, 3774 (2024) | full_text | confirmed |
| C-007 | de Mendonça, B.S. et al., Near zero energy Caroli-de Gennes-Matricon vortex states in the presence of impurities, Physical Review B 107, 184509 (2023) | full_text | confirmed |
| C-008 | Chiu, C.K. et al., Scalable Majorana vortex modes in iron-based superconductors, Science Advances 6, eaay0443 (2020) | full_text | confirmed |
| C-009 | Guo, Y. et al., Revealing intrinsic vortex-core states in Fe-based superconductors through machine-learning-driven discovery, arXiv:2302.09337 (2023) | full_text | confirmed |
| C-010 | Park, J. et al., Deciphering Majorana zero modes in topological superconductor FeTe0.55Se0.45 with machine-learning-assisted spectral deconvolution, Communications Physics (2026) | full_text | confirmed |
| C-011 | Healy, J. and McInnes, L., Uniform manifold approximation and projection, Nature Reviews Methods Primers 4, 82 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Information (1-8) was not read: it sits on a host this session's network settings do not allow. Several gaps noted here may be filled there.
- The raw data and code were not opened; no fit or clustering was re-run.
- Numbers read from figures (colour-map ratios, distances, histogram shape, scale bars) carry the stated reading uncertainties and come from the images embedded in the v3 PDF.
- Outside research papers [C-001] to [C-009] were read as arXiv versions, not published versions. The Author Correction to reference [9] was not opened. For [C-011] only the publisher page was read.
- The uncited-work search was a single web search.
- Reference [16] and [29] records were not checked.
- The published version was compared only for the passages that matter here, not line by line.
