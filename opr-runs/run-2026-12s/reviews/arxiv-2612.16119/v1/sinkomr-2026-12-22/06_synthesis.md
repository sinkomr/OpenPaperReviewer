# Review of "Signatures of vortex dynamics in Bi2Sr2CaCu2O8+x revealed by multimodal quantum sensing"

| | |
|---|---|
| Paper | arXiv:2612.16119v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The preprint uses diamond NV ensembles to image vortices in BSCCO flakes and to measure magnetic noise in MHz and GHz bands. The imaging results and the existence of strong, field- and temperature-dependent noise in both bands stand. The assignment of that noise to specific mechanisms is weaker than written: the fit is flexible and its quoted goodness cannot be reproduced; the spatial test for a delocalized near-Tc peak stops below the peak; and the field of the nominal 0.5 G data, which the free-vortex argument depends on, disagrees with the vortex density in the paper's own image. No finding is rated Critical: each headline claim survives in a narrower form.

**In plain language.** The team took pictures of tiny magnetic whirlpools inside a superconductor and measured the magnetic "static" they and other effects produce. The pictures are convincing. The explanation of where each part of the static comes from is plausible but not yet demonstrated, and a few numbers in the paper do not agree with each other.

## 2. What the paper establishes

- Vortices are imaged and behave as flux quanta, with lattice spacing following the applied field (A-01, A-02).
- Vortex order changes with temperature, seen most cleanly in field-cooled data at nearly constant field (B-01, B-02), and vortices move within 30 minutes at 65 K but not detectably at 15 K (B-04).
- Both NV rates show temperature-dependent noise at several fields (C-02), and the MHz-band noise collapses along a field-dependent line of melting form (C-05, C-07).
- A thin dielectric spacer preserves the NV charge state under BSCCO (A-04).
- Sound practice: Tc measured in situ, a low-temperature reference for the creep maps, and an explicit refit without the free-vortex term.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The delocalization of the near-Tc noise is not shown at the peak (D-01)
ΔΓ1 (vortex minus far) is plotted for 75–92 K (Fig. 4b inset) while the 0.5 G peak is at 93–96 K; the far-region rate is not shown, the masks come from 70 K, and their drawn size matches neither radius in the text. What stands is a near-Tc Γ1 peak much larger than the vortex-localized excess below 92 K. Far-region Γ1 through the peak would settle it.

#### I-2: The supercurrent-fluctuation assignment is one consistent model, not a demonstrated one (D-04, D-05, D-08)
The Fig. 4e collapse uses amplitude and rate fitted to the same data: it shows that one restricted parameter set serves all fields, not independently why the peak appears. The model misses the 40 G peak height and predicts about 0.15–0.3 kHz at 90–92 K for 129 G where the data are near zero. Several alternatives are excluded in Table III without curves or numbers, and the hysteresis data it mentions are not shown. The paper says zero-field data cannot distinguish candidates; its closing section nevertheless reports the mechanisms as disambiguated. A second sensing frequency is the direct test.

#### I-3: The field of the "0.5 G" data conflicts with Fig. 4a (D-02, D-06)
Fig. 4a holds 85 ± 8 vortex masks in about 1206 µm², which is 1.46 ± 0.15 G by flux quantization; 0.5 G would give about 29 (calculation from the figure and its 10 µm scale bar). The conclusion that field-induced vortices are too few at this field, and that a free-vortex (BKT) term is therefore needed, uses B = 0.5 G. A rough estimate shows that three times more vortices could remove much of the deficit of the no-free-vortex fits. State the measured field and refit.

#### I-4: The two-mechanism description is not isolated by the fit (C-03)
Γ2 hopping has its own barrier distribution, the two bands have separate amplitude scales, the Γ2 cutoff is put in by a switch at T*, and the jitter term needs 41 ± 12 times the Bardeen–Stephen drag. The paper states each of these choices, and the abstract claims only a description; but Sec. VI and Fig. 5 treat the mechanisms as identified. A frequency-resolved spectrum at fixed T and B would test it.

#### I-5: Fit quality and "quantitative" estimation (E-01, E-02)
The model follows the main features by eye. Γ2 residuals are unweighted, so the minimized sum is not a χ²; Table IV's J = 231.7 gives 0.70 per degree of freedom, not 1.18. Covariance errors lack a scale for Γ2-determined parameters, and uncertainties of fixed λ0, film thickness, standoff and α are not propagated. The parameters are best read as conditional values.

## 4. Minor and cosmetic points

