# Review of "Growth and hydrostatic-pressure study of a type-II superconductor Bi2Ta3S6 single crystal"

| | |
|---|---|
| Paper | arXiv:2601.10195v1 |
| Notices on the paper | none found. The listing gives Phys. Rev. B 114, 034504 (2026); the published text was not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports single crystals of Bi2Ta3S6, superconductivity at 0.84 K, critical fields, a pressure study to 13.5 GPa and DFT topology. The transition, the resistive upper critical fields, the hole-type Hall response, the type-II character and the pressure data on one crystal are shown by the data. Several derived numbers do not follow from those data: the coherence lengths and penetration depths are off by a factor √10, the stated 4.5-fold pressure enhancement of Hc2 is about 46-fold by the paper's own values, and the two Ginzburg-Landau parameters in the abstract carry field-direction labels opposite to the paper's definition, with one of them resting on a lower critical field lacking a large demagnetizing correction. No finding overturns a headline claim entirely. The most important reason for caution is that a factor-of-ten conversion between oersted and tesla appears to run through derived values and the ambient pressure-series point (an inference from the numbers, which ξ, λ and the plotted point reproduce).

**In plain language.** The crystals superconduct at a very low temperature, and squeezing them appears to raise that temperature several times. The basic measurements look usable. Several numbers calculated from them are wrong or only partly supported and should be redone before anyone uses them.

## 2. What the paper establishes

