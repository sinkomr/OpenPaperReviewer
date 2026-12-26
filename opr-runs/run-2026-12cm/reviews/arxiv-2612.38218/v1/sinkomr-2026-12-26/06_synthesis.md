# Review of "A field-induced candidate excitonic phase hosting interlayer quantum oscillations in ZrTe5"

| | |
|---|---|
| Paper | arXiv:2612.38218v1 (Wang et al.) |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that ZrTe5 under a magnetic field becomes insulating along the stacking (b) axis, conducts nonlinearly, and shows large non-monotonic interlayer magnetoresistance unlike the in-plane data. It reads this as a candidate excitonic insulator whose periodically modulated gap produces quantum oscillations. The transport observations largely stand. The excitonic identification and the gap-modulation origin do not: nothing shown separates them from ordinary mechanisms, in particular magnetic freeze-out [C-002]; the paper's own energy estimate disagrees with its gap by factors of 4 to 50; its two sets of gaps trend oppositely at high field; and the interlayer extrema are not shown to be quantum oscillations (periodic in neither 1/B nor B, and moving with temperature).

**In plain language.** A crystal was cooled and put in strong magnetic fields, and its resistance across the layers behaved in unusual ways. Those measurements look real. The explanation offered, a special state made of bound electrons and holes, is not yet backed by evidence that rules out simpler causes.

## 2. What the paper establishes

- Interlayer resistance turns up below about 15 to 20 K under field and saturates (B-01), while the in-plane sample shows no such upturn (B-02; different samples).
- Interlayer differential resistance depends strongly on temperature, bias and field, with a smooth, field-dependent onset (B-04, B-07).
- Interlayer magnetoresistance has large non-monotonic structure below about 20 K (D-01) that several maxima and minima make hard to describe as one transition (D-09); in-plane features barely move with temperature (D-02).
- The structure, anisotropy, parabolic dispersion along b and exciton-radius arithmetic agree with the literature or recompute (A-01, A-02, C-02, C-05).

Methods done well: interlayer contacts on both faces of side-cut crystals, raw curves shown beside processed ones, and data in both pulsed and steady fields. A rough test by this review on the plotted data did not favour simple uniform Joule heating as the source of the nonlinearity (claim B-05).

## 3. Main problems

### 3.1 Critical

#### I-1: The excitonic state is not distinguished from ordinary mechanisms (C-04, B-03, F-01, F-02)

The evidence is a smooth resistive upturn, a smooth nonlinearity and an activation gap. No sharp transition, collective response, thermodynamic or spectroscopic signature is shown. Field-induced insulating behaviour in low-density ZrTe5 has been attributed to magnetic freeze-out [C-002]; in HfTe5 the high-field nonlinearity has been read as freeze-out, though the lower-field one was read as a density wave [C-004]; thermodynamic and spectroscopic measurements on other ZrTe5 crystals found no Fermi-surface instability [C-008]. The paper does not discuss freeze-out or that contrary work. This does not show the excitonic reading is wrong; it shows it has not been demonstrated. Carrier density against field and temperature on the interlayer sample, and a probe specific to excitonic order, would decide it.

#### I-2: The gap-modulation origin of the oscillations does not follow (E-07, E-05, E-06)

In Fig. 4b the resistivity gap falls from 2.38 to 1.30 meV between 14.5 and 34.5 T while the oscillation-derived gap rises from 1.46 to 1.94 meV (E-05). The resistivity gap has no extremum at B2 (E-06). Theories of gap modulation give oscillations periodic in 1/B [C-001; C-005], which these extrema are not, and no model is computed for this case (E-07). A calculation that reproduces positions and temperature dependence would resolve it.

![Gaps from resistivity and from oscillation amplitudes against field](figures/fig4b_gaps.png)

*What to look at. The blue resistivity gap peaks near 15 T and falls; the red oscillation gaps keep rising. From Fig. 4b of Wang et al., arXiv:2612.38218v1; CC BY-NC-ND 4.0; cropped.*

