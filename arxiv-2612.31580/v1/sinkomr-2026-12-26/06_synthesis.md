# Review of "Deterministic real-space phase recovery and gigashot optical endurance of polar vortices"

| | |
|---|---|
| Paper | arXiv:2612.31580v1 |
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

The paper images polar-vortex stripes in PbTiO3/SrTiO3 membranes with pulsed electrons, analyses one vortex dislocation and one domain wall, and follows the fringes under 343 nm pumping. The imaging itself holds: 10 nm fringes, a dislocation and walls are resolved, the Fourier peaks vanish at +20 ps, and no contrast trend is seen over 4.8 × 10^9 pulses in one field. No finding removes a headline claim outright, but three central readings must be narrowed. The strain lobes differ from the Volterra model in shape, not in being smaller. No fringe position is ever compared between images, so recovery "at the same nanometer positions" is not measured. No suppression is shown at the fluence used for the endurance run. The first matters most, because the abstract's wording suggests a smaller strain field than the paper's own maps show.

**In plain language.** The authors filmed tiny swirl patterns of electric polarization with an electron microscope while hitting them with laser pulses. The patterns can be seen, and they are still there after billions of pulses in the one spot studied. The data do not show that the pattern comes back to exactly the same place, or that the strain around the flaw studied reaches less far than ordinary elasticity would predict.

## 2. What the paper establishes

- A-01, B-01: pulsed-beam imaging resolves ~10 nm fringes, two orthogonal variants and a terminating fringe with winding −1.
- A-02: the second harmonic behaves like diffraction contrast.
- B-04: at one dislocation, lobe width-to-reach ratios are 1.0–1.3 for thresholds of 8–15%, below the isotropic Volterra model's 1.46–1.58.
- B-06: ref. 15 supports the statement on Volterra elasticity in magnetic skyrmion lattices.
- B-08: the wall analysed is no wider than about the 20 nm filter resolution.
- C-01: image Fourier peaks fall by 95% or more between −65 and +20 ps at 0.75 mJ/cm². Matching tiles by background brightness is a sound control against bend-contour motion.
- D-01, D-02, D-05: both variants and their walls appear in the same places at three fluences, within the ~14 nm filter.
- E-01, E-07: no trend in contrast, period or angle over 4.8 × 10^9 pulses, to about 10%.

No neural-network denoising is used, the block-bootstrap and autocorrelation-robust intervals are appropriate, and the supplement states several limits (the isotropic-vortex fit, the debiased intervals) plainly.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The strain lobes differ in shape from elasticity, but are not shown to be more compact (B-03, B-02, B-05, B-07)

The compactness argument uses the ratio of lobe width to lobe length. That ratio is lower than the isotropic Volterra model's, so the lobes are less flared sideways, and this narrower statement stands. Read in absolute size from Extended Data Fig. 3 (±1 nm), however, the compressive lobe is 5–13% narrower and 13–29% longer than the model's, and the tensile lobe is 15% wider and 79% longer at 10% strain and unbounded within 40 nm at 6%. The low ratio comes mainly from a longer reach. The tensile strain is still about 6% at 40 nm, above the 5.4% noise floor, so "decays within one to two periods" holds sideways and on the compressive side only. The supplement says a phase vortex with no screening length matches the ratios equally well, so no screened regime follows. The attribution to deformability and screening rests on simulations of skyrmion lattices, a different texture.

![Experimental and Volterra strain maps](figures/ed3ab.png)

*Compare the dashed (6%) and solid (10%) contours in a (experiment) and b (Volterra). From Extended Data Fig. 3 of Chen et al., arXiv:2612.31580v1; cropped to panels a and b and downscaled.*

What would resolve it: contour areas or radial decay lengths after a documented background subtraction, for several dislocations, with a sweep of the elastic model.

#### I-2: Recovery at the same positions is inferred from visibility, not measured (C-05)

Fringes visible in a 10-minute stroboscopic average rule out fully random re-placement. They do not give the fraction of cycles or volume that returns in register, or the position jitter. With visibility V = exp(−2π²s²/L²) and L = 9.7 nm (calculation), a jitter of 2 nm rms still leaves 43% of the contrast and 3 nm leaves 15%. The unpumped amplitude of the same field is not reported, and no phase map is compared between any two images. A pattern that is never fully destroyed, held by pinned seeds, would look the same.

#### I-3: The +20 ps loss and the endurance "cycling" each lack a needed control (C-02, E-03)

At +20 ps no static feature is shown to remain sharp. Electrons emitted by a pumped surface can act as a lens in an ultrafast microscope [C-001, a copper study at much higher fluence], so blur is an untested alternative to loss of polarization order. Separately, the 4.8 × 10^9-pulse run is at 0.20 mJ/cm² and t = −2.5 ps only, and no post-pump image at that fluence shows that anything is suppressed.

