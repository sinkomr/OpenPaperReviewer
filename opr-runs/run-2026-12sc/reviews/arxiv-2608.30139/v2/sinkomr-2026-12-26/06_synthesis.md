# Review of "Superconductivity of Tellurium Polyhydride with Tc above 90K"

| | |
|---|---|
| Paper | arXiv:2608.30139v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports the first superconductivity in a tellurium hydride, with Tc ≈ 91 K at 263 GPa, assigned to hexagonal TeH4. A field-sensitive zero-resistance state in one cell supports superconductivity in the Te-H system (C-01, F-01). The 91 K value is a field-sensitive resistive onset in a single cell that never reaches zero; it is consistent with superconductivity but not established by itself (B-04). The phase assignment is the weakest part: the paper itself calls the diffraction "preliminary", yet the abstract states the assignment without that caveat; the pattern is from a third cell at another pressure, has three strong unexplained peaks and a mislabelled reflection, cannot locate hydrogen, and the cited calculation predicts a different TeH4 structure at 263 GPa (E-01, E-04, E-05).

**In plain language.** The team squeezed tellurium and a hydrogen source to millions of atmospheres and saw the electrical resistance fall on cooling. That very likely includes superconductivity at low temperature, but the headline temperature of 91 K rests on one sample that did not reach zero resistance. Which compound is responsible is not yet known.

## 2. What the paper establishes

- A Te-containing hydride was made at megabar pressure (A-01).
- Cell #2 reaches zero resistance, within noise, below 15 K, and field destroys it (C-01, C-04).
- No earlier experimental report of superconductivity in Te hydride, or in another non-sulfur chalcogen hydride, was found in a limited search (F-01, F-02).
- Cell #1 has two main resistance drops that move with field (B-01, B-02).
- Given the onset values, the slope, WHH and GL fields, coherence length (54 Å) and orbital-limit conclusion all recompute correctly (D-01 to D-05).
- The measured lattice constants agree with the calculated P6/mmm cell at the percent level (E-03), and the statements taken from ref. 38 on stoichiometries, Tc values and ionic bonding match it (E-06, E-07).

## 3. Main problems

### 3.1 Critical

No finding is Critical.

### 3.2 Major

#### I-1: The 91 K superconductivity rests on one onset without zero resistance (B-04)

In Fig. 1 the resistance at about 4 K is still about 1.4 % of its 100 K value. The onset at 91 K removes about 43 % of the resistance by 80 K and moves linearly to 69.5 K at 4.8 T, which favours superconductivity and argues against a structural transition. No other cell shows a comparably large drop there, no isotope or screening test was made, and one contact configuration is shown. Steps of this kind are common in inhomogeneous hydride samples and do not by themselves count against superconductivity [C-004], but one cell does not settle that the 91 K step is superconducting. A second cell reaching zero after a large drop near 90 K, or a deuterium isotope shift, would settle it.

#### I-2: The 82 K "onset" in the second cell is a few percent of the resistance (C-02)

In Fig. 2 the resistance falls only from 0.487 to about 0.470 Ω (about 3.5 %) between 82 K and 55-60 K; the main drop begins near 45-48 K and is half complete near 36 K. The feature does move with field, so a small superconducting fraction is possible, and an onset is conventionally read where superconductivity first emerges [C-004]. Still, it should not be read as the Tc of the sample, or as a second determination of a transition near 90 K. It also underlies the Cell #2 Hc2 slope (D-06) and the pressure trend (C-03).

#### I-3: The TeH4 phase and its superconductivity are not yet shown (E-01, E-04, E-05)

- The peak labelled (002) at 24.0° is (110); for the quoted a and c, (002) lies at 27.1°.
- Strong peaks near 12.5°, 18.0° and 24.8° are not indexed or attributed.
- For a random powder of Te on the P6/mmm site, (100) should be about three times (001); it is about one fifth. Preferred orientation might explain this but is not discussed, and no refinement is shown.
- The TeH12 cages and H2 units come from the calculation of Zhong et al. [C-001], not from the diffraction, contrary to the abstract's wording.
- The diffraction is from Cell #3 (209 GPa), which has no transport data. The same calculation has P6/mmm TeH4 transforming to an R-3m structure at 234 GPa, below the 263 GPa of the 91 K measurement [C-001]. This does not exclude P6/mmm (calculated boundaries are uncertain and products can be metastable), but the paper needs to address it.

![XRD pattern with tick marks and labels](figures/fig5a.png)

*What to look at: the unlabelled strong peaks near 12.5°, 18° and 24.8°, and the label "(002)" at 24°. From Fig. 5a of Zhu et al., arXiv:2608.30139v2; cropped.*

The Results say "likely" and "preliminary", and the Conclusion "likely responsible"; the Abstract drops these caveats.

A refinement accounting for every peak, and diffraction on a transport cell at its own pressure, would resolve this.

## 4. Minor and cosmetic points

