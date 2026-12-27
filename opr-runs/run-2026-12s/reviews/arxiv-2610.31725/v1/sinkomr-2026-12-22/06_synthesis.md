# Review of "Phonon evidence for a partial, re-entrant spin reorientation near room temperature in LaFe1−xNixO3"

| | |
|---|---|
| Paper | arXiv:2610.31725v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ZFC susceptibility features near 286 K in LaFeO3 and 323 K in LaFe0.9Ni0.1O3, finds that Raman shifts of several modes depart together from an anharmonic baseline, and concludes that the Néel vector rotates partly and returns (a re-entrant reorientation) in both. The features and a shared component in the phonon shifts are in the data. The reorientation is not established: no probe of spin direction is used, and the step that would betray a complete rotation is largely removed by a baseline fitted on both sides of the window, so its exclusion rests on an untested assumption about the couplings. That baseline also uses temperatures inside the paper's own fitted anomaly windows. The ZFC features are absent from the FC curve shown.

**In plain language.** The authors infer that tiny magnets inside this material tilt and then tilt back near room temperature. They did not observe the tilt directly. The indirect signs can arise from other causes, including the way the data were processed, and these were not ruled out.

## 2. What the paper establishes

- The Ni-substituted powder is orthorhombic with crystalline grains of about 400 nm (A-01, A-05, A-06), with hysteretic loops (B-01, B-07).
- A leading principal component of the shifts stands well above an independent-noise null, and the reviewer reproduced that threshold (C-07, C-08); the Gaussian descriptions from PC1 and the global fit agree (C-10).
- The Landau treatment and the phonon-shift expressions are internally consistent (D-01, D-02, D-04), a useful template for testing reorientation against data.
- Choosing the background windows from χ(T) rather than from the Raman data, and classifying modes against DFT-assigned literature, are sound steps in intent.

## 3. Main problems

### 3.1 Critical

#### I-1: The reorientation is inferred, not shown, and the exclusion argument is incomplete (E-01, E-02, F-01, F-02)

The case rests on excluding other scenarios. A complete rotation is excluded because no phonon step is seen (§3.6). But each mode's baseline ω0 + C·f(T) is fitted to data below and above the window, so a step is absorbed into the slope and offset: in noiseless simulations of the procedure, a 10 cm−1 step leaves residuals of at most 3 cm−1 and no visible step (assumed parameters, not a fit to the authors' data). The large bump does disfavour a step-dominated rotation, but a complete rotation with |κ| comparable to or above |Λ| is fitted by the partial-rotation form about as well. The paper's |Λ| > |κ| is a heuristic (E-02, Major). Complete and incipient models are not fitted to the broad response. LaFeO3 single crystals measured by neutrons at 300 K show G∥a spin waves with a finite anisotropy gap [C-001]; the paper's ceramic could differ, but this is not shown. Magnetostructural coupling produces phonon and magnetization anomalies in other orthoferrites without any transition [C-005]. The paper's cautious wording and its call for neutron diffraction do not carry through to the novelty and probe claims (F-01, F-02), which depend on the reorientation. **Resolve with:** temperature-dependent neutron diffraction or 57Fe Mössbauer on the same powders, and a joint baseline-plus-response fit.

### 3.2 Major

#### I-2: The magnetization anomaly is not shown to be a property of the samples (B-02, B-03, B-04, B-05, E-07)

Fig. 4a shows the dips near 290 and 322 K on the 5 kOe ZFC curve and none on FC. At other fields only ZFC is shown, with very narrow spikes; no repeat or empty-holder run is reported. Field-independent temperatures do not separate a real feature from a sweep artefact. The "fourfold enhancement" compares the 323 K dip of one sample with the 286 K dip of the other, while the doped sample also has a dip near 288 K. "K1 dips slightly below zero" presupposes the reorientation and needs a large loss of anisotropy that is not measured [C-001]. **Resolve with:** ZFC/FC repeats on both compositions, two sweep rates, holder background.

#### I-3: The baseline overlaps the anomaly it is meant to measure (C-04, C-05)

Baseline data are T < 250 K and > 310–315 K (x = 0) and < 275 and > 340 K (x = 0.1). The fitted windows are 214–350 K and 242–339 K. The statement that the anomaly does not influence its baseline is contradicted by these numbers, and the noise estimate is affected too. **Resolve with:** a joint fit, over a wider temperature range.

#### I-4: The phonon anomaly is established only in a weaker form (C-06, C-11)

Some modes co-vary, but no per-peak uncertainty, calibration line, cooling run or peak-fit stability test is given, several strong contributors sit in overlapped bands, and PC1 holds 62 % and 44 % of the variance. **Resolve with:** published spectra and errors, a reference line, PC2 and residuals.

