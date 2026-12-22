# Review of "Native-oxide-driven layer asymmetry, two-step switching and exchange bias in Co/Ir/Co trilayers"

| | |
|---|---|
| Paper | arXiv:2610.33595, v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper argues that the native oxide on the top Co layer of Si/Co/Ir(5 nm)/Co trilayers makes the two Co layers inequivalent, removes a constant amount of magnetic Co, causes two-step reversal and produces low-temperature exchange bias. The measurements themselves are largely clear: oxidized Co appears only at the surface of the profiled stack, the zero-field-cooled magnetization switches in one or two stages between 171 and 248 K, and the 4 nm stack has a coercivity above 1 kOe at 175 K. The quantitative picture built on them needs revision. The most important reason is that the paper's own magnetization values give between about 2.4 and 4 nm of inactive Co across the four stacks, not a constant 2.6 nm, and the dead-layer analysis omits the oxide from the fitted equation. The XPS fit shown also implies much less metallic Co at the surface than the 30% used (and plotted in Fig. 5a). Exchange bias and the layer-by-layer switching are plausible but untested without field cooling or a capped control. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The films show real and interesting changes in how their magnetism flips with temperature and thickness. The oxide skin on top is real, but how thick it is and how much magnetic metal it removes are not settled. The explanation that the two cobalt layers flip separately and that the oxide causes the shifts may be right, but the experiments that would test it were not done.

## 2. What the paper establishes

- No crystalline secondary phase is detected; crystallite size rises from about 5 to 6.6 nm (A-01, A-02).
- Oxidized Co is detected only at the top surface of the 10 nm stack (A-06).
- MS rises with tCo and is nearly temperature independent except at 2 nm (B-01, B-02, B-04, B-11).
- The zero-field-cooled magnetization rises between 171 and 248 K (C-01), and the flat field-cooled branch argues against superparamagnetic blocking (C-02).
- Coercivities at 175 K are as stated, each quoted 200 Oe crossing lies within 20 K of a step (except at 6 nm, as the paper says), and grain size alone does not explain the coercivity (C-03, C-06, C-07).
- The XRR table shows larger departures from nominal thickness for the thin stacks (A-04).

The structural discussion states its own limits carefully (composite diffraction peak, overlapping reflections, TEM films on a different substrate).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The inactive Co thickness is neither constant nor correctly counted (B-07, B-06)

Stack by stack, 2tCo(1 − MS/M0) with M0 = 1422 emu/cm³ and the Table 1 values gives 2.4, 3.1, 3.9 and 2.4 nm for tCo = 2, 4, 6 and 10 nm; the paper checks only the 2 and 10 nm stacks. Table 1's own layer thicknesses predict 978 and 1126 emu/cm³ for 4 and 6 nm, against 863 and 961 listed. Eq. 2 contains no tox although the Fig. 7 caption says it does. With MS normalised to the total Co volume, the fit implies 4δ ≈ 3.1 nm of inactive Co in total; the paper instead adds tox to 2δ and gets 2.6 nm. With tox = 1.1 nm, δ would be about 1.0 nm, changing every magnetic thickness in Table 1. That each stack lacks some magnetic Co stands. The volume behind MS is also uncertain, since XRR thicknesses exceed nominal by up to 3 nm (A-05). Resolution: measured volumes, a stated model with all contributions, and uncertainties.

#### I-2: Oxide thickness does not follow from the fit shown (A-07)

Integrating the components of Fig. 5b gives about 8% metallic Co (10% without the satellite), while the text and Fig. 5a give 30%. The paper's own overlayer formula with the fitted share gives an oxide near 3.7 nm and about 2.1 nm of consumed Co, against 2 and 1.1 nm. This rests on the review's digitization of a plotted fit; fitted areas from the authors would settle it.

#### I-3: The split of inactive Co between the layers is assumed (B-08, B-09)

The Si/Co interface is taken as sharp, although the Introduction expects intermixing there, and nothing measures it. A related study found nonmagnetic Co at a Co/Si interface [C-001]. The 1.1 nm difference between the layers is therefore not determined. A layer-resolved moment measurement would settle it.

