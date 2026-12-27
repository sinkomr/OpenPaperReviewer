# Review of "Reciprocal transverse Seebeck and Peltier effects in MoSi2"

| | |
|---|---|
| Paper | arXiv:2610.38506v1 |
| Notices on the paper | none found (arXiv abstract page; Crossref record of the published version, doi:10.1063/5.0355608) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that one MoSi2 crystal, cut with its a and c axes at 45 degrees to the current or heat flow, shows both a transverse Seebeck voltage and a current-odd transverse temperature pattern. Both central observations stand. The multi-contact voltages follow one cosine, with the size expected from the known thermopowers, and the lock-in images show a top-warm, bottom-cold contrast whose sign is the one those voltages require. The weaker part is quantitative: the lock-in images carry a structured background, the one result that sizes the contact Peltier contribution is in supplementary material that was not available, and several printed numbers do not follow from the plotted data. No finding is Critical or Major: each calls for a correction or caveat that leaves the conclusions standing.

**In plain language.** In this crystal, heat flowing one way makes a voltage sideways, and current flowing one way moves heat sideways. The experiment shows both. Some of the finer numbers are less reliable than their printed precision suggests.

## 2. What the paper establishes

- A transverse thermoelectric voltage in MoSi2, mapped over many contact directions, with polarity reversal holding (B-01, B-03, B-05). A refit of the plotted points reproduces the cosine fit closely.
- A current-odd, transverse temperature modulation imaged on the same crystal (C-01, C-02), with a sign consistent with the Seebeck result under Π = T S. The review derived this consistency; the paper does not compare signs or sizes.
- Both conversions in one homogeneous, nonmagnetic crystal, in the qualitative sense (E-01, C-05).
- A second-harmonic signal that behaves as Joule heating (D-02) and a finite-element model that reproduces the pattern of the fundamental image (C-09).
- The background statements on Onsager reciprocity, the principal-axis thermopowers and the mechanism of the axis-dependent polarity match their sources or standard physics (A-01 to A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

- C-03: the paper calls small off-crystal variations noise. They are smooth, current-dependent offsets and gradients. In the frame corners they reach about 0.2 K at 0.6 A, where the crystal signal is 0.03 K, and differ left to right by about 0.2 K at 3 A. The top-bottom difference at 3 A (about 0.06 to 0.12 K) is small beside the transverse contrast of about 0.73 K or more, so the contrast stands; the fitted x component (C-04) and low-current points (D-04) are exposed.
- C-07: the statement that the Cu/MoSi2 interface Peltier effect is relatively small rests on Fig. S6, which was not available. A rough estimate (copper value from recollection) puts the interface-to-transverse ratio near 0.4, and the 122 degree angle should not be read as a property of the crystal. The top-bottom contrast across a current along x does not depend on this.
- B-02: errors treat 56 readings as independent; they are 28 reversed pairs, so errors are about 1.4 times larger. The quoted angle includes the gold-lead term; without it the angle is near -76 degrees.
- B-04: the stated inputs give S_cc about -10.0 uV/K, not -11 (S_aa 7.1); the gradient is given only as "approximately" 2.5 K/mm and no errors are quoted.
- C-04: refit reproduces the values but gives about twice the quoted errors and R^2 = 0.954, not 0.916.
- C-06: the line profile is linear only over about 1.1 to 2.9 mm.
- C-08: the current-bending argument rests on the unavailable Fig. S5.
- D-01: with the paper's own definitions, A cos φ of a Joule signal cannot be positive; the 2f phase reference needs stating.
- D-03: the factor of about five between measured and modelled 2f amplitude is attributed to contact resistance without measurement; the Fig. 1 caption calls the clips low-contact-resistance.
- D-04: the f signal does not extrapolate to zero (free-line intercept about -0.06 K) and the 1.8 A 2f point is well off the curve.
- D-05: the Fig. 4k residual panel and RMSE are twice what the plotted points and line give.
- Not tied to a claim: ref. 25 had already measured a transverse thermopower in MoSi2 (8 uV/K at 300 K) [C-001]; the paper cites that work but does not say so.
- Not tied to a claim: the text describes x as 45 degrees from the a-axis toward the c-axis, while the drawn axes put c on the far side of a from x. The signs in Figs. 2 and 3 are self-consistent with the drawings.

## 6. References

Ref. 25 was read in full and supports the values it is cited for. Ref. 26 was reached only as an abstract, which supports the polarity but not the numbers. Ref. 28 (abstract level) supports the mechanism as used. All references with identifiers were looked up; ref. 9 carries a publisher correction (record only, unverified) [C-007] and is background only. No citation problem affects a conclusion.

## 7. Methods

The multi-contact design and the separation into first and second harmonics are sound. Gaps: independence of the readings and contact-position errors in the Seebeck fit; only a rounded temperature gradient; no camera, averaging or phase details for the lock-in run; structured image background; no sample with current or gradient along a principal axis; supplement and data not posted with the preprint.

## 8. What would settle the open questions

1. Post the supplementary material, especially the interface-only calculation (Fig. S6), and state amplitudes.
2. Repeat or reprocess the current series with a zero-current reference or drift correction, then refit the temperature vector.
3. State the crystal thickness and compare the imaged transverse gradient with the value predicted from Π = T S. The review's estimate agrees for a thickness near 0.1 mm.
4. Recompute errors, R^2, residuals and S_cc, and state the 2f phase reference.

There are no Critical or Major findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: voltages give field direction and establish transverse Seebeck response | established |
| C-01: transverse temperature modulation imaged | established |
| C-05: rotation of the temperature gradient demonstrates transverse Peltier effect | established |
| E-01: reciprocal transverse conversion in a homogeneous nonmagnetic crystal | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Onsager reciprocity | 1 | Supported | none | High |
| A-02 | Nernst needs field or magnetic order | 1 | Supported | none | High |
| A-03 | Principal-axis Seebeck values | 1 | Supported | none | High |
| A-04 | Mixed-dimensional origin | 1 | Supported | none | Medium |
| A-05 | Transverse Peltier is less explored | 2 | Supported | none | Medium |
| B-01 | Field direction and transverse Seebeck response | 2 | Supported | none | High |
| B-02 | Fitted field vector and its errors | 1 | Partially Supported | Minor | High |
| B-03 | Conversion occurs in MoSi2 | 2 | Supported | none | High |
| B-04 | Extracted S_aa and S_cc | 1 | Partially Supported | Minor | High |
| B-05 | Reversal check | 1 | Supported | none | High |
| C-01 | Imaged transverse temperature modulation | 2 | Supported | none | High |
| C-02 | f images represent the Peltier response | 1 | Supported | none | Medium |
| C-03 | Off-crystal variation is small noise | 1 | Partially Supported | Minor | High |
| C-04 | Fitted temperature vector and its errors | 1 | Partially Supported | Minor | High |
| C-05 | Rotation demonstrates the transverse Peltier effect | 2 | Supported | none | Medium |
| C-06 | Linear profile | 1 | Partially Supported | Minor | High |
| C-07 | Interface Peltier effect is small | 2 | Cannot Evaluate | Minor | Medium |
| C-08 | Current bending is minor | 1 | Cannot Evaluate | Minor | High |
| C-09 | FEM qualitatively reproduces the f image | 1 | Supported | none | High |
| D-01 | The 2f maps plotted as A cos φ | 1 | Contradicted | Minor | High |
| D-02 | 2f image is Joule heating | 1 | Supported | none | High |
| D-03 | Contact resistance explains the FEM shortfall | 1 | Unsupported | Minor | Medium |
| D-04 | Linear and quadratic current dependence | 1 | Partially Supported | Minor | High |
| D-05 | Printed RMSE of the f fit | 1 | Contradicted | Minor | High |
| E-01 | Reciprocal transverse conversion established | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Manako et al., Commun. Mater. (ref. 25) | full_text | confirmed |
| C-002 | Manako et al., Nat. Commun. (ref. 28) | abstract | confirmed |
| C-003 | Pavlosiuk and Winiarski (ref. 26) | abstract | confirmed |
| C-004 | Ohsumi et al., PRX Energy (ref. 29) | abstract | confirmed |
| C-005 | Takahagi et al., Sci. Adv. | abstract | confirmed |
| C-006 | Adachi et al., APEX (ref. 4) | abstract | confirmed |
| C-007 | Sakai et al., Author Correction, Nature (ref. 9) | metadata | unverified |
| C-008 | Daimon et al., Nat. Commun. | full_text | corrected |

## Appendix C: Limits of this review

- Supplementary material (Figs. S1-S6) was not available: not in the arXiv ancillary files, and the publisher page refused access. C-07 and C-08 could not be judged.
- The published version (Appl. Phys. Lett. 129, 193907) was not read; this review covers arXiv v1 only.
- Several sources were read as abstracts only. The remaining references were checked as records, not read, which is why citation verification is marked partial.
- Image backgrounds were recovered from the colour-mapped images assuming a linear map; values are good to a few hundredths of a kelvin and saturate at the scale ends.
- Raw data are available only on request and were not requested. The copper thermopower used in one estimate is recalled, not checked.
- A helper sub-agent fetched some web pages during the reference checks; its model is not reported by the tool. The sources relied on were re-fetched or read directly.
