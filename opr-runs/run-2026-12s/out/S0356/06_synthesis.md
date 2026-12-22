# Review of "The absence of a central metal ion destabilizes phthalocyanine on In2O3(111)"

| | |
|---|---|
| Paper | arXiv:2609.08742v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses low-temperature STM, nc-AFM and STS to study metal-free phthalocyanine (H2Pc) on In2O3(111). The adsorption site and orientation are well supported and match those reported for CuPc and for most CoPc. Heating clearly damages the H2Pc layer: nothing intact remains in the images after 250 °C. What is weaker is the interpretation. The onset "at ≈50 °C" rests on one anneal seen by STM, with no duration or product identification. The comparison that assigns the difference to the missing metal is made against literature data taken on a different kind of substrate, at 200 °C rather than the 250 °C the paper states. Self-metalation is not observed, although the methods used could miss a metalated minority. The main reason for caution is that the causal role of the metal ion is inferred, not tested.

**In plain language.** The images show where the metal-free molecule sits on indium oxide, and that it is damaged by heating. They do not yet show exactly when or why it breaks. A side-by-side heating test with the metal-containing molecule on the same surface would settle most of this.

## 2. What the paper establishes

- H2Pc takes the same site and orientation on In2O3(111) as reported for CuPc and majority CoPc, with one isoindole lower (A-01, A-02, A-05); the metal is therefore not needed to select this site (G-05). The limit on locating the inner H atoms is stated plainly (A-03).
- Molecules form pairs, chains and small (1×1) patches after deposition at 300 K (C-01, C-03, C-04); broad empty-state weight sits near +1 V and eight-lobed orbital patterns are seen (B-01, B-04).
- Annealing at 250 °C destroys the layer (D-01); no ordered monolayer was obtained by the anneals tried (D-03), and the damage sets in far below the 200 °C used for CoPc and CuPc in the cited studies (D-04).
- On the reduced surface new species appear, and the paper does not claim to identify them (E-03).
- Self-metalation is not observed on the stoichiometric surface (E-01), within the limited sensitivity of STM/AFM that Sec. 3.3 states.
- The S site depends on the particular metal (F-01).
- Methods done well: combined STM and AFM; a grid-overlay registry shown with raw and filtered images.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The metal's stabilizing role is inferred from a comparison that changes more than the metal (G-01, G-03)

H2Pc was studied on a 200 nm PLD In2O3 film on YSZ (Sec. 2). The CoPc and CuPc studies used In2O3 single crystals [C-001, C-002], and no metalated molecule was heated in this work. Preparation and surface defects therefore also differ; the same adsorption site shows matching structure, not matching reactivity on heating. The concluding statement that the metal ion is a prerequisite for stability and ordered films (G-03) rests on the same comparison. What survives: H2Pc as prepared here is much less robust than CoPc and CuPc as previously reported. Resolution: anneal H2Pc and CuPc identically on one substrate.

#### I-2: The ≈50 °C decomposition onset (D-02)

SI Sec. 6 reports that about half of the molecules changed appearance after one anneal (the text prints "0 °C"; heading and caption say 50 °C). Only STM is shown; no duration, temperature calibration or count is given, and no temperature between 27 and 50 °C was tried. Changed appearance could also be tilting or reaction without breaking the ring. Resolution: anneal series with AFM and core-level spectroscopy.

#### I-3: The general electronic rule for a second adsorption site (G-04)

The DFT of the CoPc study ties its second site to the Co dz² orbital [C-001]. The CuPc study computes the second site to be less stable and considers lower diffusion barriers, following from a weaker metal–substrate bond, the likely reason it is not seen [C-002]. The H2Pc data add that a metal-free molecule does not show it. Sec. 5 words the role as specific to CoPc, and that form stands; the abstract's general wording is not established.

## 4. Minor and cosmetic points

