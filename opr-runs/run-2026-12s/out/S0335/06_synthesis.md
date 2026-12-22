# Review of "La14.33(CN3)8N, a Nitridocarbonate based on the (CN3)5- Ion"

| | |
|---|---|
| Paper | arXiv:2610.26307v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a new lanthanum trinitridocarbonate nitride, made by solid-state metathesis at 550 °C, with single-crystal structure, IR, DFT, NMR and thermal analysis. The central structural result holds: planar CN3 units on two sites, isotypic with Ce15(BN3)8N, with distances that reproduce from the listed coordinates. The stated composition does not: the refined La3 occupancy of 0.853(3) gives La14.56(CN3)8N, and Table 1's formula weight and density are those of La14.56, while La14.33 is what charge balance requires. This discrepancy has to be resolved before the formula in the title can be used. Also: Figure 5 is missing from the PDF, the two 19F assignments are swapped, the 13C assignment is tentative, and the proposed role of a Na2(CN2) melt is untested.

**In plain language.** The authors made a new material containing an unusual carbon–nitrogen unit, and the evidence for its structure is good. But the recipe formula in the title does not match their own measured atom counts. Some supporting data are missing or mislabelled.

## 2. What the paper establishes

- A crystalline lanthanum trinitridocarbonate nitride forms from LaF3, Na2(CN2) and Li3N at 550 °C, with LiF, NaF and La2O2CN2 (A-01, A-02).
- A single-crystal model in R-3c with low residuals (B-03), two planar CN3 units with C–N 1.37–1.40 Å (B-04), a partly occupied La3 site (B-09), La coordination and distances that reproduce (B-05), and a site-by-site match with Ce15(BN3)8N as the paper lists it in Table S1 (B-07; the source for the Ce structure was not read).
- Mid-IR bands consistent with those units, with the strong bands assigned by DFT to asymmetric stretches of the two sites (C-01, C-03, C-06, C-08).
- A 166 ppm 13C line from the La2O2CN2 side phase, checked against a reference spectrum (D-04).
- Decomposition starting slightly below 600 °C (E-02); the isoelectronic relation to carbonate-type anions (E-07).

## 3. Main problems

### 3.1 Critical

#### I-1: Composition does not follow from the refinement (B-01, B-02)

La1 and La2 (36f) are full and La3 (18e) is 0.853(3) occupied; with Z = 6 that is 12 + 3×0.853 = 14.56 La (p. 3, Table S1). La14.33 needs 0.778. Table 1's formula weight (2468.86) and density (6.317 g/cm3) match La14.56; La14.33 would give 2437.2 and 6.237. With La3+, (CN3)5- and N3-, La14.56 carries +0.68 excess charge per formula unit. Either the occupancy or the formula needs correction, or the excess charge needs an explanation. Resolve with the CIF, an occupancy test and elemental analysis. The finding is Critical for the formula as stated; the existence of the compound and its CN3 units is not affected.

### 3.2 Major

#### I-2: NMR support rests on one tentative line (D-01, D-03)

7Li and 23Na show only the fluoride by-products, which argues against Li or Na in the La compound but says nothing about its CN3 units. The 182 ppm 13C line is assigned by elimination in a weak spectrum of an impure sample that also holds unidentified carbon, with no calculated shift. A GIPAW calculation and an enriched sample would settle it.

#### I-3: The formation DSC is not in the document (E-01)

Figure 5 has a caption and no graphic in v1, so the 470 °C ignition, −460 J/g and the Na2(CN2) melting onset cannot be checked.

## 4. Minor and cosmetic points

- 19F assignments are reversed: LiF is near −204 and NaF near −224 ppm (Sadoc et al.), and the paper's own referencing line puts NaF at −221 ppm (D-02).
- The role of a Na2(CN2) melt is untested: no melt is observed and no Li2(CN2) control is run (E-06). The paper words it as "most likely" and leaves it to future studies (p. 7).
- ν3 is not monotonic across NO3−, CO3 2−, BO3 3−: nitrates absorb below carbonates (C-02).
- 790 cm-1 is not a minimum of the plotted band (C-04); 1307 cm-1 is unassigned and Fig. S1 does not identify product bands (C-05).
- The DFT comparison supports only intramolecular modes (C-07).
- "Confirmed" amorphous carbon is stronger than the evidence (A-04); 90 % phase fraction has no reported basis (A-03).
- No data for LaN as product (E-03), for the 500 °C lower limit (E-04) or for formation without a hold (E-05).
- Reference 40 concerns CN4 frameworks, going by the paper's own description; the source was checked only as a record (B-06). The mixed-valence description of the Ce compound was not checked (B-08). The first-report claim rests on D-03 (D-05).
- Typos: La15(CN3)N (p. 6); La14.33(CN2)8N (Fig. S4 label); (BN3)5- (p. 1); (C3N6)3- (p. 2); β for γ (Table 1); six restraints unidentified.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Aslandukov et al. 2023 (full text) supports the distance comparison. Brüning et al. 2023 (abstract) supports the existence of SbCN3. Gaude et al. 1985 was confirmed only as a record. Reference 40 was checked only as a record. References 52–54 and 58–62 were not read; independent sources were used for the 19F and ν3 checks.

