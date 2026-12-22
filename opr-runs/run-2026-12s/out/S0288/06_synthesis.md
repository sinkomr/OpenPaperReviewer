# Review of "Signatures of multiorbital density waves in the electronic Raman response of bilayer nickelates"

| | |
|---|---|
| Paper | arXiv:2611.34471v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper computes the electronic Raman response of a mean-field, two-orbital bilayer model with stripe SDW order and imposed charge disproportionation. It claims that the B2g peak sits at (Mz2+Mx2)/2 and the B1g peak at √(Mz2²+Mx2²), that this explains the measured signatures including their pressure dependence, and that it allows the orbital order parameters to be separated. The calculated spectra do show a lower, sharper B2g and a higher, broader B1g feature, with a position ratio (0.62) close to experiment (0.57-0.61). But several descriptions in the text are opposite to the paper's own figures, most importantly for pressure: both channels harden and strengthen together. The two peak formulas are not derived and hold only roughly, and applying them to the model's own peaks does not recover its own orbital ratio, so the inferred Mx2/Mz2 ≈ 0.15 does not follow.

**In plain language.** The calculation gives two different light-scattering peaks for two polarizations, much as experiments see. The text then says some things about how these peaks change under pressure that the plots show the other way round. The simple formulas offered for reading magnetic strengths off the peaks are not reliable enough for that purpose.

## 2. What the paper establishes

- A mean-field model with imposed ΔCO gives a spin-amplitude modulation below TSDW that is absent without ΔCO (A-01, B-01).
- Particle-hole excitations of the ordered bands alone can give two distinct B2g and B1g energy scales with a ratio near the measured one (D-05), B2g below the upper B1g feature up to about 0.91 TSDW (C-06).
- SDW features weaken on warming (C-04), and ω/TSDW is about 2.5 (B2g) and 4 (B1g) (C-11).
- The B2g peak does not move when both order parameters grow, so Raman peaks need not be single gaps (D-10).
- The channel naming matches the experimental convention (A-04), and the vertices are built from derivatives of the multiorbital hopping matrix.
- Drawing the proposed energy scales on every spectrum lets a reader test them, and the A1g channel is correctly set apart as unscreened (C-14).

## 3. Main problems

### 3.1 Critical

#### I-1: The pressure behaviour is described contrary to the figures (D-01, D-02, C-02, C-03, C-12)

The text says pressure suppresses B2g and shifts it down, leaves the B1g upper peak stable but weaker, increases the separation of the two scales, and makes B2g soften relative to TSDW. Fig. 3(b,f) shows both peaks rising by 26-27% from 0 to 1.4 GPa and both gaining intensity; Fig. 3(d) shows a constant ratio of 0.62 and B2g/TSDW rising from 2.35 to 2.45. Fig. 3(d,h) confirm the legend order. The measurements the paper compares with find no resolvable B2g SDW peak under pressure and a B1g peak that hardens and broadens [C-003], so the claimed reproduction of a contrasting pressure dependence does not stand. Resolution: rewrite from the data, or show a calculation that does produce the contrast.

#### I-2: The proposed route to the orbital order parameters does not work on the model itself (D-06, D-07)

From the plotted lines, the model has Mx2/Mz2 ≈ 0.61 in every sweep. Inverting its own peak positions with the paper's two formulas gives 0.29 at ΔCO/U = 6% and in the pressure sweep (0.083 and 0.134), but about 0.65 at ΔCO = 0, with the same input ratio. The 0.15 quoted from experiment uses the 40.4 meV B1g value (37.5 meV gives 0.27) [C-001]; the model comes close to the measured peak ratio with 0.61, not 0.15. With JH = U/4, Eq. (4) also cannot give a ratio below 0.25 unless the two orbital moments are opposed. An earlier calculation with the same method found about 0.95 at other interaction values [C-005]. Sec. III calls the route "possible" and model-dependent; the Abstract and Conclusions do not. Resolution: fit computed spectra to data while varying the order parameters independently.

### 3.2 Major

#### I-3: The two energy formulas are empirical and only approximate (B-07, C-07, C-08)

Neither is derived. Orbital-diagonal M couples two states through a weighted sum, not a quadrature sum, and the gap labelled with the quadrature form in Fig. 2(b) is no larger than the Mx2 gap. In the ΔCO sweep the B2g scale moves 22% while the peak stays put; both relations fail near TSDW. Resolution: derivation or a test with independently varied Mz2, Mx2.

#### I-4: Ordering and intensity of the two channels need qualification (C-06, C-09)

At 95% of TSDW the single B1g peak lies below the B2g peak. The printed polarization combinations weight B1g by a factor of 4 in intensity relative to unit polarization vectors, more than the plotted B1g/B2g ratio of 2.3; whether the code does this cannot be told from the paper.

