# Review of "Tuning Dirac-Rashba and Double Dirac Cone Surface States of Topological Crystalline Insulator Pb1−xSnxSe by Transition Metal Adsorbate"

| | |
|---|---|
| Paper | arXiv:2608.25156v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows the surface bands of Pb1−xSnxSe films by ARPES while Fe or Mn is deposited. The observations are clear: on (111), new two-dimensional bands appear outside the Dirac cone in the conduction band, and on (001) the momentum separation of the two Dirac points shrinks from 0.056 to 0.034 Å⁻¹. The interpretations go further than these data. The Rashba parameter rests on an inner branch that is drawn in a fit but not visible; the (001) explanation by preserved inversion symmetry does not hold for a surface; and no test supports dephasing by charge. On (111), doping by the adsorbate is a plausible cause, but the stated route, filling of the topological states, does not fit the n-type film, whose Dirac point does not move. The paper also does not discuss that the group's earlier study, which it cites, reports gaps after Fe and Mn deposition at 200 K.

**In plain language.** The experiment adds a fraction of a layer of iron or manganese to a special semiconductor surface and watches how the electrons' energies change. The changes are real and visible. Several of the explanations offered for them, and the size of one headline number, are not yet demonstrated.

## 2. What the paper establishes

- Single-phase films of the stated composition (A-01), measured below their topological transition (A-02).
- On (111), split bands appear outside the Dirac cone on Fe and Mn deposition (B-02, B-09), with two-dimensional character shown by a photon-energy series (A-06). Raw spectra are provided alongside processed ones.
- The p-type film gains electrons and shows quantum-well levels (B-05, B-07); the n-type film's Dirac point does not move (B-06). The Mn shift is as stated (B-10).
- On (001), no splitting is resolved (D-01), the Dirac-point separation falls with Mn coverage well beyond the error bars (D-02), and the two cones stay distinct (D-03).
- The comparison with other giant Rashba systems is of the right order (C-08).

The use of both carrier types and of both surface orientations is a strength of the design.

## 3. Main problems

### 3.1 Critical

#### I-1: Preserved inversion symmetry does not explain the absence of splitting on (001) (D-04)

The (001) surface, like any surface, breaks inversion along its normal. Alternating ions in a layer cancel in-plane charge, not the perpendicular field, and the paper's own Fig. 5c shows band bending of about 0.1 eV. Bi2Se3, with an inversion-symmetric bulk and non-polar surface, shows Rashba-split states under adsorbate band bending [C-002]; the earlier study on this material says broken inversion symmetry occurs naturally on the surface [C-001]. The observation of no resolved splitting stands (D-01). An upper bound on α would replace the symmetry argument.

#### I-2: Dephasing by surface charge is not demonstrated (D-05)

The evidence is that Δk and the band position both change with coverage, and E_F saturates well before Δk does. No calculation or control tests it. Rb doping of (001) Pb1−xSnxSe moved the bands without changing the cone geometry [C-003]. The work cited for collapsing splitting used sub-monolayer PbSe and attributes it to atomic-scale disorder and steps [C-004]. An alkali-donor control on the same film, or a slab calculation with the proposed potential, would decide.

### 3.2 Major

#### I-3: Filling of the topological states does not account for the n-type film (E-02)

The model takes that filling as its assumption. In the n-type Fe film the Dirac point stays at −0.145 eV from 0 to 0.6 ML (Figs. 2j–l, 5a), so the filling of the topological states is unchanged, while α rises from 0 to about 2.3 eV·Å. Doping by the adsorbate can still plausibly create the confining field: the p-type film gains electrons (Fig. 2b–d), new occupied subbands appear in both films, and the model gives coexistence for such a well. The claim holds in that form, not as filling of the topological states.

#### I-4: The Rashba assignment and its size rest on an unobserved branch (B-03, B-04, C-01, C-04)

At the Fermi level only two contours are resolved (Fig. 2h), where a Dirac cone plus a Rashba pair needs three. The fit in Fig. 2l places the inner branches near ±0.029 Å⁻¹, where no ridge is visible, while the text says they overlap the topological states at ±0.055 Å⁻¹. The two readings give very different values: about 2.3 eV·Å with the drawn inner branch, about 0.6 eV·Å if it coincides with the cone (parabolic estimate, α = ΔE(k2−k1)/(k1k2), with ΔE = 0.103 eV, k2 = 0.082 Å⁻¹). The shape of the outer branch near its bottom favours the larger value, but that region is merged with the cone. The quoted 3.5 eV·Å lies on the guide curve; the largest point is about 3.3 ± 0.25. No fit parameters or peak positions are given, and no crossing position versus coverage is plotted. At 0.2 ML, too, only one contour is resolved outside the cone (Fig. 2g, 2k). Spin-resolved ARPES or MDC peak fits would settle it.

