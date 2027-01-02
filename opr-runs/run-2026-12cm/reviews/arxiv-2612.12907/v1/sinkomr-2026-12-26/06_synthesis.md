# Review of "At the origin of high adherence in PSA foam tapes"

| | |
|---|---|
| Paper | arXiv:2612.12907v1 |
| Notices on the paper | none found (arXiv listing; Crossref update query for doi:10.1039/d5sm00518c) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material (ESI) was not available, and the journal version was not read.

## 1. Summary

The paper argues that an acrylic foam tape adheres strongly because the matrix debonds from hollow glass spheres, turning a stiff composite into a soft foam, and that a fibril model and a single shape-versus-energy curve then describe peeling. The imaging of sphere debonding and the broad peel data set stand. The quantitative framework does not yet: the plotted fibril-model predictions cannot be reproduced from the paper's own stress–strain curves and fibril strains, the aluminium backing is bent past its elastic range so F/b contains plastic work, and the four data series do not fall on one curve at low adherence.

**In plain language.** The pictures show convincingly that tiny glass bubbles come loose inside the tape when it is stretched, leaving holes. That this is *the* reason the tape sticks so well, and that a simple model predicts how well, is not yet shown. The metal strip used to pull the tape is probably bent permanently, which would add to the measured sticking energy.

## 2. What the paper establishes

- Under large strain the matrix separates from the spheres and leaves elongated cavities much larger than the spheres (A-04), seen directly by in-situ SEM.
- The tape shows large hysteresis, softening and residual strain (B-02), and dissipates much energy while ligaments stay connected (E-02).
- Stress at different rates and temperatures collapses with a power law near 0.15 within the measured range (B-01).
- Silane treatments and a primer set clearly separated adhesion levels on glass (B-03), giving a data set from about 120 to 5000 J/m², with 0.05–10 mm/s on untreated glass; no stick-slip was reported (B-08).
- The image-derived fibril strain rises with velocity, ε_f ∝ V^0.15 (B-10).
- The cited prefactor of five for thin tapes is what the source reports (C-07).

## 3. Main problems

### 3.1 Critical

No finding is rated Critical: each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Fibril-model predictions do not follow from the stated inputs (C-02, C-08, E-03)

Calculation from the paper's vector figures: integrating Eq. 7 on the Fig. 8 curves with the Fig. 17a strains, using only measured curves at lower rates and no extrapolation, already gives more than the plotted Γ_EFM in 11 of 12 matched points (for example 3160 against 1980 J/m² at 5 mm/s). Above 2000 J/m² the required strain rates (7–14 s⁻¹) exceed the fastest curve (1.4 s⁻¹). The agreement in Fig. 15, the statement that no prefactor is needed, and the quantitative part of the "unified framework" therefore rest on an undescribed step. Ref. 9 needed a factor of five for thin tapes [C-001]. The review may be missing an input given only in the ESI or thesis. Resolution: publish the curves, ε_f, l_s and integral for each point.

#### I-2: The backing yields, and F/b is not corrected for it (C-01, B-04)

Surface strain h_b/(2R_c) is 0.9–2.2 % for the radii in Fig. 17c; staying elastic would need a yield stress of 0.6–1.6 GPa. Estimate: one plastic bend at R = 3 mm costs about 130–400 J/m² for yield stresses of 100–300 MPa (assumed, the alloy is not given), and up to about twice that with straightening, against Γ of 900–3300 J/m². Peel-arm correction is established practice [C-002]. Resolution: test the foil and subtract the bending work.

#### I-3: No single master curve, and no temperature axis (D-01, D-02, D-03)

The damaged-tape series at 360–500 J/m² has about twice the suction length of the surface-chemistry series at 290–340 J/m² (which reaches only 0.18 mm by 750), and α differs by about 20–30°. The velocity and chemistry series barely share a range of Γ. No peel test varies temperature. Shapes agree approximately in the middle range, and a calibrated ε_f might rank adherence, but neither the equivalence as named nor the one-image method is shown.

![Suction length against adherence energy for four series](figures/fig19_crop.png)

*Compare green with blue (b) below 500 J/m². From Fig. 19 of Fleury et al., arXiv:2612.12907v1; cropped.*

#### I-4: A vanishing meniscus does not show complete foaming (D-07)

The text takes e = 0 as witness that foaming is complete through the thickness above 2000 J/m². e is also zero at the lowest Γ, where the paper says there is little foaming, and some points at 2000–2600 J/m² still have e of 0.02 mm. The side views and fibril strains of 6–10 do show large stretch across the thickness; complete debonding is not observed. Resolution: post-peel or in-situ sections through the thickness.

