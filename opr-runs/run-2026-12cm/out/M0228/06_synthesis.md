# Review of "Electronic landscape beyond the layer polarized flat band in rhombohedral graphene"

| | |
|---|---|
| Paper | arXiv:2612.17551v1 |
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

The paper uses nano-ARPES with alkali dosing on rhombohedral heptalayer graphene and reports a W-shaped conduction band, a suppression of spectral weight near E_F attributed to correlations, and, at higher coverage, three nearly flat bands. The dosing experiment on an open-surface device with a Bernal region beside it is a real strength, and intensity at finite momentum and broad weakly dispersing features are visible. The correlation inference is not established: nothing measured separates it from disorder, phonons or analysis effects, and the paper's own Methods say the origin cannot be uniquely identified. The W shape is consistent with the data but its centre is not observed, and the uppermost flat band has no calculated counterpart where it is measured. The displacement-field values are a linear extrapolation about eightfold beyond the gating range and are best read as labels.

**In plain language.** The authors photographed how electrons move in a seven-layer form of graphene while adding charge to its surface. The pictures show signs of the unusual energy shapes theory predicts. Three nearly level features are visible at high coverage. The pictures do not yet prove the W shape, the strength of the electric field, or that electrons acting collectively cause the dip they see.

## 2. What the paper establishes

- A weakly dispersing band at E_F in pristine R7G (A-02).
- Surface dosing reconstructs the bands well beyond the range of the gating shown (A-04).
- Near-E_F conduction intensity appears on either side of K rather than at K (B-02).
- Three broad, nearly level features appear at high coverage on one device (D-01).
- Within the model: γ1 drives the avoided crossings (D-04), the resulting features carry weight on several layers (D-05), and they differ in origin from the zero-field surface bands (D-09).
- The quantum-geometry textures are clearly presented as predictions (E-01); a limited search found no earlier multi-ring report (E-02).
- Method strengths: open-surface devices, spatially resolved same-device Bernal reference, a gating cross-check, listed hopping parameters and an analytic seven-layer model, and a Methods section that states the limits of the gap analysis.

## 3. Main problems

### 3.1 Critical

#### I-1: Correlations are not shown (C-04)

The abstract says the suppression signals that correlations are at work. The only argument is that single-particle bands lack the feature (p.3). Disorder from the alkali ions, electron–phonon coupling, a momentum that is not k_F, and E_F or symmetrization error are also absent from that calculation. The Bernal region gets the same dose and shows no dip, but its curves are too broad and its bands too different to exclude these for R7G. Methods p.9 states that the origin cannot be uniquely identified, and p.3 calls correlations "a possible origin". The abstract should say no more than that. Temperature and disorder dependence at fixed density, after I-3 is resolved, would test it.

### 3.2 Major

#### I-2: The W shape is inferred, not resolved (B-01)

No extracted points lie within about 0.02 Å⁻¹ of K, so the central maximum of the W is not measured. The upturn toward K inside each pocket is about 10 to 15 meV at 15 meV resolution, with no fits or error bars. The paper states that surface dosing shows the dispersive part of the conduction band (p.2, Fig. 1c), so a U-shaped or flat-bottomed band would also give little intensity at K. In Fig. 2b the points stay near −0.02 eV out to 0.09 Å⁻¹, where the calculated band has crossed E_F and is rising; the paper notes the smaller curvature (B-04, minor). "Consistent with a W-shaped band" is supported.

#### I-3: The dip is not tied to a Fermi crossing (C-01, C-02, C-03)

The extracted band never crosses E_F, so the k_F used is unclear. A symmetrized EDC shows two peaks whenever the peak lies below E_F, and a wrong k_F or chemical potential produces spurious narrow structure [C-010]. No raw EDCs at k_F and no Fermi-edge position against dose are shown. The dip is shallow (about a tenth of the peak, read from Fig. 2d). The Bernal curves are 0.1 to 0.2 eV wide and only two, which is a weak test of a 30 meV feature.