![Fig. 2l and 2m enlarged](figures/fig2lm_crop.png)

*What to look at: the inner grey dashed lines (fit) have no corresponding intensity or curvature ridge. From Fig. 2(l,m) of Turowski et al., arXiv:2608.25156v1; cropped and enlarged.*

#### I-5: Dependence on the metal is not separated from sample differences (C-02)

Mn lies above Fe of the same carrier type from 0.2 ML, but with one film each. At 0.2 ML the two Fe samples differ (about 1.85 and 2.5 eV·Å) by as much as Fe and Mn do at higher coverage, and the order reverses between 0.1 and 0.3 ML. Fe and Mn on pieces of one film, with calibrated coverage, would resolve it.

#### I-6: Mechanism beyond the surface potential is not shown (C-05, F-04)

A constant E_F − E_D does not fix the surface field, and the orbital-angular-momentum contribution rests on dichroism that the supplement itself calls matrix-element dominated. Surface-field estimates from core levels and level spacing, and orbital-resolved calculations, are needed.

#### I-7: The model is qualitative (E-01)

It shows surface-localized topological states beside split subbands for two imposed potentials. No α is extracted, no comparison with data is made, and the stated requirement on the potential minimum is not tested.

#### I-8: Gapless surfaces are stated more broadly than shown (F-02)

The maps at 8–80 K show no gap, and the Discussion gives that range; the Conclusion does not. An earlier study by overlapping authors, ref. 60, cited among the deposition experiments, reports gaps of 40–80 meV after Fe or Mn deposition on (111) films at 200 K, below the topological transition; in the one sample followed in temperature the gap closed by liquid-nitrogen temperature [C-001]. It attributes the gaps to a composition change, not magnetism, and gives coverage in Å. The conclusion needs its temperature range and a discussion of that result.

## 4. Minor and cosmetic points

- F-03: the sentence on gapless states needs a note that ref. 60 found non-magnetic gaps at 200 K; its point, no magnetic gap, stands.
- C-09: Fig. 5 plots E_D − E_F under the label E_F − E_D.
- A-03: no data compare the Se-capped and UHV-transferred films.
- A-04, A-05: the chemical state of the overlayer is open; the new core-level components could include reduced Pb and Sn (unverified recollection of reference energies).
- B-01: the p-type pristine spectrum does not reach the crossing.
- B-08: the Kramers point is read from the fit, about 40 meV above the Dirac point.
- C-03: the n-type Fe series levels off below 2.5 eV·Å.
- C-06, C-07: orbital arguments are suggestions.
- E-03: depth profiles of the split states are not shown.
- F-01: the 10 meV bound has no EDC analysis.
- F-05: the device outlook is untested here.
- Cosmetic: the k³ term in Eq. (2) is called second order; Fig. 5a series are not all explained; "Pb0.65Sn0.25Se" in SI S6; "Resent", "Rashsba".

## 6. References

Ref. 60 supports the RHEED statement and the absence of a magnetic gap, but not gapless states at all temperatures. Ref. 81 supports dephasing by disorder, not by charge. Ref. 55 is used correctly for the term Lifshitz transition; its doping result weighs against I-2. Ref. 69 supports the subsurface picture for PbSe with a full metal layer. Refs. 53, 58, 59 and 73 support their uses. Preprint versions were read for all of these.

## 7. Methods

ARPES quality, the photon-energy series and the raw spectra are sound. Gaps: no fit parameters or peak positions; monolayer definition and coverage calibration not given; no replicate or preparation-route comparison; no non-reactive donor control; qualitative model; no data or code statement.

## 8. What would settle the open questions

The smallest set for the Critical findings is the first two.