#### I-5: Quantities in the abstract are not traceable or rest on thin attribution (E-08, E-09)

"116 to 84 K" appears nowhere in the body; Table 3 gives full widths of 112–136 and 82–97 K. The narrowing is 54 ± 21 K from I(T) and 15 ± 8 K from PC1. The 262 K feature coincides with the hematite Morin range, so "consistent with" holds as a temperature match (hematite phonons are anomalous there [C-009]), but how a trace below XRD detection shifts perovskite phonons by several cm−1 is not shown. **Resolve with:** a stated estimator with uncertainties after a joint baseline fit, and a hematite-free control.

## 4. Minor and cosmetic points

- A-02: angle differences hold only against the authors' own pristine refinement, with no uncertainties.
- A-03: the B–O2 values "reported there" are the authors' x = 0 column; the neutron values (2.005, 2.01 Å) are more equal than the doped pair.
- A-04: 0.69 nm is the fit error on the size centre, not the standard deviation.
- A-07: hematite identification rests mainly on one line.
- B-06: instrumental causes are missing from the exclusion argument.
- B-08: the hematite χ feature peaks at 272 K, not 264 K.
- C-02: order of mode selection cannot be checked.
- C-03: the second-order sums miss by 19–23 cm−1.
- C-09: the largest shift is B1g(4), about −14 cm−1 (3 %), not Ag(6) at 2 %.
- D-03: |Λ| > |κ| is a heuristic.
- D-05: K2 is not a LaFeO3 value; neutron anisotropy is far larger.
- D-06: G∥a, F∥c are Pbnm axes; the paper uses Pnma.
- E-03: the dip at 288 K undercuts the position argument against wobbling; the paper's size argument still disfavours it.
- E-04, E-05, E-06: fits describe but do not discriminate; χ positions are not predicted; width argument is incomplete.
- E-11: the fit gives no rotation size (App. A.3), so "enlarging the rotation" is unsupported.
- Text: "Appendix ??" (p. 6); "the difference curve shows the systematic deviations"; a duplicated sentence in §3.3; PC1 axes labelled cm−1; mode labels B1g(1)/B3g(3) in Fig. 7 legends against B2g(1)/B3g(5) elsewhere.

## 6. References

[38] supports the mode values quoted [C-002]. [22] supports a re-entrant behaviour only in part: its upper transition is at the Néel temperature, in a Tb compound [C-004]. [20] concerns YFe1−xMnxO3 but sits in a sentence on Tb compounds; it is precedent for reorientation without a magnetic rare earth [C-003]. [39] and [40] could not be judged from abstracts [C-005, C-006]; [39] has a correction to its acknowledgements [C-007]. [14] was read only as an abstract, so the K2 values and the Co–YFeO3 statement are unchecked [C-008]. [30], the source of the pristine data, was not read. Not cited and relevant: the LaFeO3 neutron study [C-001].

## 7. Methods