- The 250 °C benchmark for CoPc and CuPc is shown nowhere and the cited studies report 200 °C [C-001, C-002]; with 200 °C the comparison still holds (D-05).
- The bond-level explanation (iminic bonds alone too weak) has no product identification or calculation; the paper leaves the chemistry open (G-02).
- The abstract and summary report no self-metalation without repeating the STM/AFM limit of Sec. 3.3 (E-01, not a fault in the claim as worded).
- No molecule count supports "exclusively" F (A-06).
- HOMO "≈ −1.7 eV" is a plateau, not a resolved peak (B-02); an empty LUMO does not exclude all charge transfer (B-03).
- Immobility at 300 K is not shown: S-Fig. 10 has two different areas (C-02); the kinetic explanation of the missing (2×2) phase is untested (C-05); "whole coverage regime" holds only to about 0.6 ML (C-06).
- Surface participation in decomposition is plausible but untested (D-06); "indeed H2Pc" is not a discriminating test (E-02); orientations and structure of the new species are not established (E-04, E-05).
- InPc argument lacks energetics (G-06).
- Two statements about cited work disagree with the sources: the abstract of [44] reports hydrogen capture at room temperature (F-03); [48] finds that charge transfer promotes MgO metalation and defects are not required (F-04). The ≈270 K onset given for [43] is not in its abstract, which names 400 K; the full text was not read (F-02).
- The ≈380 °C sublimation value has no source (F-07). The 1.76 nm² molecular area matches a 1.5 nm disc, though [35] prints 1.13 nm² (F-06, supported).
- Fig. 4a has an x-axis tick labelled "1.5" where the spacing requires 1.0; captions of Figs. 2 and 5 give +1.0 V while panels say +1.2 V; fR is 30,010 Hz in Sec. 2 and 31.2 kHz in captions; the Fig. 5 caption refers to a panel (d) that is an inset; ref. [4] is in Nature Physics, not Nature Communications [C-013]; SI Sec. 6 prints "0 °C".

## 5. Concerns raised at intake

None (standard review).

## 6. References

[35] and [36] support the site comparison but report 200 °C anneals [C-001, C-002]. [44] and [48] do not say what is attributed to them in one respect each [C-005, C-004]; [44] was read as an abstract only. The abstract of [43] does not show the ≈270 K attributed to it [C-003]. [17] and [42] support their use [C-006, C-008]. [24], the only outside study of H2Pc on an oxide that the paper uses, could not be read [C-014], so statements resting on it are unverified (F-05).

## 7. Methods

Site determination is sound at the stated resolution. Spectroscopy supports approximate level positions. The thermal study lacks a bracketed onset, durations, product identification and a same-conditions control. The substrate differs from the comparison studies. No cavity-sensitive probe was used. Molecule counts, filter parameters and a data statement are missing.

## 8. What would settle the open questions

