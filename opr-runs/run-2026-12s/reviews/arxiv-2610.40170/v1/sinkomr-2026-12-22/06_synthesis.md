# Review of "Coexistence of Superconductivity and Chern insulators with |C| ≥ 1 in twisted rhombohedral bilayer-trilayer graphene"

| | |
|---|---|
| Paper | arXiv:2610.40170v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports, in one twisted bilayer–trilayer graphene device (D1, 1.20°), a superconducting pocket near ν = -2 and Chern insulators with |C| = 1 and 3 on the electron side. The Chern-insulator results are well established by quantized Hall resistance, field slopes and hysteresis. The pocket is supported by temperature, current and field dependences and survives 2 T in-plane. Several stronger statements about it are not established by the posted material. The main reason is that key numbers disagree with, or go beyond, the shown data: the figure cited as an interference pattern has no oscillation, the 467 nm zero-field coherence length is at odds with that same figure, and the supplement that should carry other points is absent. The superconducting pocket itself, its midpoint Tc, the approximate BKT temperature and survival at 2 T are supported.

**In plain language.** The device shows two kinds of unusual electron behaviour when its gate voltages are changed. One, a quantized Hall effect without magnetic field, is convincingly shown. The other looks like superconductivity, but the resistance does not vanish, and some of the details claimed about it are not yet demonstrated.

## 2. What the paper establishes

- A clear transport contrast between the 2+ABC device and one 2+ABA device (A-01), with a non-interacting model that follows the trends (A-03, A-04).
- A pocket near ν = -2 with a resistance drop, critical-current peaks and millitesla suppression (B-01, B-05, B-07, B-08, B-10), with a midpoint temperature up to about 180 mK (B-02) and a V ∝ I³ region consistent with TBKT ≈ 135 mK (B-06; fit window not stated).
- At 0.4–0.6 T the pocket turns resistive, with νH − ν0 near 2 around the resistance peak (D-03).
- The pocket persists to 2 T in-plane, about six times the g = 2 Pauli field (C-06), which motivates a spin-polarized scenario (C-10). The phase map shifts with field (C-02) and shows a hysteretic lobe (C-03).
- Zero-field Chern insulators C = 3, 1 and -3 at ν = 1, 1/2 and 3 (E-01, E-02, E-03), agreeing with earlier work (E-06). This is the strongest part of the paper.
- Both phenomena occur in one device's phase diagram (F-02), making it a usable platform (F-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: No interference pattern is shown (B-09)

The abstract cites "phase-sensitive interference patterns", and the text a "Fraunhofer-like pattern" in Fig. 2e. Fig. 2e is one lobe that narrows monotonically, with no node or revival. Interference is shown by periodic critical-current oscillations [C-005]. This would be the only evidence of phase coherence, which matters because the resistance stays finite (B-03). Resolution: an Ic(B⊥) map with oscillations, or removal of the statement.

#### I-2: The coherence-length change and what is drawn from it are not established (C-07, C-09)

At 2 T, the inset of Fig. 3f gives 15.5 mT and ξ ≈ 146 nm, as stated. A zero-field ξ of 467 nm needs B⊥c = 1.5 mT. Fig. 2e, the zero-field reference the text itself cites, keeps dV/dI at or below 25 Ω at 5 mT and reaches half the normal value only near 8 mT, which would give about 200 nm. The two panels may be at different gate points, which are not stated. The conclusion that pairs are "conclusively" more tightly bound does not follow from ξ alone, with Tc and Ic reported nearly unchanged. Resolution: raw R(B⊥, T) at 0, 1 and 2 T at one gate point.

#### I-3: Two abstract statements have no data in the posting (C-08, D-04)

No figure shows Ic against B∥. The twist-angle half of the competition claim rests wholly on Fig. S12; the Methods and Figs. S1–S12 are not supplied. These are Cannot Evaluate, not judged false. Resolution: post the supplement.

#### I-4: The competing insulator and the zero-field Fermi-surface account need more than is shown (C-01, D-01, D-02, D-05)

The "correlated insulator" is a region above the top of a 400 Ω colour scale at 10 and 300 mK; no insulating temperature dependence or gap is shown (C-01), so the competition is between the pocket and a highly resistive state (D-05). At zero in-plane field, νH − ν0 is about 3.5–3.8 over much of the pocket, as stated, but rises to a divergence at its low-ν edge. A non-integer Hall filling can also come from electron and hole carriers together, which the paper itself reports from supplementary data, so partial polarization (D-02) and the broken symmetry of the parent state (D-01) are not identified. The νH − ν0 ≈ 2 seen at 0.4–0.6 T supports reconstruction at that field, not at zero field. Resolution: R(T) in the resistive region and oscillation or two-carrier analysis at the pocket.

