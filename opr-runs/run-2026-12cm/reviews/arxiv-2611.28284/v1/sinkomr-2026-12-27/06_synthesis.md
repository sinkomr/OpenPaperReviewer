# Review of "Intrinsic volume fraction can decouple from hydrodynamic size in p(NIPAm-co-AA) microgels"

| | |
|---|---|
| Paper | arXiv:2611.28284v1 |
| Notices on the paper | none found on the arXiv abstract page (https://arxiv.org/abs/2611.28284v1) |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures p(NIPAm-co-AA) and pNIPAm microgels at two crosslinker levels by DLS, SLS and capillary viscometry. Its central observation holds: at pH 4, above about 33 °C, the viscosity-derived volume factor k falls much less than the cube of the hydrodynamic radius, while at pH 8 both stay nearly constant. The explanation, a non-uniform internal polymer distribution, is plausible but not shown: no measurement links it to the gap, the pNIPAm control shows a smaller relative gap with a uniform-sphere Rg/Rh, and salt-free electroviscous or clustering effects are not tested. The other Major points are that microphase separation at pH 8 is not shown and that the ranking of the two crosslinker levels depends on how the disagreement is measured.

**In plain language.** The authors made tiny soft gel particles that shrink on heating. Two ways of measuring how much they shrink disagree in mildly acidic water. That disagreement is well shown. Why it happens is still open.

## 2. What the paper establishes

- At pH 8 the hydrodynamic size barely changes with temperature (B-01), and both volume measures stay together within their errors (E-03, D-02). Switching the same particles to pH 4 restores a collapse (B-03, B-15), larger for the softer gel (B-04, E-07).
- At pH 4 the two volume measures separate above the transition (E-04, E-05). The reviewer refitted the plotted viscosity data and reproduced k(40 °C)/k(25 °C) = 0.177 for the 1% sample; the gap survives a dilute-only window (0.10 against 0.027 from DLS).
- Rg/Rh rises above the uniform-sphere value in the copolymers and not in pNIPAm (C-04, C-05, C-09). Caution in scaling packing fractions with Rh³ follows (F-05).
- Methods done well: multi-angle DLS and SLS, a neutral-polymer control, a pH control on the same particles, monitored pH stability, and an elemental analysis whose C/N ratios agree with the stated composition (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The cause of the decoupling is not established (F-01, F-06)

The evidence for non-uniformity as the cause is that the two occur together. They do not always: the 1% copolymer is already decoupled at 33 °C (k/DLS = 1.5) with Rg/Rh = 0.76, and pNIPAm reaches k/DLS = 1.8 at 40 °C with Rg/Rh = 0.77. Other causes are open. Viscometry was salt-free and ran up to 0.8 wt%, 200 times the DLS concentration, so electroviscous drag from the ion cloud, or clustering above the transition, could raise k without internal structure (reviewer's hypotheses). The claim that composition and crosslinking tune bulk rheology "through the internal microstructure" rests on the same unshown link and on dilute data only. Repeating viscometry and DLS with 1-10 mM salt at matched concentrations would separate these.

#### I-2: The crosslinking trend depends on the metric (E-06)

The difference k − DLS is larger for 7% MBA (0.42 against 0.23 at 37 °C). The quotient k/DLS is larger for 1% MBA (8.5 against 5.5 at 37 °C; 6.6 against 3.5 at 40 °C). Read as the vertical gap in Fig. 6b, the paper's statement holds; since the question is whether k scales as Rh³, the quotient is as natural a measure, and it reverses the ranking at 34-40 °C. The 40 °C value for 1% also depends on the fit window: a dilute-only fit gives 3.7.

#### I-3: Microphase separation at pH 8 is not shown (B-12, B-13)

No structural measurement at pH 8 is reported, and uniform counterion swelling gives the same flat Rh. The text says microphase separation occurs when s < 1 and t < 1, "as found in our system". Ref. 29 writes that condition but then gives the spinodal s − t = 2, which for s = 0.073 needs t < −1.93; the paper only argues t < 0 [C-001].

## 4. Minor and cosmetic points

- The 1% pNIPAm transition temperature, 31.0 °C, does not match Fig. 3b: the dashed fit is steepest near 33.0 °C (B-05). The other three quoted values match the fitted inflections.
- The pNIPAm control is equal on the linear scale of Fig. 6a (within about 0.07) but not as a quotient: for 1% MBA, k exceeds the DLS volume up to 1.8 times at 37-40 °C. The copolymer gap stays far larger (E-01).
- Ref. 29 does report a SANS-supported core-shell, but at pH 5 with mostly charged AA and mass at the centre (Rg/Rh falling to about 0.2), not the pH 4 situation. Ref. 28 is the matching support (F-02) [C-001, C-002].
- The version of Ref. 29 read contains no report of a poorer viscosity fit at high temperature, which Sec. III.C attributes to it [C-001].
- "More likely than not" contradicts 46% (B-11). The 98% and 46% assume strands of (NIPAm+AA)/MBA monomers; two strands per crosslinker gives about 83% and 18% (B-10).
- Fig. 5a fits miss the low-concentration points; intercept 1.05-1.06 when freed (D-03). The solvent-viscosity cross-check is not quantified (D-06).
- Footnote 47: 0.6 should be about 6.0 (A-02). The 1% sample measures 1.57% MBA (A-01).
- √(3/5) is 0.775, not 0.778 (C-03). The pH 8 diameters are about 332 and 326 nm, not 340 and 330 (B-02).
- Refractive contrasts of NIPAm and AA against water differ about twofold (C-06). Flat Rh alone is not diagnostic (B-14). Ref. 28's measurements are blended (C-08). Ref. 66 is a different regime (F-03).
- Viscosity data for the 7% gel and pNIPAm (D-01), and the composition and size of Ref. 23 (A-03), could not be checked.
- Eq. 4's 5.9 is attributed to Ref. 57, whose abstract gives 6.2 [C-007]; the Stokes-Einstein formula on p. 4 lacks D; Fig. 6 caption says Rg for Rh; "Figure 4(b)" does not exist (methods topics 2, 4, 8).

## 6. References

Ref. 29 supports its uses in part; one minor attribution was not found in it. Ref. 28 supports its use in part. Ref. 21 and Ref. 54 support theirs. Refs. 44, 62, 66 and 57 support in part from abstracts. Ref. 23 could not be assessed.

## 7. Methods

DLS with a same-particle pH control is the strongest part. SLS is sound in design but its Zimm plots and polydispersity are missing. The extraction of k lacks a stated window, uncertainties and residuals. The comparison of volumes lacks a stated metric. No salt-variation or clustering check was made, replication is unstated, and there is no data statement.

## 8. What would settle the open questions

1. Viscometry and DLS with 1-10 mM salt at fixed pH, at matched concentrations (smallest set for I-1, with item 2).
2. SANS or SAXS form factors at pH 4 and pH 8, 25 and 40 °C.
3. A dilute-limit refit of all samples with fit-window test, errors and one stated disagreement metric.
4. The supplement: Zimm plots, PDI, Figs. S17-S18, Tables S2, S5-S7.
5. An estimate of t against s − t = 2.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Size nearly independent of temperature at pH 8 | established |
| B-03: Volume phase transition at pH 4 | established |
| B-04: Larger size change for the softer gel | established |
| B-15: Electrostatic repulsion hinders collapse at pH 8 | established |
| C-04: High-temperature ratio above the sphere value | established |
| C-05: Deviation grows with crosslinking | established |
| D-02: Viscosity at pH 8 nearly independent of temperature | established |
| E-03: At pH 8 both volume measures agree | established |
| E-04: Decoupling above the transition at pH 4 | established |
| E-06: Larger disagreement with more crosslinking | established in part |
| F-01: Cause of the decoupling | established in part |
| F-05: Caution on extrapolating packing fractions | established |
| F-06: Tuning bulk properties through microstructure | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crosslinker labels against measured content | 1 | Partially Supported | Minor | Medium |
| A-02 | Footnote crosslinker percentages | 1 | Contradicted | Cosmetic | High |
| A-03 | Comparison with the composition and size of Ref. 23 | 1 | Cannot Evaluate | Minor | Medium |
| B-01 | Size nearly independent of temperature at pH 8 | 1 | Supported | none | High |
| B-02 | Size of the small drop at pH 8 | 1 | Partially Supported | Cosmetic | High |
| B-03 | Volume phase transition at pH 4 | 1 | Supported | none | High |
| B-04 | Larger size change for the softer gel | 1 | Supported | none | High |
| B-05 | pNIPAm transition temperature, 1% MBA | 1 | Contradicted | Minor | Medium |
| B-06 | Copolymer transition temperature, 1% MBA | 1 | Supported | none | Medium |
| B-07 | Fraction of AA protonated at pH 4 | 1 | Supported | none | Medium |
| B-08 | Crosslinking shifts the pNIPAm collapse upward | 1 | Supported | none | Medium |
| B-09 | Copolymer transition temperature, 7% MBA | 1 | Supported | none | Medium |
| B-10 | Probability of long NIPAm runs | 1 | Partially Supported | Minor | Medium |
| B-11 | Long runs in the 7% gel | 1 | Contradicted | Minor | High |
| B-12 | Microphase separation explains the flat Rh at pH 8 | 2 | Unsupported | Major | Medium |
| B-13 | Stated Borue-Erukhimovich criterion | 2 | Unsupported | Major | High |
| B-14 | Flat Rh as the signature of microphase separation | 1 | Partially Supported | Minor | High |
| B-15 | Electrostatic repulsion hinders collapse at pH 8 | 1 | Supported | none | Medium |
| C-01 | Rg falls with temperature | 1 | Supported | none | High |
| C-02 | Rg crossover at high temperature | 1 | Supported | none | Medium |
| C-03 | Low-temperature ratio near the sphere value | 1 | Partially Supported | Cosmetic | High |
| C-04 | High-temperature ratio above the sphere value | 2 | Supported | none | Medium |
| C-05 | Deviation grows with crosslinking | 2 | Supported | none | Medium |
| C-06 | Ratio as a measure of mass distribution | 1 | Partially Supported | Minor | Medium |
| C-07 | Ratio near one and the thin-shell limit | 1 | Supported | none | High |
| C-08 | What Ref. 28 reported | 1 | Partially Supported | Minor | Medium |
| C-09 | Deswelling not homogeneous | 2 | Supported | none | Medium |
| D-01 | Effect of crosslinker on relative viscosity | 1 | Cannot Evaluate | Minor | High |
| D-02 | Viscosity at pH 8 nearly independent of temperature | 1 | Supported | none | High |
| D-03 | Quality of the fit at pH 8 | 1 | Contradicted | Minor | High |
| D-04 | Viscosity at pH 4 falls with temperature | 1 | Supported | none | High |
| D-05 | Poorer fit at the highest temperatures | 1 | Supported | none | High |
| D-06 | Solvent viscosity cross-check | 1 | Unsupported | Minor | Medium |
| E-01 | pNIPAm control: the two measures agree | 2 | Partially Supported | Minor | Medium |
| E-02 | pNIPAm deswells isotropically | 1 | Supported | none | Medium |
| E-03 | At pH 8 both volume measures agree | 1 | Supported | none | Medium |
| E-04 | Decoupling above the transition at pH 4 | 2 | Supported | none | Medium |
| E-05 | Onset depends on crosslinking | 1 | Supported | none | High |
| E-06 | Larger disagreement with more crosslinking | 2 | Partially Supported | Major | Medium |
| E-07 | Smaller volume change with more crosslinking | 1 | Supported | none | High |
| F-01 | Cause of the decoupling | 2 | Partially Supported | Major | Medium |
| F-02 | Appeal to Ref. 29 for core-shell at low pH | 2 | Partially Supported | Minor | High |
| F-03 | Appeal to Ref. 66 | 1 | Partially Supported | Minor | Medium |
| F-04 | Consistency with Ref. 28 | 1 | Supported | none | Medium |
| F-05 | Caution on extrapolating packing fractions | 2 | Supported | none | Medium |
| F-06 | Tuning bulk properties through microstructure | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hyatt et al. 2017, Phys. Rev. E 95, 012608 | full text (repository manuscript) | corrected |
| C-002 | Hyatt et al. 2015, Phys. Rev. E 92, 030302 | full text (submitted version) | confirmed |
| C-003 | Buratti et al. 2025, J. Mol. Liq. 427, 127328 | abstract | confirmed |
| C-004 | Senff and Richtering 1999, J. Chem. Phys. 111, 1705 | abstract | confirmed |
| C-005 | Rumyantsev et al. 2015, J. Chem. Phys. 142, 171105 | abstract | confirmed |
| C-006 | Ahmed et al. 2009, J. Phys. Chem. B 113, 4248 | abstract | confirmed |
| C-007 | Batchelor 1977, J. Fluid Mech. 83, 97 | abstract | confirmed |
| C-008 | Franco et al. 2021, J. Phys. Condens. Matter 33, 174004 | full text (arXiv) | confirmed |
| C-009 | Frisken 2001, Appl. Opt. 40, 4087 | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Figs. S1-S18 and Tables S1-S13 were not available.
- Refs. 23, 44, 57, 62, 66 and 54 were read as abstracts only; Refs. 28 and 29 as repository manuscripts; Ref. 21 as its arXiv version. Refs. 61 and 63 were confirmed as records only.
- Figure values were read from the PDF's vector marker positions; the refits use those values without the authors' weights.
- Electroviscous and clustering explanations are the reviewer's hypotheses, not tested and not tied to a source.
