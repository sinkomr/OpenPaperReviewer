# Review of "Distinguishing Majorana zero modes from trivial defect states in an iron-based superconductor"

| | |
|---|---|
| Paper | arXiv:2606.17499v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports zero or near-zero tunnelling states at a step edge, a wrinkle, a line-defect bend and a ring-shaped buried object in FeTe0.55Se0.45, and argues that they are trivial or at least not Majorana states. The observations hold, and they are a useful warning: a zero-bias peak alone does not identify a Majorana state. The identifications are stronger than the evidence. The abstract says spin-polarized spectroscopy demonstrates a Yu-Shiba-Rusinov (YSR, magnetic-impurity) origin on step edges and line defects, but spin-switched spectra are shown for one line-defect bend only. There, and on the buried object, the protocol does not state how the sample moments behave when field and tip are reversed together. The exclusion of Majorana states for the buried object rests mainly on an energy shift seen along one of three lines.

**In plain language.** Some researchers hope certain superconductors host exotic "Majorana" states that could help build quantum computers. This paper shows that ordinary defects can produce signals that look similar. That warning is sound. Its stronger statement that it has shown what these signals are, and that they are not Majorana states, is only partly supported.

## 2. What the paper establishes

- Localized zero or near-zero spectral weight at several kinds of defect and at a buried object (A-02, B-01, F-01, E-01).
- A localized particle-hole-symmetric pair along one step-edge line and a pair at a wrinkle spot compatible with YSR states (B-02, C-03).
- Patchy, not continuous, zero-bias weight on the wrinkle and a filled, irregular gap at the bend (C-02, C-05, C-06).
- A lattice phase shift across the bend well below π, which argues against the proposed π-wall Majorana mode (C-07, C-08).
- Spectra at the bend that differ between +1 and -1 T, with sign reversal about a point near zero bias (D-01, D-02), and a hedged impurity proposal (D-03).
- A shift of the buried-object peak along line C, and a zero-bias field response at one of its two maxima (E-03, E-05, E-06).
- Tips with demonstrated spin sensitivity (A-06), and a model showing that zero-bias spin contrast can arise without a Majorana state (E-08).

## 3. Main problems

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The spin-polarized evidence does not cover step edges or the wrinkle (F-02, B-08, C-04)

The only spin-switched spectra on these defects are at three positions on one Type II bend (Fig. 4f). Figs. 2 and 3 report none for the step edge or wrinkle, and no impurity is imaged there. The attributions to YSR states and magnetic impurities remain candidates. The Results use "suggest" and "compatible"; the abstract says "demonstrate". Resolve with spin-resolved spectra on those defects.

#### I-2: The step-edge splitting is not resolved (B-03, B-04)

The claimed ±0.14 mV splitting is narrower than the 0.33 meV thermal width at 1.1 K (calculation). Fig. S3b, offered as the two-impurity reproduction, shows one fading zero-bias peak (B-06, Minor). The data disfavour a single isolated Majorana state but do not show that two YSR states are the only explanation. Related: the toy model gives a single peak with the captioned parameters (B-05, Minor).

#### I-3: Magnetic coupled impurities at the bend are a possibility, not a finding (D-07)

The sub-π shift argues against the π-wall reading. The magnetic and impurity origin rests on spin spectra whose protocol leaves the sample moment uncontrolled: if the spectra were taken at ±1 T, as the Fig. 4f caption reads, and field, tip and moments all reverse, time-reversal symmetry requires identical spectra (derivation), so the observed difference needs a pinned moment, a changed vortex state or drift, and the paper does not say which. The paper's ref. [41] attributes such gap filling to sub-surface debris, likely Fe clusters, without showing that magnetism is what fills the gap.

#### I-4: Majorana states are not excluded for the buried object (E-04, E-09)

Point 1 shows a field response, which is not evidence against a Majorana state, and a one-sided shift only at the periphery of one line. Point 2 shows no response and no dispersion, and the paper itself says other explanations may exist. The abstract's "cannot be attributed" is stronger than this. No tip-height dependence is shown, although tip gating is invoked. One such object is shown.

