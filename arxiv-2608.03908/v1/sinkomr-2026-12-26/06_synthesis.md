# Review of "Thermodynamic phase transition, pairing symmetry and Fermi surface topology in Ruddlesden-Popper nickelate films"

| | |
|---|---|
| Paper | arXiv:2608.03908, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on La2PrNi2O7 films, chiefly on NdAlO3. The spectra establish a gap of about 16 meV with coherence peaks at 10 K at a zone-diagonal Fermi momentum, which shrinks on warming and is not resolved at 70 K and above, and bands at the α, β and γ positions whose β part changes with substrate. The headline thermodynamic claim does not stand. The specific heat obtained from the measured intensity (Fig. 3c) shows no jump: just below the 60 K onset it is slightly under its value at 80 K. The large jump in Fig. 3e is a BCS calculation from the measured gap values, not a measurement. The symmetry and pseudogap statements hold only in narrower forms: one momentum does not establish a nodeless gap or prefer s±, and the gap remains finite at temperatures where the film is still resistive.

**In plain language.** The authors looked at electrons in a thin superconducting nickel-oxide film using light. They clearly see an energy gap at low temperature. They say they also found the heat-capacity signature of a superconducting phase transition, but no heat was measured, and the version drawn from their measured intensity does not show it.

## 2. What the paper establishes

- A gap with coherence peaks and back-bending, about 16 meV at 10 K on the diagonal (B-01, B-02), shrinking on warming and unresolved at 70-90 K (B-03).
- Bands at the α, β and γ positions in the NdAlO3 film (A-03), with strain and transport values that agree with the cited growth study (A-01, A-02, E-01).
- A β sheet that changes across four substrates, clearest at the tensile end (E-03).
- Done well: the strain series covers -2.14 % to +0.91 % with one composition; films are moved to the spectrometer cold in vacuum; the paper states that its specific-heat relations are inexact under strong correlation.

## 3. Main problems

### 3.1 Critical

#### I-1: The specific-heat jump and thermodynamic evidence are not in the data (D-03, D-05, D-07)

Read from Fig. 3c, γsDOS/γ(80 K) is 0.69, 0.78, 0.835, 0.90, 0.955, 1.06, 1.00 at 15, 25, 35, 45, 55, 65, 80 K. A superconducting transition gives an excess below TC over the normal-state value; here the 55 K point is below it and the only excess is 6 % at 65 K, with no error bar. That point comes from the 60-70 K interval, so it could belong to the onset within the 10 K sampling, but one unreplicated point is not a resolved jump. The same γ is still 0.69 of normal at 15 K, where a fully gapped state would be near zero. The paper's second route, Fig. 3e, gives 3.55 at 55 K, 3.7 times the first at that temperature. Fig. 3e is computed from the gap values of Fig. 2c with a BCS density of states; this review reproduced it from those values and the Methods formulae. It therefore carries no information beyond the gap, and its peak depends on the 60 K gap of 5 ± 5 meV. No heat capacity is measured. The method being followed sums over the Brillouin zone and finds a prominent peak [C-001]; this paper uses one cut.

![Panels b to e of Figure 3](figures/fig3_panels_b-e.png)

*What to look at: the blue curve in c (from measured intensity) has no jump of the kind the curve in e (computed from the gap) shows. From Fig. 3 of Miao et al., arXiv:2608.03908v1; cropped to panels b-e.*

**What would resolve it:** calorimetry, or an entropy summed over all sheets with uncertainties.

### 3.2 Major

#### I-2: No pseudogap and a gap opening at TC (B-04, B-05, B-06, D-06)

The gap is 12.8 meV at 50 K and 13.8 meV at 40 K. The film reaches zero resistance only at 33-38 K and screens magnetically only below about 20 K [C-003], so "TC" in these statements is the 60 K onset, a crossover. Fig. 3b has already lost 16 % of its total change by 70 K. A related study by an overlapping group found a pseudogap with a spectral-weight test on another film [C-002]; that test is not applied here. "Without any possible competing order" and "fluctuation is absent" have no measurement behind them; the two cited X-ray studies concern spin-density-wave suppression in other films [C-005, C-006]. What stands: no resolved gap at 70 K and above at one momentum.

#### I-3: Nodeless, not d-wave, s± (C-01, C-02, C-03)

