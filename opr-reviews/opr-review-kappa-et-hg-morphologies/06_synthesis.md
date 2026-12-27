# Review of "Crystal Structure and Molecular Charge of Two Crystal Morphologies of κ-(ET)4Hg3−δX8 (X = Cl, Br)"

| | |
|---|---|
| Paper | arXiv:2612.03063, v1 (2 Dec 2026) |
| Notices on the paper | none found |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper compares near-square (Type A) and elongated (Type B) crystals of κ-(ET)4Hg3−δBr8 and κ-(ET)4Hg3−δCl8 by single-crystal X-ray diffraction and Raman spectroscopy. The structural comparison holds: within each halide the two types have unit-cell volumes, interlayer repeats and in-plane areas equal to within 0.3 %, and every derived number recomputes (B-03, B-04, B-06). The Type A bromide does have a primitive, metrically orthogonal cell distinct from the C2/c Type B cell, but its assignment as lower-symmetry monoclinic P21/c is not tested against an orthorhombic polymorph of the kind reported in the paper's own references [9, 14] (B-07). The Raman-derived Hg contents are reasonable, cautiously labelled provisional values (C-08). The bromide Type A/B difference in the charge-sensitive band, 1.6 cm−1, is about 2σ against fit error alone and is not separated from structural or polarisation effects, so "smaller molecular charge in Type A" is only partly established (D-01). For the chloride, the Raman difference is not resolved, and agreement with elemental analysis holds in sign only: the elemental difference would correspond to ≈ 21 cm−1 (D-02). The single most important reason for the reduced verdicts is that the one pair with a Raman shift is also the one pair with a structural difference, and the paper's uncertainty does not include between-location or between-crystal scatter.

**In plain language.** The authors grew two shapes of crystal of two related organic superconductors and asked whether the shapes differ in structure or in the electrical charge on the molecules. The X-ray measurements convincingly show the two shapes have almost the same crystal dimensions, and that one bromide shape has a differently arranged unit cell. The charge measurements find, at most, a very small difference for the bromide and none that can be resolved for the chloride, and that small bromide difference might come from the structural difference rather than from charge. Explanations for why one shape superconducts less well remain hypotheses, as the authors themselves say.

## 2. What the paper establishes

- **Structural similarity within each halide** (B-04, B-03, B-06, B-01, B-02): volumes, a sin β and bc agree within 0.02–0.26 % between types, against a 3 % Br-to-Cl volume change driven by the interlayer repeat (2.8 %). All percentages recompute from Table I.
- **A distinct primitive cell for Type A bromide** (part of B-07, B-08, B-09): five crystals screened all primitive; strong C-forbidden reflections (≈ 40 % mean intensity) show the difference from Type B is not a re-indexing. The paper correctly notes that high R1 values in all four refinements reflect the average-structure treatment, not twinning.
- **Twinning as a possibility** (B-10): stated as suggestive, with a twin refinement named as still required.
- **Raman analysis done with stated caution** (C-01 to C-06, C-08, C-11, C-12): the ν27 assignment follows a recent dimer calculation that the paper uses correctly [C-002]; the IR-to-Raman transfer is tested at ρ = +0.5 with two references; the absolute uncertainty (±0.1 in x) is built from verified literature scatter [C-003] and the structural chloride offset [C-006]; values are labelled provisional and effective. Eq. (3) and every x in Table II recompute.
- **Honest reporting of discrepancies** (C-12, D-03): the paper itself reports that Raman values exceed elemental values by 0.1–0.4 and that the Raman A − B difference is an order of magnitude smaller than the elemental one.
- Imported background (E-01, E-02, E-03, E-06) is supported by sources opened in this run.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) The bromide Raman shift is not separated from structural and polarisation effects, and its uncertainty is fit error only (D-01, C-09).** Br-A minus Br-B is 1.6 cm−1 against ±0.78 cm−1 (Sec. 3.2), where ±0.55 cm−1 per value is the "mean fit standard error". The scatter between the ≥ 3 locations averaged on each crystal, the number of crystals per type and whether all types were measured in one session are not reported (Sec. 2). The shift is below the 2.6 cm−1 resolution. More importantly, the bromide pair is the pair that differs structurally (primitive β ≈ 90° cell versus C2/c; B-07), while the structurally identical chloride pair shows no resolved shift. Priya et al. attribute a ≈ 20 cm−1 spread of ν27 among nominal ρ = +0.5 salts to structure [C-003], and the paper's own Br − Cl comparison shows ≈ 2.9 cm−1 where Eq. (2) predicts 5.6–7.7 cm−1 from the structural x (C-10), so structure-related shifts of a few cm−1 are present. Without an analyser, an orientation-dependent ν3 admixture (C-03) could also differ between a possibly twinned Type A and Type B. What holds: in the crystals measured, the fitted ν27 of Br-A is 1.6 cm−1 higher, ≈ 2σ on fit error; if due to charge, Δρ ≈ −0.01. *Resolve by* polarisation-resolved Raman on several crystals per type, with the between-crystal scatter.