## 4. Minor and cosmetic points

- A-03: excess Fe as the buried scatterers is asserted.
- B-05: Fig. 2f parameters differ between caption (±0.14 mV, 1.1 K) and Note 3 (±0.16 mV, 1 K).
- B-06: the two-impurity model is not compared quantitatively with the data and shows no visible splitting.
- B-09: discrete peaks exclude only a uniform continuous edge mode at this step; ref. [55] bears on this by analogy.
- B-07, B-10, B-11: the inferences about impurity number, Andreev states and packed levels do not follow.
- C-01: "clearly rules out" holds for a continuous mode on this wrinkle only.
- D-04, D-05, D-06: off-zero crossing and model agreement are weak support.
- E-02 (cosmetic): FWHM and HWHM are conflated.
- E-07: depth of point 2 is not measured.
- F-04: no source data accompany the arXiv version.
- Fig. 2b's axis reads "Model DOS" for measured spectra; the supplementary link reads "URL…".

## 5. Concerns raised at intake

None (standard review).

## 6. References

[36], [41], [57], [59] and [35] support their use. [58], [51] and [56] support in part (different temperature or system). [55] supports its use only by analogy (different material, normal-state gap; abstract only). [38] supports the tip-gating statement; the height test it used is not applied here. Sun et al. (2016) on spin-selective Andreev reflection is relevant and not cited [C-011].

## 7. Methods

Sound: spin-sensitive tips shown on a magnetic reference film; a repeated field run; lattice-phase analysis; qualitative models with linked code. Gaps: tip and sample magnetization not separated; energy resolution coarser than the splitting; no model-data overlays; number of objects and selection not stated; no source data in this version.

## 8. What would settle the open questions