The gap is shown at one diagonal momentum on one band, and the paper does not say whether it is α or β. That does disfavour d_x2-y2, which must vanish on the diagonal on every band, and this is the alternative the paper frames (p. 3). It does not test d_xy, which is large on the diagonal, or nodes elsewhere, and a gap magnitude cannot distinguish s± from s++. Full angle dependence exists for related films [C-002] but is not measured here.

#### I-4: The density-of-states drop and the computed jump (D-02, D-04)

The "sudden drop" is one temperature interval (60-70 K), above the onset, without error bars or repeats. The computed γ maximum moves from 55 K (height 4.3) to 65 K (height 3.4) across the error bar of the 60 K gap.

#### I-5: γ pocket in all films, and what follows from it (E-02, F-01)

All four films show weight near EF at the γ momenta. A Fermi crossing is not demonstrated with EDCs, and no γ-sensitive map is shown for three of the four. Other growth and doping routes place this band about 70 meV below EF [C-009, C-010], while a SrLaAlO4 study sees it cross [C-008].

#### I-6: Substantial hole doping (E-05)

No electron count is given, and the LSAT β contour in Fig. 4m lies on the bulk one. The growth paper reports an electron-like Hall coefficient for the NdAlO3 film [C-003].

## 4. Minor and cosmetic points

- D-01: ref. 2 reports qualitative agreement with bulk specific heat, not "the same result" [C-001].
- E-04: the γ-γ separation changes by no more than about 4 %; "moderate change" (p. 5) and "little change" (p. 6) differ.
- E-06: the calculation is stated for La3Ni2O7 and captioned La2PrNi2O7; doping level and U are not given.
- F-02: participation of γ in pairing is not measured. F-03: "for the first time" rests on B-04. F-04: "last piece of puzzle" rests on I-1. F-05: cannot be evaluated without extended data Fig. 1.
- Fig. 4a and 4d reuse the data of Fig. 1c and 1d without saying so.

## 6. References

The deep-dives (ten references) found that refs. 23, 24, 25, 32, 34 and 35 support their use. Refs. 2, 28, 29 and 30 support narrower statements than the text makes: ref. 2 a qualitative, zone-summed agreement in overdoped Bi2212; refs. 28 and 29 suppression of spin-density-wave order in other films; ref. 30 a theoretical relation for condensation energy. All ten were read in full text, as preprints or accepted manuscripts.

## 7. Methods

The low-temperature gap measurement is sound but lacks fit parameters (Topic 1). The thermodynamic analysis uses one cut and a model transform (Topic 2). It is not said which or how many films were measured, or whether the measured piece was superconducting (Topic 3). Extended data and processing details are missing (Topic 4). The strain series shows the β evolution well; the γ crossing, doping and calculation need more (Topic 5).

## 8. What would settle the open questions