- C-04: the shared rate law places features in both bands, but the band amplitudes are free (C2/C1 about 1000, units not given) and only Γ2 has a barrier spread, as the paper states.
- C-06: static contrast and Γ2 do fall together near 81 K in ED Fig. 14 (17.6 G), but the flake is not named and the noise flake's fitted line gives 87.3 K there. If it is the 86.4 K flake, saying so removes the conflict but leaves the Fig. 3 flake without this static check.
- E-05: the agreement with independent measurements cannot be evaluated: the table pointed to lists only fit parameters and the compared works were not reached. The cited flux-noise study [35] reports pinning energies near 0.2 eV (about 2300 K) against U0 = 624 K, under different conditions not discussed; quote the values and conditions.
- A-03: 20.68(3) G µm² carries no calibration uncertainty; ED Fig. 5 (10.4–11.2 G) and ED Fig. 7 (12–14 G) differ for FC 16 G.
- B-03: ZFC temperature dependence mixes pinning with a five-fold change in flux density; a0 is defined differently in the Fig. 2 caption and Methods VI.
- C-01: the six-fold noise autocorrelation is judged by eye.
- D-03, D-09: peak height does not fall from 0.5 G (about 0.49 kHz) to finite field (0.57–0.72 kHz); the ~10 K shift at 129 G is poorly fixed.
- D-07: a 500 nm flake needs a justification for a 2D BKT picture; D = kBT/η (η per unit length) is not a diffusivity dimensionally.
- E-03: the d uncertainty omits fixed inputs. E-04: Γ0 (text) against Γ0/2π (table).
- E-06: "optimally doped" against Tc = 86.4 K and a possibly over-doped flake.
- E-07: oxygen loss during liquid-nitrogen storage is implausible; dates disagree (7, 10, 11 months).
- E-08: broad applicability is a forecast.
- U0 is 614 K in ED Fig. 9 and 624 K in Table II; the barrier's temperature law is written three ways.
- "[Fig. 3b]" is cited in Secs. IV–V where panels 3c/d are meant; the Fig. 3 caption says 15–90 K while data reach about 104 K.

## 6. References

Supports: [29], [52], [11], [35] (for hopping noise). Supports in part: [50], [51], the model papers. Could not access for the specific use: [8], [13], [7]/[34], [49], [53]. No record mismatch or retraction flag was found among those checked; background references were not checked.

## 7. Methods

Imaging is adequate for locating vortices; calibration budgets are thin. Relaxation measurements lack decay curves, fit forms and background data. Sample identity, residual field and laser heating need statement. The fit needs error weighting and a sensitivity analysis. Data and code are on request only.

## 8. What would settle the open questions