#### I-4: Endurance is shown for one field, not for membranes in general (E-04)

The run covers one field of one membrane at one fluence, with no unpumped image before or after, so damage in the first 10^8 pulses would not show as a trend. The data establish no trend in that field over 4.8 × 10^9 pulses. The membrane sits on 20 nm Si3N4, which the Methods state as their meaning of "freestanding".

#### I-5: The late-run domain wall leaves the noise band (E-05)

In Fig. 5d the contour for groups 15–20 runs outside the shaded band over part of its length. The supplement puts its offset at about 35 nm, against a noise median of 16 nm. The first 200 minutes agree within 4.3 nm.

![Fig. 5d wall contours](figures/fig5d.png)

*Follow the dotted contour between y = 230 and 300 nm. From Fig. 5d of Chen et al., arXiv:2612.31580v1; cropped and downscaled.*

#### I-6: The stack behind the defect analysis is not the raw data, and the step is not described (A-05)

For the same acquisition the Bragg signal-to-noise ratio is 1,709 in the 16-bit stack and 69.7 in the raw frames. An "ImageJ 16-bit stack pre-conditioning" is mentioned and not defined. Camera corrections described for raw frames may explain part of this, but the paper does not say so. The period and winding number survive on raw data; the strain lobes and wall width are not shown from it.

## 4. Minor and cosmetic points

- A-06: 0.125 e−/pixel per frame corresponds to about 5 electrons per packet, not ~130.
- A-03: UEM Bragg SNRs are about half (q1) and a fifth (2q1) of TEM values.
- A-04: a split single frame does not establish 6.7 nm resolution.
- B-09: the non-Volterra result is from simulated polar skyrmion lattices (ref. 14, restated by ref. 15), not vortex stripes.
- E-02: "within a few percent" should read about 10%: the noise-corrected intervals are −10.6 to +6.5% and −10.2 to +4.5%.
- C-03: a flat baseline bounds only a strong diffuse ring.
- C-04: the "uniform" 76% reduction ranges from 50 to 81% across strata.
- D-03: Variant A contrast falls 42% between the lowest and higher fluences.
- D-04: the paper's own local fluence (2F) reaches 1.2–1.5 mJ/cm², at the lower restructuring value of ref. 23.
- E-06: 0.12 nm drift over 400 min rests on zero-shift correlations; a specimen fiducial is needed.
- F-01, F-02, F-03: the fatigue comparison is untested; the films are Si3N4-supported; the outlook is undemonstrated.
- The delay is given as tag −1,585.0 ps and file name "-1555ps"; the 30 ps difference is not explained.

## 6. References

Refs. 1, 6, 11 and 23 support their use. Ref. 15 supports the statement on magnetic skyrmion lattices; "stiff" simplifies its account, since cores deform strongly. Refs. 14, 12 and 19 were read as abstracts; 13 supports its use (abstract). Refs. 1, 6, 11, 15 and 23 were read as repository or preprint copies. No retraction was found on the checked records; ref. 1 has a corrigendum [C-011] and ref. 11 a correction [C-012], whose texts were not obtained. Relevant and not cited: work on transient lensing in ultrafast electron microscopy [C-001].

## 7. Methods

GPA forward-modelling through the same filter is good practice; the chosen metric (aspect ratio) does not measure compactness. The recovery design has no pristine reference. No temperature is estimated: an order-of-magnitude steady-state calculation (speculative, with assumed conductivity and window size) allows tens to hundreds of kelvin at 200 kHz. Processing mixes three data types with one undescribed step. Every result comes from single fields. Data and code are promised on publication.

## 8. What would settle the open questions

