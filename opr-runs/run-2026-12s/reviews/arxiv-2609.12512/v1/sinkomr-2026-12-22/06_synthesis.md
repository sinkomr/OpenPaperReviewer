# Review of "Critical current anisotropy of practical superconductors: analysis methods and application cases"

| | |
|---|---|
| Paper | arXiv:2609.12512v1 (author's translation of doi:10.1134/S1063778825130034) |
| Notices on the paper | none found (arXiv abstract page and Crossref record of the published DOI) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports Ic(θ) at 77 K and 0.1-1.5 T for four REBCO coated-conductor tapes and compares three ways of analysing it: mass-anisotropy scaling, vortex-path (Lorentzian) fits and an anisotropic pinning model (APM), which it extends to asymmetric and polarity-dependent data. The measurements and main observations stand: distinct anisotropy in each tape, a skewed peak in two, a polarity dependence in SmBCO at low field, and an almost isotropic mixed (Y,Sm) tape. The analysis needs correction. The APM equations as printed use an angle convention, offset placement and normalisation that do not reproduce the paper's own fits; the YBCO "no scaling" plot appears to use a γ about half the stated one, and the same data collapse reasonably well at γ ≈ 11.6; and the statement that the APM fits single-peak data best is not borne out in 3 of 15 cases in the paper's own tables (3 more are ties).

**In plain language.** The measurements of how much current these superconducting tapes can carry in magnetic fields of different directions look useful. Several of the formulas and one key graph used to interpret them have errors, so readers should not copy the equations as printed. The explanation of why the tapes differ is plausible but not tested.

## 2. What the paper establishes

- A-01, A-02: standard four-probe Ic(θ) data with in-plane maxima.
- A-04, A-05, A-06: asymmetry in GdBCO and SmBCO; in SmBCO the 0° and 180° peaks exchange size on current reversal, fading with field. Reversing the current at fixed mounting is a good control.
- A-07: the (Y,Sm) tape varies by only about 1.4 times at 1 T.
- B-02, C-01, C-03, C-05, C-06: the scaling and vortex-path fit statistics are reproduced from the plotted data.
- D-01: the APM source applied the formula to Nb-Ti only.
- E-04: none of the three analyses covers all the features.
- The APM, once written correctly, does fit the single-peak data closely (Table 4, Figs. 11, 13, 14).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The APM equations as published are not the ones that were fitted (D-03, D-04, D-05; with D-02, minor)

Eq. (7) puts the offset θ0 in the kU (energy) factor; with the Table 4 parameters this does not reproduce the GdBCO fits (R² 0.56-0.82 at 0.3-1.5 T under either offset sign). Moving θ0 to the kL (dimensional) factor gives 0.98-1.00 and lies on the curves of Fig. 13. The text and Fig. 12 attribute the tilt to the energy ellipsoid, so the interpretation of θ0 needs revising too, unless the zero of θ was off by θ0. SmBCO needs in addition Ic0 defined at field normal, and the "egg-shaped" model has no equation. Separately, the sentence after Eq. (6) says θ is from the plane, against the Introduction and the source [C-001]; read literally it inverts the anisotropy (D-02, minor). The fitted curves themselves are good, so the remedy is to publish the expressions actually used and to reconcile the discussion with them.

#### I-2: The test of scaling does not support "no agreement" for YBCO (B-03, B-04, B-05)

Fig. 8's smallest H/f(θ) values (0.030, 0.089, 0.147, 0.29, 0.44) correspond to γ ≈ 3.4, not the captioned 6.7. The same data collapse near γ ≈ 11.6 (RMS 6% in ln Ic; 9% at the stated 6.7). The per-field γ of 2.9-11.2 assumes Ic ∝ 1/H̃, which the data do not follow (local exponent 0.26-1.4) [C-002]. The scaling form still cannot describe asymmetry, extra peaks or polarity, so the negative verdict holds for the other tapes.

#### I-3: APM is not best in every single-peak case (D-08)

Vortex-path R is higher beyond rounding for GdBCO at 0.3 T and SmBCO at 1 and 1.5 T (Tables 3, 4); GdBCO 0.5, 1 and 1.5 T are ties. The adjusted R is undefined and the gaps are small.

#### I-4: The interpretation of the peak asymmetry is not tested (D-09, E-05)

θ0 is a free offset with no independent measurement. The reference given for a c-axis-tilt correlation does not mention the c axis or tilt [C-006], and the one given for the demagnetisation mechanism does not mention demagnetisation [C-002]. The fitted offset sits in the dimensional factor, not the energy one the text invokes (D-03). The kL → 1 argument matches YBCO only; kL rises with field in GdBCO and SmBCO (D-07, minor). No structural data link any parameter to microstructure.

#### I-5: Lorentz-force dependence may be a surface effect (E-03)

In-plane, reversing the current drives vortices toward one interface of the HTS layer or the other (buffer side or silver side). Unequal surface barriers give this signature, strongest at low field [C-004]; the paper does not exclude it. The observation itself (A-05) stands, and so does the bare dependence on force direction; its reading as bulk pinning anisotropy does not yet.

#### I-6: Attribution of tape differences to the rare earth and to pinning (E-01, E-02)

One tape per composition, with different thickness and self-field Ic, and no microstructure. The data show large extrinsic differences between tapes, not that the RE element or the pin configuration causes them.

## 4. Minor and cosmetic points

- A-03: YBCO 1 T anisotropy ratio from the figures is 7.5-8.5, not 6.9.
- B-01: weak collective pinning underlies the Jc application, not the scaling rules themselves [C-003].
- C-02: the energy argument against vortex paths is asserted only.
- C-04: Table 3, GdBCO 0.3 T: I1 = 47.74 should be about 41.7.
- D-02: the sentence after Eq. (6) gives θ from the plane; the formulas need it from the normal.
- D-06: YBCO kL trend is monotonic only from 0.3 T.
- D-07: the strong-field explanation of kL → 1 does not extend to GdBCO or SmBCO, where kL rises with field.
- Cosmetic: two figures are numbered 8; the text cites "Fig. 4, YBCO tape" (it is Fig. 3) and "Figures 9 and 10"; ref. [10] DOI lacks a hyphen; ref. [14] first author is "Civale", printed "Civare"; the adjusted R is never defined.

## 5. Concerns raised at intake

None (standard review).

## 6. References

Ref. [28] supports the APM formula but with θ from the normal (C-001). Refs. [33] and [34] do not support the statements they are cited for (C-006, C-002). Ref. [12] supports the γ statement in part (C-005). Other references were checked for their records only; [1], [29], [31] could not be confirmed in Crossref but their DOIs resolve. Refs. [3], [13], [24], [25] were not opened.

## 7. Methods

Sound: criterion, geometry, field range, polarity reversal, and fits that can be reproduced from the plots. Gaps: no uncertainties or repeat specimens; composition confounded with thickness; no angle-zero procedure; fit functions and adjusted R not as printed or not defined; no surface-barrier control; no data or code statement.

## 8. What would settle the open questions

1. Publish the exact fitted APM expressions, θ0 sign and Ic0 definition for each tape, with the Ic(θ,H) tables.
2. Redo Fig. 8 with a global γ and free Ic(H̃) for all four tapes.
3. Modify one HTS surface or vary thickness and repeat the polarity reversal.
4. Measure c-axis tilt and defect structure on the same specimens and compare with θ0 and kL.
5. Matched-thickness tapes, several per composition.

Items 1 and 2 resolve the errors; 3 and 4 the interpretation. No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-05: Ic depends on current polarity in SmBCO | established |
| B-05: scaling lacks justification and agreement for practical tapes | established in part |
| D-05: refined APM accurately describes observed phenomena | established in part |
| D-08: APM gives the highest R for single-peak data | established in part |
| E-01: RE substitution changes Ic(θ), not by ionic radius | established in part |
| E-02: pinning configuration, not crystal anisotropy, governs Ic(θ) | established in part |
| E-04: no universal methodology explains all features | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Routine four-probe transport at 77 K with a stated criterion and | 1 | Supported | none | High |
| A-02 | The three tapes plotted in Figs. 3-5 show in-plane | 1 | Supported | none | High |
| A-03 | GdBCO and SmBCO ratios agree with the plots; the YBCO value 6.9 is lower than | 1 | Partially Supported | Minor | High |
| A-04 | GdBCO and SmBCO show a skewed in-plane peak; YBCO fits without an | 1 | Supported | none | Medium |
| A-05 | At 0.1-0.5 T the SmBCO 0° and 180° peaks swap magnitude on reversing the | 2 | Supported | none | High |
| A-06 | Polarity difference shrinks from about 10% at 0.1 T to a few per cent at 1 | 1 | Supported | none | High |
| A-07 | At 1 T the mixed tape varies only between about 13.4 and 19.1 A, against a | 2 | Supported | none | High |
| B-01 | Weak collective pinning was used to apply scaling to Jc, but the scaling rules | 2 | Partially Supported | Minor | Medium |
| B-02 | Table values agree with the text and are reproduced from digitized data for | 1 | Supported | none | High |
| B-03 | The fitted numbers do vary with field, but they are not the Blatter γ: the fit | 2 | Partially Supported | Major | High |
| B-04 | Fig. 8 was evidently drawn with γ ≈ 3.4, not 6.7; the same YBCO data collapse | 2 | Contradicted | Major | High |
| B-05 | Holds for the asymmetric, polarity-dependent and multi-peak tapes; not shown | 2 | Partially Supported | Major | High |
| C-01 | True as a sufficient condition; the exact threshold is Γ > | 1 | Supported | none | High |
| C-02 | The argument about constant energy at high path density is asserted, not | 2 | Unsupported | Minor | Medium |
| C-03 | Table 3 values reproduce the digitized YBCO | 1 | Supported | none | High |
| C-04 | The listed I1 = 47.74 does not reproduce the plotted component or data; about | 1 | Contradicted | Minor | High |
| C-05 | Fits with up to two Lorentzians reproduce asymmetry and the extra | 1 | Supported | none | High |
| C-06 | Both functions are | 1 | Supported | none | High |
| D-01 | The source of Eq. (6) applies it to Nb-Ti and only discusses extension to | 1 | Supported | none | Medium |
| D-02 | Eq. (6) is for θ from the tape normal; with θ from the plane, as stated, it | 1 | Contradicted | Minor | High |
| D-03 | Eq. (7) as printed does not reproduce the GdBCO fits; the offset θ0 is in the | 1 | Contradicted | Major | High |
| D-04 | The idea is described, but no formula says where k1L and k2L enter or what Ic0 | 2 | Partially Supported | Major | High |
| D-05 | The fits are accurate for single-peak data, but the refined model as written | 2 | Partially Supported | Major | High |
| D-06 | True from 0.3 T upward; the 0.1 T value (1.33) is lower, so the trend is not | 1 | Partially Supported | Minor | High |
| D-07 | The field-driven approach of kL to 1 is seen only in YBCO; GdBCO and SmBCO kL | 2 | Unsupported | Minor | High |
| D-08 | The paper's own tables show the vortex path model higher in 3 of 15 | 2 | Partially Supported | Major | High |
| D-09 | No measurement separates the two interpretations; the two sources offered for | 2 | Unsupported | Major | Medium |
| E-01 | Four tapes of different composition differ strongly, but one tape per | 2 | Partially Supported | Major | Medium |
| E-02 | Different Ic(θ) in the same crystal structure shows extrinsic factors matter; | 2 | Partially Supported | Major | Medium |
| E-03 | Ic in SmBCO does depend on the sense of the Lorentz force; that this is a bulk | 2 | Partially Supported | Major | Medium |
| E-04 | None of the three analyses covers polarity, extra peaks and structural meaning | 1 | Supported | none | Medium |
| E-05 | No structural measurement of these samples is presented to connect the | 2 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Guryev et al. 2021, APM method | full_text | confirmed |
| C-002 | Wimbush and Long 2012 | full_text | confirmed |
| C-003 | Blatter et al. 1992 | abstract | confirmed |
| C-004 | Harrington et al. 2009 | full_text | confirmed |
| C-005 | Bartolomé et al. 2019 | full_text | confirmed |
| C-006 | Jiang et al. 2019 | full_text | confirmed |

## Appendix C: Limits of this review

The sources the findings rest on were opened; C-003 at abstract level only. Several of the paper's own references were checked for record only and not opened. All numbers from figures were digitized from embedded plot images; no raw data were available. The Russian published version was not compared. Phase 7 is recorded in 07_verification.md.