#### I-4: The agreement with theory along the field axis is not independent (D-07)

Each dose's field is assigned by matching its spectrum to the model (Methods p.7), and the same model is then compared with the data along that axis (Fig. 3c). Several branches share one value per dose, so the comparison is a consistency check, not an independent test. The V/nm values themselves (A-05, minor) are a straight line from gating points at about 0.5 to 0.76 V/nm extended to 6.4 V/nm, in a model without screening; in trilayer, screening makes the gap saturate near 3 V/nm [C-004].

#### I-5: The calculation misses the uppermost flat band (D-03)

Three broad, nearly level features are visible, but in the Fig. 3a overlay the uppermost one sits at about −0.13 eV near K, between calculated curves at about −0.08 and −0.22 eV. The two lower features have calculated bands nearby. The identification of the manifold with the model's bands is therefore established only in part.

![Extracted points and calculated curves near the uppermost flat feature](figures/fig3a_top_feature.png)

*The upper row of circles (extracted positions) lies between two calculated curves; the dashed line is E_F. From Fig. 3a of Peng et al., arXiv:2612.17551v1; cropped and resized.*

#### I-6: Link to the metallic Wigner crystal and the broad conclusion (E-03, E-04)

The transport observations are in tetra- to hexalayer devices at 0.3 to 0.5 × 10¹² cm⁻², about 0.65 to 1.05 V/nm and millikelvin temperatures [C-002]. The paper gives neither n nor D for Fig. 2. From the calculated crossings in Fig. 2b this review estimates about 9 × 10¹² cm⁻² (fourfold degeneracy assumed; calculation-based, not measured), roughly 20 to 30 times higher. The data support the existence of a finite-momentum feature under dosing, not its presence in the regime where those phases are seen.

## 4. Minor and cosmetic points

- A-01: the B7G gapless citations concern trilayer or rhombohedral material.
- A-03: ED Fig. 2c markers (about −0.010 to −0.023 eV) and ED Fig. 2d positions (about −0.004 to −0.006 eV centrally) disagree; the |k|⁷ exponent is fixed.
- A-05: the field scale is an extrapolation without uncertainty; the Fig. 2c caption (calibration from the charge-neutrality shift) and Methods p.7 (band matching) describe it differently.
- B-03: the "sharp contrast" is with a pentalayer study at lower field.
- B-04: the calculated minima match the intensity; the curvature does not, as the paper says.
- D-02: bandwidths have no uncertainty or peak-finding procedure; two are below the resolution.
- D-06: no data between 3.2 and 5.7 V/nm.
- D-08: Δ1 ≈ Δ2 is not a measure of bandwidth.
- γ3 = γ4 = 0.161 eV follows from the neighbour-shell scheme and differs from a standard set [C-006].
- ED Fig. 5 caption says two "red stars"; the panel shows more than two overlapping circles.
- Fig. 2 captions call the grey bar an energy window; in Fig. 2c it marks a range of doses.
- The ED Fig. 2c caption points to arrows "in d" that are in panel b.
- Methods p.7 lists ED Fig. 7 under device D3, but ED Fig. 7i repeats Fig. 3a, and Fig. 3c places the high-field data on D1.
- Fig. 2c colour bar has no values. F1 dose labels appear for both D2 and D4.

## 6. References

[4] supports the context it is cited for. [26] supports the contrast only in part (different layer number and field). [23] and [24] show Bernal trilayer gaplessness; [25] is about rhombohedral graphite and does not show Bernal heptalayer is gapless. Records of [2]–[10] and [21]–[30] matched where an identifier was given.

## 7. Methods

Sound: device design, spatial mapping, same-device reference, gating cross-check, listed model parameters. Gaps: one photon energy and polarization; no extraction method or error bars; near-E_F processing without raw EDCs at k_F or the k_F selection; uncalibrated field scale; linear unscreened potential; γ3 = γ4; mostly one device per result; data and code on request only.

## 8. What would settle the open questions

