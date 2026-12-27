# Review of "Tuning the Dzyaloshinskii-Moriya interaction in CoFeB thin film heterostructures"

| | |
|---|---|
| Paper | arXiv:2611.26808v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a 0.1–0.4 nm Ta insertion tunes the DMI of Pt/CoFeB/Ta/Pt films, and that three methods agree on its value. The Brillouin light scattering (BLS) shifts show clearly that the insertion changes the non-reciprocity several-fold, and Kerr images show left-handed chirality at 0.3 nm. The quantitative statements are weaker. The edge-nucleation formula used does not describe the measured field dependence with the stated parameters, so 1.86 mJ/m2 is not established. Every BLS value uses a control-film Ms of 1650 kA/m, not the measured magnetizations, and the agreement between methods depends on assumed inputs. The most important reason is that the absolute D values are set by choices (Ms, exchange stiffness, magnetic volume) that the data do not fix.

**In plain language.** The authors add a very thin tantalum layer to a magnetic film and see that a twisting magnetic interaction changes. That change is visible in the raw data. The exact size of the effect, and the statement that three techniques confirm it, depend on numbers that were assumed. One of the three calculations does not match its own measurements.

## 2. What the paper establishes

- The BLS frequency non-reciprocity grows from about 0.3 to 1.7 GHz between 0 and 0.3 nm Ta, so the insertion tunes the DMI (E-04).
- Which edge nucleates switches with the signs of both fields, so it is not a tilt or defect artifact (B-01) and gives left-handed chirality at 0.3 nm (B-02).
- The BLS non-reciprocity does not require the exchange stiffness (E-03).
- Methods done well: both field polarities and both BLS sides are shown with raw points; all four edge-nucleation quadrants are measured; the series convergence of the stripe model is tested; both stripe values reproduce from the stated inputs.

## 3. Main problems

### 3.1 Critical

#### I-1: Edge-nucleation magnitude is not supported by the field dependence (B-03)

With the stated parameters and D = 1.86 mJ/m2, Eq. (1) falls from 1.95 kA/m at zero in-plane field to zero near 15 kA/m, where it stops being valid. The measured easy-branch values are 2.0, 1.7 and 1.4 kA/m at 15, 31 and 49 kA/m. The data also carry an odd-in-Hx term, the same for both Hz signs, which matches a field tilt of about 0.76°; without it the field falls by only 0.15 kA/m. The paper says tilt is excluded; that holds for which edge nucleates, not for the field values. The SI takes D from the intercept of a free quadratic fit, but the other coefficients do not obey the model, and the intercept barely constrains D, which then follows the assumed A and Keff. The sign result survives. Evidence: Eq. (1), Fig. 2(g), SI Sec. 4, [C-001]. Resolve by overlaying the fit on tilt-corrected data, or using a model that follows them.

### 3.2 Major

#### I-2: Absolute D rests on an assumed Ms (A-02, D-01, D-02, D-03)

The BLS values follow from Δf with Ms = 1650 kA/m for all films. The paper says Ms is "independently measured for our samples"; the measured values (936 kA/m at 0.3 nm) would give D = 0.85 instead of 1.50, and a trend of 0.28, 0.53, 1.00, 0.85, 0.62 mJ/m2, peaking at 0.2 nm. The fixed value is defensible only if Ta creates a dead layer and leaves Ms unchanged elsewhere, which is not tested; Ta intermixing can dilute Ms [C-004]. The "nearly sixfold", monotonic rise holds only under that assumption. The printed wave vector is also half the value used (misprint). Resolve with a thickness series or depth-resolved magnetometry.

#### I-3: Domain-based values appear to mix magnetic volumes (C-02, C-03, E-02)

Keff appears to be per nominal 0.7 nm volume while A, Ms and t refer to the 0.40 nm live layer. This is an inference from the units of Fig. 1 and the in-plane loop, not stated in the paper. On the live layer, D becomes about 2.37 (finite wall) and 1.66 (sharp wall) instead of 1.60 and 0.95, against BLS 1.50. With the measured Ms and nominal thickness instead, they are 1.91 and 1.53, against BLS 0.85. In neither case do sharp walls fall below BLS, and the finite-wall value moves away from it. Δ = 9.6 nm also does not follow from Eq. (S5). Resolve by stating the normalization and recomputing.

#### I-4: Agreement and reliable quantification are overstated (E-01, E-05)

The three values agree only for a chosen bulk-like exchange stiffness (the paper notes this gives the best agreement), an assumed Ms and the Keff as entered. Edge and BLS values differ by 1.5 combined standard errors, and the edge value is unsupported (I-1). Tuning stands; "reliably quantify" does not yet.

## 4. Minor and cosmetic points