- B-03: field suppression and a fall to about 1.4 % make superconductivity the natural reading of the drops, but "exclude" (structural or magnetic transitions) is stronger than shown.
- B-05: hydrogen-content variation as the "most likely" cause of the steps rests on analogy.
- C-03: a pressure trend cannot be drawn from two dissimilar cells; the cited calculation has Tc falling with pressure.
- D-06: the Cell #2 slope describes the weak onset feature; the main drop moves at roughly 0.27 T/K (read from Fig. 4a).
- D-07: the band-broadening explanation of the slope difference is a hypothesis; neither N(EF) nor resistivity was measured.
- E-02: c is 2.6488 Å in the text and 2.6448 Å in Fig. 5a; no uncertainties.
- Cosmetic: "Web" for Wb; μ0Hc2(T) written where μ0Hc2(0) is meant in the WHH formula and the reverse in the GL fit sentence; resistance is called resistivity for Fig. 4a; the arXiv listing abstract ("diacovery") differs from the PDF abstract.
- No reference is given for the WHH and Pauli-limit formulae.

## 6. References

Zhong et al. (ref. 38) supports the stoichiometry, Tc, structure and bonding statements; the paper does not mention its structural transition at 234 GPa [C-001]. Drozdov et al. (ref. 12) supports the SH3 comparison [C-002]. Li et al. (ref. 17) reports a similar hydrogen-content attribution for Ca hydrides, an analogy [C-003]. Refs. 13 and 18 were not read. Of 37 identifiers looked up, 36 matched; the one not found was an identifier supplied by the reviewer for ref. 31, not by the paper.

## 7. Methods

Transport with field dependence on two cells and a shown noise floor for zero resistance are sound. The field-analysis arithmetic is correct. Gaps: onset criterion, uncertainties, contact combinations, independent (isotope or magnetic) evidence, diffraction refinement, and a data statement.

## 8. What would settle the open questions

1. XRD on a cell that has transport data, at its pressure, with full-pattern refinement and the 2D image (I-3).
2. Zero resistance after a large drop near 90 K in a further cell (I-1).
3. A deuterated cell (I-1).
4. dR/dT and all contact combinations for Cells #1 and #2 (I-1, I-2).

Items 1 and 2 are the smallest set that would resolve the Major findings on the headline claims.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Te polyhydride synthesized | established |
| B-04: Tc about 91 K at 263 GPa | established in part |
| D-04: ξ about 54 Å (as an estimate) | established |
| E-01: hexagonal TeH4 present | established in part |
| E-04: cages and H2 units from XRD | established in part |
| E-05: superconducting phase is TeH4 | established in part |
| F-01: first SC in Te polyhydride | established |
| F-02: no other chalcogen polyhydride superconductor reported | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Te hydride synthesized | 2 | Supported | none | Medium |
| A-02 | Transport procedure | 1 | Supported | none | Medium |
| A-03 | Pressure cycling precluded | 1 | Supported | none | Medium |
| B-01 | Two distinct drops | 1 | Supported | none | High |
| B-02 | Approaches zero, field suppressed | 2 | Supported | none | High |
| B-03 | Excludes other origins | 3 | Partially Supported | Minor | Medium |
| B-04 | Tc 91 K at 263 GPa | 3 | Partially Supported | Major | Medium |
| B-05 | Variable H content | 2 | Unsupported | Minor | Medium |
| C-01 | Zero resistance below 15 K | 2 | Supported | none | High |
| C-02 | Onset 82 K | 3 | Partially Supported | Major | Medium |
| C-03 | Tc rises with pressure | 2 | Unsupported | Minor | High |
| C-04 | Weak links | 1 | Supported | none | Medium |
| D-01 | Slope 0.22 T/K | 1 | Supported | none | High |
| D-02 | WHH 13.8 T | 1 | Supported | none | High |
| D-03 | GL 11.2 T | 1 | Supported | none | High |
| D-04 | ξ 54 Å | 2 | Supported | none | Medium |
| D-05 | Orbital limit | 1 | Supported | none | High |
| D-06 | Cell #2 slope | 2 | Partially Supported | Minor | Medium |
| D-07 | Pressure mechanism | 3 | Unsupported | Minor | High |
| E-01 | Hexagonal TeH4 | 3 | Partially Supported | Major | High |
| E-02 | Lattice constants | 2 | Partially Supported | Minor | High |
| E-03 | Agreement with theory | 1 | Supported | none | High |
| E-04 | Cages and H2 from XRD | 3 | Partially Supported | Major | High |
| E-05 | SC phase is TeH4 | 3 | Partially Supported | Major | High |
| E-06 | Ref. 38 predictions | 1 | Supported | none | High |
| E-07 | Ionic bonding | 1 | Supported | none | High |
| F-01 | First SC in Te hydride | 2 | Supported | none | Medium |
| F-02 | No other chalcogen hydride SC | 2 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhong et al., PRL 116, 057002 (2016), read as arXiv v3 | full_text | confirmed |
| C-002 | Drozdov et al., Nature 525, 73 (2015), read as arXiv v1 | full_text | confirmed |
| C-003 | Li et al., Nat. Commun. 13, 2863 (2022), read as arXiv v3 | full_text | confirmed |
| C-004 | Eremets et al., arXiv:2201.05137 | full_text | corrected |

## Appendix C: Limits of this review

No supplementary material or raw data exist to inspect. Sources were read as arXiv copies, not published versions. Refs. 13 and 18 were not read. The priority search was brief and not exhaustive. Values from figures were read by eye; the XRD intensity comparison uses peak heights, not integrated areas. No person has checked this review.