1. **(Resolves the Critical issue)** Electronic specific heat: calorimetry, or zone-summed ARPES entropy with background and linearity corrections, repeats and uncertainties.
2. Spectral weight and EDCs from 30 to 150 K in fine steps on a film whose transport is measured afterwards.
3. Gap against angle on α, β and γ; a phase-sensitive probe for the sign.
4. EDCs and γ-sensitive maps for all four films; Luttinger areas.
5. The extended data, fit parameters and spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: α, β, γ pockets, multi-orbital | established |
| B-04: superconducting state without pseudogap | established in part |
| B-05: gap opens at TC, order parameter emerges | established in part |
| C-01: nodeless behaviour | established in part |
| C-02: inconsistent with d-wave | established in part |
| C-03: s-wave (s±) supported | established in part |
| D-03: γsDOS jump at TC | not established |
| D-05: specific-heat jump demonstrates a transition | not established |
| D-07: missing thermodynamic evidence established | not established |
| E-02: γ pocket in all films | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2.14 % compressive strain | 1 | Supported |  | High |
| A-02 | Onset 60 K, zero 33 K | 2 | Supported |  | High |
| A-03 | α, β, γ pockets | 2 | Supported |  | Medium |
| B-01 | Gap 16 meV | 2 | Supported |  | Medium |
| B-02 | Coherence peaks, back-bending | 1 | Supported |  | Medium |
| B-03 | Gap shrinks on warming | 1 | Supported |  | High |
| B-04 | No pseudogap | 3 | Partially Supported | Major | Medium |
| B-05 | Gap opens at TC | 2 | Partially Supported | Major | Medium |
| B-06 | No competing order | 3 | Unsupported | Major | High |
| C-01 | Nodeless | 3 | Partially Supported | Major | High |
| C-02 | Not d-wave | 3 | Partially Supported | Major | High |
| C-03 | s± supported | 3 | Partially Supported | Major | High |
| D-01 | Same as bulk specific heat | 2 | Partially Supported | Minor | High |
| D-02 | Sudden DOS drop | 2 | Partially Supported | Major | Medium |
| D-03 | Jump in γ from DOS | 3 | Unsupported | Critical | High |
| D-04 | Jump in γ from gap | 2 | Partially Supported | Major | High |
| D-05 | Jump shows transition | 3 | Unsupported | Critical | High |
| D-06 | Fluctuations absent | 2 | Unsupported | Major | High |
| D-07 | Thermodynamic evidence | 3 | Unsupported | Critical | High |
| E-01 | SC only on NAO, SLAO | 1 | Supported |  | Medium |
| E-02 | γ pocket in all films | 2 | Partially Supported | Major | Medium |
| E-03 | β pocket changes | 2 | Supported |  | Medium |
| E-04 | γ moderate change | 1 | Partially Supported | Cosmetic | Medium |
| E-05 | Substantial hole doping | 2 | Partially Supported | Major | Medium |
| E-06 | DFT captures evolution | 1 | Partially Supported | Minor | Medium |
| F-01 | γ not one-to-one with SC | 2 | Partially Supported | Major | Medium |
| F-02 | γ participates | 2 | Unsupported | Minor | High |
| F-03 | First without pseudogap | 3 | Unsupported | Minor | Low |
| F-04 | Last piece of puzzle | 3 | Unsupported | Minor | High |
| F-05 | Electron-boson coupling | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chen, S.-D. et al. Unconventional spectral signature of Tc in a pure d-wave superconductor. Nature (2022) | full_text | confirmed |
| C-002 | Shen, J. et al. Nodeless superconducting gap and electron-boson coupling in (La,Pr,Sm)3Ni2O7 films. Science (2026) | full_text | confirmed |
| C-003 | Wang, Z. et al. Electron-like high-temperature superconductivity induced by compressive strain in La2PrNi2O7 thin films. (2026) | full_text | confirmed |
| C-004 | Yang, J. et al. Orbital-dependent electron correlation in double-layer nickelate La3Ni2O7. Nat. Commun. (2024) | full_text | confirmed |
| C-005 | Zhang, S. et al. Interlayer hybridization enables superconductivity in bilayer nickelates. (2026) | full_text | confirmed |
| C-006 | Chen, X. et al. 3dz2 orbital delocalization and magnetic collapse in superconducting (La,Pr)3Ni2O7 films. (2026) | full_text | confirmed |
| C-007 | Norman, M. R. et al. Condensation energy and spectral functions in high-temperature superconductors. Phys. Rev. B (2000) | full_text | confirmed |
| C-008 | Li, P. et al. Angle-resolved photoemission spectroscopy of superconducting (La,Pr)3Ni2O7/SrLaAlO4 heterostructures. Natl Sci. Rev. (2025) | full_text | confirmed |
| C-009 | Wang, B. Y. et al. Electronic structure of compressively strained bilayer nickelate thin film. Phys. Rev. X (2026) | full_text | confirmed |
| C-010 | Sun, W. et al. Observation of superconductivity-induced leading-edge gap in a bilayer nickelate. Nat. Phys. (2026) | full_text | confirmed |
| C-011 | Wang, X. et al. Atomically resolved intrinsic superconducting gap in (La,Pr)3Ni2O7 films. arXiv:2605.14806 (2026) | full_text | confirmed |
| C-012 | Shi, M. et al. Bulk superconductivity in quintuple-layer square-planar nickelate La6Ni5O12. arXiv:2610.20249 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Extended data Figs. 1-4, cited by the paper, are not in the v1 file, and no ancillary files or published version were found. The fits, the DOS(E) processing and the calculation could not be checked.
- No spectra were available; values were read from the figures.
- Ref. [34] carries a correction update on its record whose content was not examined. Background references without identifiers were not record-checked.
- Several sources were read as preprints or accepted manuscripts (see the citations table); the Critical findings rest on the paper's own Fig. 3.
- The general benchmark sources named on the method's checklist cards are not relied on by any finding and were not opened.
- Phase 7 results are in 07_verification.md.