Sound: low-power sub-gap excitation; loops and three fields; explicit mode classification; a simulated null for PC1; a clear derivation. Gaps: no FC reproduction or holder run for the χ features; no Raman calibration, repeat or per-peak errors; a baseline that overlaps the signal and absorbs steps; model choice without fitted comparison; data only on request and no code.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Neutron diffraction or Mössbauer across 200–400 K on the same powders.
2. Joint baseline and response fit of all modes for all three scenarios, with χ² comparison.
3. ZFC, FC and repeat magnetometry with an empty-holder run.
4. Raman with a reference line, on warming and cooling, with spectra and errors deposited.
5. A phase-pure LaFeO3 control without hematite, and a known reorienting crystal run through the same pipeline.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: magnetic anomalies at 285.6 and 323 K | established in part |
| B-04: fourfold enhancement with Ni | established in part |
| C-06: correlated deviations of 12 modes | established in part |
| C-11: common temperature-dependent response | established in part |
| E-01: partial re-entrant reorientation | not established |
| E-08: interval narrows from 116 to 84 K | established in part |
| E-09: 262 K feature from hematite Morin transition | established in part |
| F-01: reorientation without magnetic rare earth | not established |
| F-02: phonons as probe of anisotropy | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Orthorhombic phase | 1 | Supported | none | Medium |
| A-02 | B-O-B angles | 1 | Partially Supported | Minor | Medium |
| A-03 | Less distorted octahedra | 1 | Contradicted | Minor | High |
| A-04 | Particle size spread | 1 | Contradicted | Minor | High |
| A-05 | EDS composition | 1 | Supported | none | High |
| A-06 | Crystallinity | 1 | Supported | none | Medium |
| A-07 | Trace hematite | 1 | Partially Supported | Minor | Low |
| B-01 | Hysteresis loops | 1 | Supported | none | Medium |
| B-02 | Magnetic anomalies near room temperature | 2 | Partially Supported | Major | Medium |
| B-03 | Anomaly is intrinsic and field independent | 2 | Unsupported | Major | Medium |
| B-04 | Fourfold enhancement with Ni | 2 | Partially Supported | Major | Medium |
| B-05 | Ni modifies the Fe sublattice anisotropy | 2 | Unsupported | Major | Medium |
| B-06 | Domain walls and blocking | 1 | Partially Supported | Minor | Medium |
| B-07 | Weak irreversibility | 1 | Supported | none | Medium |
| B-08 | 264 K feature | 1 | Partially Supported | Minor | Medium |
| C-01 | Nonresonant, bulk probe | 1 | Supported | none | Low |
| C-02 | Mode selection | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Second-order assignments | 1 | Partially Supported | Minor | Medium |
| C-04 | Baseline independent of the anomaly | 2 | Contradicted | Major | High |
| C-05 | Return to baseline on both sides | 2 | Unsupported | Major | High |
| C-06 | Correlated deviations of 12 modes | 2 | Partially Supported | Major | Medium |
| C-07 | PC1 significance | 1 | Supported | none | Medium |
| C-08 | PC1 shape for doped sample | 1 | Supported | none | High |
| C-09 | Largest shift and volume argument | 1 | Contradicted | Minor | High |
| C-10 | Gaussian analysis agreement | 1 | Supported | none | High |
| C-11 | Common temperature-dependent response | 2 | Partially Supported | Major | Medium |
| D-01 | Landau free energy | 1 | Supported | none | High |
| D-02 | Phonon shift expression | 2 | Supported | none | Medium |
| D-03 | Step expected for complete rotation | 2 | Partially Supported | Minor | Low |
| D-04 | Correlation of basis functions | 1 | Supported | none | High |
| D-05 | Wobbling needs small regions | 2 | Partially Supported | Minor | Medium |
| D-06 | Spin configuration convention | 1 | Partially Supported | Minor | High |
| E-01 | Partial re-entrant reorientation | 3 | Unsupported | Critical | High |
| E-02 | No step, so no complete rotation | 3 | Unsupported | Major | High |
| E-03 | Wobbling excluded for doped sample | 2 | Unsupported | Minor | Medium |
| E-04 | Partial rotation describes both | 2 | Partially Supported | Minor | Medium |
| E-05 | Magnetization anomaly positions | 2 | Unsupported | Minor | Medium |
| E-06 | Width reflects slowly varying K1 | 2 | Unsupported | Minor | Medium |
| E-07 | K1 dips slightly below zero | 2 | Unsupported | Major | Medium |
| E-08 | Narrowing of the interval | 2 | Partially Supported | Major | Medium |
| E-09 | 262 K feature and hematite | 2 | Partially Supported | Major | Medium |
| E-10 | No prior bulk reorientation | 1 | Supported | none | Medium |
| E-11 | Ni enlarges the rotation | 2 | Unsupported | Minor | High |
| F-01 | Reorientation without magnetic rare earth | 3 | Unsupported | Critical | Medium |
| F-02 | Raman as a probe of anisotropy | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Park et al., arXiv:1705.09441 | full_text | confirmed |
| C-002 | Weber et al. 2016, arXiv:1609.07987 | full_text | confirmed |
| C-003 | Mandal et al. 2011 | abstract | confirmed |
| C-004 | Mali et al. 2020 | abstract | confirmed |
| C-005 | Vilarinho et al. 2022 | abstract | confirmed |
| C-006 | Weber et al. 2022 | abstract | confirmed |
| C-007 | Vilarinho et al. correction 2023 | abstract | confirmed |
| C-008 | Belov et al. 1976 | abstract | confirmed |
| C-009 | Pattanayak et al. 2021 | abstract | confirmed |
| C-010 | Maity et al. 2026, J. Alloys Compd. 1077, 189520 (ref. [30]) | metadata | unverified |
| C-011 | Mali et al. 2022, Phys. Rev. B 105, 214417 (ref. [19]) | metadata | unverified |

Checklist benchmark papers listed in the method's core cards were not used as evidence for any verdict.

## Appendix C: Limits of this review

- Raw spectra, peak-fit tables and magnetization files are not available; plot values carry reading uncertainty.
- The step-absorption result is a simulation with assumed parameters and an assumed temperature grid of 27 points, not a reanalysis.
- [14], [39], [40] were read as abstracts only; [19] and [30] only as bibliographic records [C-010, C-011]; most other references were not checked. No finding rated Critical or Major rests on the unread sources.
- Publisher pages for several cited works could not be reached.
- No supplementary material exists.
