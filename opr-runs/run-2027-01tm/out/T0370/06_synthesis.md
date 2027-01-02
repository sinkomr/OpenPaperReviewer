# Review of "Uncovering surface states of the Dirac semimetal BaMg2Bi2"

| | |
|---|---|
| Paper | arXiv:2512.05886v1 |
| Notices on the paper | none found on the arXiv page, which lists a published version (Phys. Rev. B 113, 035148) that was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports ARPES on BaMg2Bi2 at several photon energies and both linear polarizations, compares it with bulk and slab DFT, and concludes that it has found topologically trivial surface states. The photoemission data set is broad and useful. The surface-state observation is only partly established: along Γ–K one branch lies outside the computed bulk bands and near a computed surface band, but nothing shows it is independent of kz, and along Γ–M the computed surface states have no measured counterpart. The bulk comparison also needs redoing, because the photon energies labelled Γ, A, Γ cannot be those planes and the Γ–M/Γ–M′ curves violate time-reversal symmetry at the planes named. The statement that earlier ARPES was limited to high photon energies is contradicted by the cited study.

**In plain language.** The authors shine light on a crystal and measure the electrons that come out. They say some signals come from electrons living only on the surface. One such signal is a reasonable candidate, but the tests that would rule out electrons in the bulk are not shown, and in one direction the computer prediction does not line up with the data.

## 2. What the paper establishes

