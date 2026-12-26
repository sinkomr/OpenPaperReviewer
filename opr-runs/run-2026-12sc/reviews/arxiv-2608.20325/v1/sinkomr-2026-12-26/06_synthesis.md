# Review of "Strange Metal Hall Effect in Underdoped BaFe2(As1−xPx)2"

| | |
|---|---|
| Paper | arXiv:2608.20325v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports field-dependent Hall data on underdoped BaFe2(As1−xPx)2 (x = 0, 0.10, 0.16, 0.23) and combines them with earlier overdoped data to argue that a doping-independent "strange metal" Hall term fills a fan above the quantum critical point, ends abruptly at x = 0.16 at the edge of the superconducting dome, and differs from the large field dependence caused by antiferromagnetic reconstruction. The large, composition-dependent field dependence in the antiferromagnetic state is well shown. The new underdoped universality is much weaker than stated: below x = 0.31 only x = 0.23 follows the common curve, and the x = 0.16 data that the caption says follow it lie at about 40 % of it (Fig. 3c). This is the main reason the onset and dome-edge claims do not stand as written.

**In plain language.** The authors measured how a metal's Hall response changes in strong magnetic fields for several chemical compositions. They show clearly that the magnetic phase has a large effect that depends on composition. They also argue that a smaller, universal effect switches on sharply at one composition, but their own plot shows that composition behaving differently from the universal curve.

## 2. What the paper establishes