#### I-3: The interlayer features are not shown to be a new kind of quantum oscillation (D-07, D-06, D-04)

The extrema read from Fig. 3 (about 0.7, 4.8, 14 and 34 T) are periodic in neither 1/B nor B, and the markers in Fig. 3e move with temperature (B2 from about 3 to 12 T, B3 from about 10 to 28 T between 2 and 24 K, though they are nearly fixed from 3.4 to 10 K). The same panel shows them present at 24 K (flat by 28 K) and evolving continuously, against "sudden" appearance below 20 K (D-04); the steady-field data of another sample do change character near 20 K, so the two samples disagree there. The in-plane comparison uses other samples. Non-1/B oscillations in ZrTe5 have single-particle models [C-006; C-007], so a Landau origin is possible but has to be shown. A level assignment valid across temperatures and samples would do that.

![Fig. 3e markers against temperature](figures/fig3e_markers.png)

*What to look at. The B2, B3 and B4 markers are nearly fixed from 3.4 to 10 K and shift to higher field from 14 K upward (and lie lower at 2 K). From Fig. 3e of Wang et al., arXiv:2612.38218v1; CC BY-NC-ND 4.0; cropped.*

### 3.2 Major

#### I-4: The energy-scale estimate linking the threshold field to the gap does not hold (C-06)

The value e E a_B is 0.19 to 0.63 meV at 9 T against a gap of 2.67 meV, and 0.007 to 0.025 meV at 1 T against 0.33 meV. It is built from the measured threshold, so it is not an independent binding energy. The paper calls the estimate rough because the exciton is anisotropic in field; the shortfall remains a factor of 4 or more. The hydrogenic binding implied by the paper's inputs (reduced mass 0.006 to 0.02, dielectric constant 400) is about 0.5 to 1.7 µeV at zero field; the reviewer's variational estimate in field is 0.015 to 0.07 meV. These are one-body estimates and do not bound a collective gap. An independent binding-energy calculation in field, compared with the gap at each field, would settle it.

#### I-5: The low-temperature activated behaviour rests on one pulsed data set (E-02)

The fall of amplitude below about 5 to 9 K is visible (Fig. 4a) and departs from Lifshitz-Kosevich. It is shown for one sample, in pulsed fields at 0.2 mA; the steady-field data shown cover 7 to 20 K only. Spin-split interference [C-006] is not excluded, so "thermally activated" is one description among several. Excitation heating could shift the fitted gaps but would not by itself produce the downturn. A second sample at two excitation levels would settle it.

## 4. Minor and cosmetic points

- A-03: ref 4 concerns HfTe5 (density wave at lower fields, possible freeze-out at high fields); contrary ZrTe5 work is not mentioned.
- A-04: saturation alone does not identify side surface states.
- A-05, A-06, A-07, B-05, B-06: evidence or details not available (SI, dimensions, Source Data).
- B-08: gap and onset field both rise with field, but their ratio changes by about three between 1 and 9 T, so "coincident" reflects the two axis scales.
- D-05: the second pulsed-field sample (Fig. S7) is not available; Fig. 3d shows similar features in another crystal in steady fields.
- B-09: the nonlinear "critical temperature" is the highest temperature plotted and is not sharp.
- C-01, C-03: reentrance and the Zeeman crossing are sketched, not computed; the gap appears below a crossing field of about 4 T estimated from published parameters.
- C-07: ref 6 reports insulating, not metallic, interlayer resistivity below 10 K [C-003].
- D-03: the 20 K positions read from Figs. 3c and 3d do not line up well; markers are diamonds, not squares.
- D-08: an upturn at the end of the field range is not yet a peak.
- E-01, E-03, E-04: masses and windows unreported; the formula is used beyond its asymptotic range, the legend prints +bT, a factor of two in the exponent is unstated, and the curves miss the 28 K points by factors of 4 to 5.
- E-08: nothing shown excludes multiple transitions.
- F-03: a finite resistance of at most about 130 Ω (about 20 Ω at 9 T) is a narrow sense of "insulator".
- Cosmetic: duplicate panel letter "c" in Fig. 4 and a wrong panel citation; -3 mA in the Fig. 2f caption against 3 mA on the axis.