1. Spin-resolved spectra with tip and sample moments set independently (all four orientations), with off-defect references. Smallest set for I-1, I-3, I-4.
2. Tip-height (transmission) dependence at both maxima of the buried object and along step-edge line B. Smallest set for I-2, I-4.
3. Superconducting-tip spectra to resolve the step-edge peaks.
4. Several buried objects, edges and bends, with counts.
5. Model-data overlays with parameters; deposited spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: near-zero states that could pass for Majorana modes | established |
| F-02: SP-STS shows edge and line-defect states are trivial YSR | established in part |
| E-01: zero-bias states without surface defects | established |
| E-09: those zero-bias states are not Majorana states | established in part |
| D-07: bend states from coupled impurities, not a Majorana mode | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Samples and Tc | 1 | Supported | none | Medium |
| A-02 | Three defect types seen | 1 | Supported | none | High |
| A-03 | Origin of the impurities | 2 | Unsupported | Minor | Medium |
| A-04 | Type II line defect is narrower and taller | 1 | Supported | none | High |
| A-05 | Which profile is narrowest and tallest | 1 | Supported | none | High |
| A-06 | Tip spin direction can be switched | 2 | Supported | none | Medium |
| B-01 | Two spectral types at the step | 1 | Supported | none | High |
| B-02 | Pair along A stays at fixed energy | 1 | Supported | none | High |
| B-03 | The zero-bias peak splits | 2 | Partially Supported | Major | Medium |
| B-04 | Splitting is from two YSR states, not an MBS | 3 | Partially Supported | Major | Medium |
| B-05 | Two-Lorentzian model matches the spectra | 1 | Partially Supported | Minor | High |
| B-06 | Two-impurity model reproduces the spatial distribution | 2 | Partially Supported | Minor | High |
| B-07 | Two couplings imply more than one impurity | 2 | Unsupported | Minor | High |
| B-08 | Edge zero-bias weight is from edge YSR states | 2 | Unsupported | Major | Medium |
| B-09 | Topological edge states are ruled out | 2 | Partially Supported | Minor | Medium |
| B-10 | Andreev bound states are excluded | 2 | Unsupported | Minor | Medium |
| B-11 | Not several packed peaks | 2 | Unsupported | Minor | Medium |
| C-01 | No dispersing mode along the wrinkle | 2 | Partially Supported | Minor | Medium |
| C-02 | No adatoms at the spot | 1 | Supported | none | Medium |
| C-03 | Symmetric peaks compatible with YSR | 1 | Supported | none | Medium |
| C-04 | Wrinkle weight comes from magnetic impurities | 2 | Unsupported | Major | Medium |
| C-05 | Gap fills at the bend | 1 | Supported | none | High |
| C-06 | No systematic dependence along the bend | 1 | Supported | none | High |
| C-07 | Lattice phase shift | 2 | Supported | none | Medium |
| C-08 | Shift far below π, so look beyond a Majorana mode | 2 | Supported | none | Medium |
| D-01 | Spin contrast within ±0.8 mV | 2 | Supported | none | Medium |
| D-02 | Polarization sign reverses with energy | 2 | Supported | none | Medium |
| D-03 | Enhanced in-gap DOS is from interacting magnetic impurities | 3 | Supported | none | Low |
| D-04 | Off-zero crossing is additional evidence | 2 | Unsupported | Minor | Medium |
| D-05 | Ensemble model fills the gap like the data | 2 | Partially Supported | Minor | Medium |
| D-06 | Model qualitatively simulates the spin spectra | 2 | Partially Supported | Minor | Medium |
| D-07 | Flat DOS at the bend is from coupled impurities, not a Majorana mode | 3 | Partially Supported | Major | Medium |
| E-01 | Ring of zero-bias weight without surface defect | 2 | Supported | none | High |
| E-02 | Width of the zero-bias peaks | 1 | Partially Supported | Cosmetic | High |
| E-03 | Shift along line C only | 2 | Supported | none | High |
| E-04 | Shift means point 1 is probably not an MBS | 3 | Partially Supported | Major | Medium |
| E-05 | Magnetic response at point 1 only | 2 | Supported | none | Medium |
| E-06 | Point 2 may not be a spin-polarized MBS | 2 | Supported | none | Medium |
| E-07 | Point 2 is a deeper defect | 2 | Unsupported | Minor | Medium |
| E-08 | Spin polarization at zero bias is not proof of an MBS | 2 | Supported | none | Medium |
| E-09 | None of these zero-bias peaks is an MBS | 3 | Partially Supported | Major | Medium |
| F-01 | Near-zero states that could be mistaken for MZMs | 1 | Supported | none | High |
| F-02 | Step-edge and line-defect states are trivial YSR, shown by SP-STS | 3 | Partially Supported | Major | High |
| F-03 | Spin-dependent studies are important | 1 | Supported | none | Medium |
| F-04 | Source data are provided | 1 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jeon et al. 2017 | full_text | confirmed |
| C-002 | Kawakami & Hu 2015 | full_text | confirmed |
| C-003 | Wang et al. 2021 | full_text | confirmed |
| C-004 | Chatzopoulos et al. 2021 | full_text | confirmed |
| C-005 | Mesaros et al. 2024 | full_text | corrected |
| C-006 | Wang et al. 2020 | full_text | confirmed |
| C-007 | Wang et al. 2018 | full_text | confirmed |
| C-008 | Wang et al. 2016 | abstract | confirmed |
| C-009 | Li et al. 2024 | full_text | confirmed |
| C-010 | Machida et al. 2019 | full_text | confirmed |
| C-011 | Sun et al. 2016 | full_text | confirmed |
| C-012 | Chen et al. 2022 | abstract | confirmed |

## Appendix C: Limits of this review

- Sources were read as arXiv preprints; published versions were not opened. Refs. [55] and [49] were read as abstracts only.
- Textbook points on Andreev bound states and Majorana hybridization are not verified; no Major finding rests on them alone.
- The paper's raw data and model code were not run; values were read from figures.
- Background references were not all checked.