1. (Resolves the Critical finding) MDC-determined k_F, raw EDCs and a per-dose Fermi edge; then temperature dependence of the dip at fixed coverage.
2. Data through K at another photon energy or polarization, with fitted dispersion and errors.
3. Self-consistent U(D) and Luttinger density at each dose, with n and D quoted for Fig. 2.
4. A simulated spectrum from that model showing the three features, and a repeat on a second device.
5. Release of the raw spectra.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: W-shaped conduction band resolved | established in part |
| C-01: spectral weight suppressed near E_F | established in part |
| C-04: suppression signals correlations | not established |
| D-01: three nearly flat bands | established |
| E-01: quantum-geometric textures predicted | established |
| E-04: establishes the structure essential to competing phases | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | B7G gapless control | 1 | Partially Supported | Minor | Medium |
| A-02 | Pristine flat band | 1 | Supported | none | High |
| A-03 | k^7 fit | 1 | Partially Supported | Minor | Medium |
| A-04 | Dosing exceeds gating | 1 | Supported | none | Medium |
| A-05 | Field calibration | 2 | Partially Supported | Minor | Medium |
| B-01 | W-shaped band | 2 | Partially Supported | Major | Medium |
| B-02 | Weight at finite momenta | 1 | Supported | none | High |
| B-03 | Contrast with [26] | 1 | Partially Supported | Minor | High |
| B-04 | Agreement with calculation | 2 | Partially Supported | Minor | Medium |
| C-01 | Suppression near E_F | 2 | Partially Supported | Major | Medium |
| C-02 | Dip in R7G, not Bernal | 2 | Partially Supported | Major | Medium |
| C-03 | No Fermi-level shift | 1 | Unsupported | Major | Medium |
| C-04 | Correlations | 3 | Unsupported | Critical | Medium |
| D-01 | Three flat bands | 2 | Supported | none | Medium |
| D-02 | Bandwidths | 2 | Partially Supported | Minor | Medium |
| D-03 | Calculation reproduces | 2 | Partially Supported | Major | Medium |
| D-04 | γ1 = 0 | 1 | Supported | none | High |
| D-05 | Layer-distributed weight | 1 | Supported | none | Medium |
| D-06 | Regime at strong field | 2 | Partially Supported | Minor | Medium |
| D-07 | Evolution agrees | 2 | Partially Supported | Major | Medium |
| D-08 | Gap criterion | 2 | Partially Supported | Minor | High |
| D-09 | Different mechanism | 2 | Supported | none | Medium |
| E-01 | Quantum geometry | 1 | Supported | none | Medium |
| E-02 | Ripples unreported | 2 | Supported | none | Low |
| E-03 | Support for Wigner-crystal band | 2 | Partially Supported | Major | Medium |
| E-04 | Essential electronic structure | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zhang et al., arXiv:2605.05199 | full_text | confirmed |
| C-002 | Han et al., arXiv:2604.00113 | full_text | confirmed |
| C-003 | Bao et al. 2011 | full_text | confirmed |
| C-004 | Zou et al. 2013 | full_text | confirmed |
| C-005 | Shi et al. 2020 | full_text | confirmed |
| C-006 | Zhou et al., arXiv:2104.00653 | full_text | confirmed |
| C-007 | Patri and Franz, arXiv:2505.21616 | full_text | confirmed |
| C-009 | Zhong et al., arXiv:2612.40179 | abstract | confirmed |
| C-010 | Norman et al. 1998 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data or code were available.
- Sources C-003, C-004, C-005 and C-010 were read as arXiv versions; published versions were not opened. Long sources were read in the parts relevant to the statements attached to them.
- Several paper references without identifiers ([1], [11]–[20], [31]–[33]) were not record-checked; [5]–[10], [21], [27] were record-checked and only partly read.
- Core checklist benchmark sources were not opened; checklist items drawn from them are method guidance and support no verdict.
- Values read from plots carry the reading uncertainties stated.