- In the antiferromagnetic state R_H rises below TN and falls steeply with field, with an amplitude that decreases with P content (B-01, B-02, B-06), including above Hc2 in a superconducting composition (B-07). This amplitude is 20–30 times the normal-state one at x = 0 and 0.16, and less at x = 0.23 (B-08).
- Microfabricated bars and pulsed fields to 60 T, with field antisymmetrization, give smooth curves that the exponential form follows closely (A-02, B-05).
- The compared high-temperature curves marked as universal do coincide (C-02), and x = 0.10 behaves differently, rising with field (C-05). In Fig. 3(e), at fixed temperature inside the fan, the amplitude varies little with x (C-08).
- The fan geometry is consistent with a link to critical fluctuations, as a statement of consistency (E-02). Field suppression of R_H is known elsewhere (E-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The underdoped universality and its abrupt edge are not shown (C-01, C-03, C-04, E-01, E-03)

Fig. 3(c) colours x = 0.16 grey, and it lies clearly apart from the red curves: about −0.08 against −0.20×10⁻¹⁰ Ω m/T at 13 T (±0.02). The caption and text say it follows the quantum critical fall-off and that the term switches on there, independent of x. x = 0.16 does not appear at 140 K. Of the newly measured compositions only x = 0.23 is ever on the common curve, so the underdoped part of the fan rests on one composition. What the data support is a field-induced decrease of R_H that appears somewhere between x = 0.10 and 0.23, and grows across that range. That is compatible with the underdoped edge of superconductivity but does not locate either edge better than the composition spacing. The overdoped fan itself was reported in ref. [19] [C-001].

![Fig. 3(c): grey circles (x = 0.16) lie above the red common curve](figures/fig3c_125K.png)

*What to look at: circles against red symbols. From Fig. 3(c) of Ghiotto et al., arXiv:2608.20325v1; cropped and enlarged.*

Resolution: several crystals between x = 0.10 and 0.23 (and between 0.20 and 0.31), with uncertainties on ΔR_H(H) and a stated criterion for collapse.

#### I-2: A scale-invariant mechanism is not demonstrated (E-04)

There is no scaling collapse of the Hall term and no measurement of disorder. In clean samples the Hall effect near an antiferromagnetic critical point is predicted to be very sensitive to small amounts of disorder, though not once disorder dominates [C-008], so insensitivity has to be shown, for example with crystals of one composition and different residual resistivity.

#### I-3: The turning-point explanation of the AFM fall-off is one possibility (E-08)

It rests on a shape match at x = 0, 10 K after an unstated amplitude rescaling. Ishida et al. describe nonlinear Hall resistivity in BaFe2As2 with three carrier types [C-005], an alternative the paper does not test. A simultaneous, unscaled fit of ρxx and ρxy by both pictures would discriminate.

## 4. Minor and cosmetic points

- B-03: the paper plots positive R_H and infers "majority holes" above TN. Kasahara et al. report negative R_H [C-002], and Hayes et al., whose overdoped data are reused here, state that the sign is everywhere electron-like and the system compensated [C-001]. No sign convention is given. The field comparisons do not depend on the statement, but it should be corrected or supported with signed ρxy, and the hotspot parameter μh/μe = 1.2 (D-05) checked.
- C-08: inside the fan the amplitude in Fig. 3(e) is nearly independent of x at fixed temperature, but it is not weakly temperature dependent (about 1.05 to 0.15×10⁻⁹ Ω m/T from 25 to 150 K at x = 0.31, read from the colours), and it fades gradually rather than being cut off at lines (1) and (2).
- B-04: for x = 0.23 the R_AFM points of Fig. 2(b) (0.41, 0.37, 0.33, 0.23 ×10⁻⁸ at 10–40 K) are about half what the fit curves in Fig. 2(a) give (≈0.8, 0.80, 0.62, 0.48). The trend with x survives; the values need correcting.

![Fig. 2: compare the green curves in (a) with the green points in (b)](figures/fig2.png)

*From Fig. 2 of Ghiotto et al., arXiv:2608.20325v1; cropped.*

- C-09: the AFM boundary in Fig. 3(e) reads about 124, 96, 74, 43 K against quoted TN of 133, 100, 85, 52 K; the map extends to x = 0.9; no data points or interpolation method.
- C-06, C-07: ref. [20] does not state an onset of T-linear resistivity at x = 0.16; no overlay supports "remarkably consistent".
- D-01, D-02, D-04, D-08, E-05: cited works do not say what they are cited for (details in section 6).
- D-03, D-05: models rescaled or given one parameter set.
- D-06, D-07 (Cannot Evaluate): rest on the unavailable S.I.
- No uncertainties, sample counts, composition determination or data statement.

## 5. Concerns raised at intake

None; standard review.

## 6. References

- Support their use: [22] (abstract), [32], [34].
- Support in part: [19] (overdoped fan, not "many classes"), [20] (region near x ≈ 0.3, no onset at 0.16), [21] and [24] (magnetoresistance, not Hall).
- Do not support: [25] (no turning points or curvature), [26] (no Fermi arcs), [31] (no mobility ratio).
- Could not access beyond the abstract: [18], [33]. The FeSe1−xSx example that [33] is cited for (E-06) is therefore unverified.
- All records with identifiers match; [17] lists one of its two authors.

## 7. Methods

Sound: FIB-defined geometry, pulsed fields, antisymmetrization, comparison with non-superconducting overdoped crystals, and an explicit statement that the hotspot model cannot explain the x-independence. Gaps: no sample table or composition uncertainty; no sign convention; fit parameters H0 and R_H0 absent; no uncertainties or repeat crystals on a signal of order 10⁻¹⁰ Ω m/T; phase-diagram construction undescribed; S.I. and data not supplied.

## 8. What would settle the open questions

1. ΔR_H(H) with uncertainties for more compositions between x = 0.10 and 0.31, at least two crystals each (I-1).
2. Numerical x = 0.16 data at 125 and 140 K (I-1).
3. Signed ρxy and ρxx for all crystals (B-03, I-3).
4. Amplitude values as points with error bars, replacing or accompanying Fig. 3(e) (C-08, C-09).
5. Disorder variation at fixed x and a scaling analysis (I-2).
6. The S.I., fit parameter table and data deposit.

There are no Critical findings. Items 1–2 address the most consequential one.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: AFM fall-off depends strongly on composition | established |
| C-01: doping-independent contribution in a fan | established in part |
| C-04: abrupt, x-independent onset at x = 0.16 | established in part |
| E-01: universal properties distinct from reconstruction | established in part |
| E-02: consistent with critical fluctuations | established |
| E-03: cut-off coincides with the dome edge | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | crystal growth | 1 | Supported | none | Medium |
| A-02 | antisymmetrization | 1 | Supported | none | Medium |
| B-01 | AFM enhancement | 1 | Supported | none | High |
| B-02 | field fall-off in AFM state | 2 | Supported | none | Medium |
| B-03 | majority holes | 2 | Contradicted | Minor | Medium |
| B-04 | R_AFM values | 1 | Contradicted | Minor | High |
| B-05 | fit quality | 1 | Supported | none | Medium |
| B-06 | composition dependence of the AFM fall-off | 2 | Supported | none | Medium |
| B-07 | enhancement in superconducting compositions | 1 | Supported | none | High |
| B-08 | size relative to the SMHE | 1 | Supported | none | High |
| C-01 | doping-independent term in a fan | 3 | Partially Supported | Major | Medium |
| C-02 | collapse of red compositions | 2 | Supported | none | Medium |
| C-03 | x = 0.16 at 125 K | 3 | Contradicted | Major | High |
| C-04 | abrupt onset at x = 0.16 | 3 | Partially Supported | Major | High |
| C-05 | x = 0.10 rises then saturates | 1 | Supported | none | High |
| C-06 | agreement with the T-linear fan | 2 | Partially Supported | Minor | Medium |
| C-07 | onset of T-linear resistivity at 0.16 | 2 | Unsupported | Minor | Medium |
| C-08 | weak T and x dependence, cut-off | 2 | Partially Supported | Minor | Medium |
| C-09 | phase diagram | 1 | Partially Supported | Minor | Medium |
| D-01 | models capture magnetotransport | 1 | Partially Supported | Minor | High |
| D-02 | disorder and turning points | 2 | Unsupported | Minor | High |
| D-03 | turning-point fit | 2 | Partially Supported | Minor | Medium |
| D-04 | origin of the hotspot model | 1 | Unsupported | Minor | High |
| D-05 | hotspot fit | 2 | Partially Supported | Minor | Medium |
| D-06 | fine-tuning requirement | 2 | Cannot Evaluate | Minor | Low |
| D-07 | sensitivity to mobility ratio | 1 | Cannot Evaluate | Minor | Low |
| D-08 | electron mobility from [31] | 2 | Unsupported | Minor | High |
| E-01 | universal properties distinct from reconstruction | 3 | Partially Supported | Major | Medium |
| E-02 | consistent with critical fluctuations | 2 | Supported | none | Medium |
| E-03 | cut-off at the dome edge | 3 | Partially Supported | Major | Medium |
| E-04 | scale-invariant mechanism | 3 | Unsupported | Major | Medium |
| E-05 | similar effects in many strange metals | 2 | Unsupported | Minor | Medium |
| E-06 | field suppression elsewhere | 1 | Supported | none | Medium |
| E-07 | compensation as an advantage | 1 | Supported | none | High |
| E-08 | mechanism of the AFM fall-off | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hayes et al., Nat. Phys. 17, 58 (ref. [19]) | full_text | corrected |
| C-002 | Kasahara et al., PRB 81, 184519 (ref. [20]) | full_text | confirmed |
| C-003 | Maksimovic et al., PRX 10, 041062 (ref. [21]) | full_text | confirmed |
| C-004 | Koshelev, PRB 88, 060412 (ref. [24]) | full_text | confirmed |
| C-005 | Ishida et al., PRB 84, 184514 (ref. [25]) | full_text | confirmed |
| C-006 | Shishido et al., PRL 104, 057008 (ref. [31]) | full_text | confirmed |
| C-007 | Abanov and Chubukov, PRL 84, 5608 (ref. [26]) | full_text | confirmed |
| C-008 | Rosch, PRB 62, 4945 (ref. [30]) | full_text | confirmed |
| C-009 | Shekhter et al., arXiv:2207.10244 (ref. [32]) | full_text | confirmed |
| C-010 | Čulo et al., PRResearch 3, 023069 (ref. [33]) | abstract | unverified |
| C-011 | Putzke et al., Nat. Phys. 17, 826 (ref. [34]) | full_text | confirmed |
| C-012 | Chien et al., PRB 43, 6242 (ref. [18]) | abstract | confirmed |
| C-013 | Nakajima et al., JPSJ 81, 104710 (ref. [22]) | abstract | confirmed |
| C-014 | Pippard, Magnetoresistance in Metals (ref. [23]) | none | unverified |

## Appendix C: Limits of this review

- The supplementary information is not available (no ancillary files; no appendix in the PDF).
- Values from figures are pixel or colour readings; the uncertainties quoted are reading uncertainties only.
- Cited works were read mostly as arXiv versions, not the published ones.
- [18], [22], [33] were read as abstracts only; hosts of repository copies of [33] were blocked in this session.
- Ref. [23] (a book) was not opened; nothing in the review rests on it.
- Refs. [1]–[17] and [27]–[29] were not read; their records were checked where they have identifiers.
