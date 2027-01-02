# Review of "Demonstration of Robust Chiral Edge Transport in Field-Induced Chern Insulator MnBi2Te4 Devices with Engineered Geometric Defects"

| | |
|---|---|
| Paper | arXiv:2603.03927v2 (journal record: Phys. Rev. Lett. 137, 156601, not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper cuts slits into MnBi2Te4 devices with an AFM tip and finds that the field-induced C = 1 state still gives near-quantized resistances. That observation holds: three slit devices show values within about 2% of the chiral-edge predictions, and one device was measured before and after. The stronger readings are narrower than stated. Only one of the six cuts on measured devices (s3-B) is shown by AFM and SEM to reach the substrate, and that device has only two-terminal data. The slits start at one edge and leave a passage to the other, so they lengthen the edge path without bringing opposite edges together, and ideal transport values are the same with or without them. The main reason for caution is that the transport data cannot by themselves show that a cut was complete (I-1).

**In plain language.** In this kind of material, electric current is expected to run one way around the rim of the sample and not be bounced backwards. The authors scratched narrow slots into the samples and the current still behaved that way. This is what theory predicts for slots of this kind. The paper shows that one slot goes all the way through, but not the others, and it calls the test more severe and more novel than it has shown.

## 2. What the paper establishes

- A field-induced Chern insulator state in s1, s2 and s4, with quantized Hall and vanishing longitudinal resistance (B-01, B-02, D-07), and chiral multi-terminal signatures (B-04).
- AFM nanomachining can cut through a flake: shown on cut s3-B by a profile into bare substrate and by SEM, and on a test flake (C-01, G-03).
- Devices with slits remain near-quantized in four-, two-, three-terminal and nonlocal configurations (D-01, D-02, D-04, D-05, D-06).
- On s3, a two-terminal plateau near 0.98 h/e² is present before and after cutting (E-01).
- The ideal values in Table I are correct: all 45 were recomputed (F-01). Vacuum tunnelling across the trench is negligible (F-04), and the paper states that it cannot separate pure edge rerouting from edge-bulk coexistence (F-05).

Done well: both field signs and both sweep directions are shown; a before/after comparison on one device; direct topography and SEM on one measured cut.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Severing is shown for one cut, and transport cannot supply it for the others (F-03, G-01)

Figs. S6 and S7 both show cut s3-B. No depth data are given for s2-A, s2-B, s4-A, s4-B or s3-A, yet p. 9 states that "the structural cuts reach the substrate" on the basis of those figures. Because a chiral ring gives the same resistances with or without a slit, a thin conducting remnant at the bottom of an unchecked trench would reproduce the s2 and s4 results. The same procedure worked on s3-B and a test flake, and the s2 slits are visible optically, so the cuts are probably through; this has not been shown. The abstract's "strong evidence" (G-01) therefore holds in a narrower form: near-quantized chiral transport in devices with slits, with verified severing for one slit measured two-terminal. AFM line profiles across the s2 and s4 cuts would settle it.

#### I-2: The s3 before/after comparison is thin for "strong evidence" of immunity (E-03)

The comparison is one two-terminal pair on one device, with the back gate moved from 33 V to 12 V, no gate sweeps, and no Rxx or Ryx for s3. The plateaus lie 1.4% (before) and 2.0% (after) below h/e². Both traces also fall to about 0.4 h/e² near ±4.5 T (Fig. 3e,f), which the text does not mention; this is outside the quantized range and unchanged by cutting, so it does not itself count against the comparison. The multi-terminal data on s2 and s4 support edge transport in slit devices but have no before measurement. What stands: the near-h/e² plateau survives two slits, one of them shown to be through. Four-terminal data and gate sweeps before and after would settle it.

#### I-3: "First" and "extreme" go beyond the evidence (G-02)

The modifications are slits 10-450 nm wide (as tabulated) that leave the opposite edge connected; the passage width is never given. The QAH effect is reported to persist in a Hall bar about 72 nm wide, though no longer exactly quantized (Ryx about 0.95 h/e², Rxx about 0.19 h/e²) [C-001]; such narrowing is a harsher test of coupling between edges. The paper defines Chern insulators as quantum anomalous Hall insulators (p. 1), so the 2009 photonic demonstration of edge states passing metallic obstacles [C-003] (abstract and opening text read) is related work, not a precedent that defeats "first". This review found no earlier AFM-slit test on an electronic Chern insulator, but its search was not exhaustive; the objection is mainly to "extreme". A defensible statement is: an early post-fabrication slit test of a field-induced Chern insulator in MnBi2Te4.

## 4. Minor and cosmetic points

- Every two-terminal plateau (0.980-0.996 h/e²) is below h/e², the floor with any series resistance: a current or voltage calibration offset, or parallel conduction, of 0.4-2% (D-03; also B-03). No uncertainties are given for any resistance.
- Fig. 3e,f: the dashed lines captioned h/e² sit at about 0.98 and 0.95 h/e² on the panels' own axes, so the data in 3f appear to match a line they are below (E-04).
- Table S2 gives 10 nm for cut s3-A; Fig. S3d shows a slit about 0.1 µm wide (E-05).
- Table S1 omits s4 and all nonlocal data, although the text cites it for "all tested configurations" (F-02).
- How severely the slits obstruct bulk transport is asserted, not measured (C-03).
- The gate shift after cutting is attributed, tentatively, to air exposure without data (E-02).
- The introduction could cite related work on narrowed QAH devices and photonic edge states (A-02).
- Fig. S1 data for s1 are labelled Vbg = 1.5 V; Fig. 1 uses 1 V. The layer number of s2 is not stated.
- Ref. 10 prints the compound as BiMn2Te4; the record title and abstract read Bi2MnTe4 [C-011] (cosmetic).

![Fig. 3 panels e and f with dashed reference lines](figures/fig3ef.png)

*Compare the dashed line in each panel with the 1.0 tick: it is slightly below in (e) and clearly below in (f). From Fig. 3 of Wang et al., arXiv:2603.03927v2; cropped to panels (e) and (f), with a solid green line added at 1.00 h/e² on each axis.*

## 6. References

Refs. 22, 29, 32, 33 and 35 support their use. Ref. 36 supports the work-function number only in part (a computed 4.8 eV rather than about 4 eV), which does not change the conclusion. Refs. 22, 29 and 35 were read as arXiv versions. For ref. 10 the abstract was read. The paper's other references were record-checked only or, for ref. 34 (a book), not checked. No retraction or correction notice was reported. Uncited work read: [C-001], [C-002] (arXiv versions) and [C-003] (publisher page). Most sources were read only in their abstracts and opening passages (Appendix B).

## 7. Methods

Multi-terminal consistency with Landauer-Büttiker theory is sound. Cut verification is direct for s3-B and absent for the other measured cuts. The slit geometry is a mild perturbation whose remaining width is not given. Calibration and uncertainties are missing, and two-terminal values below h/e² show that this matters at the percent level. The one before/after control lacks gate sweeps and four-terminal data. Raw data are available on request only.

## 8. What would settle the open questions

1. AFM profiles across the s2 and s4 cuts (smallest set for I-1), or an electrical isolation test.
2. Rxx, Ryx, three-terminal data and gate sweeps before and after cutting on one device (I-2).
3. Channel and passage widths; slits extended towards the opposite edge until quantization changes (I-3).
4. Measured current, a reference resistor and uncertainties.
5. Corrected Fig. 3 lines and Table S2; deposited raw data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: field-induced Chern insulator state | established |
| C-01: cut reaching the substrate by AFM | established |
| D-01: quantization survives the cut | established |
| D-06: two-, three-terminal, nonlocal confirm edge transport | established |
| E-01: s3 values before and after | established |
| E-03: strong evidence of immunity from s3 | established in part |
| G-01: strong evidence of robustness | established in part |
| G-02: first evidence, extreme modifications | established in part |
| G-03: AFM nanomachining promising | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | textbook edge-state property | 1 | Supported | none | High |
| A-02 | verification "still lacking" | 2 | Supported | none | Medium |
| A-03 | A-type antiferromagnet | 1 | Supported | none | Medium |
| B-01 | field-induced Chern insulator state | 1 | Supported | none | High |
| B-02 | s1 plateau values | 1 | Supported | none | High |
| B-03 | s1 two-terminal plateau | 1 | Supported | none | High |
| B-04 | chirality from three-terminal data | 1 | Supported | none | High |
| C-01 | cut reaching the substrate | 2 | Supported | none | High |
| C-02 | s2 cut dimensions | 1 | Supported | none | High |
| C-03 | cuts disrupt bulk transport | 2 | Partially Supported | Minor | Medium |
| D-01 | quantization survives | 2 | Supported | none | High |
| D-02 | s2 Hall and longitudinal values | 2 | Supported | none | High |
| D-03 | s2 two-terminal value | 2 | Partially Supported | Minor | Medium |
| D-04 | three-terminal chirality on s2 | 2 | Supported | none | High |
| D-05 | no dissipation or loss of chirality | 2 | Supported | none | Medium |
| D-06 | two-, three-terminal and nonlocal confirmation | 2 | Supported | none | Medium |
| D-07 | s4 longitudinal resistance | 2 | Supported | none | High |
| E-01 | s3 values before and after | 2 | Supported | none | Medium |
| E-02 | origin of the gate-voltage change | 2 | Unsupported | Minor | Medium |
| E-03 | strong evidence of immunity from s3 | 2 | Partially Supported | Major | Medium |
| E-04 | dashed line as h/e² | 1 | Contradicted | Minor | High |
| E-05 | width of cut s3-A | 1 | Contradicted | Minor | Medium |
| F-01 | Table I ideal values | 1 | Supported | none | High |
| F-02 | agreement across all tested configurations | 2 | Partially Supported | Minor | High |
| F-03 | all cuts reach the substrate | 2 | Partially Supported | Major | Medium |
| F-04 | vacuum tunnelling negligible | 1 | Supported | none | High |
| F-05 | scenarios not distinguished | 2 | Supported | none | Medium |
| G-01 | strong evidence of robustness | 2 | Partially Supported | Major | Medium |
| G-02 | first evidence, extreme modifications | 3 | Partially Supported | Major | Medium |
| G-03 | AFM nanomachining promising | 1 | Supported | none | Medium |
| G-04 | cut proposal for Majorana modes | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhou et al., PRL 130, 086201 (2023) | abstract (arXiv) | corrected |
| C-002 | Qiu et al., PRL 128, 217704 (2022) | abstract (arXiv) | confirmed |
| C-003 | Wang et al., Nature 461, 772 (2009) | abstract | confirmed |
| C-004 | Xie et al., arXiv:2012.15523 | abstract | confirmed |
| C-005 | Akhgar et al., ACS AMI 14, 6102 (2022) | full_text (arXiv) | confirmed |
| C-006 | Li et al., npj Quantum Mater. 10, 89 (2025) | full_text | confirmed |
| C-007 | Zhang et al., Nat. Commun. 16, 5587 (2025) | abstract | confirmed |
| C-008 | Zhu et al., Nat. Commun. 16, 963 (2025) | abstract | confirmed |
| C-009 | Ying et al., PRB 105, 085412 (2022) | abstract (arXiv) | confirmed |
| C-010 | Fox et al., PRB 98, 075145 (2018) | abstract (arXiv) | confirmed |
| C-011 | Lee et al., CrystEngComm 15, 5532 (2013) (ref. 10) | abstract | confirmed |

## Appendix C: Limits of this review

- The published PRL version was not opened; it may differ from arXiv v2.
- Wang et al. 2009 was read only as far as the publisher page shows; open repository copies were refused by this session's network settings.
- C-001, C-002, C-004 and C-007 to C-010 were downloaded but only their abstracts and opening or matching passages were read; they are recorded at abstract level.
- Most of the paper's references were checked as records only; the review relies on none of those. "All" under citation verification refers to the sources in Appendix B. The core checklist cards' own benchmark sources were not opened and no finding rests on them.
- Passage widths and the s3-A width were estimated from low-resolution images.
- Underlying data are not public, so no trace could be reanalysed.
- The search for earlier slit experiments was brief.