#### I-4: Two-step switching is observed but not tied to the two layers (C-04)

No loop shows two levels, no control removes the asymmetry, and the step heights are nearly equal although Table 1 predicts unequal moments. Domain or pinning populations within a layer are not excluded. Capped and single-layer controls, or XMCD/PNR, would test it.

#### I-5: Exchange bias and oxide pinning are not demonstrated (D-01, D-02)

The shifts are small (7–55 Oe), of both signs under one protocol, measured at one temperature below 250 K, without field cooling, offset calibration or capped reference. Co/CoO coupling is established in general [C-003] and is a likely source of the 4 nm coercivity rise, but small shifts can be instrumental [C-007]. ±Field-cooled loops and a capped stack would settle it.

#### I-6: The oxide's causal role is untested (E-01, E-02)

No oxide-free or capped stack was measured, so the oxide cannot be separated from the different seed layers. The paper itself recommends capped references for other studies.

## 4. Minor and cosmetic points

- The XRR excesses of 2.1 and 3.1 nm (2 and 4 nm stacks) are not explained by an oxide that adds about 0.9 nm (A-05).
- The dilution numbers do not follow from Table 1: the top layers are 1.9 and 3.7 times that of the 4 nm stack, not 3.5 and 7 (the numbers fit a 3 nm stack). Inverse-thickness scaling [C-002] gives about 25 and 13 Oe, of the order of the field offset (D-05).
- Table 1 gives MS = 863 emu/cm³ for 4 nm; Fig. 7a plots about 811 (B-03).
- The 0.01 nm change of δ with temperature is far inside its uncertainty (B-05).
- "About 0.15 nm" left in the 2 nm top layer has no meaningful precision (B-10).
- The single step at 10 nm is explained after the fact (C-05).
- The source of the shifts at 380 K is asserted, not measured (D-03); the blocking temperature is only bounded, and only if the oxide is the cause (D-04).
- "Controls" overstates what the thickness series shows (E-03).
- Fig. 4's histograms appear crossed with the micrograph labels (A-03).
- "Sharp steps" does not describe the broad 6 nm rise (noted under C-01).
- Fig. 12 and p. 9 refer to a "3 nm" stack; Fig. 6's axis is labelled MS for M; references [36], [37] have an empty year.

## 6. References

Meiklejohn and Bean [C-003] and Skumryev et al. [C-005] support their use. Wang et al. [C-006], Bufaiçal and Bittar [C-007] and Ambrose and Chien [C-004] support narrower statements (a different system, or a warning about artefacts). Roy et al. [C-011], Strohmeier [C-009], Nogués and Schuller [C-010] and Parkin [C-008] could not be judged from what was reached. For [46] the record gives a title about oxide on aluminium and pages 51–56.

## 7. Methods

Sound: the diffraction discussion, and the ZFC/FCW protocol as a test against blocked superparamagnetism. Gaps: sample volume and thickness for MS; the dead-layer model; XPS fit reporting; no loops across the switching range; loop shifts without field cooling or offset calibration; no capped controls; data only on request.

## 8. What would settle the open questions

The first three address the dead-layer analysis (I-1, I-3).

1. Moments, measured areas and layer-fitted XRR thicknesses for each sample, with uncertainties.
2. The dead-layer model written with all terms and refitted.
3. Polarized neutron reflectometry (or XMCD) on the 4 nm stack to give each layer's moment.
4. The XPS component areas, or a cross-section TEM measurement of the oxide.
5. Capped trilayers and single layers: ZFC/FCW and loops every 10–20 K from 170 to 250 K.
6. ±Field-cooled loops with a measured trapped field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: oxidation confined to the top surface | established |
| A-07: 1.1 nm of Co forms a 2 nm oxide | established in part |
| B-09: top layer 1.1 nm thinner magnetically | established in part |
| C-01: steps between 171 and 248 K | established |
| C-02: thermal switching, not superparamagnetic blocking | established |
| C-04: 4 and 6 nm layers switch separately | established in part |
| D-01: oxide pinning in the 4 nm stack | established in part |
| D-02: shifts are exchange bias from the oxide | established in part |
| E-01: oxide makes layers inequivalent and governs reversal | established in part |
| E-02: oxide produces asymmetry, two steps and exchange bias | established in part |

