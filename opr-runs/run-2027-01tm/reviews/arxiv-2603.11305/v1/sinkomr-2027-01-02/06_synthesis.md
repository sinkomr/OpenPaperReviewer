# Review of "Intrinsic Even-Odd Thickness-Driven Anomalous Hall in Epitaxial MnBi2Te4 Thin Films"

| | |
|---|---|
| Paper | arXiv:2603.11305v1 |
| Notices on the paper | none found (arXiv abstract page; listing says "Accepted in Physical Review Materials") |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports MBE-grown MnBi2Te4 films of nominally 4, 5, 6 and 7 septuple layers (SL), characterized by X-ray diffraction and reflectivity, and finds an even-odd dependence of the anomalous Hall effect. The central observation stands: at 2 K the zero-field Hall hysteresis is about 9 to 18 times larger in the 5 and 7 SL films than in the 4 and 6 SL films, and it closes near 23 K. Some wider statements go further than the data. The assignment of one sign to "intrinsic" antiferromagnetism and the other to defects is not demonstrated, and reference [38], cited as confirming it, gives the intrinsic component a sign that depends on parity. "Minimal defects" and "pure" ferromagnetism are not quantified for the measured films. The conclusion's "nearly absent" holds for the zero-field signal, not for the field-induced one.

**In plain language.** The authors grew very thin magnetic films and found that films with an odd number of layers keep a strong magnetic memory while films with an even number keep very little. The data show that. They do not yet show which part of the signal comes from crystal defects, or how free of defects the films are.

## 2. What the paper establishes

- XRR and XRD with a kinematic intergrowth model give thickness, roughness and a recognizable intergrowth signature (A-03, A-08). Raw data with fits are shown, including deliberately offset thickness trials.
- Spontaneous (zero-field) anomalous Hall hysteresis alternates with layer parity over four films (B-02, B-04, B-06, B-14), as a prior MBE study also found [C-001].
- The odd-layer hysteresis persists to about 20 K and closes near the expected ordering temperature (B-03).
- Spin-flop features appear in the MR at 3-4 T at low temperature (B-08), and the soft component disappears between 14 and 17 K in 5 SL (B-17).
- The odd-layer sign differs from that of reference [38], as the paper says, given matching wiring signs (C-02). Raw and symmetrized transport data are shown (Fig. S3).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sign assignment to intrinsic and defect magnetism (C-01, C-03, C-08)

The intrinsic sign is called negative (up sweep minus down sweep) and said to be confirmed by reference [38]. That work gives the AFM component a sign that flips between even and odd thickness; read in the same up-minus-down sense, its odd-layer loops are positive, opposite to the 5 and 7 SL films here [C-001]. An earlier study the paper cites reports that surface oxidation can reverse the sign [C-004]. No sign convention relative to magnetization is given. The attribution of the other sign to QL intergrowths rests on the likeness between the 4 SL film, which shows no resolved split, and one Bi-rich split-peak film. That Bi-rich film does differ from the stoichiometric 6 SL film, but one pair does not separate intergrowths from antisites or doping. Opposite-sign contributions are visible, and the sign of the soft part agrees with the earlier two-component analysis [C-001].

To resolve: a loop decomposition for every film with a stated convention, and films with graded, quantified intergrowth content.

#### I-2: "Minimal defects" and "pure" ferromagnetism are stated more firmly than shown (A-01, D-02)

Single XRD peaks exclude heavy intergrowth, not a dilute one, STEM is shown only for a Bi-rich film, and antisites and carrier density are not measured for the transport films. The odd-layer loops keep a soft part of roughly 10-20% at 2 K (Fig. 4c). Table 1 gives 52, 64, 84 and 94 Å, about 3.8, 4.7, 6.2 and 6.9 SL with 1.36 nm per SL [C-001]; the paper states offsets of this order.

To resolve: a defect limit for the measured films, thickness with uncertainties, and carrier densities against growth conditions.

#### I-3: The conclusion's "nearly absent" holds only for the zero-field signal (B-05)

Fig. S3b,d and Fig. 3a,b give an anomalous Rxy, as the paper defines it (Hall resistance minus a linear background), of about 0.56 kΩ for 4 SL and 0.95 kΩ for 5 SL at 9 T. A field-induced step of this kind can come from canting in an even-layer antiferromagnet, and the abstract, which speaks of hysteresis, is supported (B-04). The repair is one qualifier, "spontaneous" or "zero-field"; it is rated Major only because a headline conclusion must be narrowed.

## 4. Minor and cosmetic points