## 7. Methods

Sound: single-crystal fit quality, use of a La2O2CN2 reference for IR and 13C, DFT support for the strong IR bands. Gaps: composition versus occupancy, unreported Rietveld fractions, missing DSC figure and residue identification, 19F labels, untested 13C assignment, no reagent control or stated replicate count.

## 8. What would settle the open questions

1. CIF occupancies, a free-versus-fixed La3 test and elemental analysis (smallest set for I-1).
2. Supply Figure 5.
3. GIPAW 13C shifts and a repeat or enriched 13C spectrum.
4. Synthesis with Li2(CN2) under identical conditions.
5. PXRD of the TG residue; Rietveld weight fractions; full-range IR overlay.

Item 1 is the smallest set that resolves the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: synthesis by metathesis at 550 °C | established |
| B-01: composition La14.33(CN3)8N | contradicted |
| B-03: single-crystal refinement in R-3c | established |
| B-04: two distinct CN3 units | established |
| B-07: isotypic with Ce15(BN3)8N | established |
| C-01: mid-IR frequencies reported | established |
| D-01: NMR supports identity | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Synthesis of the new compound | 2 | Supported | none | Medium |
| A-02 | Reaction equation | 1 | Supported | none | High |
| A-03 | Phase content of the powder | 1 | Partially Supported | Minor | Medium |
| A-04 | Amorphous carbon | 1 | Partially Supported | Minor | Medium |
| B-01 | Composition of the compound | 2 | Contradicted | Critical | High |
| B-02 | Charge neutrality from La vacancies | 2 | Contradicted | Major | High |
| B-03 | Structure solution and refinement | 2 | Supported | none | Medium |
| B-04 | Two planar CN3 units | 2 | Supported | none | High |
| B-05 | La coordination | 1 | Supported | none | High |
| B-06 | Agreement of C–N distances with earlier work | 1 | Partially Supported | Cosmetic | Medium |
| B-07 | Isotypism with Ce15(BN3)8N | 2 | Supported | none | Medium |
| B-08 | Mixed-valence description of the Ce compound | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Deficiency on the La3 site | 1 | Supported | none | Medium |
| C-01 | Mid-IR frequencies reported | 2 | Supported | none | Medium |
| C-02 | ν3 trend across isoelectronic anions | 1 | Contradicted | Minor | High |
| C-03 | ν3 assignment to the two sites | 2 | Supported | none | Medium |
| C-04 | ν1 and ν2 frequencies | 1 | Partially Supported | Minor | Medium |
| C-05 | Side-phase bands | 1 | Partially Supported | Minor | Medium |
| C-06 | DFT agreement | 1 | Supported | none | Medium |
| C-07 | Validity of the fully occupied model | 1 | Partially Supported | Minor | Medium |
| C-08 | Splitting as a probe of environment | 1 | Supported | none | Medium |
| D-01 | NMR support for identity | 2 | Partially Supported | Major | Medium |
| D-02 | 19F assignment of NaF and LiF | 1 | Contradicted | Minor | High |
| D-03 | Assignment of the 182 ppm line | 2 | Partially Supported | Major | Medium |
| D-04 | 166 ppm line and La2O2CN2 | 1 | Supported | none | Medium |
| D-05 | First report of the 13C shift | 2 | Partially Supported | Minor | Low |
| E-01 | DSC of the formation reaction | 2 | Cannot Evaluate | Major | High |
| E-02 | Decomposition onset | 1 | Supported | none | Medium |
| E-03 | LaN as decomposition product | 1 | Unsupported | Minor | Medium |
| E-04 | Synthesis temperature window | 1 | Partially Supported | Minor | Medium |
| E-05 | Instantaneous formation | 1 | Unsupported | Minor | Medium |
| E-06 | Role of a Na2(CN2) melt | 2 | Unsupported | Minor | Medium |
| E-07 | Outlook and isoelectronic relation | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | Aslandukov et al. 2023 | full_text | confirmed |
| C-003 | Brüning et al. 2023 | abstract | confirmed |
| C-004 | Aslandukov et al. 2024 | metadata | unverified |
| C-005 | Gaude et al. 1985 | metadata | unverified |
| C-006 | Weir and Lippincott 1961 | full_text | confirmed |
| C-007 | Sadoc et al. 2011 | full_text | confirmed |

## Appendix C: Limits of this review

- Figure 5 is absent from the PDF. The CCDC deposition and the Zenodo data were not opened.
- Gaude et al. 1985 and reference 40 read only as records; references 52–54, 58–62 not read; several publisher and database hosts were blocked by the session's network settings.
- Most background references were not record-checked.
- Plot values were read from 300 dpi renders.
- The sources listed in the core checklist cards belong to the method, are not cited by this review and were not re-opened.