#### I-5: The mechanism is seen but not isolated as the key (A-08, E-01)

Cavities larger than the spheres imply some volume gain at the surface, but none is measured, and no tape without spheres or without debonding is compared. The narrower statement, that sphere debonding occurs under large strain and probably helps the thick layer stretch, is supported. Resolution: volumetric strain measurement and a matrix-only control.

## 4. Minor and cosmetic points

- A-01: fraction, shell, size and density do not close without further assumptions.
- A-02: a ten-fold stiffening is not shown to come from the spheres (Guth–Gold gives about four [C-003]).
- A-03: no strain series for the 15 % onset.
- A-05, A-06: bulk behaviour and sphere survival are not quantified.
- A-07: EDX data unavailable; not a surface-sensitive test.
- B-05: the rebonded tape loses about 55 %, not 45 %.
- B-06: rebonded adherence is at most 1.8 kJ/m², not "several".
- B-07: l_s falls with velocity up to 5 mm/s.
- B-09: side views cannot exclude front fingering.
- C-03, C-04, C-05, C-06: model underestimate, scatter argument, exponent bookkeeping and stability extrapolation.
- D-04: ε_f supports little stretch at very low Γ, but the plotted l_s (2.0–2.7 mm) is not "almost vanishing".
- D-05, D-06: elastica prefactor unstated; suction-length reading depends on the ESI.
- D-09: R_c is 1.6–2.7 times smaller than a0 ε_f and not proportional to it, though both grow.
- D-10: Eq. 16 has its inequality reversed; with the 0.31 prefactor of the Fig. 17c curve the crossover is near 1300, not 2800 J/m².
- D-08, D-11: α falls from about 95° to 50° and l_s/R_c grows from 1.6 to 2.45 above 2000 J/m².
- E-04, E-05, E-06: no tack or shear data; recovery data absent; priority not shown.
- Cosmetic: "400 MPa" should be 400 kPa; Fig. 17a cited for α; strain rates in §2.2 differ from Fig. 8; "more than ten times" exceeds Fig. 8.

## 6. References

Ref. 9 supports its use (read as preprint). Ref. 11, the sole source for backing elasticity and EDX, was not obtained. Other references were checked as records only. Elastic–plastic peel analyses (Kim & Aravas 1988; Kinloch et al. 1994) are not cited; their records were confirmed but they were not read.

## 7. Methods

Sound: constant-angle instrumented peel with side imaging over wide velocity and adhesion ranges; in-situ SEM; rate rescaling within range. Gaps: uncorrected backing plasticity; model input extrapolated beyond data; image metrics without procedure, replicate counts or defined error bars; no volume-strain measurement; no matrix-only or temperature control; ESI not provided with this version.

## 8. What would settle the open questions

The first two would settle the largest problems (there are no Critical findings).