- Each thickness is one film, and no moment is measured; the 4 and 5 SL Hall slopes differ by about four times (single-carrier estimate). Replicates would strengthen the parity result (note on B-02, C-10).
- C-09: thickness non-uniformity is a plausible, untested cause of the small 6 SL signal; "must" is too strong. Surface or disorder asymmetry is also reported for even-SL samples [C-006, C-007].
- A-02: "self-doping" is defined on p. 2 as defect ferromagnetism; its reduction is not compared across growth conditions, and carrier density is not reported.
- A-11: offsets of 0.2-0.3 SL are within the roughness range of the set, but not within the 0.1 SL roughness of the 4 and 5 SL films.
- B-09, B-11: the MR statements (falls above spin flop; monotonic decrease near 20-23 K) do not hold for 5 SL, whose MR rises (Fig. 3d).
- B-19: HSF is still 1.3-2.2 T at 23 K in Fig. 4d; it vanishes between 23 and 25 K.
- B-20: Fig. 4d includes 6, 7 SL and points near 25 K that are not in Fig. 3.
- B-01: the background fit window "9-10T" extends beyond the 9 T data.
- B-07, B-10, B-13, B-15, B-16, B-18: ranges and ratios slightly off or loosely attributed.
- B-12: disorder as the cause of the MR difference is unmeasured.
- C-04: the 4 SL signal changes sign twice; only one change is described.
- C-05, C-06: two origins and the 0.5 T isolation are assumptions.
- C-07: reference [38] gives a defect TC of 15-20 K, not 10-15 K.
- D-01: "large net moment per unit cell" for an antiferromagnet.
- D-04: the route to higher quantization temperature has no supporting data.
- A-05, A-06, A-07, A-09, A-10, A-12: vacancies not shown; simulated 3 SL splitting is about 2°, not 3°; single peaks do not exclude dilute intergrowth; no XRR uncertainties; ±0.5 SL trials do not show sub-ångström accuracy; step flow inferred without data.
- A-04, C-11 (cosmetic): reference [23] (GenX) cited for the growth window; "sign is odd" is unclear.
- Presentation (no claim affected; see Methods notes): a template note remains on p. 1, and the supplement's dBT and dMBT equation numbers are swapped (p. 13).

## 6. References

[19] supports its use. [25] supports the step-flow analogy for Bi2Se3. [20] supports its use as a growth reference; its surface-oxidation sign result is not discussed, and the parity-dependent sign it states is taken from [38]. [38] supports the parity-dependent sign as quoted (C-02), but not a single negative intrinsic sign (C-03), and gives a different TC (C-07). [40], [27], [31] and [29] support their use in part. References outside the reading list were checked as records only.

## 7. Methods

Sound: XRR with offset trials, a clear kinematic XRD model, raw and processed transport shown. Gaps: no fit uncertainties; no defect limit or STEM for stoichiometric films; one film per thickness; background window inconsistent with the field range; no loop decomposition or sign convention; undefined spin-flop extraction; data on request only.

## 8. What would settle the open questions

1. Two-component fits versus temperature with a stated sign convention, on films with graded intergrowth content. (I-1.)
2. XRR uncertainties, a quantitative XRD or STEM defect limit and carrier density on sister films. (I-2.)
3. State zero-field and field-induced anomalous Hall values separately; add replicate films with magnetization or RMCD. (I-3; note on B-02, C-10.)
4. State the actual background window and vary it; show 6 and 7 SL MR and the source of the 25 K points.