**(b) "Consistent with elemental analysis" holds in sign only (D-02).** The chloride Raman difference is 0.6 ± 0.78 cm−1 (0.8σ), not a resolved tendency. EPMA's xA − xB ≈ 0.30 would correspond under Eq. (3) to ≈ 21 cm−1, about 35 times the observed difference. The paper reports the order-of-magnitude gap in Sec. 3.3, but the abstract presents the two as consistent. What holds: Raman resolves no chloride difference; its non-significant sign matches EPMA's. *Resolve by* standards-based EPMA on the Raman crystals with point statistics.

**(c) The Type A bromide symmetry is not tested against orthorhombic (B-07).** β = 90.04° with no standard uncertainty is metrically orthorhombic. Li et al. report separate orthorhombic and monoclinic modifications of κ-HgBr, with only the monoclinic one superconducting [C-008, abstract], and Priya et al., cited by this paper for x, refine κ-HgBr in orthorhombic Pmcn (β = 90°) and distinguish it from twinned monoclinic crystals [C-006]. P21/c with b unique is a subgroup of that group, so an orthorhombic structure refined in P21/c would give β ≈ 90°. The paper discusses only twinning. What holds: a primitive, metrically orthogonal cell distinct from Type B. *Resolve by* Laue-class merging statistics (mmm vs 2/m) and an orthorhombic refinement for comparison. This also bears on Scenario II (D-05) and on whether "the same ET packing" includes layer stacking (B-05).

**(d) Evidence held in an unavailable reference (A-01, E-04, E-05).** The morphology classification, the elemental Hg contents and the shielding and onset data all come from [8], which is "submitted" and could not be obtained. These claims are Cannot Evaluate.

## 4. Minor and cosmetic points

- A-03: "Neutral density filters prevented radiation damage" is asserted with no power at the sample or power series; heating shifts ν27.
- A-04: SCXRD crystals are "assumed to be representative"; only the Type A bromide has a multi-crystal screen.
- B-05: "the same ET packing" is shown for the in-plane κ arrangement only (Fig. 1); no distances, angles or stacking comparison.
- C-07: the IR ν27 of κ-HgBr (≈ 1454 cm−1) attributed to [11] could not be checked (abstract only). If correct, it would place κ-HgBr ≈ 6 cm−1 off Eq. (2), a scale larger than the A − B shifts.
- C-10: Δx depends on the untested slope; only the Δν values are calibration-independent.
- C-13: the preliminary XPS result is described but not shown, on "non-fresh" crystals.
- D-04, D-05: both scenarios are hypotheses, as the paper says. Scenario II with an unchanged local Tc does not by itself account for the lower onset (≈ 3 K vs 4.3 K) the paper cites from [8]. [9]'s finding that only the monoclinic modification superconducts suggests a third, polymorph-based route the paper does not discuss.
- D-06: chloride Type A shows no sign of twinning, but the chloride "composition difference" rests on EPMA in [8] and is not resolved by Raman.
- E-07: [9]'s abstract reports two modifications and twinning arising on cooling, not coexisting domains at room temperature.
- Table I: no standard uncertainties for the Type A bromide row. Table II: EPMA values given as "≈" with no uncertainty.
- References [13] and [14] give no year or title; [8] has no identifier.
- No CIFs, deposition numbers or data statement.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