- A C3-protected Dirac semimetal picture consistent with earlier work, with the nodes near Γ (A-01, A-02).
- Crystals grown by a standard flux route (B-01).
- A photon-energy series, 75–115 eV, in two polarizations along two directions after a 20 K cleave (Figs. S1–S2): dispersive hole bands, with polarization- and energy-dependent weight beyond single bulk curves (B-07, B-08, in narrowed form).
- kz broadening is a plausible source of much of the diffuse weight (C-01, narrowed).
- At 75 eV along Γ–K (clearest in LV) a branch lies outside the computed bulk continuum and close to a computed slab band: a candidate surface state (D-01, D-02, in narrowed form).
- Earlier work supports superconductivity below about 5 K (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: A candidate surface state, not a demonstrated one (D-01, D-02)

Momentum maxima read by this review from the data half of Fig. 4 (75 eV, ±0.03 1/Å) show, along Γ–K in LV, a branch at 0.33, 0.40, 0.46, 0.51 1/Å from −0.3 to −0.6 eV. It is outside the drawn bulk continuum (0.27–0.39) and near a slab band (0.39–0.52). This supports the authors. The LH edge down to −0.4 eV and the Γ–M edge stay at the continuum boundary. Along Γ–M the inner slab band is 0.12–0.15 1/Å or more further out, with no feature there. No test of kz independence and no termination or surface-sensitivity control is presented, and a DFT error in the outer bulk band is not excluded (the overlays already need a 0.22 eV shift).

![Slab states mirrored onto Γ–K data](figures/fig4a_lv_mirrored.png)

*Γ–K, LV: slab bands (red) and outer edge of the projected bulk bands (yellow) mirrored onto the measured half. A weak branch lies beyond the yellow line. From Fig. 4(a) of De Vita et al., arXiv:2512.05886v1; CC BY 4.0; cropped, curves mirrored and recoloured, axes redrawn.*

![Slab states mirrored onto Γ–M data](figures/fig4b_mirrored.png)

*Γ–M, LH: the slab bands (red), mirrored onto the measured half, follow no feature. From Fig. 4(b) of the same paper; CC BY 4.0; cropped, curves mirrored and recoloured.*

What would resolve it: MDC-fitted dispersion of the Γ–K branch at every photon energy, with projected bulk and slab bands on one stated energy zero, showing that it does not move with kz.

#### I-2: The kz assignment is inconsistent (B-03, B-07)

With a free-electron final state [C-004], 75→85→95 eV covers 0.33–0.37 and 0.64–0.71 of a Brillouin-zone period (V0 10–20 eV, c 7.8–8.32 Å, assumed ranges), not 0.5 and 1.0. The curves on the "A" panel match the paper's own Γ–A calculation at about 0.6–0.65 of the way to A, not at A, and the 95 eV panel carries the Γ curves. The earlier study placed A at 90 eV [C-001]. The 85 eV curves may be right with a wrong label; the 95 eV comparison is not, and its maxima at −0.85 and −1.75 eV lie near bulk tops at 0.6 of Γ–A. Relatedly, the Γ–M and Γ–M′ curves differ in Γ-labelled panels, which symmetry forbids (B-05, Minor). Resolution: fit V0 from the existing series and recompute every overlay.

#### I-3: The topology statement conflicts with the abstract and the cited study (A-03)

The paper cites Takane et al. for BaMg2Bi2 being topologically trivial. That study attributes the Dirac point to bulk band inversion [C-001], and the paper's abstract says non-trivial. A trivial surface state would not make the bulk trivial.

#### I-4: Kz broadening and reconciliation are asserted more strongly than shown (C-01, E-03)

Fig. 3 is an unweighted projection at one photon energy, not a photoemission simulation, and no earlier experiment–theory discrepancy is specified.

#### I-5: Slab model underspecified and triviality count incomplete (D-03, D-07)

Termination, relaxation, functional and selection threshold are not given, and the "24 atomic layers" matches the drawing in Fig. S3 only under an unstated way of counting; the two faces of the drawn slab differ. The even-crossing argument needs a path between time-reversal-invariant momenta with a bulk gap [C-003]; the gap closes at Γ, and the energy zero differs between Fig. 4 and Fig. S4.

## 4. Minor and cosmetic points

- A-01: Dirac points lie on Γ–A near Γ.
- A-04: the cited study used 70–110 eV for its near-E_F data, the same range as here, so earlier work was not limited to high photon energies [C-001].
- B-04: Fig. 2 covers about two thirds of a kz period; the supplementary series covers more than one.
- B-05: Γ–M and Γ–M′ bulk curves cannot differ at Γ.
- B-02: resolution "better than 10 meV" is not demonstrated.
- B-06: theory is shifted by 0.22 eV without saying so.
- B-08: persistence of weight does not show it is a new intrinsic state.
- C-02: vacancy and correlation broadening is unsupported.
- D-04: the (001) surface keeps point group 3m, not one operation.
- D-05: visibility in LH and LV does not imply both orbital characters.
- D-06: Fig. S4 is along Γ–M and cannot show splitting at K.
- D-08, E-02: mechanism and superconductivity link are speculation.
- Fig. 2: a panel in the LH column is labelled LV; broken axis label; "2×LH−LV" unexplained.

## 6. References

[13] contradicts two of the paper's uses and supports the Dirac picture. [12] supports the superconductivity statement (read as preprint). [22] supports the crossing logic only in part. [21] was not read.

## 7. Methods

Acquisition is sound and the supplementary series is informative. Gaps: no stated V0 or c; unstated energy shift; no peak analysis; slab and functional details missing; no data statement or sample/cleave count.

## 8. What would settle the open questions

1. MDC peaks of the Γ–K branch versus hν with projected bulk and slab bands on one energy zero (resolves I-1; smallest set, with item 2).
2. Fitted V0 and recomputed bulk overlays (I-2).
3. Relaxed slab calculations for each plausible termination with layer-resolved weights and input files (I-1, I-5).
4. Surface aging or K-dosing dependence of the edge.
5. Bulk parity invariants with GGA and a hybrid functional.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-07: several bands neither in DFT nor earlier work | established in part |
| C-01: filling from kz broadening | established in part |
| D-01: surface states observed | established in part |
| D-02: slab calculation captures the features | established in part |
| D-07: surface states trivial | established in part |
| E-03: reconciles earlier discrepancies | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dirac cone at zone centre | 1 | Partially Supported | Minor | High |
| A-02 | Sr insulator, Ba non-trivial | 1 | Supported | none | High |
| A-03 | BaMg2Bi2 topologically trivial | 2 | Contradicted | Major | Medium |
| A-04 | earlier ARPES at high energies only | 1 | Contradicted | Minor | High |
| B-01 | flux growth | 1 | Supported | none | Medium |
| B-02 | 10 meV resolution | 1 | Cannot Evaluate | Minor | Medium |
| B-03 | 75/85/95 eV = Γ/A/Γ | 2 | Contradicted | Major | High |
| B-04 | one full kz period | 1 | Contradicted | Minor | High |
| B-05 | Γ–M and Γ–M′ curves | 1 | Contradicted | Minor | High |
| B-06 | calculations follow data | 1 | Partially Supported | Minor | High |
| B-07 | extra bands | 2 | Partially Supported | Major | Medium |
| B-08 | persistence excludes matrix elements | 1 | Partially Supported | Minor | Medium |
| C-01 | kz broadening explains filling | 2 | Partially Supported | Major | Medium |
| C-02 | vacancies and correlation | 1 | Unsupported | Minor | Medium |
| D-01 | surface states observed | 2 | Partially Supported | Major | Medium |
| D-02 | slab captures features | 2 | Partially Supported | Major | Medium |
| D-03 | surface localization | 1 | Partially Supported | Major | Medium |
| D-04 | one symmetry at surface | 1 | Contradicted | Minor | High |
| D-05 | orbital inference from LH/LV | 1 | Unsupported | Minor | High |
| D-06 | spin splitting in Fig. S4 | 1 | Partially Supported | Minor | High |
| D-07 | even crossings, trivial | 2 | Partially Supported | Major | Medium |
| D-08 | charge redistribution origin | 1 | Unsupported | Minor | High |
| E-01 | 2D superconductivity below 5 K | 1 | Supported | none | High |
| E-02 | surface states help superconductivity | 2 | Unsupported | Minor | High |
| E-03 | reconciles discrepancies | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takane et al., Sci. Rep. 11, 21937 (2021) | full text | confirmed |
| C-002 | Liu et al. 2022 (arXiv v1) | full text | confirmed |
| C-003 | Hasan and Kane, RMP (arXiv:1002.3895) | full text | confirmed |
| C-004 | Damascelli, arXiv:cond-mat/0307085 | full text | confirmed |
| C-005 | Damascelli, Hussain, Shen (arXiv:cond-mat/0208504) | full text | confirmed |
| C-006 | Facca et al., arXiv:2608.18729 | full text | confirmed |
| C-007 | Fu and Kane 2007 (arXiv v2) | full text | confirmed |

## Appendix C: Limits of this review

- The published journal version was not read; findings apply to arXiv v1.
- Momenta from figures were read from the figure images, not raw data (about ±0.03 1/Å, ±0.04 eV).
- The photon-energy series (Figs. S1–S2) was not analysed for the kz dependence of the Γ–K branch.
- The kz estimate assumes a work function of 4.5 eV, V0 of 10–20 eV and c of 7.8–8.32 Å; no measured c for BaMg2Bi2 was opened (8.32 Å is a relaxed DFT value [C-006]).
- No calculation was rerun.
- Figures of the outside sources were not viewed. Preprints were read for [12], [22] and the method sources.
- [21] and several background references were not read; the [15] and [21] records and those without identifiers were not checked. No statement of this review rests on them. The checklist benchmark for slab practice is unverified judgement.