- A-01: magnetization is not strictly monotonic (0.1 against 0.2 nm); loops carry an offset.
- A-03: the 0.4 nm Keff sits uneasily with its hard-axis-like OOP loop.
- C-01: periodicity is constant only near zero field; one region jumps to 13 µm. Quoted 5.6±0.2 µm, regions read 5.0 and 6.0.
- D-04: one point cannot show saturation above 0.3 nm.
- D-05: cause of the 0 nm DMI untested; its +H/−H intensity order is reversed, so check the sign.
- The text says four samples; five appear.
- The SI cites [32] for the edge-nucleation equation; that paper has no DMI edge model. Reference [35] has no venue.
- BLS absolute frequencies are about 25–35% below an estimate from the VSM anisotropy at 0.2 and 0.3 nm; VSM substrate is not stated (methods, Topic 4).

## 6. References

[27], [4] and [37] support the method, formula and conventions (read as arXiv copies); [27] does not show that the formula fits this data set. [24] and [13] support reduced magnetization near Ta in part. [32] does not support the SI's use for edge nucleation. [25] (source of 1650 kA/m), [31] and [35] (source of 27.5 pJ/m) could not be checked for those numbers.

## 7. Methods

BLS is the strongest measurement. The gaps are a common magnetic volume and Ms (Topic 1), field-tilt handling and pulse length in edge nucleation (Topic 2), the FFT procedure and wall width (Topic 3), BLS uncertainties and substrate matching (Topic 4), and replicates, error budgets and data availability (Topic 5).

## 8. What would settle the open questions

1. Overlay Eq. (1) on tilt-corrected nucleation data. This alone decides I-1, the only Critical finding.
2. State the Keff normalization and recompute the domain values.
3. Determine the live-layer Ms (CoFeB thickness series or polarized neutron reflectometry).
4. Run VSM on the Si pieces used for BLS; measure A for this stack.
5. Repeat films and 0 nm BLS spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| E-04: systematic tuning of DMI by Ta | established |
| D-03: monotonic rise, 0.27 to 1.50 mJ/m2 | established in part |
| B-02: negative, left-handed DMI | established |
| B-03: 1.86 mJ/m2 from edge nucleation | not established |
| C-03: 1.60 mJ/m2 from finite-wall stripes | established in part |
| D-01: 1.50 mJ/m2 from BLS | established in part |
| E-01: three methods agree | established in part |
| E-05: controllable tuning and reliable quantification | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Magnetization falls with Ta | 1 | Partially Supported | Minor | High |
| A-02 | Effective thickness from a fixed Ms | 2 | Partially Supported | Major | High |
| A-03 | PMA is minimized | 1 | Partially Supported | Minor | Medium |
| B-01 | Asymmetry is not due to field tilt | 2 | Supported | none | High |
| B-02 | Negative DMI, left-handed | 1 | Supported | none | High |
| B-03 | D from edge nucleation | 2 | Unsupported | Critical | High |
| C-01 | Periodicity nearly constant | 1 | Partially Supported | Minor | High |
| C-02 | Sharp-wall D | 1 | Partially Supported | Major | Medium |
| C-03 | Finite-wall-width D | 2 | Partially Supported | Major | Medium |
| D-01 | BLS D at 0.3 nm | 2 | Partially Supported | Major | High |
| D-02 | Ms is independently measured | 2 | Contradicted | Major | High |
| D-03 | Monotonic rise from 0.27 to 1.50 | 2 | Partially Supported | Major | High |
| D-04 | Saturation above 0.3 nm | 2 | Unsupported | Minor | High |
| D-05 | Origin of DMI in the 0 nm film | 1 | Partially Supported | Minor | Medium |
| E-01 | Three methods agree | 2 | Partially Supported | Major | High |
| E-02 | Sharp walls underestimate D | 2 | Partially Supported | Major | Medium |
| E-03 | BLS does not depend on A | 1 | Supported | none | High |
| E-04 | DMI tuned by Ta | 2 | Supported | none | Medium |
| E-05 | Route to chiral textures | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Pizzini et al. | full_text | confirmed |
| C-002 | M. Kuepferling et al. | full_text | confirmed |
| C-003 | S. Tacchi et al. | full_text | confirmed |
| C-004 | T. Tanigaki et al. | full_text | confirmed |
| C-005 | S. H. Shen et al. | abstract | confirmed |
| C-006 | N. Saratz et al. | full_text | confirmed |
| C-007 | I. Lemesh | abstract | confirmed |
| C-008 | P. Agrawal et al. | abstract | confirmed |
| C-009 | R. Lavrijsen | none | unverified |
| C-010 | S. Bhatti et al. | abstract | unverified |
| C-011 | W. K. Peria et al. | none | unverified |
| C-012 | A. Adhikari et al. | none | unverified |

## Appendix C: Limits of this review

- Not read: [25] thesis and [35] abstract (hosts refused by the network policy), [28] (not sought beyond the record). [13], [31], [33], [34] read as abstracts; publisher or repository copies were paywalled or refused.
- [4], [27], [32], [37] read as arXiv versions; the published versions were not opened.
- Figure values were read from rendered images (about ±0.03 kA/m in Fig. 2(g), ±0.02 mJ/m2 in Fig. 6(a)).
- No raw data or code are available. The volume convention of Keff is an inference.
- The check of this review was a separate pass by the same model; no human has checked it.
- Background references were not checked.
