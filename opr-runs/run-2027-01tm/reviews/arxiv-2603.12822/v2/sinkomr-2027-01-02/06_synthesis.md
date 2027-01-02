# Review of "Optimized growth of large-size, high quality ZrTe5 single crystals enabling clear quantum oscillations in electrical transport"

| | |
|---|---|
| Paper | arXiv:2603.12822, v2 |
| Notices on the paper | none found (https://arxiv.org/abs/2603.12822v2) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a modified Te-flux growth of ZrTe5 giving centimetre-long crystals, and characterizes them by diffraction, EDS and magnetotransport. The crystals, their Cmcm phase and large quantum oscillations are well shown. The superlatives and the link to the growth changes are weaker: reference [12], which the paper cites, reports in its preprint a much lower oscillation onset (≈0.067 T against 0.38 T) and a Hall mobility of similar size; no crystal grown without the changes was measured electrically; and the mobility and quantum-limit field rest on analyses that the paper's own figures do not pin down. The main reason is that no comparison, internal or external, is carried out.

**In plain language.** The authors grew large, good crystals of a much-studied material and saw clear magnetic oscillations in their resistance. The data do not show that these crystals are better electrically than earlier ones, or which change in the recipe helped. Several quoted numbers need error bars and a fuller analysis.

## 2. What the paper establishes

- A Te-flux protocol that can give crystals about 1 cm long (A-01), described with temperatures and rates.
- Oriented, single-phase Cmcm ZrTe5 by powder XRD, Laue and (0k0) reflections (B-01, B-02, B-03, B-04); composition near 1 : 5 within EDS precision (B-06), uniform at the imaged scale (B-07).
- A resistivity peak near 90 K (C-01) and large SdH oscillations below 2 T, roughly periodic in 1/B with a frequency near 1 T (reviewer's estimate) (C-03). These are visible in unprocessed data.
- Crystals usable for further study (D-03).
- Background statements E-01, E-02 and E-05 stand.

## 3. Main problems

### 3.2 Major

#### I-1: The effect of the individual growth changes is not isolated or compared (A-03, A-04, A-05, D-01, D-02)

Purification, charge, vessel, filter and cycling changed together. The only baseline is the authors' own run of the ref. [26] recipe, which gave 2 × 0.2 × 0.05 mm3, while [26] itself reports crystals 10–20 mm long (preprint) [C-002]. No transport is shown for baseline or raw-Te crystals, so the statement that purified Te gives lower density and higher mobility has no data. Temperature cycling at similar Te ratios was already used in [34] [C-003] and [13] [C-005], both cited for other points. What stands: this recipe, as a whole, gives large crystals with low carrier density. One-variable comparison runs with transport would resolve it.

#### I-2: Onset field described as remarkably low without comparison (C-05)

The first feature in Fig. 4b is a weak shoulder near 0.38 T. The preprint of [12] reports oscillations discernible at about 0.067 T for the same field direction, and its Fig. 2a shows resolved peaks near 0.3 and 0.4 T [C-001]. The published version was not opened. With F ≈ 1 T, only a few Landau levels lie above 0.38 T, so the onset is a coarse quality measure. Stated criterion and comparison would resolve it.

#### I-3: The mobility is not pinned down (C-07)

µ = R_H/ρ0 with R_H from |B| < 0.6 T and ρ0 = 0.12 mΩ cm (Fig. 4b) gives 5.6 × 10^5 cm2/Vs. Fig. 4a shows ρ ≈ 0.085 mΩ cm at low temperature, which gives ≈7.9 × 10^5. The Hall slope within ±0.1 T is about 1.5 times the fitted one (digitized, about ±20 %), which gives ≈8 × 10^5 with 0.12 mΩ cm. No uncertainty or geometry is given. The value is also comparable to Fig. 1d of [12] (≈5 × 10^5 at 1.5 K) [C-001]. What stands: a Hall mobility of several 10^5 cm2/Vs.

#### I-4: Quantum-limit field not determined (C-09)

No frequency, Landau fan or criterion is given. The last ρxx maximum is at 1.6 T and 1.3 T is on its rising flank; in [12] the corresponding maximum sits where that paper places its quantum limit (≈1.3 T) [C-001]. By that analogy the field here would be nearer 1.6 T; this is an inference, and ρxx to high field with a fan diagram would settle it.

## 4. Minor and cosmetic points

- The tenfold size gain is against the authors' own run of the [26] recipe, as §III.A says, and sets a typical size against a maximum; [26] itself reports crystals 10–20 mm long, though thinner (A-02).
- SEM cannot exclude the defects that limit mobility (A-06).
- The (020) "rocking curve" is plotted against 2θ at the Bragg angle (12.18°); it does not show mosaicity as presented (B-05).
- "ZrTe3 tetrahedron" should be trigonal prism (B-08).
- Table I labels (0, y, 1/4) sites 4e; they are 4c (B-09).
- The Lifshitz attribution is untested here and the preprint of [34] does not state it; [18] does (C-02).
- "More than three sets" of oscillations: about two periods are visible (C-04).
- The single-slope density depends on the fit window (C-06).
- The kink at 1.3 T is in ρxy, not magnetoresistance (C-08).
- Robustness on tilting and "3D Dirac semimetal" do not follow from Fig. 4d (C-10).
- Ref. [5] concerns an anomalous, not quantum anomalous, Hall effect (E-03); ref. [16] is a calculation, not STM/ARPES (E-04).
- Fig. 3(f) and 3(g) are swapped between text and figure (Methods, Topic 2).

## 6. References

[26], [13], [14], [18] broadly support their uses, [26] also reporting longer crystals than the authors' run of its recipe. [12] supports low-density, high-quality ZrTe5 but also holds the lower onset field. [34]: the preprint lacks the Lifshitz attribution (could not be judged for the published text). [5] and [16] do not support the specific statements. Other references were not opened.

## 7. Methods

Sound: protocol temperatures and rates; phase and orientation by three probes; oscillations visible without processing. Gaps: no one-variable growth comparison (Topic 1); no ω scan, Wyckoff error, no composition uncertainty (Topic 2); single-carrier, narrow-analysis Hall treatment and unexplained ρ0 difference (Topic 3); no SdH index analysis (Topic 4); crystal count and data availability not stated, and the described second-harmonic measurements are not shown (Topic 5).

## 8. What would settle the open questions

1. ρxx and ρxy of one identified crystal to 8–14 T with dimensions; derivative against 1/B, frequency and fan diagram (I-2, I-4).
2. Multicarrier fit with uncertainties and matching ρ(T) and ρ(B) data (I-3).
3. Transport on several crystals from baseline, raw-Te and optimized growths, and runs without cycling (I-1).
4. ω rocking curve; corrected Table I.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: centimetre-scale crystals | established |
| A-03: cycling and crucible-free setup suppress nucleation | established in part |
| A-05: contamination eliminated | established in part |
| B-04: high-purity Cmcm, excellent crystallinity | established |
| C-03: clear quantum oscillations | established |
| C-05: remarkably low onset 0.38 T | established in part |
| C-07: ultra-high mobility 5.58 × 10^5 | established in part |
| C-09: quantum limit at ≈1.3 T | established in part |
| D-01: superior quality and efficacy | established in part |
| D-02: growth control is crucial | established in part |
| D-03: platform for further work | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fig. 2b shows a crystal about ten grid squares long; yield statistics are not given. | 2 | Supported | — | Medium |
| A-02 | The baseline is the authors' own reproduction; ref. [26] itself reports 10–20 mm long crystals. | 2 | Partially Supported | Minor | High |
| A-03 | Larger crystals are shown, but several variables changed at once; no run isolates cycling  | 2 | Partially Supported | Major | High |
| A-04 | No data from any crystal grown with unpurified Te are shown. | 2 | Unsupported | Major | High |
| A-05 | A low carrier density is measured, but no comparison or impurity analysis shows that conta | 2 | Partially Supported | Major | High |
| A-06 | SEM shows a layered surface; it cannot see the point defects that limit mobility. | 1 | Partially Supported | Minor | High |
| B-01 | Spots are compact and unsplit at the resolution of the reproduced image; the (010) orienta | 1 | Supported | — | Medium |
| B-02 | No unindexed peak is visible; residuals at strong reflections are intensity misfits at ind | 1 | Supported | — | Medium |
| B-03 | Within 0.2 % of ref. [26] in each axis. | 1 | Supported | — | High |
| B-04 | XRD, Laue and (0k0) reflections agree on single-phase, oriented Cmcm ZrTe5. | 1 | Supported | — | Medium |
| B-05 | The inset is plotted against 2θ near the (020) Bragg angle, which is not an ω rocking scan | 2 | Unsupported | Minor | Medium |
| B-06 | 83.19/16.81 = 4.95; 'near ideal' is right within EDS precision. | 1 | Supported | — | Medium |
| B-07 | Maps show no clustering at the imaged scale. | 1 | Supported | — | Medium |
| B-08 | The ZrTe3 units are trigonal prismatic chains. | 1 | Contradicted | Cosmetic | High |
| B-09 | A (0, y, 1/4) site in Cmcm is 4c, not 4e. | 1 | Contradicted | Cosmetic | High |
| C-01 | The peak is plainly at about 90 K. | 1 | Supported | — | High |
| C-02 | An established reading for similar crystals, but not tested here and not shown by the cite | 2 | Partially Supported | Minor | Medium |
| C-03 | Large ρxx oscillations, roughly periodic in 1/B, are visible. | 1 | Supported | — | High |
| C-04 | The trace shows three maxima and two clear minima, about two periods. | 1 | Partially Supported | Minor | Medium |
| C-05 | Oscillations from about 0.38 T are seen, but ref. [12] reports a much lower onset in ZrTe5 | 2 | Partially Supported | Major | High |
| C-06 | Order of magnitude is sound; the single-slope value depends on the fit window. | 2 | Partially Supported | Minor | Medium |
| C-07 | Follows from Figs. 4b and 4c, but other readings of Fig. 4 give about 8 × 10^5; no uncertainty; comparable to earlier ZrTe5. | 2 | Partially Supported | Major | Medium |
| C-08 | ρxx rises smoothly through 1.3 T; the slope change is in ρxy. | 1 | Contradicted | Minor | High |
| C-09 | A low oscillation frequency puts the quantum limit within a few tesla, but the field is no | 2 | Partially Supported | Major | Medium |
| C-10 | The Hall shoulder moves to higher field on tilting and fades near in-plane; neither robust | 2 | Unsupported | Minor | High |
| D-01 | Good quality and large size are shown; superiority and an electronic benefit of the optimi | 2 | Partially Supported | Major | High |
| D-02 | The paper's data come from one growth recipe, so cannot show that control is what matters; | 2 | Partially Supported | Major | High |
| D-03 | Large crystals with low carrier density and clear SdH are usable for such studies. | 1 | Supported | — | Medium |
| E-01 | Established; the paper does not itself measure a Berry phase. | 1 | Supported | — | Medium |
| E-02 | Sample dependence of ZrTe5 is documented. | 1 | Supported | — | Medium |
| E-03 | Ref. [5] reports an anomalous Hall effect, not an anomalous quantum Hall effect. | 1 | Partially Supported | Minor | High |
| E-04 | Ref. [16] is a first-principles calculation, not an STM or ARPES study. | 1 | Partially Supported | Minor | High |
| E-05 | Ref. [26] reports this comparison. | 1 | Supported | — | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | F. Tang et al., Three-dimensional quantum Hall effect and metal-insulator transition in ZrTe5, Nature 569, 537 (2019) | full_text | confirmed |
| C-002 | P. Shahi et al., Bipolar Conduction as the Possible Origin of the Electronic Transition in Pentatellurides: Metallic vs Semiconducting Behavior, Phys. Rev. X 8, 021055 (2018) | full_text | confirmed |
| C-003 | Q. Li et al., Chiral magnetic effect in ZrTe5, Nat. Phys. 12, 550 (2016) | full_text | confirmed |
| C-004 | Y. Zhang et al., Electronic evidence of temperature-induced Lifshitz transition and topological nature in ZrTe5, Nat. Commun. 8, 15512 (2017) | full_text | confirmed |
| C-005 | D. Xing et al., Rashba-splitting-induced topological flat band detected by anomalous resistance oscillations beyond the quantum limit in ZrTe5, Nat. Commun. 15, 4407 (2024) | full_text | confirmed |
| C-006 | H. Weng, X. Dai, Z. Fang, Transition-Metal Pentatelluride ZrTe5 and HfTe5: A Paradigm for Large-Gap Quantum Spin Hall Insulators, Phys. Rev. X 4, 011002 (2014) | full_text | confirmed |
| C-007 | S. Nishihaya et al., Anomalous Hall Effect in the Dirac Semimetal Cd3As2 Probed by In-Plane Magnetic Field, Phys. Rev. Lett. 135, 106603 (2025) | full_text | confirmed |
| C-008 | Z. Fan et al., Transition between strong and weak topological insulator in ZrTe5 and HfTe5, Sci. Rep. 7, 45667 (2017) | abstract | confirmed |
| C-009 | J. Wang et al., Vanishing quantum oscillations in Dirac semimetal ZrTe5, Proc. Natl. Acad. Sci. 115, 9145 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- [12], [26], [34], [13], [14], [18], [5] were read as arXiv preprints; published versions not opened. The onset-field comparison rests on the preprint of [12].
- [16] and [21] abstract only. Other references were not opened.
- No raw data; values read or digitized from figures carry reading errors.
- No supplementary material exists for the paper; supplements of [12] were not in the preprint copy read.
