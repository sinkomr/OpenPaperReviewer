# Phase 1: Checklist and reference triage

## Part A: Checklist

Techniques the paper uses: (1) Nb/TI and Nb/Au Josephson junction array fabrication with SEM; (2) low-temperature transport, Ic(B) extraction from V(I,B) and dV/dI maps (lock-in and oscilloscope IV); (3) RCSJ numerical simulation of arrays (pyJJAsim); (4) an analytical effective-area model (concentric rings, Eq. 1); (5) a COMSOL magnetostatic estimate of flux focusing; (6) a geometric inductance estimate. Ad hoc items were written for techniques (2)-(5), which carry the headline claims; none for (1) beyond the core cards. No user concerns (standard review, run automated).

### Core cards

| Id | Question (short) | Source | Applies to |
|---|---|---|---|
| P-1 | Data behind the main results available, with where and in what form? | C-AVAILABILITY 1 | whole paper |
| P-2 | Analysis code available or analysis described to be repeatable? | C-AVAILABILITY 2 | Secs. III, V; Suppl. A, D, E |
| P-3 | Does each reported quantity carry an uncertainty and its origin? | C-UNCERTAINTY 1 | DeltaB values, B0, Ic, Fig. 3c |
| P-4 | Are uncertainties carried into derived quantities (N_eff, A_ff, beta_L)? | C-UNCERTAINTY 2 | Eq. 1, Suppl. D, E, I |
| P-5 | Is calibration of instruments (field, current, voltage) described? | C-UNCERTAINTY 3 | Sec. IV; Suppl. C |
| P-6 | Is there a control in which the claimed effect should be absent, shown absent? | C-CONTROLS 1 | TI against Au devices; Sec. V-VI |
| P-7 | Protection against expectation (choice of devices shown, fixed analysis)? | C-CONTROLS 2 | Sec. V first paragraph; Fig. 3c outlier |
| P-8 | Is every ordinary alternative to the headline interpretations tested by measurement? | C-CONTROLS 3 | Secs. V, VI; Conclusions |
| P-9 | Is every processing step from raw data to plot described? | C-PROCESSING 1 | Ic extraction, smoothing, rescaling (Figs. 3b, 4, S8) |
| P-10 | Is unprocessed data shown or available for the key results? | C-PROCESSING 2 | Fig. 3b, S7 |
| P-11 | Do features survive reasonable processing choices? | C-PROCESSING 3 | Ic criterion, smoothing, period extraction |
| P-12 | Is evidence stronger for exceptional claims than for routine ones? | C-EVIDENCE 1 | no tier-3 claim found; applied to the null result |
| P-13 | Do independent kinds of measurement support each headline claim? | C-EVIDENCE 2 | effective-area claim; null result |
| P-14 | Do abstract and conclusion statements match specific results, no more strongly? | C-EVIDENCE 3 | Abstract; Sec. VII |
| P-15 | Does any value lie beyond an established limit? | C-EVIDENCE 4 | Ic of Au devices; beta_L |
| P-16 | Same samples and values everywhere (abstract, text, figures, supplement)? | C-CONSISTENCY 1 | Fig. 3c against Fig. S6-S7; Sec. III against Fig. 1-2 |
| P-17 | Can quoted numbers be recomputed from stated inputs? | C-CONSISTENCY 2 | B0, A_hole, N_eff, L, beta_L |
| P-18 | Does each figure show what the text says, with readable axes and units? | C-CONSISTENCY 3 | Figs. 2, 3, S1, S10 |
| P-19 | Where panels are separate measurements, do they show different data? | C-CONSISTENCY 4 | Figs. 4, S7, S8 |
| P-20 | Number of independent samples stated, unit of replication named? | C-STATISTICS 1 | Fig. 3c; Sec. V |
| P-21 | Effect sizes with uncertainties, not only thresholds? | C-STATISTICS 2 | agreement of periods, "matches well" |
| P-22 | Analysis choices (exclusions, which devices shown) disclosed? | C-STATISTICS 3 | outlier at M = 18; devices shown |
| P-23 | Scatter in keeping with the measurement noise? | C-STATISTICS 4 | Fig. 3c scatter, Fig. S7 |

All seven core cards apply to this paper; none was dropped. P-12 applies in its general form only because no claim is tier 3.

### Ad hoc items

