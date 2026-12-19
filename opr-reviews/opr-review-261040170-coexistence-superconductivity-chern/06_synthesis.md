# Review of "Coexistence of Superconductivity and Chern insulators with |C| ≥ 1 in twisted rhombohedral bilayer-trilayer graphene"

| | |
|---|---|
| Paper | arXiv:2610.40170, v1 (29 Oct 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

The paper's Supplementary Materials (Methods and Figs. S1–S12) were not available: they are not in the arXiv PDF and the arXiv record has no ancillary files. Eight claims that rest only on them are Cannot Evaluate. Three outside sources used by the review were not opened beyond their bibliographic records (C-006, C-007, C-008); no verdict rests on them.

## 1. Summary

The paper reports that a 1.20° twisted Bernal-bilayer/rhombohedral-trilayer graphene device (D1) hosts a superconducting pocket near ν = −2 at small displacement field (Tc ≈ 180 mK, surviving a 2 T in-plane field), next to a correlated insulator, and, on the electron side at large displacement field, zero-field Chern insulators with C = 1, 3 and −3 at ν = 1/2, 1 and 3. The Chern insulators are well established (E-01 to E-03), as are the transition temperature, the critical-current and critical-field signatures, the Pauli-limit excess, and the displacement-field-tuned adjacency of the pocket and a resistive state (B-02, B-05, B-07, B-09, D-01, F-01). What does not hold as written is mainly on the superconducting side. The resistance never reaches zero, so superconductivity is shown in part of the current path only (B-04). The abstract's "signature of phase-sensitive interference patterns" has no visible support in the figure cited (B-08). The coherence-length analysis cannot be fully checked and is over-interpreted (D-03, D-05). The twist-angle half of the competition claim rests on missing supplementary data (F-02). The single most important reason for the qualified verdicts is the finite residual resistance (≈20 Ω, about 15% of RN) together with a single probe pair.

**In plain language.** The authors stacked two- and three-layer graphene with a small twist and found, in one device, two interesting states at different gate settings. One is a state with quantized Hall resistance and no applied magnetic field, which the data show convincingly. The other is a state whose resistance drops sharply below about 0.18 K and behaves like a superconductor in current and magnetic field, but never reaches zero, so it looks like superconductivity in part of the device. Some of the stronger statements in the abstract, about interference patterns and about what the in-plane magnetic field does to the electron pairs, go beyond what the figures show.

## 2. What the paper establishes

- **Quantized Chern insulators with |C| up to 3 in D1 (E-01, E-02, E-03).** For each state, three independent signatures agree: a ρxx minimum with a ρxy plateau, a Streda slope, and a zero-field hysteresis loop at ±h/Ce². Streda slopes recomputed with ns from θ = 1.20° give C ≈ 1.0, 2.9 and −3.0. The results agree with [C-001] at larger angles (E-05).
- **A superconducting transition near ν = −2 with Tc ≈ 180 mK (B-01, B-02, B-03, B-05, B-07, B-09).** The paper shows a sharp drop at a stated 0.5 RN criterion, a Tc dome across filling, dV/dI peaks with an Ic dome that tracks Tc, and suppression by a few mT of B⊥. It states the residual resistance (≈20 Ω) openly.
- **Survival beyond the Pauli limit (D-01).** The pocket persists at B// = 2 T with Tc essentially unchanged. With BP = 1.86 T/K × Tc ≈ 0.34 T, that is about six times the weak-coupling limit, which motivates a spin-polarized scenario as the paper says (D-06).
- **Displacement-field-tuned adjacency of the SC pocket and a resistive state (F-01)**, with localized hysteresis at the lobe boundary under both gates, suggesting a first-order transition (C-03), and a one-fold-degenerate lobe at B// = 2 T, B⊥ = 1 T (C-04, C-05; period recomputed for g = 1).
- **Stacking contrast (A-01 to A-03, A-05, A-06).** A 2+ABA device at the same angle is markedly less correlated, and the continuum-model gaps and DOS reproduce the contrast qualitatively.
- **Sound practice.** The paper shows threshold-robustness error bars for the GL analysis (0.45–0.55 RN) and two Hall-fit windows, and uses antisymmetrized hysteresis loops for the Chern insulators.

## 3. Main problems

### 3.1 Critical

**Phase-sensitive interference is claimed but not shown (B-08).** The abstract lists "a signature of phase-sensitive interference patterns" among the evidence for superconductivity, and the text says Fig. 2(e) shows "spindle-shaped features with a Fraunhofer-like pattern". Fig. 2(e) shows a single critical-current diamond with Ic falling monotonically to zero near ±8 mT and no side lobes or periodic modulation (paper: Fig. 2(e), rendered at 500 dpi). The cited precedents describe interference as periodic Ic(B⊥) oscillations [C-004]. The closest related study separates a "critical-current diamond characteristic of a superconducting state" from "a Fraunhofer-like pattern of side lobes" [C-002]. To resolve it: show dV/dI(Idc, B⊥) over a wider B⊥ range with periodic side lobes and their period, or remove the claim. The rest of the superconductivity evidence does not depend on this point.

### 3.2 Major

- **Superconductivity without zero resistance, on one probe pair (B-04, G-01).** About 20 Ω (≈15% of RN) remains in the SC state (Fig. 2(b)). Only one contact pair is shown, the excitation is not stated, and reproduction in D3 is in the missing Fig. S11. The evidence establishes a superconducting transition in part of the current path, not global superconductivity between the probes; [C-002] and [C-003] use "incipient" and "SC-like" for the same situation. This qualifies the headline "coexistence" (G-01), which otherwise holds in the sense of both phases occurring in different (ν, D) regions of one device. Resolve with Rxx(T) on every probe pair at two excitations and a twist-angle map.
- **BKT temperature cannot be checked (B-06).** In Fig. 2(d) the curves carry no temperature labels, no exponent α(T) is shown, and TBKT has no uncertainty; [C-004] calls the same criterion "tentative". Resolve with α(T) and the fit range.
- **In-plane-field enhancement of B⊥c and ξGL from 467 to 145 nm (D-02, D-03).** The 145 nm value at 2 T is reproduced from the Fig. 3(f) inset (B⊥c(0) ≈ 15.5 mT gives ≈146 nm). The 0 and 1 T values rest on Fig. S6, which was not supplied. ξ = 467 nm implies B⊥c(0) ≈ 1.5 mT, but Fig. 2(e), whose B//, ν and D are not stated and which the text cites for the enhancement, shows a low-resistance region beyond ±8 mT, which would imply ξ ≲ 200 nm if taken at B// = 0. Resolve by stating the conditions of Fig. 2(e) and showing B⊥c(T) at each B// at one (ν, D).
- **"Conclusively … more tightly bound Cooper pairs" (D-05).** Tc at 2 T (≈0.18 K, Fig. 3(f) inset) is about the same as at 0 T while ξ falls threefold. Changes of vF, mean free path or Fermi surface under B//, which the paper itself shows (C-08), are not excluded; the coherence length tracks coupling strength only under unstated assumptions (D-04).
- **SC from a symmetry-breaking Fermi surface (C-11).** The pocket borders symmetry-breaking boundaries, but the direct evidence that its own normal state is polarized is a single-carrier Hall filling (≈3.5, C-07). The paper itself reports coexisting electron and hole pockets in that regime (C-09), which undermines a single-carrier reading (C-08). The rest is in Figs. S8–S10, not supplied.
- **Twist-angle control of the competition (F-02).** It rests entirely on Fig. S12 (not supplied) and on one device per angle (D1 versus D5). The U/t analogy (F-05) gives no values of U or t (λM changes by 9% between 1.20° and 1.31°).
- **Novelty (F-03) and significance (G-02).** "Unlike previous studies in RMG" holds against non-twisted RMG, but [C-002], a month earlier in the same system, reports a ν = −2 insulator driven by D into incipient SC, and [C-003] reports SC and high-Chern insulators in the same device for 2+4 to 2+6. The significance statement (G-02) generalizes from one 2+3 configuration to "twisted rhombohedral graphene multilayers"; as a candidate system for studying the interplay of SC and topology, twisted 2+3 is established, with the SC in the qualified sense of B-04.

## 4. Minor and cosmetic points

- A-07: "demonstrating the crucial role" of stacking rests on one 2+ABA device.
- C-01, C-10: insulating character of the resistive states is not shown by R(T) in the main text.
- E-06: ref. [34] is cited for correlated insulators at ν = −2 near D = 0; none was found in it [C-001].
- E-01 to E-03: the measurement temperature, current and quantization accuracy are not stated; ρxx at (3, −3) is ≈0.1–0.3 h/3e².
- Fig. 2(e): ν, D and B// are not stated; Fig. 4: temperature not stated.
- Fig. 3(e): background subtraction not described; one trace shown.
- Ref. [40] is listed as "T. Michael"; the book with that title and year is by M. Tinkham (metadata only, C-008). Refs. [17] and [57] duplicate each other. Refs. [48]–[58] are not cited in the main text.
- D-07: "Ic barely changes" (abstract) has no main-text figure.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [34] (C-001, full text): supports the angle range and C = 3 at ν = 1, C = −3 at ν = 3 (E-05). It was not found to support a ν = −2 correlated insulator near D = 0 (E-06). Supports in part.
- [47] (C-002, full text): accurately cited as a related study; its content narrows the novelty claim F-03. It serves as a benchmark for residual resistance, the Pauli formula and diamond-versus-lobe interference.
- [24] (C-003, full text): supports the B//-boosted SC it is cited for; it reports SC and high-Chern insulators in the same device for 2+n, n = 4–6.
- [41] (C-004, preprint full text): supports the Vxx ∝ I³ BKT criterion, which it calls tentative.
- [3] (C-005): abstract only; supports the quarter-metal concept; its use as evidence that hysteresis means a first-order transition was not verified. [42] (C-006) and [39] (C-007): records only, not read.

## 7. Methods

1. SC transport evidence: consistent signatures, but no zero resistance, one probe pair, excitation unstated (gap).
2. Stacking and twist angle: direct characterization in the SM; θ = 1.20° checks against ν = ±4 and the Streda slopes (sound as far as checkable); homogeneity not addressed (gap).
3. Low-T conditions: thermometry, electron temperature, filtering and B// alignment not described (not enough detail).
4. Processing: Chern-insulator processing sound; oscillation background and single-carrier Hall filling are gaps.
5. Fitting: threshold robustness shown; fit uncertainties and the 0 and 1 T GL data missing; BKT not reproducible (gap).
6. Consistency: conditions of Fig. 2(e) unstated, in tension with ξ = 467 nm; Tc unchanged at 2 T not discussed (gap).
7. Chern-insulator characterization: three independent signatures per state (sound); accuracy and conditions not reported.
8. Replication and availability: all replications and the twist-angle argument are in missing SM; data and code on request (gap).

## 8. What would settle the open questions

1. **(Resolves the Critical finding)** dV/dI(Idc, B⊥) over a wider field range showing periodic Ic side lobes with their period, or removal of the interference claim (B-08).
2. Rxx(T) on every voltage-probe pair of D1 at two excitations, with the noise floor, to show whether any segment reaches zero resistance (B-04, G-01).
3. The B//, ν and D of Fig. 2(e), and B⊥c(T) with fits at B// = 0, 1 and 2 T at one (ν, D), with fit uncertainties (D-02, D-03).
4. Posting the Supplementary Materials, in particular Figs. S6, S8–S12 (C-09, C-11, F-02, B-10, D-07).
5. Tc(B//) and a normal-state characterization (oscillation frequencies, mobility) at each B// (D-05).
6. The fitted exponent α(T) with the fit range and an uncertainty on TBKT (B-06).
7. A two-carrier analysis of ρxx and ρxy in the pocket, or Hall filling from a window above B⊥c (C-08, C-11).
8. Continuum-model valence bandwidths and U/t at 1.20° and 1.31° (F-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: coexistence of SC and Chern insulators in twisted 2+3 graphene | established in part |
| B-04: SC pocket near ν = −2, D = 0 | established in part |
| B-02: Tc ≈ 180 mK | established |
| B-06: TBKT ≈ 135 mK | established in part |
| B-08: phase-sensitive interference (Fraunhofer-like) | not established |
| C-11: SC emerges from a symmetry-breaking Fermi surface | established in part |
| D-01: survives B// = 2 T, beyond the Pauli limit | established |
| D-03: ξGL 467 → 145 nm with B// | established in part |
| D-07: Ic barely changes with B// | not established |
| F-01: SC competes with a correlated insulator, tuned by D | established |
| F-02: competition tuned by twist angle | not established |
| F-03: unlike previous studies in RMG | established in part |
| E-01: C = 3 Chern insulator at ν = 1 | established |
| E-02: C = 1 Chern insulator at ν = 1/2 | established |
| E-03: C = −3 Chern insulator at ν = 3 | established |
| G-02: platform for unconventional SC, high-C topology and their interplay | established in part |

D-07 and F-02 are "not established" because their evidence was not available (Cannot Evaluate), not because it was found wanting.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stacking assignment 2+ABA / 2+ABC | 1 | Supported | none | Medium |
| A-02 | Twist angles 1.20° and 1.19° | 1 | Supported | none | Medium |
| A-03 | D1 strongly correlated, D2 much weaker | 1 | Supported | none | High |
| A-04 | Similar behaviour in D3–D5 | 1 | Cannot Evaluate | Minor | High |
| A-05 | Calculated gaps reproduce contrast | 1 | Supported | none | Medium |
| A-06 | DOS enhancement coincides with correlated states | 1 | Supported | none | Medium |
| A-07 | Demonstrates crucial role of stacking | 2 | Partially Supported | Minor | Medium |
| B-01 | Low-resistance pocket, D/ε0 0.05 to −0.04 V/nm | 1 | Supported | none | High |
| B-02 | Tc maximized around 180 mK | 1 | Supported | none | High |
| B-03 | Residual resistance ≈20 Ω | 1 | Supported | none | High |
| B-04 | The pocket is superconducting | 2 | Partially Supported | Major | Medium |
| B-05 | Nonlinear dV/dI | 1 | Supported | none | High |
| B-06 | TBKT ≈ 135 mK | 2 | Partially Supported | Major | Medium |
| B-07 | mT critical B⊥, spindle shape | 1 | Supported | none | High |
| B-08 | Fraunhofer-like / phase-sensitive interference | 2 | Unsupported | Critical | Medium |
| B-09 | Ic dome tracks Tc dome | 1 | Supported | none | High |
| B-10 | Similar pocket in D3 | 1 | Cannot Evaluate | Minor | High |
| C-01 | Neighbour is a spin-polarized correlated insulator | 2 | Partially Supported | Minor | Medium |
| C-02 | B// expands insulator, shrinks pocket | 1 | Cannot Evaluate | Minor | High |
| C-03 | Hysteresis suggests first-order transition | 2 | Supported | none | Medium |
| C-04 | One-fold degeneracy in lobe | 2 | Supported | none | Medium |
| C-05 | Quarter-metal interpretation | 2 | Supported | none | Medium |
| C-06 | Four-fold normal metal outside | 1 | Cannot Evaluate | Minor | High |
| C-07 | νH − ν0 ≈ 3.5 in pocket | 1 | Supported | none | High |
| C-08 | Partially polarized, further polarized by B// | 2 | Partially Supported | Minor | Medium |
| C-09 | Electron and hole pockets, band inversion | 2 | Cannot Evaluate | Minor | High |
| C-10 | B⊥ = 0.6 T gives incipient correlated insulator | 2 | Partially Supported | Minor | Medium |
| C-11 | SC from a symmetry-breaking Fermi surface | 2 | Partially Supported | Major | Medium |
| D-01 | Survives 2 T, beyond Pauli limit | 2 | Supported | none | Medium |
| D-02 | B// enhances B⊥c | 2 | Partially Supported | Major | Medium |
| D-03 | ξGL 467 → 145 nm | 2 | Partially Supported | Major | Medium |
| D-04 | ξ approximates coupling strength | 2 | Partially Supported | Minor | Medium |
| D-05 | Conclusively more tightly bound pairs | 2 | Unsupported | Major | Medium |
| D-06 | Motivates spin-polarized SC | 2 | Supported | none | Medium |
| D-07 | Ic barely changes | 1 | Cannot Evaluate | Minor | High |
| E-01 | C = 3 at ν = 1 | 2 | Supported | none | High |
| E-02 | C = 1 at ν = 1/2 | 2 | Supported | none | Medium |
| E-03 | C = −3 at ν = 3 | 2 | Supported | none | Medium |
| E-04 | Similar CIs in D3–D5 | 1 | Cannot Evaluate | Minor | High |
| E-05 | Agreement with [34] | 1 | Supported | none | High |
| E-06 | What [34] reported | 1 | Partially Supported | Minor | Medium |
| F-01 | SC competes with insulator, tuned by D | 2 | Supported | none | Medium |
| F-02 | Correlated insulator at 1.31° | 2 | Cannot Evaluate | Major | High |
| F-03 | Unlike previous studies in RMG | 2 | Partially Supported | Major | High |
| F-04 | Both bounded with sharp boundaries | 2 | Partially Supported | Minor | Medium |
| F-05 | Analogous to U/t competition | 2 | Unsupported | Minor | Medium |
| F-06 | θ and D shift balance; isospin implicated | 2 | Partially Supported | Minor | Medium |
| G-01 | Coexistence of SC and CIs | 2 | Partially Supported | Major | Medium |
| G-02 | Platform for SC, topology, interplay | 2 | Partially Supported | Major | Medium |

Counts: 22 Supported, 16 Partially Supported, 3 Unsupported, 0 Contradicted, 8 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dong et al., arXiv:2507.09908 (paper's ref. [34]) | full_text | confirmed |
| C-002 | Waleffe et al., arXiv:2609.30202 (ref. [47]) | full_text | confirmed |
| C-003 | Huo et al., arXiv:2609.12504 (ref. [24]) | full_text | confirmed |
| C-004 | Cao et al., Nature 556, 43 (2018), read as arXiv:1803.02342v2 (ref. [41]) | full_text | confirmed |
| C-005 | Zhou et al., Nature 598, 429 (2021) (ref. [3]) | abstract | confirmed |
| C-006 | Liu et al., Phys. Rev. X 13, 031015 (2023) (ref. [42]) | metadata | unverified |
| C-007 | Dong et al., Chin. Phys. Lett. 43, 060716 (2026) (ref. [39]) | metadata | unverified |
| C-008 | M. Tinkham, Introduction to Superconductivity, 2nd ed. (1996) (ref. [40]) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Materials (Methods, Figs. S1–S12) were not available; claims A-04, B-10, C-02, C-06, C-09, D-07, E-04 and F-02 are Cannot Evaluate for that reason, and several others are partial.
- No source data were available; values were read from the rendered figures (100–500 dpi), with the reading accuracy that implies.
- Refs. [42] and [39] could not be read (the publisher page returned a browser challenge; the other was not attempted); ref. [3] only as abstract; ref. [40] only as a bibliographic record. Supplementary figure images of [34] were not all inspected, so E-06 has Medium confidence.
- Only part of [24] was read (abstract, introduction, Chern-insulator and superconductivity sections).
- The run was automated: no questions could be asked of the user, and no person checked the review.