1. Far-region Γ1 at 0.5 G through 93–100 K, with the measured residual field (smallest set for I-1 and I-3, with item 2).
2. Refit with that field and error-weighted Γ2, reporting χ² per data set.
3. Near-Tc peak at two or more NV frequencies.
4. One amplitude and barrier distribution for both bands, or a fixed-(T, B) spectrum.
5. Sample label for ED Fig. 14 and static data on the noise flake.
6. Literature comparison table; raw data and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: vortices imaged | established |
| B-02: temperature-dependent order | established |
| B-04: creep | established |
| C-02: signatures in MHz and GHz bands | established |
| C-03: described by hopping and jitter | established in part |
| C-07: MHz noise tied to vortex solid | established |
| D-01: delocalized noise near Tc | established in part |
| D-04: ascribed to supercurrent fluctuations | established in part |
| E-02: quantitative multiparameter estimation | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | We directly image superconducting vortices | 1 | Supported | none | High |
| A-02 | we compare the average spacing of the point-like features at different applie… | 1 | Supported | none | High |
| A-03 | the slope (20.68(3) G·µm2 ) gives the average flux per region, which quantita… | 1 | Partially Supported | Minor | Medium |
| A-04 | This is effective in preserving the charge state of the NV centers in the NV−… | 1 | Supported | none | Medium |
| B-01 | The ring diameter grows with temperature as more vortices enter and saturates… | 2 | Supported | none | Medium |
| B-02 | observe temperature-dependent vortex lattice order | 2 | Supported | none | Medium |
| B-03 | The thermal activation of vortex lattice ordering suggests that the vortices … | 1 | Partially Supported | Minor | Medium |
| B-04 | observe temperature-dependent vortex lattice order and creep | 1 | Supported | none | Medium |
| C-01 | The sixfold symmetry in the autocorrelation maps [Fig. 3b, inset] suggests th… | 1 | Partially Supported | Minor | Low |
| C-02 | Noise spectroscopy at several applied magnetic fields reveals temperature-dep… | 1 | Supported | none | High |
| C-03 | which we describe using models of thermally activated flux hopping and viscou… | 2 | Partially Supported | Major | Medium |
| C-04 | This model explains how a single mechanism manifests as a temperature-depende… | 2 | Partially Supported | Minor | Low |
| C-05 | Following [8], we fit the cutoff temperature to the reported solid-to-liquid … | 2 | Supported | none | Medium |
| C-06 | we observe a sharp disappearance of the static vortex pattern at the cutoff t… | 2 | Partially Supported | Minor | Medium |
| C-07 | From these observations, we conclude that the MHz band noise is associated wi… | 2 | Supported | none | Medium |
| D-01 | near the critical temperature, we observe spatially delocalized magnetic noise | 2 | Partially Supported | Major | Medium |
| D-02 | Without an applied field, we image a low superconducting vortex density consi… | 1 | Contradicted | Major | Medium |
| D-03 | The amplitude of the excess noise peak decreases slightly with field | 1 | Unsupported | Minor | Medium |
| D-04 | that can be ascribed to supercurrent fluctuations | 2 | Partially Supported | Major | Medium |
| D-05 | We rule out models that are inconsistent with our empirical observations [33,… | 2 | Partially Supported | Major | Medium |
| D-06 | near zero applied field (the 0.5 G dataset), we find that considering only fi… | 2 | Partially Supported | Major | Medium |
| D-07 | Adding this term to the fit for the full field-dependent dataset yields TBKT … | 2 | Partially Supported | Minor | Medium |
| D-08 | The shape of the renormalized data is independent of the applied field, showi… | 2 | Unsupported | Major | Medium |
| D-09 | the peak lies just below Tc at zero field and shifts downward by ∼10 K in a 1… | 1 | Partially Supported | Minor | Medium |
| E-01 | The model captures all of the salient features in temperature and field depen… | 2 | Partially Supported | Major | High |
| E-02 | illuminate complex superconducting dynamics in cuprates with quantitative mul… | 2 | Partially Supported | Major | Medium |
| E-03 | The inferred average hop distance d = 6.18 ± 0.15 nm is comparable to the spa… | 2 | Partially Supported | Minor | Medium |
| E-04 | To the best of our knowledge, the fitted hop attempt rate Γ0 = 1.6 × 109 Hz h… | 2 | Partially Supported | Minor | Medium |
| E-05 | Other parameters agree with independent measurements on BSCCO: the field scal… | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | we fully exploit the multimodal capabilities of NV sensing to study supercond… | 1 | Partially Supported | Minor | Medium |
| E-07 | We believe that the change in sample properties is consistent with a change i… | 2 | Unsupported | Minor | Medium |
| E-08 | This framework can be immediately applied to probing other phases in BSCCO [3… | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Anderson and Kim | abstract | confirmed |
| C-002 | Zeldov et al. | metadata | unverified |
| C-003 | Palstra et al. | abstract | confirmed |
| C-004 | Oral et al. | abstract | confirmed |
| C-006 | Liu et al. | full_text | confirmed |
| C-007 | Cheng et al. | abstract | confirmed |
| C-008 | Romare et al. | abstract | confirmed |
| C-009 | Anderson | metadata | unverified |
| C-010 | Ferrari et al. | abstract | confirmed |
| C-011 | Lee et al. | abstract | confirmed |
| C-012 | Bachman et al. | abstract | confirmed |
| C-013 | Bardeen and Stephen | abstract | confirmed |
| C-014 | Gittleman and Rosenblum | metadata | unverified |
| C-015 | Coffey and Clem | abstract | confirmed |
| C-016 | Curtis et al. | abstract | confirmed |
| C-017 | Orgad | abstract | confirmed |
| C-018 | Zhang et al. | abstract | confirmed |
| C-019 | Li et al. | full_text | confirmed |
| C-020 | Weyeneth et al. | full_text | confirmed |
| C-021 | Corson et al. | full_text | confirmed |
| C-022 | Halperin and Nelson | metadata | unverified |
| C-023 | Zeljkovic et al. | abstract | confirmed |
| C-025 | Yang et al. | abstract | confirmed |
| C-026 | JCGM 100:2008 | none | unverified |
| C-027 | FAIR data principles | none | removed |

## Appendix C: Limits of this review

Full texts of [8], [13] and several APS papers were not reached (some hosts were blocked by the session's network settings). Raw data and code are not public. Values read from figures carry reading uncertainties; the vortex count in Fig. 4a was made by eye and repeated in verification with a simple circle detector checked by eye. Sources marked full text were read in the relevant passages only. The NV orientation, decay curves and heating could not be assessed. No person has checked this review.
