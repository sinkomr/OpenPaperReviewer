# Review of "ZnO/Ni interface-activated enhancement of spintronic terahertz emission from Ni/Pt bilayers"

| | |
|---|---|
| Paper | arXiv:2610.36889 v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary
The paper reports that a ZnO layer beneath Ni in sputtered Ni/Pt raises THz emission by up to about 2.8 times, attributed to a short-range ZnO/Ni interface effect. The data show a magnetisation-odd signal that is larger on ZnO in several stacks, saturating within about 1 nm of ZnO. The main problem is that the figures disagree with each other and with the text: at Ni 3 nm the gain is about 2.5 in Figs 1, 2 and 4 but about 1.1 in Fig 3b; Fig 3 legends give different thicknesses from its caption; and a Cu spacer leaves 1.8 times the reference, though the text says it returns close to it. The mechanism is not isolated from changes in Ni growth, dead layer or pump absorption.

**In plain language.** Adding a thin zinc oxide layer under a nickel/platinum film made it emit a stronger terahertz pulse. The size of the gain differs between the paper's own graphs. Why it happens has not been shown.

## 2. What the paper establishes
- A ZnO film alone gives no visible signal (A-01); in the main Ni(3)/Pt(3) comparison the ZnO stack is 2.2 to 2.8 times stronger (A-02).
- The signal reverses with field and follows a sinusoid in field angle, with no azimuthal anisotropy (B-01, B-02, B-04, B-05).
- The gain sets in within about 1 nm of ZnO and then saturates, which argues against a bulk ZnO effect (C-04). This is the strongest part of the work.
- The excess is confined to thin Ni (C-02); Pt dependence peaks near 2 nm (C-05); Ni and Pt are both needed (C-07).
- Underlayer comparisons: ZnO far above Al2O3, Cu below bare (D-01, D-02); no ZnO/Fe emission and no gain for Fe/Pt (D-10, D-11).
- The best ZnO stacks beat the best bare Ni/Pt stacks plotted (F-03). Context statements F-01, F-02, F-04 stand.

## 3. Main problems

### 3.1 Critical
None.

### 3.2 Major

#### I-1: The size of the enhancement is not reproduced across figures (A-03)
"Up to approximately 2.8" agrees with Figs 1, 2 and 4 at Ni 3 nm (2.5 to 2.8), and optimum-to-optimum ratios in Fig 3 are about 2.6 (Ni series) and 3.7 (Pt series). But the nominal Ni 3 nm comparison reads 1.1 in Fig 3b, and Fig 3 legends give ZnO 4 nm and Ni 1.5 nm where caption and text give 40 nm and 3 nm (C-06). An enhancement exists; its value and reproducibility need replicate depositions.

#### I-2: The Cu-spacer signal is not close to the reference (D-06)
ZnO/Cu/Ni/Pt reads 76, against 42 for the reference and 106 for ZnO/Ni/Pt.

#### I-3: A required direct contact is not shown (D-07)
With 1 nm Cu about half of the excess remains. The drop (28 %) is also about that produced by a 2 nm Cu underlayer on glass (26 %), so Cu itself may account for much of it. A Cu thickness series with matched Cu references would be needed. The interface-rather-than-bulk conclusion (C-04) does not depend on this.

#### I-4: Ordinary causes of the gain are not all excluded (D-08, E-01)
No pump absorption, THz impedance or magnetometry is reported, though emitted field depends on the first two as well as on current [C-001]. The signal onset moves to thinner Ni on ZnO (Fig 3b), as a change of Ni continuity or dead layer would give; film structure can change amplitude [C-004]. Bulk ZnO optics is disfavoured (C-04).

#### I-5: Key supporting results are only in an unsupplied supplement (D-03, D-09)
XRR widths and the reversed-stack result cannot be judged. As worded, a similar gain in ZnO/Pt/Ni, where ZnO touches Pt and not Ni, would cut against the ZnO/Ni attribution.

## 4. Minor and cosmetic points
- C-01: the ZnO series is not larger "over most of" the Ni range; the curves overlap from 3 to 15 nm. The paper's next sentence already confines the gain mainly to thin Ni.
- C-06: the Fig 3 sample labels in caption and text disagree with the legends, which match Fig 3b at Ni 1.5 nm.
- C-03, D-12: growth, dead-layer or continuity changes could produce the thin-Ni and Ni-only behaviour.
- B-03: the field sweep stops at 500 Oe and the trilayer is still rising.
- B-06: the spectra show no broadening with ZnO (FWHM about 1.35 to 1.1 THz, ±0.15).
- B-07, D-05, D-13: results only in the supplement.
- D-04: only one oxide gives a large gain.
- E-02: defects, fields and Ni state are untested, and worded as possibilities.
- The Pt-dependence text cites "Figs. 3(c) and 3(d)" for panels 3(d,e); delay times in Fig 3c,f are not discussed; error bars are undefined outside Fig 2d.

## 5. Concerns raised at intake
None (standard review).

## 6. References
Full text read for [17] (supports) and [25] (supports in part: nothing on oxygen defects or growth sensitivity) and [34] (supports in part: a different interface). Abstract only for [22] (supports) and [35] (supports in part). [26] was not reached. Records checked by script matched.

