# Review of "Bulk Ising superconductivity in an intercalated TaSe2 bilayer structure"

| | |
|---|---|
| Paper | arXiv:2608.01209v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (Table SI, Figs. S1–S10, Notes 1, 7, 8) was not available.

## 1. Summary

The paper reports an intercalated compound, InBr(TaSe2)2, superconducting at 2.26 K in bulk, and argues it is a bulk Ising superconductor. The data show in-plane upper critical fields about three to four times the Pauli value in three crystals, a comparable or larger ratio in thin flakes, and a diode effect that is clear in 1- and 2-unit-cell flakes and weak at 5 and 12; calculations for an ordered model give Ising-type spin splitting. That makes Ising coupling a plausible contributor. It is not shown to be the main cause: the thickness argument against spin–orbit scattering cannot resolve it, and the diode effect is attributed to Ising coupling by excluding edge effects with a test that reads the diode peak as a lower critical field, which the cited work does not do.

**In plain language.** The new material stays superconducting in surprisingly strong magnetic fields. A particular quantum effect would explain this, and calculations suggest it can occur. Other ordinary explanations have not been ruled out. The one-way supercurrent the authors present as further proof can also arise from uneven device edges.

## 2. What the paper establishes

- A layered intercalated superconductor with bulk Tc = 2.26 K, strongly anisotropic Bc2 (A-05, B-01).
- Bc2∥ well above 1.86 Tc in three bulk crystals, with Bc2∥/Bp = 3.56 at 1.15 K in S15; the recomputation agrees (B-02). Conventional 2D FFLO pairing alone cannot give this (B-05).
- DFT for the ordered structure gives spin-polarized split bands near K (A-06).
- Flakes of 1–5 UC are in the dirty limit (D-01) and have larger near-Tc ratios than 12, 20 UC and bulk; disorder grows as they thin (D-06).
- A field-odd diode effect in the 1- and 2-UC flakes, with half-wave rectification in the 2-UC one (E-01, E-02); a weak field-odd trend remains at 5 and 12 UC. Using three bulk crystals and many thicknesses is a strength.
- At 1.51 K the bulk angle dependence fits the 3D anisotropic form (B-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The diode effect does not discriminate Ising coupling from edge effects (E-13, E-10, E-05)

The paper attributes the diode effect to Ising coupling after ruling out alternatives (E-13). The main alternative, screening currents with asymmetric edge barriers, gives a field-odd diode effect in ordinary V and Nb films at small out-of-plane fields [C-001]. The paper rejects it because the arrowed peak fields, read as a "hypothetical Bc1", rise with thickness. The cited work makes no such identification: the peak sits at a fraction, set by edge asymmetry, of a surface-barrier field that depends on coherence length and width (or the Pearl length), not on Bc1 [C-001] (E-10). Widths are not given, and a rough estimate shows that micrometre-wide flakes could give peaks of a few millitesla. No test specific to an Ising origin is shown; an intrinsic effect under out-of-plane field is known in few-layer NbSe2, where the authors used further checks against vortex effects, though they could not settle the current-direction dependence [C-002]. The attribution may be right; these data do not show it. For the same reason the weak antisymmetry at 5 and 12 UC, which is visible in the points, does not show that Ising pairing persists to bulk-like thickness (E-05). This rating concerns the diode attribution, not the diode effect itself or the large Bc2∥. **Would resolve:** devices of known width with controlled edges and several current directions; temperature, hysteresis and in-plane-field checks.

### 3.2 Major

#### I-2: Ising coupling is not separated from spin–orbit scattering (D-08, F-01)

The claim that the large ratio is primarily Ising rests on disorder rising while the ratio stays flat below 5 UC. At a common T/Tc = 0.88 the ratios scatter between about 3 and 5; scattering rates τso are quoted for one flake only; all flake ratios are near-Tc values. Theory for layered superconductors gives large in-plane fields from spin–orbit scattering, most strongly in the dirty limit that the paper says applies [C-004]. The paper calls quantifying the two contributions an open challenge but still states which dominates. The headline "bulk Ising superconductivity" therefore stands as a plausible interpretation, not a demonstrated one. **Would resolve:** low-temperature Bc2∥ with τso fits at every thickness, or a spin-texture-sensitive probe.

#### I-3: Thickness independence of the ratio (C-03)

"Exceeds 4 and changes slightly" holds only at the lowest temperature measured for each thin flake; at fixed T/Tc the spread is a factor 1.7. The much lower near-Tc ratio of 12 and 20 UC stands out, but the cause the paper suggests for it (C-06, rated Minor because it is worded as a possibility) has no supporting measurement. **Would resolve:** replicates, and Bc2(T) to low temperature with structural characterization of the same pieces.

#### I-4: Griffiths singularity from one anomalous device (D-04)

The zν analysis uses only S1, whose resistivity is about 20 times that of bulk; zν stays below 1 and no divergence towards a zero-temperature critical point is shown [C-005]. **Would resolve:** lower-temperature scaling on a second thin device.

#### I-5: Evidence held in unavailable supplementary material (A-01, A-09)

The noncentrosymmetric space group, on which the Ising argument depends, and the monolayer-intercalated control rest on material not available here. **Would resolve:** supply it, with absolute-structure test or second-harmonic data.

## 4. Minor and cosmetic points

- Thick samples have higher Tc, but it does not rise gradually across the flakes in Fig. 2(e); the 12-UC flake is below some 1-UC flakes (C-02).
- The Fig. 2 caption calls panel (a) a "3-UC device"; panel and text say bulk (B-04). Please correct or explain.
- Interference is excluded by assertion; the maps show no oscillations (E-07).
- Fig. 4(i) polarity labels give signs opposite to Fig. 4(a,e,j) (E-03).
- "Exceeding 20 UC" refers to data at 20 UC (E-06).
- τso fit not shown (D-02); weak localization not tested (D-03); growth of spin–orbit scattering assumed (D-07).
- "Ratio above 3 even in bulk" does not show defects are mild (C-07).
- Ref. 28, as far as its abstract goes, does not report spin-split bands (A-08). Ref. 45's preprint shows no thickness series (E-12; unverified). Ref. 34 is cited for a thickness trend it does not report (C-04).
- Supplementary-only items: A-02, A-03, A-07, E-11.
- Call-outs "Fig. 2(e)" (Hall), "Fig. 2(f)" and "Fig. 2(d)" (ratio) should be 2(f), 2(g), 2(g). The diode thickness range is stated three ways. A 4-UC Hall point has no named device; a 7-UC η point appears where 12 UC is expected. "KLB fitting" cites ref. 1 instead of ref. 27.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Support their use: 3, 14, 15, 27 (abstract), 36 (abstract). In part: 5 (shows an Ising origin is possible), 29, 34 (FFLO bound yes, thickness trend no). Does not support: 42 as used (it does not identify the diode peak with a lower critical field). Could not be judged: 28 (abstract only), 45 (preprint only), 16 (abstract only). Ref. 15 has a correction notice that was not opened.

## 7. Methods

Sound: replication across three bulk crystals; several thicknesses; a clear diode signal and rectification in thin flakes. Gaps: no Bc2 criterion or alignment procedure; no device table (S1 is 20 times more resistive than bulk per thickness); no diode sweep statistics or widths; structure and composition numbers in unavailable supplement; DFT spin–orbit setting not stated; data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) η against current direction and device width on controlled-edge thin devices. Then: (2) low-temperature bulk and flake Bc2∥ with KLB/Ising fits and τso; (3) the refinement or SHG evidence for broken inversion; (4) repeated-sweep diode statistics at 5–12 UC; (5) a corrected Fig. 2 caption and bulk Bc2(θ) well below Tc; (6) the monolayer-compound comparison.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: noncentrosymmetric structure | not established (cannot be checked here) |
| A-06: DFT Ising-type splitting | established (ordered model) |
| B-02: Bc2∥ above the Pauli limit | established |
| B-04: bulk 3D behaviour | established at 1.51 K; caption to be corrected |
| C-03: ratio above 4, weakly thickness dependent | established in part |
| D-08: Ising rather than spin–orbit scattering | established in part |
| E-01: diode effect in thin flakes | established |
| E-13: diode effect due to Ising coupling | not established |
| F-01: bulk Ising superconductivity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Noncentrosymmetric R3m structure | 2 | Cannot Evaluate | Major | Medium |
| A-02 | InBr layer occupancy | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | Composition | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Lattice parameters | 1 | Supported | — | Medium |
| A-05 | Bulk Tc | 1 | Supported | — | High |
| A-06 | DFT spin splitting near K | 1 | Supported | — | Medium |
| A-07 | Single-cell bands | 1 | Cannot Evaluate | Minor | Medium |
| A-08 | Spin splitting attributed to ref. 28 | 1 | Unsupported | Minor | Medium |
| A-09 | Monolayer-intercalated control | 2 | Cannot Evaluate | Major | Medium |
| A-10 | Monolayer-unit compounds without enhanced Hc2 | 1 | Supported | — | Medium |
| B-01 | Anisotropy of Hc2 | 1 | Supported | — | High |
| B-02 | Bulk Hc2 above the Pauli value | 2 | Supported | — | High |
| B-03 | Spin–orbit origin of large Hc2 | 1 | Supported | — | Medium |
| B-04 | 3D anisotropic GL behaviour of the bulk | 2 | Supported | — | Medium |
| B-05 | FFLO cannot be the main cause | 2 | Supported | — | Medium |
| C-01 | 1-UC Hc2 fits | 1 | Supported | — | High |
| C-02 | Tc against thickness | 1 | Partially Supported | Minor | High |
| C-03 | Ratio against thickness below 5 UC | 2 | Partially Supported | Major | High |
| C-04 | Contrast with few-layer TMDs | 2 | Supported | — | Medium |
| C-05 | Carrier density against thickness | 1 | Supported | — | High |
| C-06 | Why thick flakes differ | 2 | Unsupported | Minor | Medium |
| C-07 | Bulk ratio above 3 | 1 | Partially Supported | Minor | Medium |
| D-01 | Dirty limit | 1 | Supported | — | Medium |
| D-02 | Spin–orbit scattering time | 2 | Cannot Evaluate | Minor | Medium |
| D-03 | Field-driven transition to a weakly localized metal | 2 | Partially Supported | Minor | Medium |
| D-04 | Griffiths singularity | 3 | Unsupported | Major | Medium |
| D-05 | 3- and 5-UC transitions | 1 | Supported | — | Medium |
| D-06 | Disorder grows in thinner flakes | 1 | Supported | — | Medium |
| D-07 | Spin–orbit scattering grows with disorder | 2 | Unsupported | Minor | Medium |
| D-08 | Ising coupling rather than spin–orbit scattering | 3 | Partially Supported | Major | Medium |
| E-01 | Diode effect in the thin flakes | 2 | Supported | — | High |
| E-02 | Half-wave rectification | 1 | Supported | — | High |
| E-03 | Curves at ±6 mT | 1 | Partially Supported | Minor | High |
| E-04 | Scattering alone gives no diode effect | 1 | Supported | — | Medium |
| E-05 | Diode effect at 5–12 UC as evidence of Ising pairing | 3 | Unsupported | Major | Medium |
| E-06 | Vanishing in thick flakes | 1 | Partially Supported | Minor | Medium |
| E-07 | Exclusion of interference | 2 | Partially Supported | Minor | Medium |
| E-08 | No zero-field diode | 1 | Supported | — | Medium |
| E-09 | Rashba and finite momentum | 2 | Supported | — | Medium |
| E-10 | Exclusion of edge/Meissner diode effect | 2 | Unsupported | Major | High |
| E-11 | Nb film control | 1 | Cannot Evaluate | Minor | Medium |
| E-12 | Thickness dependence attributed to ref. 45 | 2 | Unsupported | Minor | Medium |
| E-13 | Diode effect attributed to Ising coupling | 3 | Unsupported | Critical | Medium |
| F-01 | Bulk Ising superconductivity | 3 | Partially Supported | Major | Medium |
| F-02 | Outlook | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Y. Hou et al., Ubiquitous superconducting diode effect in superconductor thin films, Phys. Rev. Lett. 131, 027001 (2023) | full_text | confirmed |
| C-002 | L. Bauriedl et al., Supercurrent diode effect and magnetochiral anisotropy in few-layer NbSe2, Nat. Commun. 13, 4266 (2022) | full_text | confirmed |
| C-003 | Y. Matsuda, H. Shimahara, Fulde-Ferrell-Larkin-Ovchinnikov State in Heavy Fermion Superconductors, J. Phys. Soc. Jpn. 76, 051005 (2007) | full_text | confirmed |
| C-004 | R. A. Klemm, A. Luther, M. R. Beasley, Theory of the upper critical field in layered superconductors, Phys. Rev. B 12, 877 (1975) | abstract | confirmed |
| C-005 | Y. Xing et al., Quantum Griffiths singularity of superconductor-metal transition in Ga thin films, Science 350, 542 (2015) | abstract | confirmed |
| C-006 | H. Katzke, P. Toledano, W. Depmeier, Phase transitions between polytypes and intralayer superstructures in transition metal dichalcogenides, Phys. Rev. B 69, 134111 (2004) | abstract | unverified |
| C-007 | J. Ingla-Aynes et al., Efficient superconducting diodes and rectifiers for quantum circuitry, Nat. Electron. 8, 411 (2025) | full_text | unverified |
| C-008 | Y. Li et al., Enhanced anisotropic superconductivity in the topological nodal-line semimetal InxTaS2, Phys. Rev. B 102, 224503 (2020) | full_text | confirmed |
| C-009 | Y. Li et al., Anisotropic gapping of topological Weyl rings in the charge-density-wave superconductor InxTaSe2, Sci. Bull. 66, 243 (2021) | full_text | confirmed |
| C-010 | X. Xi et al., Ising pairing in superconducting NbSe2 atomic layers, Nat. Phys. 12, 139 (2016) | full_text | confirmed |
| C-011 | S. C. de la Barrera et al., Tuning Ising superconductivity with layer and spin-orbit coupling in two-dimensional transition-metal dichalcogenides, Nat. Commun. 9, 1427 (2018) | full_text | confirmed |
| C-012 | X. Yang et al., Superconductivity in a misfit compound (PbSe)1.12(TaSe2), Supercond. Sci. Technol. 31, 125010 (2018) | abstract | unverified |

## Appendix C: Limits of this review

Supplementary material not available (no ancillary files, no published version). Refs. 16, 27, 28, 36 read as abstracts; 3, 5, 14, 15, 29, 34, 42, 45 as preprints; refs. 45, 28 and 16 could not be judged. Correction on ref. 15 not opened. No raw data. Plot values are reading estimates. Background references were not opened.