#### I-5: Vertex corrections are stated but not computed (A-03)

The appendix derives a single bubble and calls it the full bubble-and-ladder response. Peak positions have not been tested against final-state interactions.

#### I-6: The effect of charge order is overstated (D-09)

From ΔCO/U = 0 to 6% the B2g peak rises about 9% and the B1g weight a few per cent, while the B1g peak moves up and loses about 5% in height (Fig. 3(a,e)). The redistribution is real; a "substantial" enhancement, "particularly pronounced" in B1g, is not. Resolution: give integrated weights.

#### I-7: Comparison with experiment is narrower than stated (C-13, D-03, D-04, D-11)

Ref. [29] is a phonon study and gives no B1g ratio [C-004]; measured 2Δ/kTSDW is 5.5-5.9 (B1g) and 3.4 (B2g) in Ref. [26] [C-001] and about 7.5 (B1g) in Ref. [28] [C-003], against about 4 and 2.4 computed. The measured temperature dependence is much weaker than mean field [C-001]. The unified interpretation and the sensitivity claim hold in narrower form: a two-channel difference in a mean-field bubble calculation.

## 4. Minor and cosmetic points

- A-02: Appendix D keeps orbital-diagonal vertex elements only.
- B-02: the pressure dependence of the modulation at fixed T/TSDW is small and not monotonic.
- B-03: charge disproportionation falls on cooling; only a kink at TSDW suggests the stated enhancement.
- B-04: local-probe data are not shown to favour preceding charge order; the model input rests on X-ray reports.
- B-05: ARPES agreement is not overlaid; the source describes oxygen-centred orbitals [C-008].
- B-06: gap sizes and the gap-to-M convention are not given.
- C-01: ΔCO shifts weight upward but enhances intensity only modestly.
- C-05: no spectrum above TSDW is plotted; the Appendix B pointer for the B2g vertex is wrong.
- C-10: line-shape attribution lacks a band-resolved decomposition.
- C-15: A1g rises with pressure, contrary to the text.
- D-08: the cited probes do not all support dz2 predominance.
- "Ref. [our paper]" placeholder (App. D); "Fig. 1(h)" should be 3(h); "D. J. ino" in Ref. [50]; broadening "0+/tz ≈ .006 meV" mixes units; "openly available code" has no link.

## 6. References

[26] and [28] report what the paper says of the experiments; the 0.15 ratio is the paper's own inference. [27] supports the two-magnon statement but only partly the dz2 one. [29] does not support the B1g comparison, and neither does [28] (about 7.5). [38] supports the method and gives a different orbital ratio. Medium-priority items were checked mostly at abstract level.

## 7. Methods

The mean-field formulation is written out in full and the vertex is built from the multiorbital matrix. Missing: parameter values, order-parameter values, k mesh, convergence, code location. The response is a bare mean-field bubble.

## 8. What would settle the open questions