## 4. Minor and cosmetic points

- B-03: the "approximately 20 Ω" residual holds only on part of the pocket. Fig. 2b at 15 mK reads about 15 Ω at ν = -1.9 but 35, 45, 60 and 75–80 Ω at ν = -2.1, -2.13, -2.2 and -2.25 (±5 Ω), against about 140–200 Ω at 300 mK. The paper does state a finite residual; quote it versus ν, on more than one probe pair.
- B-04: on the low-ν side Tc belongs to shallow drops and RN is not listed; the Ic dome of Fig. 2f supports the overall shape.
- A-02, B-11, C-05, E-05: evidence only in absent supplements or not shown.
- A-05: "crucial role" of rhombohedral stacking rests on one ABA device; [C-002] reports similar states with a trilayer it takes, without verification, to be Bernal.
- C-04: one oscillation period marked; g ≈ 0.95 for it.
- D-06: the novelty sentence should be set against [C-004] and [C-002].
- D-07: the U/t analogy has no bandwidths; U differs by about 9%.
- E-04: the drawn Středa lines in Fig. 4c, d are 7% shallower than C e/h divided by the density per moiré cell at 1.20°. |C| is unaffected.
- F-01: Ref. [34] as posted shows no ν = -2 insulator [C-001].
- Cosmetic: Refs. [17] and [57] are one preprint; Ref. [40] prints the author as "T. Michael", apparently a name-order error (unchecked).

## 5. Concerns raised at intake

None (standard review).

## 6. References

[34] supports the Chern comparisons but not the ν = -2 statement. [47], [24], [19] and [41] support their uses. [47] and [24] predate this paper and report closely related coexistence; [47] differs on the assumed stacking and finds the zero-field pocket slightly expanding, not shrinking, with in-plane field. [39] was read only as an abstract. Other references were not read.

## 7. Methods

Sound: Chern-state identification; the 2 T critical-field analysis; showing two Hall fitting windows. Gaps: residual resistance and phase coherence; criterion and BKT fit-window dependence; in-plane alignment not described (0.1° at 2 T is 3.5 mT); degeneracy and replication resting on absent supplements.

## 8. What would settle the open questions