| Id | Question | Source | Where |
|---|---|---|---|
| P-24 | Does the effective-area expression reproduce the period of the authors' own simulation of the same geometry, over the range of M used experimentally? (An area model of Ic(B) oscillations in arrays should be tested against a full simulation of the lattice before it is used to interpret data.) | ad hoc; benchmark C-004 (the authors' earlier work reports RCSJ simulation agreeing with experiment) and C-009 (periodic flux dependence in 2D arrays); no independent benchmark for the concentric-ring model, so this is unverified judgement | Eq. 1, Suppl. D, Figs. S1, S10, 3b |
| P-25 | Can the experiment discriminate the proposed area model from simpler alternatives (hole area, whole-array area, a fitted offset), given how M and N co-vary in the device series? | ad hoc; unverified judgement (no benchmark source) | Fig. 3c; Sec. V |
| P-26 | Is beta_L estimated from per-junction Ic and an inductance whose formula is standard, and is the stated beta_L consistent with measured Ic? (beta_L = 2 pi L Ic / Phi0 for the junction.) | ad hoc; benchmark is the definition used by the paper itself (Suppl. Sec. A, D); unverified judgement on the loop-inductance formula | Sec. VI; Suppl. I, K |
| P-27 | For the null result on topological signals: is the expected signature (period in Gauss, amplitude) stated for these devices, and is the sensitivity of the TI data to it shown, with temperature and film differences between TI and Au accounted for? | ad hoc; benchmark C-004 (expected 4 x 2 pi phase interference period) | Abstract; Sec. VII; Suppl. Fig. S7 |
| P-28 | Is the flux-focusing contribution derived from stated lead dimensions and checked against an independent measurement or simulation? | ad hoc; unverified judgement | Suppl. Sec. E |

## Part B: Reference triage

References were looked up through Crossref and the arXiv listing in this run (script `verify_citations.py` on 19 identifiers, plus manual lookups). "matches" means first author, year and title agree with the record.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [18] Brevoord et al., Nanotechnology 32, 435001 (2021) | basis of the premise; source of the earlier result the paper extends; comparison | Abstract; Sec. I; Sec. III | matches (doi:10.1088/1361-6528/ac14e8) | none found | high |
| [17] Nogueira, Nussinov, van den Brink, PRL 121, 227001 (2018) | sole support for the "4 Phi0 compared to Phi0" period | Sec. I | matches | none found | high |
| [15] Nogueira et al., PRL 117, 167002 (2016) | theoretical basis (e/4 charge on Josephson vortices) | Sec. I | matches | none found | high |
| [16] de Wit et al., "arXiv:2025.06334v2 (2026)" | theoretical basis (e/4 charge) | Sec. I | mismatch: printed identifier invalid ("not found"); arXiv:2505.06334v2 is "Manipulating the topological spin of Majoranas" by the same authors, v2 dated 4 Feb 2026 | none found | high |
| [27] Kasaei et al., IEEE TAS 29 (2019) | sole support for the plateau explanation in other arrays | Sec. VI | matches (doi:10.1109/TASC.2019.2903418) | none found | high |
| [14] van Wees, PRL 65, 255 (1990) | basis for the Corbino-disk vortex interference | Sec. I | matches | none found | medium |
| [20] pyJJAsim (GitHub, 2022) and [S7] fork | basis of all simulations | Sec. III; Suppl. A | not checked (no DOI or arXiv identifier; a software repository) | not checked | medium |
| [19] Mulder et al., Nanomaterials 12, 1790 (2022) | source of the BST film properties | Sec. II | matches (doi:10.3390/nano12111790, title "Revisiting the van der Waals Epitaxy in the Case of (Bi0.4Sb0.6)2Te3 Thin Films on Dissimilar Substrates") | none found | medium |
| [S6] Shea, Itzler, Tinkham, PRB 51 (1995) | source of the inductance formula | Suppl. I | not checked (no identifier given; not searched) | not checked | medium |
| [28], [29], [25] (note, note, PhD thesis) | method notes and a thesis | Secs. III | not applicable | not applicable | low |

Background references, all low priority: [1] Hamilton RSI 71, 3611 (2000), [3] Trías et al., [5] Lankhorst et al., [7] Bøttcher et al., [9] Lankhorst et al., [10] Myoren et al., [11] Vervoort et al., [12] Castellanos-Beltran and Lehnert, [13] Macklin et al., [22] Teitel and Jayaprakash, [23] Tinkham et al. all match their records. [4] Fazio and van der Zant, Physics Reports: the record is volume 355, 235-334 (2001); the paper prints "335" (mismatch in the volume field only). [24] Panghotra et al., Commun. Phys. 3, 53 (2020), matches; an Author Correction exists on it (Commun. Phys. 3, 169, 2020), which does not touch the way the paper uses it (cited as background for frustration in arrays). [8] Poccia et al., Science 349 (2015), matches doi:10.1126/science.1260507. [26] Sasmal et al., PRL 135, 156301 (2025), matches doi:10.1103/xbm4-37cf. [6] Pei et al. is not checked (not searched). [2] Likharev and Semenov (1991) is not checked (no identifier).

Incomplete or placeholder citations: none, apart from the invalid identifier of [16] and the volume number of [4]. Reference [21] is the supplement itself.

Relevant work not cited: B. J. van Wees is cited as the origin of the Corbino-disk Aharonov-Casher idea, but the experimental observation, Elion et al., "Observation of the Aharonov-Casher effect for vortices in Josephson-junction arrays", Phys. Rev. Lett. 71, 2311 (1993), is not cited (record and abstract confirmed, C-007; [17] also cites it as the demonstration). A reader of "Such experiments were firstly introduced..." would expect it.

## Reading list for Phase 4 (fixed in Phase 2 below)

Refs [18], [17], [15], [16], [27], [14] (the last three because the paper leans on them for the premise and the plateau explanation).