1. Per-point σ(ε), ε_f, l_s, rate and integral behind Fig. 15.
2. Foil yield test and bending-work correction.
3. Matched-Γ peel tests across velocity, chemistry, damage and temperature, with repeats.
4. Volumetric strain or in-situ tomography.
5. A matrix-only or bonded-sphere control.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: debonding leaves large cavities | established |
| A-08: becomes a compressible closed foam | established in part |
| E-01: this transition is the key to high adherence | established in part |
| E-02: large dissipation with integrity | established |
| C-02: EFM predicts high-adherence energy | established in part |
| C-08: no prefactor mismatch | established in part |
| D-01: one shape curve for all parameters | established in part |
| D-02: one image gives adherence | established in part |
| D-03: Time–Temperature–Interface Equivalence | established in part |
| D-07: foaming complete above 2000 J/m² | established in part |
| E-03: framework bridging fracture and cohesive models | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | sphere size, shell and fraction | 1 | Partially Supported | Minor | Low |
| A-02 | ten-fold stiffening attributed to spheres | 2 | Unsupported | Minor | Medium |
| A-03 | debonding onset at 15 % strain | 2 | Unsupported | Minor | Medium |
| A-04 | debonding cavities much larger than the spheres | 1 | Supported |  | High |
| A-05 | same mechanism in the bulk | 2 | Partially Supported | Minor | Medium |
| A-06 | most spheres intact to 450 % | 1 | Partially Supported | Minor | Medium |
| A-07 | EDX found no surface treatment | 2 | Cannot Evaluate | Minor | Medium |
| A-08 | adhesive becomes a compressible closed-cell foam | 2 | Partially Supported | Major | Medium |
| B-01 | rate–temperature rescaling of stress | 1 | Supported |  | Medium |
| B-02 | hysteresis, softening, residual strain | 1 | Supported |  | High |
| B-03 | silanes give three weaker adhesion levels | 1 | Supported |  | High |
| B-04 | adherence energy from F/b | 1 | Partially Supported | Major | Medium |
| B-05 | −45 % and −30 % losses | 1 | Contradicted | Minor | High |
| B-06 | several kJ/m² after rebonding | 1 | Contradicted | Minor | High |
| B-07 | size of debonding region rises with velocity | 2 | Contradicted | Minor | High |
| B-08 | no stick-slip observed | 1 | Supported |  | Medium |
| B-09 | no morphological instabilities | 2 | Partially Supported | Minor | Medium |
| B-10 | stretch rises with velocity, unlike office tapes | 2 | Supported |  | High |
| C-01 | backing stays elastic | 2 | Contradicted | Major | High |
| C-02 | EFM predicts peel energy above 2000 J/m² | 2 | Partially Supported | Major | Medium |
| C-03 | EFM underestimates at weak adherence | 1 | Partially Supported | Minor | Medium |
| C-04 | scatter in Γ is real variation | 2 | Unsupported | Minor | Medium |
| C-05 | rate dependence of Γ exceeds that of stress | 2 | Partially Supported | Minor | Medium |
| C-06 | stable beyond the observed velocities | 2 | Unsupported | Minor | Medium |
| C-07 | thin tapes needed a prefactor of five | 1 | Supported |  | High |
| C-08 | no prefactor mismatch for foam tapes | 2 | Partially Supported | Major | Medium |
| D-01 | one master curve for all parameters | 2 | Partially Supported | Major | High |
| D-02 | one image gives the adherence | 2 | Partially Supported | Major | Medium |
| D-03 | Time–Temperature–Interface Equivalence | 3 | Partially Supported | Major | High |
| D-04 | negligible large-strain zone at low adherence | 2 | Partially Supported | Minor | Medium |
| D-05 | elastica radius describes the initial decrease | 1 | Partially Supported | Minor | Medium |
| D-06 | suction length means near-incompressibility | 2 | Cannot Evaluate | Minor | Medium |
| D-07 | foaming complete above 2000 J/m² | 2 | Partially Supported | Major | Medium |
| D-08 | debonding angle constant near 45° | 1 | Contradicted | Minor | High |
| D-09 | radius scales as fibril extension | 2 | Contradicted | Minor | High |
| D-10 | Euler–Laplace crossover at 2800 J/m² | 2 | Contradicted | Minor | High |
| D-11 | constant aspect ratio | 1 | Contradicted | Minor | High |
| E-01 | transition to foam is the key to high adherence | 2 | Partially Supported | Major | Medium |
| E-02 | dissipation with integrity | 2 | Supported |  | Medium |
| E-03 | framework bridging fracture and cohesive models | 2 | Partially Supported | Major | Medium |
| E-04 | overcomes peel–tack–shear conflict | 2 | Unsupported | Minor | High |
| E-05 | recovery and self-healing | 2 | Cannot Evaluate | Minor | Medium |
| E-06 | first visualisation of the transition | 2 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Chopin et al. 2018 (arXiv:1807.11312) | full_text | confirmed |
| C-002 | Padhye, Parks, Slocum (arXiv:1511.06472) | full_text | confirmed |
| C-003 | Rong et al. (arXiv:1905.09857) | full_text | confirmed |
| C-004 | Kim & Aravas 1988 | metadata | unverified |
| C-005 | Kinloch, Lau, Williams 1994 | metadata | unverified |
| C-006 | Fleury thesis 2019 (ref. 11) | none | unverified |
| C-007 | Villey et al. 2015 (arXiv:1505.05399, ref. 7) | full_text | confirmed |

## Appendix C: Limits of this review

- ESI not obtained: publisher hosts refused or are blocked; HAL blocked. The thesis (ref. 11) was not found.
- The journal version (doi:10.1039/d5sm00518c) was not read; some points may differ there.
- Network policy allowed little beyond arXiv and Crossref; most references were checked as records only.
- Digitised values come from the PDF's vector paths (Figs. 8, 11, 15, 17) or were read from raster panels (Figs. 18, 19, reading uncertainty about ±4° and ±0.01 mm).
- The aluminium yield range and the EDX probe depth are recalled, not verified.