1. Correct the pressure passages against Fig. 3 (with item 2, resolves the Critical findings).
2. Vary Mz2 and Mx2 independently and test both peak formulas and the inversion.
3. Print the two coded vertex matrices and re-evaluate intensities.
4. Add RPA vertex corrections.
5. Give parameter values, k mesh, broadening and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-06: B2g peak always below B1g peak | established in part |
| C-07: B2g peak at (Mz+Mx)/2 | established in part |
| C-08: B1g dominant peak at the quadrature scale | established in part |
| C-09: B1g response is stronger | established in part |
| D-01: Contrasting pressure dependence reproduced | contradicted |
| D-02: B2g softens relative to TSDW | contradicted |
| D-03: Temperature evolution reproduces experiment | established in part |
| D-04: Unified interpretation of the observed signatures | established in part |
| D-06: Means of disentangling orbital order parameters | not established |
| D-09: ΔCO substantially enhances the response | established in part |
| D-10: Peak positions are not single gaps | established |
| D-11: Raman is a sensitive probe of multiorbital order | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Am2m modelled as Amam hoppings plus staggered potential | 1 | Supported |  | High |
| A-02 | Full multiorbital Raman vertex | 1 | Partially Supported | Minor | Medium |
| A-03 | Response includes all bubble and ladder diagrams | 2 | Contradicted | Major | High |
| A-04 | Channel labels follow the experimental convention | 1 | Supported |  | Medium |
| A-05 | Pressure through crystal-field splitting | 1 | Supported |  | Low |
| B-01 | Stripe order produces a spin modulation | 2 | Supported |  | High |
| B-02 | Pressure weakens the modulation | 2 | Partially Supported | Minor | Medium |
| B-03 | Charge disproportionation enhanced below TSDW | 2 | Partially Supported | Minor | Medium |
| B-04 | Local probes favour charge order preceding SDW | 3 | Unsupported | Minor | Medium |
| B-05 | Electronic structure consistent with ARPES | 2 | Partially Supported | Minor | Medium |
| B-06 | Single-orbital gaps on the Y-Γ-X-M path | 2 | Partially Supported | Minor | Medium |
| B-07 | Hybridized gap scale is the quadrature sum | 2 | Unsupported | Major | Medium |
| C-01 | ΔCO enhances the spectra, especially B1g | 2 | Partially Supported | Minor | Medium |
| C-02 | Pressure suppresses B2g | 2 | Contradicted | Major | High |
| C-03 | B1g high feature stable and weakening with pressure | 2 | Contradicted | Major | High |
| C-04 | Peaks weaken toward TSDW | 1 | Supported |  | High |
| C-05 | Residual continuum above the transition | 1 | Partially Supported | Minor | Medium |
| C-06 | B2g peak always below B1g peak | 2 | Partially Supported | Major | High |
| C-07 | B2g peak at (Mz+Mx)/2 | 2 | Partially Supported | Major | High |
| C-08 | B1g dominant peak at the quadrature scale | 2 | Partially Supported | Major | High |
| C-09 | B1g response is stronger | 2 | Partially Supported | Major | Medium |
| C-10 | Line shapes follow from dispersions | 2 | Partially Supported | Minor | Low |
| C-11 | Normalized peak values | 2 | Supported |  | High |
| C-12 | Ratio falls and separation grows with pressure | 2 | Contradicted | Major | High |
| C-13 | B1g ratio consistent with experiment [29] | 2 | Contradicted | Major | High |
| C-14 | A1g resembles B2g | 1 | Supported |  | Medium |
| C-15 | Pressure suppresses A1g | 1 | Contradicted | Minor | High |
| D-01 | Contrasting pressure dependence reproduced | 3 | Contradicted | Critical | High |
| D-02 | B2g softens relative to TSDW | 2 | Contradicted | Critical | High |
| D-03 | Temperature evolution reproduces experiment | 2 | Partially Supported | Major | Medium |
| D-04 | Unified interpretation of the observed signatures | 3 | Partially Supported | Major | Medium |
| D-05 | Separation of energy scales can arise electronically | 2 | Supported |  | Medium |
| D-06 | Means of disentangling orbital order parameters | 3 | Unsupported | Critical | High |
| D-07 | Inferred Mx2/Mz2 of 0.15 | 3 | Contradicted | Major | Medium |
| D-08 | dz2 predominance compatible with other probes | 2 | Partially Supported | Minor | Medium |
| D-09 | ΔCO substantially enhances the response | 2 | Partially Supported | Major | High |
| D-10 | Peak positions are not single gaps | 2 | Supported |  | Medium |
| D-11 | Raman is a sensitive probe of multiorbital order | 2 | Partially Supported | Major | Medium |
| D-12 | State of the experimental interpretation | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | G. He et al. (doi:10.1038/s41467-026-72810-0) | full_text | confirmed |
| C-002 | D.-H. Gim et al. (arXiv:2602.05365) | full_text | confirmed |
| C-003 | X. Zhou et al. (arXiv:2608.17505) | full_text | confirmed |
| C-004 | H. Zhang et al. (arXiv:2511.15265) | full_text | confirmed |
| C-005 | L. B. Braz et al. (arXiv:2606.29527) | full_text | confirmed |
| C-006 | R. Khasanov et al. (doi:10.1038/s41567-024-02754-z) | abstract | confirmed |
| C-007 | R. Khasanov et al. (doi:10.1103/84hf-dl4p) | abstract | confirmed |
| C-008 | C. C. Au-Yeung et al. (doi:10.1038/s41567-026-03286-4) | abstract | confirmed |
| C-009 | T. P. Devereaux and R. Hackl (doi:10.1103/RevModPhys.79.175) | full_text | confirmed |
| C-011 | T. Xie et al. (doi:10.1016/j.scib.2024.07.030) | abstract | confirmed |
| C-012 | N. K. Gupta et al. (doi:10.1038/s41467-025-61653-w) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were measured from the embedded images; no numerical data or code were available, and nothing was recalculated from the model.
- The reading that M couples states linearly and the factor in the vertex rest on the printed equations, not the code.
- References [46], [47] and most background references were checked for existence only; [35] was not read closely enough to judge.
- Sources at abstract level: C-006, C-007, C-008, C-011, C-012.
- No search was made for later or competing theory beyond the sources listed.