- [12] Girlando (full text): supports the ν27 assignment, ν3 masking and the 1468/140 cm−1 parameters, exactly as used [C-002].
- [13] Priya et al. (full text): supports the ≈ 20 cm−1 / ±0.045 e scatter [C-003]; it also attributes the scatter to structure, which the review uses in D-01.
- [14] Priya et al. (full text): supports the structural x values [C-006]; also reports an orthorhombic κ-HgBr form not discussed by the paper.
- [11] Yamamoto et al. (abstract): supports Eq. (2) and the flat-molecule intercept; the κ-HgBr IR value could not be checked [C-001].
- [9] Li et al. (abstract): supports in part; two modifications and twinning on cooling [C-008].
- [4] Oike et al. (full text): supports δ ≈ 0.11 as 11 % hole doping [C-004].
- [6] (abstract) and [7] (abstract): records match; the specific points cited (x = 2.78; morphology-dependent shielding) are not settled at abstract level [C-005, C-007].
- Not read: [8] (unpublished) [C-011]; [1] (no identifier) [C-010]; [10] (paywalled, record only) [C-009]; [2], [3], [5] (records only, not relied on).

## 7. Methods

- SCXRD (Topic 1): sound for cell metrics at the 0.1–0.3 % level; gaps in symmetry testing, twin refinement, uncertainties for one row, and deposition.
- Raman measurement (Topic 2): calibration and resolution well described; laser power and polarisation geometry not.
- Fitting and uncertainty (Topic 3): fits shown on data; uncertainty is fit error only; the main limit on D-01.
- Calibration transfer (Topic 4): handled carefully for absolute values; slope untested for relative values.
- Samples (Topic 5): which crystals were used for which technique is stated; counts and growth conditions are not.
- Cross-technique consistency (Topic 6): discrepancies reported openly; abstract wording stronger than the data.
- Availability (Topic 7): no data, CIFs or supplementary material; key inputs in a submitted reference.

## 8. What would settle the open questions

There are no Critical findings. Most decisive first:

1. Polarisation-resolved Raman (parallel and crossed, with b and c identified) on several crystals of each bromide type, one session, reporting ν27 per location and crystal (D-01, C-09, Topic 2–3).
2. Laue-class merging statistics and an orthorhombic refinement for the Type A bromide, plus a C2/c twin refinement; deposited CIFs (B-07, B-10, D-05).
3. Standards-based EPMA on the Raman crystals with point statistics (D-02, E-05).
4. The data of [8]: L/W distributions and counts, shielding curves (A-01, E-04).
5. A laser-power series for ν27 (A-03).
6. Hg 4f XPS spectra on fresh surfaces (C-13).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: both compounds grow in two reproducible morphologies (evidence in unavailable [8]; Cannot Evaluate) | not established |
| B-04: within each halide, nearly identical V, a sin β, bc | established |
| B-07: Type A bromide refines in a lower-symmetry P21/c cell | established in part |
| B-10: the Type A bromide cell is suggestive of (possible) twinning | established |
| C-08: provisional Raman x values with ±0.1 absolute uncertainty | established |
| D-01: Raman indicates smaller charge / higher effective Hg in Type A bromide | established in part |
| D-02: chloride shows the same tendency, consistent with elemental analysis | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Two reproducible morphologies in both compounds | 1 | Cannot Evaluate | Major | Medium |
| A-02 | Raman spot, resolution, Si calibration | 1 | Supported | none | High |
| A-03 | ND filters prevented radiation damage | 1 | Unsupported | Minor | Medium |
| A-04 | SCXRD crystals assumed representative | 1 | Partially Supported | Minor | High |
| B-01 | Layered structure, Z = 2 | 1 | Supported | none | High |
| B-02 | C2/c agrees with reported structure | 1 | Supported | none | Medium |
| B-03 | Br→Cl: −3.0 % V, −2.8 % a sin β, bc < 0.4 % | 1 | Supported | none | High |
| B-04 | Within halide: nearly identical V, a sin β, bc | 1 | Supported | none | High |
| B-05 | Same ET packing | 2 | Partially Supported | Minor | Medium |
| B-06 | Chloride A/B differences | 1 | Supported | none | High |
| B-07 | Type A bromide: primitive cell, P21/c, β ≈ 90° | 2 | Partially Supported | Major | Medium |
| B-08 | C-centring violations: not a setting artefact | 2 | Supported | none | Medium |
| B-09 | High R1 not evidence of twinning | 1 | Supported | none | Medium |
| B-10 | Orthogonal metric and Rint indicate possible twinning | 2 | Supported | none | Medium |
| C-01 | Charge count, ρ = 0.555 for δ = 0.11 | 1 | Supported | none | High |
| C-02 | Lower band assigned to ν27-derived mode | 2 | Supported | none | High |
| C-03 | ν3 admixture would bias ν27 upward | 1 | Supported | none | High |
| C-04 | Fitted ν27 values | 1 | Supported | none | High |
| C-05 | Girlando used 1468 cm−1 and same slope | 1 | Supported | none | High |
| C-06 | References 1.7 and 4.2 cm−1 below Eq. (2) | 1 | Supported | none | High |
| C-07 | IR ν27 of κ-HgBr ≈ 1454 cm−1 [11] | 1 | Cannot Evaluate | Minor | Low |
| C-08 | Provisional xRaman, ±0.1 | 2 | Supported | none | Medium |
| C-09 | Bromide ≈ 2σ, chloride unresolved | 2 | Partially Supported | Major | Medium |
| C-10 | Relative differences calibration-independent | 1 | Partially Supported | Minor | High |
| C-11 | Eq. (2) fits Br, overshoots Cl by 0.04–0.09 | 1 | Supported | none | Medium |
| C-12 | Raman exceeds elemental by 0.1–0.4 | 1 | Supported | none | High |
| C-13 | Preliminary XPS: one Hg environment | 1 | Unsupported | Minor | Medium |
| D-01 | Bromide Type A: smaller charge, higher x | 2 | Partially Supported | Major | Medium |
| D-02 | Chloride same tendency, consistent with elemental | 2 | Partially Supported | Major | High |
| D-03 | Raman Δx order of magnitude below elemental | 1 | Supported | none | High |
| D-04 | Scenario I: band filling may contribute | 2 | Unsupported | Minor | High |
| D-05 | Scenario II: twin boundaries may reduce shielding | 2 | Unsupported | Minor | Medium |
| D-06 | Twinning cannot explain chloride composition difference | 1 | Partially Supported | Minor | Medium |
| E-01 | Tc ≈ 4.3 K, incommensurate Hg [1] | 1 | Supported | none | High |
| E-02 | δ ≈ 0.11 hole-dopes [3–5] | 1 | Supported | none | High |
| E-03 | κ-HgCl larger Hg deficiency [6] | 1 | Supported | none | Medium |
| E-04 | Morphology-dependent shielding [7, 8] | 2 | Cannot Evaluate | Major | Low |
| E-05 | Elemental x values [8] | 2 | Cannot Evaluate | Major | Low |
| E-06 | ρ = +0.5 salts scatter ≈ 20 cm−1 [13] | 1 | Supported | none | High |
| E-07 | Twinning and coexisting domains reported [9] | 1 | Partially Supported | Minor | Medium |