1. Δk against band shift for an alkali donor and for Mn on one (001) film (I-2).
2. A bound on, or measurement of, α on (001) with MDCs or spin resolution (I-1).
3. A self-consistent model applied to both the p- and n-type starting points (I-3).
4. Spin-resolved ARPES or MDC fits locating both Rashba branches, with all fit parameters (I-4).
5. Fe and Mn on one film with calibrated coverage (I-5).
6. Temperature series from 8 to 200 K on deposited films (I-8).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: Rashba states coexist with topological states on (111) | established in part |
| C-01: α tunable from 0 to 3.5 eV·Å | established in part |
| C-02: dependence on type and coverage | established in part |
| D-02: Dirac-point separation shrinks on (001) | established |
| D-04: inversion symmetry forbids splitting on (001) | contradicted |
| D-05: charge-induced dephasing | not established |
| E-01: model shows coexistence | established in part |
| E-02: coexistence results from filling the topological states | established in part |
| F-02: states remain gapless after deposition | established in part |
| F-04: inversion breaking, bending and orbital momentum as cause | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | film composition | 1 | Supported | none | High |
| A-02 | TCI phase at measurement temperature | 1 | Supported | none | Medium |
| A-03 | two preparation routes agree | 2 | Cannot Evaluate | Minor | High |
| A-04 | nature of the metal overlayer | 1 | Partially Supported | Minor | Medium |
| A-05 | origin of new core-level components | 2 | Partially Supported | Minor | Low |
| A-06 | surface character of the states | 1 | Supported | none | Medium |
| B-01 | pristine Dirac dispersion in both films | 1 | Partially Supported | Minor | High |
| B-02 | new states appear in the conduction band | 2 | Supported | none | High |
| B-03 | Rashba-split states coexist with TSS | 2 | Partially Supported | Major | Medium |
| B-04 | inner branches overlap the TSS | 2 | Unsupported | Major | Medium |
| B-05 | Fermi level shift in p-type film | 1 | Supported | none | High |
| B-06 | no shift in n-type film | 1 | Supported | none | High |
| B-07 | band bending and quantum-well levels | 1 | Supported | none | Medium |
| B-08 | Kramers point position | 1 | Partially Supported | Minor | Medium |
| B-09 | same behaviour for Mn on (111) | 2 | Supported | none | Medium |
| B-10 | size of the Mn-induced shift | 1 | Supported | none | High |
| C-01 | range of the Rashba parameter | 2 | Partially Supported | Major | Medium |
| C-02 | dependence on the type of metal | 2 | Partially Supported | Major | Medium |
| C-03 | saturation values | 2 | Partially Supported | Minor | High |
| C-04 | crossing position fixed | 2 | Unsupported | Major | Medium |
| C-05 | more than surface potential | 2 | Unsupported | Major | Medium |
| C-06 | d-orbital enhancement | 2 | Unsupported | Minor | Medium |
| C-07 | orbital angular momentum from dichroism | 2 | Partially Supported | Minor | Medium |
| C-08 | comparison with other giant Rashba systems | 1 | Supported | none | Medium |
| C-09 | sign of the plotted Fermi level | 1 | Contradicted | Minor | High |
| D-01 | no splitting on (001) | 1 | Supported | none | Medium |
| D-02 | Dirac-point separation shrinks | 2 | Supported | none | Medium |
| D-03 | no Lifshitz transition | 1 | Supported | none | Medium |
| D-04 | inversion symmetry on (001) | 2 | Contradicted | Critical | High |
| D-05 | dephasing mechanism | 2 | Unsupported | Critical | Medium |
| E-01 | model shows coexistence | 2 | Partially Supported | Major | Medium |
| E-02 | coexistence caused by filling the TSS | 2 | Partially Supported | Major | Medium |
| E-03 | agreement with prior theory | 2 | Partially Supported | Minor | Medium |
| F-01 | no gap within 10 meV | 2 | Partially Supported | Minor | Medium |
| F-02 | TSS stay gapless after deposition | 2 | Partially Supported | Major | High |
| F-03 | prior works report gapless TSS | 1 | Partially Supported | Minor | High |
| F-04 | origin of the coexistence | 2 | Partially Supported | Major | Medium |
| F-05 | platform for devices | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Turowski et al., Appl. Surf. Sci. (2023) | full_text | corrected |
| C-002 | King et al., PRL (2011) | full_text | confirmed |
| C-003 | Pletikosić et al., PRL (2014) | full_text | confirmed |
| C-004 | Polley et al., ACS Nano (2018) | full_text | confirmed |
| C-005 | Cuono et al., PCCP (2025) | full_text | confirmed |
| C-006 | Ast et al., PRL (2007) | full_text | confirmed |
| C-007 | Wang et al., Nano Lett. (2015) | full_text | confirmed |
| C-008 | Scholz et al., PRL (2012) | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources were read as arXiv preprints; published versions were not opened.
- Refs. 57 and 74 and most background references were not opened; records of background references without identifiers were not checked.
- Values read from figures carry reading uncertainty of about ±0.005 Å⁻¹ and ±0.005 eV; no raw data are available.
- The small-α reading in I-4 is a parabolic estimate, not a refit of the data.
- No human has checked this review.