No Critical findings, so there is no minimal set for them; item 1 is the most decisive.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Minimal defects and accurate thickness | established in part |
| A-03: XRD and XRR are quantitative probes | established |
| B-02: Even-odd AHE dependence | established |
| B-03: Odd layers: hysteresis up to TN | established |
| B-04: Even layers: minimal response (abstract) | established |
| B-05: AHE nearly absent in even layers | established in part |
| C-01: Sign reversal, intrinsic vs defect | established in part |
| C-03: Intrinsic sign is negative | established in part |
| C-10: AHE tied to antiferromagnetism | established |
| D-02: Critical factors for pure ferromagnetism | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Minimal defects and accurate thickness | 2 | Partially Supported | Major | Medium |
| A-02 | Self-doping minimized | 2 | Partially Supported | Minor | Medium |
| A-03 | XRD and XRR are quantitative probes | 1 | Supported |  | Medium |
| A-04 | Growth temperature window | 1 | Partially Supported | Cosmetic | High |
| A-05 | Defect types seen by STEM | 1 | Partially Supported | Minor | Medium |
| A-06 | 3 SL simulated splitting | 1 | Partially Supported | Minor | Medium |
| A-07 | Single peaks indicate high quality | 1 | Partially Supported | Minor | Medium |
| A-08 | Split peak shows intergrowth | 1 | Supported |  | High |
| A-09 | XRR thickness values | 2 | Partially Supported | Minor | High |
| A-10 | XRR sensitivity | 1 | Partially Supported | Minor | High |
| A-11 | Integer thickness within roughness | 2 | Partially Supported | Minor | Medium |
| A-12 | Step-flow growth | 1 | Partially Supported | Minor | Medium |
| B-01 | Transport data processing | 1 | Partially Supported | Minor | High |
| B-02 | Even-odd AHE dependence | 2 | Supported |  | Medium |
| B-03 | Odd layers: hysteresis up to TN | 2 | Supported |  | Medium |
| B-04 | Even layers: minimal response (abstract) | 2 | Supported |  | Medium |
| B-05 | AHE nearly absent in even layers | 2 | Partially Supported | Major | High |
| B-06 | 2 K hysteresis contrast | 1 | Supported |  | High |
| B-07 | Hysteresis vanishes at 23-26 K | 1 | Partially Supported | Minor | Medium |
| B-08 | MR peaks are spin-flop | 1 | Supported |  | Medium |
| B-09 | MR falls above spin flop | 1 | Contradicted | Minor | High |
| B-10 | Spin flop persists to 20-23 K | 1 | Partially Supported | Minor | Medium |
| B-11 | Paramagnetic MR shape | 1 | Contradicted | Minor | High |
| B-12 | MR difference from disorder | 2 | Unsupported | Minor | Medium |
| B-13 | Hysteresis near spin flop in 4 SL | 1 | Partially Supported | Minor | Medium |
| B-14 | Four-sample hysteresis comparison | 1 | Supported |  | High |
| B-15 | 2 T closure and spin-flop onset | 2 | Partially Supported | Minor | Medium |
| B-16 | Wasp-waist: two components | 2 | Partially Supported | Minor | Medium |
| B-17 | Two temperature scales | 1 | Supported |  | Medium |
| B-18 | Even/odd amplitude ratio | 1 | Partially Supported | Minor | High |
| B-19 | All HSF vanish near 23 K | 1 | Partially Supported | Minor | Medium |
| B-20 | Spin-flop data source | 1 | Partially Supported | Minor | High |
| C-01 | Sign reversal, intrinsic vs defect | 2 | Partially Supported | Major | Medium |
| C-02 | Odd-layer sign vs literature | 2 | Supported |  | Medium |
| C-03 | Intrinsic sign is negative | 2 | Partially Supported | Major | Medium |
| C-04 | 4 SL sign change | 1 | Partially Supported | Minor | High |
| C-05 | Two origins from sign change | 2 | Partially Supported | Minor | Medium |
| C-06 | 0.5 T isolates the AFM part | 2 | Unsupported | Minor | Medium |
| C-07 | Merging and defect TC | 1 | Partially Supported | Minor | High |
| C-08 | 6SL-SP shows QL origin | 2 | Unsupported | Major | High |
| C-09 | 6 SL response from thickness error | 2 | Unsupported | Minor | Medium |
| C-10 | AHE tied to antiferromagnetism | 2 | Supported |  | Medium |
| C-11 | Prior impurity sign | 1 | Unsupported | Cosmetic | High |
| D-01 | Net moment per unit cell | 1 | Contradicted | Minor | High |
| D-02 | Critical factors for pure ferromagnetism | 2 | Partially Supported | Major | Medium |
| D-03 | Step towards QAHE | 1 | Supported |  | Medium |
| D-04 | Route to higher temperature | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhao et al., Nano Lett. 2021 (arXiv:2106.13772v1) | full_text | confirmed |
| C-002 | Bansal et al., Thin Solid Films 2011 (arXiv:1104.3438v2) | full_text | confirmed |
| C-003 | Lapano et al., Phys. Rev. Mater. 2020 (arXiv:2010.14306v1) | full_text | confirmed |
| C-004 | Mazza et al., Adv. Funct. Mater. 2022 (arXiv:2205.10991v1) | full_text | corrected |
| C-005 | Tai et al., ACS Nano 2022 (arXiv:2103.09878v3) | full_text | confirmed |
| C-006 | Yang et al., Phys. Rev. X 2021 (arXiv:2006.07216v1) | full_text | confirmed |
| C-007 | Chen et al., Nano Lett. 2024 (arXiv:2404.03032v1) | full_text | confirmed |
| C-008 | Li et al., Nat. Commun. 2024 (arXiv:2306.02046v2) | full_text | confirmed |

## Appendix C: Limits of this review

- All eight sources were read as arXiv versions; published versions were not opened, and reading was targeted to the relevant passages. Other references that the paper cites for claims ([22], [35], [36] and others) were checked only as bibliographic records, not for content, and the review relies on none of them.
- The sign comparison assumes that this paper and reference [38] use the same Hall wiring sign; both show a negative ordinary Hall slope. Loop directions in [38] were read from its Fig. 3.
- Values read from plots carry the stated reading uncertainties; the carrier-density ratio is a single-carrier estimate.
- No raw data were available. The paper's publisher version was not looked at.
- Books and chapters ([21], [24], [44], [45]) were not checked.
