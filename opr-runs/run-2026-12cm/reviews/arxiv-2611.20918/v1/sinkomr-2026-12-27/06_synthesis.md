# Review of "Model-free stiffness measurement of microscale soft contacts by far-field traction force microscopy"

| | |
|---|---|
| Paper | arXiv:2611.20918v1 |
| Notices on the paper | none found (arXiv abstract page, 2026-12-27) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The Supplementary Information, datasets and movies it refers to were not available.

## 1. Summary

The paper drags a colloidal probe over soft silicone, tracks surface tracers, and fits their far-field displacement with the point-force (Cerruti) solution to get Young's modulus without a contact model. The idea is sound and the main result largely holds: four of six moduli agree with rheology within about 4% and the other two differ by -17% and +22%, which is narrower than "successfully match ... six". The slip results are weaker: gross slip is tracked, but the micrometre-scale "pre-slip" rests on a fitted origin that also moves backward by a similar amount when slip cannot explain it, and the force curve is not analysed. A calculation made for this review finds the sampled depth is of order the contact radius for the radii fitted here, but that changing the normal force alone would not profile depth.

**In plain language.** The authors push sideways on rubbery surfaces with a tiny bead and watch how far the surface around it moves; that gives the material's stiffness. It works well on most samples, not all. The claim that the bead creeps before it visibly slides is plausible but not yet measured cleanly.

## 2. What the paper establishes

- A conventional JKR retraction fit gives about 60% of the rheometer modulus for both 35:1 samples (A-03, A-04).
- For a homogeneous, incompressible, linear half-space the far field depends on the tangential force and E only, and fitting it needs no contact model (B-01, B-02, B-03).
- For the 35:1 pair FF-TFM is much closer to rheology than that JKR fit (C-04).
- The fitted origin follows gross slip: it jumps with force drops and moves with the cantilever in sliding (D-02, D-03).
- A working route to the modulus of flat, transparent elastomers of 38-220 kPa (E-05); the 100:1 literature spread is reported as cited (E-04).
- Done well: rheology is compared at a frequency matched to the sliding strain rate; displacement is referenced to the loaded, unsheared state; in-plane lever bending is included in the lateral calibration.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Agreement with rheology is not uniform (C-01)

FF-TFM divided by rheology is 1.04, 0.99 (30:1 AP, SE), 1.03, 0.83 (35:1), 1.22, 0.99 (40:1), read from Figs. 1 and 5. For 40:1 as-prepared (46 against 38 kPa) the error bars do not overlap; for 35:1 solvent-extracted they just fail to meet. The number of independent films and runs is not stated, and the FF-TFM bars are scatter within one loop, without lateral-calibration uncertainty. Replicates on the same films with an uncertainty budget would settle whether these are method or sample effects.

#### I-2: Slip precision, pre-slip and "silent" slip (D-01, D-04, D-05)

The fitted origin ΔX0 advances about 1.5-2 µm before the force peak in the as-prepared loop (Fig. 4E inset, about ±0.5 µm reading). The solvent-extracted inset shows no rise, and in later stick phases ΔX0 falls by 2-3 µm (Fig. 4F), where forward slip cannot be negative. Contact-shape change or finite strain could move the origin without slip; no no-slip control is shown. Partial slip before sliding is well documented elsewhere [C-003, C-004], so the effect is plausible. The force trace (Fig. 4A) has no abrupt event but its slope falls from about 1.1 to 0.3 µN/µm between about 4 µm and the peak, over the same range in which ΔX0 rises, so "no detectable signature" is established only for discrete events. A bonded-contact control, synchronous contact imaging and a no-slip force reference would settle it.

## 4. Minor and cosmetic points

- The fitted F̂ misses the post-slip minima of Fig. 4D (about 35 against 20 µm²), so E is not recoverable from every point (B-05, B-06).
- The ±3 and ±10 kPa are loop scatter, not total uncertainty (C-02).
- Torsional arm 75 µm against an 80 µm bead plus half the lever thickness: about 9% in force unless the bead is flattened (B-07).
- Normal-force range is 200-1200 nN on p. 5 and 0.1-1 µN on p. 9; 1 V is quoted as both 394 and 703 nN.
- "Model-free" in the title means contact-model-free; elasticity, homogeneity and ν = 1/2 are assumed (B-02).
- The averaging depth is set by the radii fitted, not by the contact radius itself. In a reciprocity calculation (methods, Topic 4) half the weight lies within about 13 µm (1.6a) and a fifth below about 32 µm (4a) (E-01). Varying the normal force at fixed radii would not profile depth; this needs the radii varied and a bilayer test (E-06). A silicone gel with a softened layer of this scale has been reported [C-005].
- Surface elasticity is not excluded by "not affeectd [sic] by these issues" (E-02); irregular probes are untested (E-03).
- "Unlike stiffer contacts" rests on macroscopic PMMA work, one item not readable (D-06).
- The oligomer and contact-patch explanations are untested (D-08, D-09).
- Dependence on exclusion radius and normal force, the JKR comparison for four samples, and the loss modulus rest on unsupplied SI (B-04, C-03, C-05, C-06).
- Typos: "affeectd", "distnace" (Fig. 4 axis).
- A shear-flow bead-tracking measurement of gel modulus is a relevant precedent not cited [C-007].

## 6. References

Norman et al. support the quoted 100:1 values as a secondary source. Katano et al. support a force signature of precursors for their PMMA contact only; Rubinstein et al. could be judged only from the abstract, which describes area imaging; Maegawa et al. could not be read. Bain et al. (preprint passages) report a surface layer unlike the bulk. Mullin and Hobbs and Style et al. (abstracts) support their use.