- Layered single crystals with composition close to 2:3:6 (A-01, A-02, A-04).
- Superconductivity with onset 0.84 K, seen in resistivity and magnetization (B-01), with a large field-cooled diamagnetic signal (C-01) and mixed-state magnetization (C-02).
- Resistive Hc2(0) of 404 Oe (H//ab) and 231 Oe (H//c), from data down to 0.1 K, and their ratio 1.75 (C-04, C-07). This is the most solid quantitative result.
- Positive, linear Hall resistivity (B-04).
- Normal-state fit parameters under pressure as plotted (D-04).
- A DFT calculation with Dirac points that gap under spin-orbit coupling, a nontrivial indicator and surface states on (100) (E-02, E-03, E-04), stated with appropriate caution as making the compound a candidate only (F-01).
- A Ginzburg-Landau parameter well above 1/√2, about 4.5-5.5 for in-plane field, and an in-plane lower critical field of roughly 11-15 Oe (parts of C-08, C-03).
- A comparison with 2H-TaS2 that the literature supports (F-03), and no earlier single-crystal report found (F-02, low confidence).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The Ginzburg-Landau parameters hold only in part (C-08, C-03)

Recomputing from the paper's values, 231/4 = 57.8 = 2κ²/ln κ gives κ = 7.67, and 404/15 = 26.9 gives κ = 4.50. So the number labelled κab comes from the H//c data and κc from the H//ab data, although the text defines them "with H//ab and H//c". The H//c lower critical field is an apparent flux-entry field for a thin plate (up to 6 x 4 x 0.05 mm) with no demagnetizing correction; the Fig. 3(e) slope implies 1/(1-N) of order 70 [C-001]. The 7.67 therefore is not established. The in-plane data are little affected by demagnetization, so κ ≈ 4.5-5.5 for H//ab and the type-II classification (C-02) stand. Resolving it needs a corrected Hc1 for H//c.

#### I-2: The Hc2 enhancement under pressure is about 46-fold, not 4.5 (D-03)

1.06 T / 0.0231 T = 45.9. Fig. 5(c) plots the ambient point near 0.23 T. A 46-fold rise beside a 4-fold rise in Tc is a different physical result and needs the same-crystal check in I-3.

#### I-3: The ambient reference is a different crystal, and the fall at high pressure is large for Hc2 (D-01, D-02)

Pressure data are from crystal #S2 starting at 3 GPa; the 0 GPa points repeat the Fig. 2 crystal. At 3 GPa ρ(300 K) is about 0.225 mOhm cm against 1.73 at ambient. The rise of Tc may well be due to pressure, but 0 to 3 GPa is not measured on one specimen. Hc2(0) falls from 1.06 to 0.45 T above 5 GPa, which the abstract calls slight suppression.

#### I-4: Weak coupling does not follow from the Pauli limit (C-06)

An Hc2 far below 1.83 Tc shows orbital limiting. Coupling strength needs the gap, specific heat or λ_ep.

#### I-5: The inference that Bi contributes few carriers is not supported (B-08)

The paper gives no comparison densities, and none was found in the preprint copies of [20] and [23]. The Hall coefficient plotted in [14], on a selenide, corresponds to about 3.6e20 cm^-3 at 1.5 K, equal to the paper's 3.54e20 at 2 K, though about 5e21 cm^-3 at high temperature [C-008]. A total density also does not isolate one element's contribution.

## 4. Minor and cosmetic points

- C-09: 231 Oe = 0.0231 T gives ξab = 119 nm, not 37.7 nm, and ξc = 68 nm, not 21.6 nm; the printed values are reproduced with 0.231 and 0.404 T. Neither appears in the Abstract or Conclusion.
- C-10: λab = 289 nm predicts Hc1c of 40 Oe against the stated 4 Oe, and λc = 57 nm < λab is opposite to the anisotropy implied by Hc2.
- C-11: InxTaS2, cited by the paper, has Tc of 0.34-0.69 K [C-006], below Bi2Ta3S6 (preprint read; a published correction exists and was not read).
- A-03: space group and coordinates rest on an unavailable supplement; the reference [32] URL is a placeholder (Cannot Evaluate).
- B-02: α = 2.55 does not show a Fermi-liquid T² law, and the electron-phonon reading is not tested.
- B-03: RRR 31.7 is compared only with lower values; PbTaS2 (~251) and SnTaS2 (380) are higher [C-002, C-005].
- B-05, B-09: linear ρxy does not show a single band; a temperature-dependent n points the other way.
- B-06: RH should be about 1.8e-8 m³/C. B-07: mobilities should be about 320 and 6 cm²/Vs on the plotted ρ, unless the Hall specimen's resistivity differs.
- C-05: the Conclusion gives 404 Oe as the out-of-plane value; it is 231 Oe.
- D-05: a pressure-induced phase transition is not indicated by the smooth parameter changes.
- E-01, E-05, E-06: Ta-d weight, weak coupling of surface states and "two Dirac points" are not shown as stated.
- Fig. 6(a) label "2 GPa"; "0.5.5 K" in Fig. 4(a); 1.83 against 1.84 Tc; "liner", "Messiner".

## 6. References

[15], [22], [24] and [34] support their use (preprints read). [15] also contradicts the lowest-Tc statement. [14] supports the carrier comparison only at high temperature and is a selenide (C-008). [20] and [23] gave no carrier density in the preprint copies, so that use could not be judged. [16] was read as an abstract only and [17] not at all.

## 7. Methods

Growth, structural characterization and dilution-refrigerator critical-field measurements are adequate for their purpose, and the cubic anvil cell suits the pressure range. The gaps are the missing demagnetizing correction, the derived-parameter arithmetic, a Hall mobility that does not follow from n and ρ, a pressure series without its own ambient point, no protecting symmetry for the surface states, and no uncertainties or specimen identification.

## 8. What would settle the open questions

1. Demagnetization-corrected Hc1 with sample dimensions, then κ and λ recomputed with labels tied to field direction (there is no Critical finding; this and item 2 resolve most of the derived-parameter problems).
2. Recalculate ξ, λ, the ambient Hc2 point and the enhancement factor with 1 Oe = 1e-4 T.
3. ρ(T, H) of crystal #S2 at zero pressure below 1.8 K and points at 0.5-2 GPa.
4. Specific heat for coupling strength.
5. Carrier-density table with sources; multiband Hall and magnetoresistance analysis.
6. Supplement with refinement tables; orbital projections and protecting symmetry for the surface states.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: single crystals grown | established |
| A-02: alternating Ta-S and Bi layers | established |
| B-01: superconductivity at 0.84 K | established |
| B-04: holes dominate | established |
| C-02: type-II superconductor | established |
| C-04: Hc2 (231 Oe out of plane) | established |
| C-08: κ = 7.67 and 4.50 | established in part |
| D-01: Tc rises then falls under pressure | established in part |
| D-02: Hc2 rises then slightly falls | established in part |
| E-04: nontrivial (100) surface states (DFT) | established |
| F-01: candidate topological superconductor | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Crystals grown | 2 | Supported |  | High |
| A-02 | Layered structure | 2 | Supported |  | Medium |
| A-03 | Space group and lattice parameters | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Composition | 1 | Supported |  | High |
| B-01 | Transition at 0.84 K | 2 | Supported |  | High |
| B-02 | Origin of the power law | 2 | Unsupported | Minor | Medium |
| B-03 | RRR comparison | 1 | Partially Supported | Minor | High |
| B-04 | Hole-dominated | 1 | Supported |  | High |
| B-05 | Single band | 2 | Unsupported | Minor | High |
| B-06 | Hall coefficient | 1 | Contradicted | Minor | High |
| B-07 | Carrier density and mobility | 1 | Contradicted | Minor | Medium |
| B-08 | Low carrier density and the role of Bi | 2 | Unsupported | Major | Medium |
| B-09 | Temperature dependence of n | 1 | Unsupported | Minor | Medium |
| C-01 | Bulk superconductivity | 1 | Supported |  | Medium |
| C-02 | Type-II character | 1 | Supported |  | Medium |
| C-03 | Lower critical fields | 2 | Partially Supported | Major | Medium |
| C-04 | Upper critical fields | 2 | Supported |  | High |
| C-05 | Value in the Conclusion | 1 | Contradicted | Minor | High |
| C-06 | Weak coupling | 2 | Unsupported | Major | High |
| C-07 | Anisotropy ratio | 1 | Supported |  | Medium |
| C-08 | G-L parameters | 2 | Partially Supported | Major | Medium |
| C-09 | Coherence lengths | 1 | Contradicted | Minor | High |
| C-10 | Penetration depths | 2 | Contradicted | Minor | High |
| C-11 | Lowest Tc in the family | 2 | Contradicted | Minor | High |
| D-01 | Tc under pressure | 2 | Partially Supported | Major | Medium |
| D-02 | Hc2 under pressure | 2 | Partially Supported | Major | High |
| D-03 | 4.5-fold enhancement | 2 | Contradicted | Major | High |
| D-04 | Fit parameters | 2 | Supported |  | Medium |
| D-05 | Possible phase transition | 2 | Unsupported | Minor | Medium |
| E-01 | Orbital character | 1 | Partially Supported | Minor | Medium |
| E-02 | Dirac points and SOC gap | 1 | Supported |  | Medium |
| E-03 | Symmetry indicators | 2 | Supported |  | Medium |
| E-04 | Surface states | 2 | Supported |  | Medium |
| E-05 | Weak coupling to bulk | 2 | Unsupported | Minor | Medium |
| E-06 | Two Dirac points | 2 | Partially Supported | Minor | Medium |
| F-01 | Candidate for topological superconductivity | 2 | Supported |  | Medium |
| F-02 | First single crystals | 2 | Supported |  | Low |
| F-03 | Comparison with 2H-TaS2 | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Prozorov and Kogan, Phys. Rev. Applied 10, 014030 (preprint) | full text | confirmed |
| C-002 | [23] Gao et al. (preprint) | full text | confirmed |
| C-003 | Khalaf et al., Phys. Rev. X 8, 031070 (preprint) | full text | confirmed |
| C-004 | Xie et al., arXiv:2601.11175 | full text | confirmed |
| C-005 | [24] Chen et al. (preprint) | full text | confirmed |
| C-006 | [15] Li et al. (preprint) | full text | confirmed |
| C-007 | [20] Ali et al. (preprint) | full text | confirmed |
| C-008 | [14] Li et al. (preprint) | full text | corrected |
| C-009 | [22] Zhang et al. (preprint) | full text | confirmed |
| C-010 | [34] Yang et al. (preprint) | full text | confirmed |
| C-011 | Navarro-Moratalla et al., arXiv:1604.05656 | full text | confirmed |
| C-012 | [16] Feig et al. | abstract | unverified |
| C-013 | [17] Eppinga and Wiegers | metadata | unverified |

## Appendix C: Limits of this review

- The published PRB version and its supplement were not read (publisher refuses automated access; an institutional-repository copy listed by OpenAlex is outside the network allowlist). Some findings may already be corrected there. The abstract that OpenAlex indexes for the published DOI carries the same values, but may derive from the preprint.
- Tables SI-SIV and Figs. S1-S2 were not available.
- References [14], [15], [20], [22], [23], [24], [34] were read as preprints; [16] as abstract; [17] not at all; [33] not checked.
- Textbook statements on scattering exponents (B-02) were not checked against a source.
- Values from Fig. 2(e) of [14] were read off a log-scale plot in the preprint.
- Plot readings carry the uncertainties given in the extraction; the demagnetizing factor is an order-of-magnitude estimate.
- No data files were available.