## 7. Methods
Sound: field reversal, angle dependences, ZnO thickness series, underlayer and Fe controls. Gaps: sample labelling and replication, normalisation by absorption and impedance, magnetic and structural characterisation, a single Cu spacer thickness, undefined uncertainties, missing supplement (Topics 1-6).

## 8. What would settle the open questions
1. Correct the Fig 3 sample labels and repeat Ni(d)/Pt against ZnO/Ni(d)/Pt on several depositions (smallest set for I-1).
2. Magnetisation versus Ni thickness, pump absorbance and THz sheet conductance for both series (I-4).
3. ZnO/Cu(t)/Ni/Pt and Cu(t)/Ni/Pt with several Cu thicknesses (I-2, I-3).
4. Post the supplement, above all the ZnO/Pt/Ni result (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: up to about 2.8-fold gain | established in part |
| B-05: spintronic field and angle dependence | established |
| C-04: interface, not bulk ZnO | established |
| C-07: emission tied to Ni/Pt | established |
| D-07: direct ZnO/Ni contact required | established in part |
| D-08: controls exclude simple origins | established in part |
| E-01: more current injected into Pt | established in part |
| F-03: strategy for Ni/Pt emitters | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ZnO alone does not emit | 1 | Supported | none | Medium |
| A-02 | Enhancement about 2.5 in Fig 1 | 2 | Supported | none | High |
| A-03 | Size of the enhancement | 2 | Partially Supported | Major | High |
| B-01 | Field reversal | 1 | Supported | none | High |
| B-02 | Front and back excitation | 1 | Supported | none | Medium |
| B-03 | Saturation below 1000 Oe | 1 | Partially Supported | Minor | Medium |
| B-04 | No in-plane anisotropy | 1 | Supported | none | High |
| B-05 | Angular dependence | 1 | Supported | none | High |
| B-06 | Bandwidth broadening | 2 | Unsupported | Minor | Medium |
| B-07 | Mica substrate bandwidth | 1 | Cannot Evaluate | Minor | High |
| C-01 | Larger over most of the Ni range | 2 | Contradicted | Minor | High |
| C-02 | Enhancement strongest for thin Ni | 2 | Supported | none | High |
| C-03 | ZnO modifies the near-interface Ni | 2 | Partially Supported | Minor | Medium |
| C-04 | Interface, not bulk ZnO | 2 | Supported | none | High |
| C-05 | Nonmonotonic Pt dependence | 1 | Supported | none | High |
| C-06 | Which samples the Pt series used | 1 | Contradicted | Minor | High |
| C-07 | Emission stays tied to Ni/Pt | 1 | Supported | none | Medium |
| D-01 | ZnO is the strongest underlayer | 1 | Supported | none | High |
| D-02 | Cu underlayer lowers the signal | 1 | Supported | none | High |
| D-03 | XRR peak widths | 2 | Cannot Evaluate | Major | High |
| D-04 | Oxide versus metal interface | 2 | Partially Supported | Minor | High |
| D-05 | Growth and annealing trends | 2 | Cannot Evaluate | Minor | High |
| D-06 | Cu spacer brings signal to reference | 2 | Contradicted | Major | High |
| D-07 | Direct contact required | 2 | Partially Supported | Major | Medium |
| D-08 | Controls exclude simple origins | 2 | Partially Supported | Major | Medium |
| D-09 | Enhancement in ZnO/Pt/Ni | 2 | Cannot Evaluate | Major | High |
| D-10 | No emission from ZnO/Fe | 1 | Supported | none | High |
| D-11 | No enhancement for Fe | 1 | Supported | none | High |
| D-12 | Ni-specific coupling | 2 | Partially Supported | Minor | Medium |
| D-13 | Co shows no enhancement | 2 | Cannot Evaluate | Minor | High |
| E-01 | More angular-momentum current into Pt | 2 | Partially Supported | Major | Medium |
| E-02 | Proposed microscopic causes | 2 | Unsupported | Minor | High |
| F-01 | Ni/Pt is a weaker emitter | 1 | Supported | none | Medium |
| F-02 | VO2/Ni/Pt precedent | 1 | Supported | none | Medium |
| F-03 | A strategy for Ni/Pt emitters | 2 | Supported | none | Medium |
| F-04 | ZnO properties | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Seifert et al. 2016 | full_text | confirmed |
| C-002 | Li et al. 2018 | full_text | confirmed |
| C-003 | Mishra et al. 2024 | full_text | confirmed |
| C-004 | Nenno et al. 2019 | full_text | confirmed |
| C-005 | Zhou et al. 2024 | abstract | confirmed |
| C-006 | Xu et al. 2025 | abstract | confirmed |
| C-007 | Zhao et al. 2024 | metadata | unverified |

## Appendix C: Limits of this review
The supplementary material (S1-S12) was not available. [26] was not reached (publisher host blocked); [5], [13], [14] and other background references were not opened. Values were read from plots, with no raw data. Outside sources read as preprints where noted. The search for prior work was brief.