## 7. Methods

Sound: Cerruti model, reference state, rheology frequency, described calibrations, dense tracers. Gaps: lateral-force uncertainty and arm length; frame exclusion rules and residuals; replicate counts; sampled depth; a control for the slip estimator; SI, data and code not yet available.

## 8. What would settle the open questions

1. Independent replicates of both methods on the same films, with a lateral-calibration uncertainty budget (I-1).
2. A no-slip (bonded) control and synchronous contact-area imaging for ΔX0, with a no-slip force prediction (I-2).
3. A bilayer of known top-layer thickness measured at several exclusion radii and loads (E-01, E-06).
4. Post the SI, datasets and fitting code.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: JKR gives about 60% of rheology | established |
| B-01: far field depends on force and stiffness | established |
| B-02: no contact model needed | established |
| C-01: matches rheology for six elastomers | established in part |
| C-04: better than JKR (35:1) | established |
| D-01: precise slip measurement | established in part |
| D-04: soft contacts pre-slip | established in part |
| D-05: no signature in the force | established in part |
| E-05: route to stiffness and slip | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | stiffness matters and is hard to measure | 1 | Supported |  | Medium |
| A-02 | contact-model assumptions often break | 1 | Supported |  | Medium |
| A-03 | JKR gives about 60% of the rheology modulus | 2 | Supported |  | High |
| A-04 | good fits can give wrong moduli | 1 | Supported |  | High |
| B-01 | far field depends only on force and modulus | 1 | Supported |  | High |
| B-02 | stiffness without any contact model | 2 | Supported |  | High |
| B-03 | theory and data agree | 1 | Supported |  | Medium |
| B-04 | insensitive to the excluded radius | 1 | Cannot Evaluate | Minor | High |
| B-05 | shape match confirms fitting; E from each point | 2 | Partially Supported | Minor | Medium |
| B-06 | F̂ and scaled force match in all phases | 1 | Partially Supported | Minor | High |
| B-07 | torsional arm length of 75 µm | 1 | Partially Supported | Minor | Medium |
| C-01 | FF-TFM matches rheology for six elastomers | 2 | Partially Supported | Major | High |
| C-02 | S35:1 moduli with uncertainties | 2 | Partially Supported | Minor | High |
| C-03 | E independent of normal force | 2 | Cannot Evaluate | Minor | High |
| C-04 | FF-TFM agrees better than JKR (S35:1) | 2 | Supported |  | High |
| C-05 | systematically outperforms JKR | 2 | Cannot Evaluate | Minor | High |
| C-06 | loss modulus below 10% of storage | 1 | Cannot Evaluate | Minor | High |
| D-01 | precise measurement of slip | 2 | Partially Supported | Major | Medium |
| D-02 | origin jumps at force drops | 1 | Supported |  | High |
| D-03 | origin follows the probe in sliding | 1 | Supported |  | High |
| D-04 | soft contacts pre-slip | 2 | Partially Supported | Major | Medium |
| D-05 | no detectable signature in the force | 2 | Partially Supported | Major | Medium |
| D-06 | unlike stiffer contacts | 1 | Partially Supported | Minor | Medium |
| D-07 | slip makes the contact look softer | 1 | Supported |  | Medium |
| D-08 | oligomers promote pre-slip | 2 | Unsupported | Minor | High |
| D-09 | stick-phase variation from contact patch changes | 2 | Unsupported | Minor | High |
| E-01 | averaging depth O(a) | 2 | Partially Supported | Minor | Medium |
| E-02 | unaffected by surface tension and roughness | 2 | Partially Supported | Minor | Medium |
| E-03 | any probe shape, contact details ignorable | 2 | Partially Supported | Minor | Medium |
| E-04 | reported 100:1 values spread | 1 | Supported |  | Medium |
| E-05 | a contact-model-free route | 2 | Supported |  | Medium |
| E-06 | depth profiling by normal force | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chung, doi:10.1021/la902488r | abstract | confirmed |
| C-002 | Mullin and Hobbs, doi:10.1063/1.4901221 | abstract | confirmed |
| C-003 | Prevost, doi:10.1140/epje/i2013-13017-0 | full_text | confirmed |
| C-004 | Sahli et al., doi:10.1073/pnas.1706434115 | abstract | confirmed |
| C-005 | Bain et al., doi:10.1103/8msx-l8s7 | full_text | confirmed |
| C-006 | Style et al., doi:10.1038/ncomms3728 | abstract | confirmed |
| C-007 | Gutierrez and Groisman, doi:10.1371/journal.pone.0025534 | full_text | confirmed |
| C-008 | Norman et al., doi:10.1038/s41596-021-00495-4 | full_text | confirmed |
| C-009 | Rubinstein, doi:10.1103/physrevlett.98.226103 | abstract | confirmed |
| C-010 | Katano et al., doi:10.1038/srep06324 | full_text | confirmed |
| C-011 | Maegawa, doi:10.1007/s11249-010-9611-7 | metadata | unverified |
| C-012 | Xu et al., doi:10.1038/s41467-017-00636-y | abstract | confirmed |
| C-013 | Glover et al., doi:10.1002/pol.20190032 | abstract | confirmed |

## Appendix C: Limits of this review

- SI sections S1-S5, Figs S1-S12, rheology data, Movies S1-S2 and Datasets S1-S8 were not available.
- Values from plots carry the reading uncertainties given in the extraction.
- The depth calculation is first order and assumes a fitted field about 240 µm wide, taken from Fig. 3.
- Primary sources behind [C-008] were not opened; several sources were read only as abstracts or preprints; [C-011] was not read.
- Most background references were not looked up.