## 6. References

Supports: refs 15, 17. Supports in part: refs 4, 7, 31, 32. Supports for the point cited: refs 21 (parameter; its main conclusion, freeze-out, is not discussed) and 37 (its predicted temperature trend does not match). Contradicts: ref 6, on "metallic". Could not access: ref 20. Refs 27 and 28 have no identifier and were not checked. Ref 17 has a published correction and ref 26 has one; no verdict depends on them. Not cited and relevant: Galeski et al. [C-008].

## 7. Methods

Raw data are shown with processed data, and pulsed and steady fields are both used. Gaps: no sample dimensions or current-distribution estimate; comparisons across different samples; gap convention, fit windows and error origin unstated; background procedure and controls deferred to an SI that was not available; no periodicity analysis; an asymptotic formula applied outside its conditions.

## 8. What would settle the open questions

The smallest set addressing the Critical findings is items 1 to 3.

1. Hall and carrier density against field and temperature on the interlayer sample, to test freeze-out.
2. A probe specific to excitonic or density-wave order (thermodynamic, spectroscopic, or a sharp threshold with collective noise).
3. A Landau-level or gap-modulation calculation reproducing extremum positions and their temperature dependence on two samples.
4. In-plane and interlayer resistance on one crystal, with dimensions.
5. Pulsed current-voltage curves and amplitude against temperature at two excitations.
6. Release of the SI and Source Data, with fit windows and parameters.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: interlayer insulating upturn | established |
| C-04: excitonic instability opens a gap | not established |
| D-06: distinct interlayer quantum oscillations | established in part |
| D-07: a new type of oscillation in an excitonic phase | not established |
| E-02: non-Lifshitz-Kosevich, activated amplitude | established in part |
| E-07: oscillations from gap modulation | not established |
| F-01: candidate excitonic phase hosting oscillations | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Low-density narrow-gap ZrTe5 | 1 | Supported | — | Medium |
| A-02 | Anisotropic layered structure | 1 | Supported | — | High |
| A-03 | Prior evidence of out-of-plane modulation | 1 | Partially Supported | Minor | Medium |
| A-04 | Saturation shows side surface states | 2 | Unsupported | Minor | Medium |
| A-05 | Two bulk gaps | 2 | Cannot Evaluate | Minor | High |
| A-06 | Interlayer electrode geometry | 2 | Cannot Evaluate | Minor | Medium |
| A-07 | Source data provided | 1 | Cannot Evaluate | Minor | High |
| B-01 | Interlayer insulating upturn under field | 2 | Supported | — | High |
| B-02 | No upturn in plane | 2 | Supported | — | Medium |
| B-03 | Sudden upturn indicates instability | 3 | Unsupported | Major | High |
| B-04 | dV/dI depends on T, bias, field | 1 | Supported | — | High |
| B-05 | Heating cross-checks | 2 | Cannot Evaluate | Minor | Medium |
| B-06 | No in-plane nonlinearity | 2 | Cannot Evaluate | Minor | High |
| B-07 | V-shaped onset | 1 | Supported | — | High |
| B-08 | Gap and onset field coincide | 2 | Partially Supported | Minor | High |
| B-09 | Nonlinear onset temperature matches | 2 | Partially Supported | Minor | High |
| C-01 | Landau band reentrance | 2 | Unsupported | Minor | High |
| C-02 | Parabolic kz dispersion | 1 | Supported | — | Medium |
| C-03 | Zeeman band crossing | 2 | Partially Supported | Minor | Medium |
| C-04 | Excitonic instability opens gap | 3 | Unsupported | Critical | High |
| C-05 | Bohr radius 1-3 µm | 1 | Supported | — | High |
| C-06 | Threshold energy matches gap | 3 | Contradicted | Major | High |
| C-07 | HfTe5 interlayer metallic | 1 | Contradicted | Minor | High |
| D-01 | Giant interlayer oscillatory MR | 2 | Supported | — | Medium |
| D-02 | In-plane data barely change with T | 1 | Supported | — | Medium |
| D-03 | 20 K features match in plane | 2 | Unsupported | Minor | Medium |
| D-04 | Features appear suddenly below 20 K | 3 | Contradicted | Major | Medium |
| D-05 | Reproduced in another sample | 2 | Cannot Evaluate | Minor | High |
| D-06 | Interlayer oscillations distinct | 3 | Partially Supported | Major | Medium |
| D-07 | Contrast confirms new oscillations | 3 | Unsupported | Critical | High |
| D-08 | Spike implies further peak | 2 | Unsupported | Minor | Medium |
| D-09 | Not a single transition | 1 | Supported | — | Medium |
| E-01 | Lifshitz-Kosevich at high T | 2 | Partially Supported | Minor | Medium |
| E-02 | Activated amplitude at low T | 3 | Partially Supported | Major | Medium |
| E-03 | Modified formula | 2 | Partially Supported | Minor | High |
| E-04 | Fit over entire range | 2 | Contradicted | Minor | High |
| E-05 | Two sets of gaps agree | 3 | Unsupported | Major | High |
| E-06 | Gap modulation matches B2-B4 | 3 | Contradicted | Major | High |
| E-07 | Oscillations from gap modulation | 3 | Unsupported | Critical | High |
| E-08 | No multiple transitions | 2 | Unsupported | Minor | High |
| F-01 | Candidate excitonic phase with oscillations | 3 | Unsupported | Critical | High |
| F-02 | Further evidence of instability | 3 | Unsupported | Major | High |
| F-03 | New platform | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang, Song, Wang, PRL 116, 046404 (2016), arXiv:1510.04065v2 | full text | confirmed |
| C-002 | Gourgout et al., npj Quantum Mater. 7, 71 (2022), arXiv:2205.01622v2 | full text | confirmed |
| C-003 | Liu et al., PRL 135, 046601 (2025), arXiv:2501.12572v1 | full text (main text) | confirmed |
| C-004 | Zhang C. et al., Natl. Sci. Rev. 9, nwab208 (2022), arXiv:2311.11517v1 | full text | corrected (description) |
| C-005 | Lee, PRB 103, L041101 (2021), arXiv:2010.09653v1 | full text | confirmed |
| C-006 | Kaufmann Ribeiro et al., Nat. Commun. (2026), arXiv:2511.16806v1 | full text (read in part) | confirmed |
| C-007 | Xing et al., Nat. Commun. 15, 4407 (2024), arXiv:2311.13346v2 | full text (main text) | confirmed |
| C-008 | Galeski et al., Nat. Commun. 12, 3197 (2021), arXiv:2005.12996v3 | full text (read in part) | confirmed |
| C-009 | Knolle and Cooper, PRL 115, 146401 (2015), arXiv:1507.00885v1 | full text (read in part) | confirmed |
| C-010 | Martino et al., PRL 122, 217402 (2019), arXiv:1905.00280v2 | full text (read in part) | confirmed |
| C-011 | Tang et al., Nature 569, 537 (2019), arXiv:1807.02678v2 | full text (read in part) | confirmed |
| C-014 | Yafet, Keyes, Adams, J. Phys. Chem. Solids 1, 137 (1956) | none | unverified |

## Appendix C: Limits of this review

The supplementary information, Figs. S1 to S10 and the Source Data file were not available. All numbers attributed to figures were read or digitised from the plots by this review and carry reading uncertainty of roughly 10 % or more; the heating test and variational exciton estimate are rough calculations by the reviewer. Sources were read as arXiv preprints, not published versions; several were read only in part. Citation verification is partial because ref 20 [C-014] could not be opened. Ref 20 was not opened; refs 27 and 28 were not checked. No human has checked this review.