1. Post the Methods, Figs. S1–S12 and source data.
2. Raw R(B⊥, T) and Ic at B∥ = 0, 1, 2 T at one stated gate point, with alignment correction.
3. Residual resistance versus ν on two probe pairs.
4. An Ic(B⊥) map showing oscillations, or drop the interference statement.
5. R(T) in the resistive region, and oscillation data at the pocket.
6. The fit of α(T) for TBKT, with its window and uncertainty.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: superconducting pocket near ν = -2 | established |
| B-02: Tc up to about 180 mK | established |
| B-06: TBKT ≈ 135 mK | established |
| C-06: survives 2 T, beyond Pauli limit | established |
| C-07: ξ from 467 to 145 nm | established in part |
| C-08: Ic barely changes | not established |
| D-01: emerges from symmetry-broken Fermi surface | established in part |
| D-04: competition tuned by twist angle | not established |
| D-05: competition with correlated insulator, tuned by D | established in part |
| E-01: C = 3 at ν = 1 | established |
| E-02: C = 1 at ν = 1/2 | established |
| E-03: C = -3 at ν = 3 | established |
| F-02: coexistence in one superlattice | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | D1 displays pronounced correlated insulating behavior near integer… | 1 | Supported | none | High |
| A-02 | Similar correlated insulating behaviors are also observed at T = 1.5… | 1 | Cannot Evaluate | Minor | High |
| A-03 | The calculated gaps qualitatively reproduce this contrast,… | 1 | Supported | none | Medium |
| A-04 | 2+ABC exhibits an enhanced DOS on the electron-doped side at positive… | 2 | Supported | none | Medium |
| A-05 | These observations agree well with the previous reports with larger… | 2 | Partially Supported | Minor | Medium |
| B-01 | We observe evidence of a SC pocket near v = -2 for a small range of… | 2 | Supported | none | Medium |
| B-02 | with a SC critical temperature maximized around 180 mK | 2 | Supported | none | Medium |
| B-03 | Note that there is a small finite resistance of approximately 20 Ω in… | 2 | Partially Supported | Minor | High |
| B-04 | The SC transition exhibits a dome-shaped profile across the pocket… | 2 | Partially Supported | Minor | Medium |
| B-05 | characteristic nonlinear differential resistance dVxx/dI curves… | 2 | Supported | none | High |
| B-06 | We observe a Berezinskii–Kosterlitz–Thouless (BKT) transition… | 2 | Supported | none | Medium |
| B-07 | its recovery to linear metallic state at T > 250 mK | 1 | Supported | none | High |
| B-08 | a critical B⊥ on the millitesla scale and characteristic… | 2 | Supported | none | High |
| B-09 | a signature of phase-sensitive interference patterns | 2 | Unsupported | Major | High |
| B-10 | the critical current shares a dome structure that resembles the… | 1 | Supported | none | Medium |
| B-11 | A similar SC pocket was also observed in device D3 (2+ABC with θ =… | 2 | Cannot Evaluate | Minor | High |
| C-01 | a correlated insulator in proximity at v = -2 for D/ε0 < -0.04 V/nm,… | 2 | Partially Supported | Major | Medium |
| C-02 | By applying an in-plane magnetic field B// = 2 T, the insulator… | 2 | Supported | none | Medium |
| C-03 | Sweeping either the top- or bottom-gate voltage across the boundary… | 2 | Supported | none | High |
| C-04 | Inside the metallic region, the oscillations extracted after… | 2 | Partially Supported | Minor | Medium |
| C-05 | the frequency peak at fν = 1/4 [Fig. S8(d) and S8(f)] supports a… | 2 | Cannot Evaluate | Minor | High |
| C-06 | The characteristic SC evidence persists in in-plane magnetic fields… | 2 | Supported | none | Medium |
| C-07 | in which ξGL decreases from 467 nm at B// = 0 to 145 nm at B// = 2 T. | 3 | Partially Supported | Major | Medium |
| C-08 | whereas the critical current Ic barely changes. | 2 | Cannot Evaluate | Major | High |
| C-09 | The observations conclusively indicate more tightly bound Cooper… | 3 | Unsupported | Major | Medium |
| C-10 | motivate a scenario of a spin-polarized superconductivity. | 2 | Supported | none | Medium |
| D-01 | emerges from a symmetry-breaking Fermi surface near v = -2 and D = 0 | 2 | Partially Supported | Major | Medium |
| D-02 | At \|B⊥\| < 0.1 T and B// = 0, vH -v0 in the SC pocket is around 3.5… | 2 | Partially Supported | Major | Medium |
| D-03 | the SC pocket evolves into an incipient correlated insulator with a… | 2 | Supported | none | Medium |
| D-04 | As the twist angle θ increases from 1.20° to 1.31°, a correlated… | 2 | Cannot Evaluate | Major | High |
| D-05 | we observe a competition between superconductivity and a correlated… | 2 | Partially Supported | Major | Medium |
| D-06 | Unlike previous studies in RMG, we observe a competition between… | 2 | Partially Supported | Minor | Medium |
| D-07 | the θ-dependent competition between SC and correlated insulator is… | 2 | Unsupported | Minor | Medium |
| E-01 | the observation of a Chern insulator with C = 3 at v = 1,… | 2 | Supported | none | High |
| E-02 | we also identify a symmetry-breaking Chern insulator with C = 1 at v… | 2 | Supported | none | High |
| E-03 | we also observe a Chern insulator with C = -3 at v = 3 [Fig. 4(b)] | 2 | Supported | none | High |
| E-04 | Dashed lines are following the Streda’s formula (∂n/∂B⊥ = C·e/h) and… | 1 | Partially Supported | Minor | High |
| E-05 | Similar Chern insulating states are also observed in devices D3-D5. | 2 | Cannot Evaluate | Minor | High |
| E-06 | The observations of high Chern insulators at integer fillings v = 1… | 1 | Supported | none | High |
| F-01 | where correlated insulators were observed at v = -2 on the moiré… | 1 | Unsupported | Minor | High |
| F-02 | we observe a coexistence of superconductivity and Chern insulators in… | 2 | Supported | none | High |
| F-03 | Our work establishes twisted rhombohedral bilayer-trilayer graphene… | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dong et al., arXiv:2507.09908 | full_text | confirmed |
| C-002 | Waleffe et al., arXiv:2609.30202 | full_text | confirmed |
| C-003 | Huo et al., arXiv:2609.12504 | full_text | confirmed |
| C-004 | Xie et al., Phys. Rev. Lett. 136, 176505 (read as arXiv:2512.24306) | full_text | confirmed |
| C-005 | Cao et al., Nature 556, 43 (read as arXiv:1803.02342) | full_text | confirmed |
| C-006 | Dong et al., Chin. Phys. Lett. 43, 060716 | abstract | confirmed |

## Appendix C: Limits of this review

- The paper's Methods and Figs. S1–S12 were not available.
- Values read from figures carry the stated reading uncertainties; colour-scale readings (Fig. 2e) are approximate, about ±15 Ω.
- No raw data or code.
- Ref. [39] read only as an abstract; most background references were not opened or record-checked.