1. (Resolves I-1.) Radial or area measures of data and models after background subtraction, on several dislocations.
2. Laser-off, −65 ps and +20 ps images of one field with phase-difference maps (I-2).
3. A static sharpness target at +20 ps, and a +20 ps image at 0.20 mJ/cm² (I-3).
4. Unpumped images before and after an endurance run on a second field (I-4).
5. Drift from a fiducial and the late-block wall re-examined against tilt (I-5).
6. The defect analysis repeated on raw frames, with the pre-conditioning described (I-6).
7. An estimate or measurement of specimen temperature at 200 kHz.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: vortex pairs, dislocations and walls resolved | established |
| B-02: strain decays within one to two periods | established in part |
| B-03: more compact than a Volterra dislocation | established in part |
| B-08: walls sharp to within ~20 nm | established |
| C-01: >95% peak suppression within 20 ps | established |
| C-05: same-position recovery across >10^8 cycles | established in part |
| E-01: no measurable contrast decay over 4.8 × 10^9 pulses | established |
| E-04: gigashot stability of vortex order in freestanding membranes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | real-space resolution of vortex fringes, dislocations and walls | 2 | Supported | none | High |
| A-02 | second harmonic as diffraction contrast | 1 | Supported | none | Medium |
| A-03 | UEM against thermionic TEM | 1 | Partially Supported | Minor | High |
| A-04 | 6.7 nm resolution | 2 | Unsupported | Minor | Medium |
| A-05 | the 16-bit stacks as lossless data | 1 | Partially Supported | Major | Medium |
| A-06 | electrons per packet at 10 kHz | 1 | Contradicted | Minor | High |
| B-01 | phase singularity at the termination | 1 | Supported | none | High |
| B-02 | range of the strain around the dislocation | 2 | Partially Supported | Major | High |
| B-03 | more compact than a Volterra dislocation | 3 | Partially Supported | Major | High |
| B-04 | aspect ratios near unity | 2 | Supported | none | Medium |
| B-05 | screened regime and penetration length | 3 | Partially Supported | Major | High |
| B-06 | magnetic skyrmions and stiff internal modes | 2 | Supported | none | Medium |
| B-07 | deformability and screening as the cause | 3 | Unsupported | Major | Medium |
| B-08 | sharp domain walls | 2 | Supported | none | High |
| B-09 | cited non-Volterra elasticity | 1 | Partially Supported | Minor | Medium |
| C-01 | peak suppression at +20 ps | 2 | Supported | none | Medium |
| C-02 | the loss as intrinsic suppression of vortex order | 3 | Partially Supported | Major | Medium |
| C-03 | no labyrinth or orientational scrambling | 2 | Partially Supported | Minor | Medium |
| C-04 | uniform 76% amplitude reduction | 2 | Partially Supported | Minor | High |
| C-05 | deterministic recovery at the same positions | 3 | Partially Supported | Major | High |
| D-01 | both variants resolved at three fluences | 1 | Supported | none | High |
| D-02 | wall positions across fluences | 2 | Supported | none | Medium |
| D-03 | no progressive thermal depolarization | 2 | Partially Supported | Minor | Medium |
| D-04 | below the restructuring fluences | 2 | Partially Supported | Minor | Medium |
| D-05 | excitation through the stack | 1 | Supported | none | Medium |
| E-01 | no measurable decay | 2 | Supported | none | Medium |
| E-02 | drift bounded within a few percent | 2 | Partially Supported | Minor | High |
| E-03 | the series as suppression and recovery cycling | 3 | Unsupported | Major | High |
| E-04 | gigashot stability of polar-vortex order in freestanding membranes | 3 | Partially Supported | Major | Medium |
| E-05 | wall inside the shot-noise band throughout | 2 | Contradicted | Major | High |
| E-06 | 0.12 nm net drift | 2 | Unsupported | Minor | Low |
| E-07 | variants unchanged in the three blocks | 1 | Supported | none | High |
| F-01 | circumventing electrical fatigue pathways | 2 | Partially Supported | Minor | Medium |
| F-02 | membranes without structural support | 1 | Partially Supported | Minor | High |
| F-03 | extension to other textures | 1 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zandi et al. (2020) | full_text | confirmed |
| C-002 | Kasai et al. (2026) | full_text | corrected |
| C-003 | Kasai et al. (2024) | abstract | confirmed |
| C-004 | Zajac et al. (2024) | full_text | confirmed |
| C-005 | Stoica et al. (2024) | full_text | confirmed |
| C-006 | Stoica et al. (2019) | full_text | confirmed |
| C-007 | Ma et al. (2026) | abstract | confirmed |
| C-008 | Fan et al. (2026) | abstract | confirmed |
| C-009 | Yadav et al. (2016) | full_text | confirmed |
| C-010 | Dimos et al. (1996) | abstract | confirmed |
| C-011 | Yadav et al., corrigendum (2016) | metadata | unverified |
| C-012 | Stoica et al., correction (2024) | metadata | unverified |
| C-013 | Hÿtch et al. (1998), ref. 29 | metadata | unverified |
| C-014 | Pershan (1974), ref. 33 | metadata | unverified |
| C-015 | Brener & Marchenko (1999), ref. 34 | metadata | unverified |
| C-016 | Rijal et al. (2024), ref. 35 | metadata | unverified |
| C-017 | Gudbjartsson & Patz (1995), ref. 42 | metadata | unverified |

## Appendix C: Limits of this review

- Raw data, scripts and CSV files are not available, so no processing was rerun.
- Sizes read from figures carry ±1 nm (ED Fig. 3) and ±10 nm (Fig. 5d).
- Refs. 12, 13, 14 and 19 were read as abstracts only; refs. 33, 35 and 42 [C-014, C-016, C-017] were not opened; the corrigendum to ref. 1 and the correction to ref. 11 were not obtained.
- The GPA and smectic references [C-013, C-014, C-015] were not opened; method-practice statements without a citation id are the reviewer's unverified judgement.
- Web searches also listed copies or summaries of the paper itself on aggregator sites; none was opened, and no earlier review was consulted.