Counts: 23 Supported, 9 Partially Supported, 4 Unsupported, 0 Contradicted, 4 Cannot Evaluate (40 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yamamoto et al., J. Phys. Chem. B 109, 15226 (2005) [11] | abstract | confirmed |
| C-002 | Girlando, Phys. Rev. B 110, 035101 (2024) [12] | full_text | confirmed |
| C-003 | Priya et al., arXiv:2605.16012 [13] | full_text | confirmed |
| C-004 | Oike et al., Nat. Commun. 8, 756 (2017) [4] | full_text | confirmed |
| C-005 | Lyubovskii et al., J. Phys. I France 6, 1609 (1996) [6] | abstract | confirmed |
| C-006 | Priya et al., arXiv:2610.12044 [14] | full_text | confirmed |
| C-007 | Sari et al., J. Phys.: Conf. Ser. 2462, 012061 (2023) [7] | abstract | confirmed |
| C-008 | Li et al., Chem. Mater. 10, 1521 (1998) [9] | abstract | confirmed |
| C-009 | Sari et al., Interactions 245, 191 (2024) [10] | metadata | unverified |
| C-010 | Lyubovskaya et al., JETP Lett. 46, 188 (1987) [1] | none | unverified |
| C-011 | Tupe et al., JPS Conf. Proc. (SCES 2026), submitted [8] | none | unverified |

## Appendix C: Limits of this review

- Reference [8], which holds the morphology classification, elemental analysis and shielding data, is unpublished and was not available; A-01, E-04 and E-05 are Cannot Evaluate.
- [11] and [9] were read at abstract level only (publisher pages refused access); C-07 is Cannot Evaluate, E-07 rests on the abstract.
- [1] (no identifier), [10] (paywalled) and [6] beyond its abstract (repository host not reachable) were not read; claims citing them were judged through other opened sources.
- No CIFs, reflection data or raw spectra were available; structural and Raman claims were judged from Table I, Fig. 1 and Fig. 2 as printed.
- This run had no sub-agent tool: all phases, including Phase 7 verification, were done by one agent that had seen the reasoning.