1. Co-deposit or identically anneal H2Pc and CuPc on one substrate (addresses I-1; no Critical finding exists).
2. Anneal series between 30 and 80 °C with durations, counts, and N 1s/C 1s spectroscopy or temperature-programmed desorption (I-2, I-1).
3. N 1s XPS or tautomer switching on deposited molecules (sharpens E-01).
4. Barrier calculations or deposition-temperature dependence for the second site (I-3).
5. A table of molecule, image and preparation counts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: same site and configuration as CuPc and most CoPc | established |
| D-02: decomposition starts at ≈50 °C | established in part |
| D-03: no ordered monolayers by gentle annealing | established |
| D-04: well below the MPc growth temperature | established |
| E-01: self-metalation not observed | established |
| E-03: new unidentified features on the reduced surface | established |
| G-01: metal is a structural anchor | established in part |
| G-03: metal ion a prerequisite for stability and ordered films | established in part |
| G-04: frontier-orbital character decides the second site | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Three orientations | 1 | Supported | — | High |
| A-02 | Intramolecular AFM contrast | 1 | Supported | — | Medium |
| A-03 | Inner H positions undetermined | 1 | Supported | — | High |
| A-04 | Adsorption site and orientation | 2 | Supported | — | Medium |
| A-05 | Same site as CuPc and majority CoPc | 2 | Supported | — | Medium |
| A-06 | Exclusive F configuration | 2 | Partially Supported | Minor | Medium |
| A-07 | Loss of symmetry | 1 | Supported | — | Medium |
| B-01 | LUMO energy | 1 | Supported | — | Medium |
| B-02 | HOMO energy | 1 | Partially Supported | Minor | Medium |
| B-03 | No charge transfer expected | 2 | Partially Supported | Minor | Medium |
| B-04 | Eight-lobed frontier orbitals | 1 | Supported | — | Medium |
| C-01 | Random distribution | 1 | Supported | — | Medium |
| C-02 | No diffusion at 300 K | 2 | Partially Supported | Minor | Medium |
| C-03 | Pairs and chains | 1 | Supported | — | Medium |
| C-04 | Small (1×1) domains | 1 | Supported | — | Medium |
| C-05 | Missing (2×2) phase explained by diffusion | 2 | Unsupported | Minor | Medium |
| C-06 | Coverage series behaves like MPc | 2 | Partially Supported | Minor | Medium |
| D-01 | Fragmentation at 250 °C | 2 | Supported | — | Medium |
| D-02 | Onset near 50 °C | 2 | Partially Supported | Major | Medium |
| D-03 | No ordered layers by annealing | 2 | Supported | — | Medium |
| D-04 | Well below MPc growth temperature | 2 | Supported | — | High |
| D-05 | MPc unchanged at 250 °C | 2 | Unsupported | Minor | High |
| D-06 | Surface plays an active role | 2 | Partially Supported | Minor | Low |
| E-01 | No self-metalation on stoichiometric surface | 2 | Supported | — | Medium |
| E-02 | Decomposition shows the molecules are H2Pc | 2 | Partially Supported | Minor | Medium |
| E-03 | New species on reduced surface | 2 | Supported | — | Medium |
| E-04 | Three orientations of new species | 2 | Partially Supported | Minor | Low |
| E-05 | Tilted molecules with In | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | MPc preference baseline: CoPc S only | 2 | Supported | — | Medium |
| F-02 | 2HTPP metalation temperature | 1 | Cannot Evaluate | Minor | Medium |
| F-03 | Protonation not observed in [44] | 1 | Contradicted | Minor | Medium |
| F-04 | MgO self-metalation mechanism | 1 | Contradicted | Minor | High |
| F-05 | H2Pc on TiO2 | 2 | Cannot Evaluate | Minor | Medium |
| F-06 | Molecular size equals unit cell | 1 | Supported | — | Medium |
| F-07 | Sublimation temperature | 1 | Unsupported | Minor | Medium |
| G-01 | Metal as structural anchor | 3 | Partially Supported | Major | Medium |
| G-02 | Iminic bonds insufficient | 3 | Unsupported | Minor | Medium |
| G-03 | Metal prerequisite for stability and ordered films | 3 | Partially Supported | Major | Medium |
| G-04 | Frontier character decides second site | 3 | Partially Supported | Major | Medium |
| G-05 | F preference is intrinsic to the macrocycle | 2 | Supported | — | Medium |
| G-06 | In unfavourable in the cavity | 2 | Partially Supported | Minor | Medium |
| G-07 | Little prior work on oxides | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | M. Wagner et al., doi:10.1016/j.susc.2022.122065 | full_text | confirmed |
| C-002 | M. A. Blatnik et al., doi:10.1039/d5tc01394a | full_text | confirmed |
| C-003 | J. Köbl et al., doi:10.1002/slct.201601398 | abstract | confirmed |
| C-004 | L. Egger et al., doi:10.1002/anie.202015187 | full_text | confirmed |
| C-005 | G. Lovat et al., doi:10.1039/c5cp05437k | abstract | confirmed |
| C-006 | L. Smykalla et al., doi:10.1021/acs.jpcc.5b04977 | full_text | confirmed |
| C-008 | N. Ide et al., doi:10.1039/d4ra07270g | abstract | confirmed |
| C-013 | F. Schulz et al., doi:10.1038/nphys3212 | metadata | unverified |
| C-014 | P. Palmgren et al., doi:10.1016/j.solmat.2006.06.054 | metadata | unverified |
| C-016 | L. Gross et al., doi:10.1126/science.1176210 | abstract | confirmed |
| C-017 | R. M. Feenstra, doi:10.1116/1.1606466 | abstract | confirmed |

## Appendix C: Limits of this review

- Ref. [24] was not reached. Refs. [42], [43], [44] and the two technique benchmarks were read as abstracts only.
- Of the paper's references only [17], [24], [35], [36], [42], [43], [44] and [48] were examined beyond the bibliographic record ([24] not beyond it).
- [35] and [36] were read as arXiv manuscript versions, main text only; their supplementary files and the journal versions were not read.
- The venue of ref. [4] rests on the registry record only.
- The reference list prints no DOIs, so DOIs used for lookups were found or recalled by the review.
- No raw data are available; image judgements are by eye from the PDF renderings.
- The literature search for prior H2Pc-on-oxide work was brief.