B-07 (nearly constant inactive thickness) is stated in Sec. 4 and p. 7, not in the title or abstract, and no abstract claim rests on it; it is contradicted by the paper's own values, while some loss of magnetic Co in every stack stands (I-1).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | no secondary phase | 1 | Supported | none | High |
| A-02 | crystallite size | 1 | Supported | none | Medium |
| A-03 | grain sizes | 1 | Partially Supported | Minor | High |
| A-04 | XRR deviations | 1 | Supported | none | High |
| A-05 | cause of XRR deviations | 2 | Unsupported | Minor | High |
| A-06 | oxide only at top | 1 | Supported | none | Medium |
| A-07 | oxide thickness | 2 | Partially Supported | Major | Medium |
| B-01 | MS vs thickness | 1 | Supported | none | Medium |
| B-02 | MS vs temperature | 1 | Supported | none | High |
| B-03 | Table 1, 4 nm MS | 1 | Contradicted | Minor | High |
| B-04 | fitted M0 | 1 | Supported | none | Medium |
| B-05 | δ vs temperature | 2 | Unsupported | Minor | High |
| B-06 | δ per interface | 2 | Contradicted | Major | High |
| B-07 | constant inactive Co | 2 | Contradicted | Major | High |
| B-08 | sharp Si/Co | 2 | Unsupported | Major | Medium |
| B-09 | top layer thinner | 2 | Partially Supported | Major | Medium |
| B-10 | 0.15 nm remnant | 2 | Partially Supported | Minor | High |
| B-11 | discontinuous Co | 2 | Supported | none | Medium |
| C-01 | ZFC steps | 1 | Supported | none | High |
| C-02 | thermal switching | 2 | Supported | none | Medium |
| C-03 | HC vs Tsw | 1 | Supported | none | Medium |
| C-04 | separate switching | 2 | Partially Supported | Major | Medium |
| C-05 | 10 nm merge | 2 | Unsupported | Minor | Medium |
| C-06 | HC at 175 K | 1 | Supported | none | High |
| C-07 | interfaces vs grains | 2 | Supported | none | Medium |
| D-01 | oxide pinning, 4 nm | 2 | Partially Supported | Major | Medium |
| D-02 | exchange bias | 2 | Partially Supported | Major | Medium |
| D-03 | 380 K offset | 1 | Unsupported | Minor | Medium |
| D-04 | blocking temperature | 2 | Partially Supported | Minor | Medium |
| D-05 | dilution scaling | 2 | Contradicted | Minor | High |
| E-01 | oxide governs reversal | 2 | Partially Supported | Major | Medium |
| E-02 | oxide gives three effects | 2 | Partially Supported | Major | Medium |
| E-03 | chemistry controls | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Banu | full_text | confirmed |
| C-002 | F. Radu and H. Zabel | full_text | confirmed |
| C-003 | W. H. Meiklejohn and C. P. Bean | abstract | confirmed |
| C-004 | T. Ambrose and C. L. Chien | abstract | confirmed |
| C-005 | V. Skumryev | abstract | confirmed |
| C-006 | B. M. Wang et al. | full_text | confirmed |
| C-007 | L. Bufaiçal and E. M. Bittar | full_text | confirmed |
| C-008 | S. S. P. Parkin | abstract | unverified |
| C-009 | B. R. Strohmeier | metadata | unverified |
| C-010 | J. Nogués and I. K. Schuller | metadata | unverified |
| C-011 | R. Roy | metadata | unverified |

## Appendix C: Limits of this review

- Publisher pages for several references were not reachable; [20], [46], [59] and [33] could not be judged. [48], [53]–[56] and most background references were not opened.
- No raw data were available. XPS areas and several plot values were read by the reviewer from rendered figures.
- The dead-layer checks assume MS is normalised to the total nominal Co volume, as the paper's own 2.6 nm cross-check implies.
- No supplementary material exists for this preprint.
