# Review of "Vanadium Shapes Crystal Morphology, Disorder, and Excitons in Layered MoS2"

| | |
|---|---|
| Paper | arXiv:2612.08789v3 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that CVD MoS2 flakes of more complex shape (triangle, tricorn, six-armed star) carry more vanadium, and follows Raman, PL, surface potential and transport across them. The composition-morphology association, the appearance of V-related and disorder-activated Raman bands, and the strong PL quenching in the measured flakes hold. The emergence of in-plane anisotropy does not: in the polarization series, orientations that are physically identical (-90° and +90°) differ by up to a factor of about 2.4 (in the triangle series), and the MoS2 reference varies with angle about as much as the claimed effect. Several further conclusions (mode softening, energetic disorder, preferential V incorporation, the transport trend) hold only in narrower form, mostly because each rests on one flake or device and on an analysis that does not isolate the stated quantity.

**In plain language.** Adding vanadium while growing very thin molybdenum disulfide crystals goes along with more star-like shapes and much weaker light emission. The claim that the crystal also starts to behave differently along different directions is not supported by the measurements shown. The effects on electrical behaviour are based on one crystal of each kind.

## 2. What the paper establishes

- Flake shape and EDS V/(V+Mo) are associated on the studied substrate (A-01), and ToF-SIMS confirms V on the flakes (A-03).
- MoS2-like bands persist, V-related bands matching the literature appear, and disorder-activated scattering is stronger in the measured tricorn and star (B-01, B-02, B-05, B-06).
- Within the monolayer alloy model, both sublattices' phonon spectra change, mixing energies are positive and the selected cells are stable (C-01, C-02, C-03).
- PL area falls by more than tenfold across the three measured flakes (E-01), with near-linear power dependence in the triangle (E-04).
- The measured star device conducts 15 times less than the tricorn device (G-01); CPD contrast differs in sign between the maps (F-04).
- Done well: ToF-SIMS and EDS limits are stated; Raman processing parameters, PL fit tables, gate currents and hysteresis are all shown, which is what allows the checks below.

## 3. Main problems

### 3.1 Critical

#### I-1: In-plane anisotropy is not established (D-04, D-02, D-03)

Fig. 4, read from the panels (±300 units): triangle A1g parallel is about 8900 at -90° and 3700 at +90°, its E2g 2600 and 1100; these are the same polarization. The triangle is fitted as constant and described as resembling the reference. The tricorn A1g differs by about 2300 between the two ends, as large as its fitted modulation, and its crossed-channel 90° oscillation has the same phase (maxima at ±45°) and similar relative size (18% against 14%) as that of the exfoliated MoS2 reference. The repeated crossed-channel reading disagrees by up to about 20%. The star E2g and V3 are the best case: one smooth rise and fall, ends agreeing within about 5-10% and a flat reference E2g, but one series of one period, with a crossed form that the paper says no symmetric tensor gives. Half-wave-plate retardance error is a known source of non-centrosymmetric profiles [C-005]; drift is another. Each morphology is one flake and one series. The star data may still contain a real effect. A 0-360° series with further repeats and rotation of the flake, next to the reference, would decide it.

![Angle dependence of integrated Raman areas for four samples](figures/fig4_angles.png)

*Compare the two ends of each curve in panels (b) and (f): -90° and +90° are the same orientation. From Fig. 4 of Delfino et al., arXiv:2612.08789v3; cropped to panels (a)-(h).*

### 3.2 Major

#### I-2: The 8 cm-1 softening is not shown to be a mode shift (B-03)

Positions are spectral maxima of an overlapping band. In Fig. 2a one triangle already has a component near 375 cm-1 beside one near 384 cm-1, and the tricorn a shoulder there; in the star that component is the maximum. The calculated strongest peak in this region does not move with x (Fig. 2c), so the strain explanation (B-04, minor) has little support. Consistent multi-peak fits on several flakes would settle it.

#### I-3: Phase assignment rests on non-discriminating evidence (B-08, H-01)

The shared polarization behaviour of E2g and V3 comes from abutting integration windows on overlapping bands and an angle dependence that is itself in doubt; no VS2 calculation or structural probe is given. Some V very probably sits in the MoS2 lattice, but "strong evidence" for a Mo-V-S alloy at these fractions is not shown. STEM-EELS or XPS with diffraction would settle it.

#### I-4: The PL tail energy restates the fitted LX band (E-05)

The fitted window lies on the low side of the LX Gaussian. From the Table S1 widths and centres the local slope gives 33, 85 and 86 meV, close to the reported 35±1, 73±12 and 69±14 meV. The SI says Etail describes the observed profile, so it adds no evidence beyond the width. The broader LX band in tricorn and star is the evidence for more inhomogeneity; there is no independent tail measurement and no increase from tricorn to star.

#### I-5: Causal and spatial conclusions outrun the design (H-02, H-05, F-02, F-03)

All shapes come from one growth with no V-precursor series and no V-free CVD control, so association does not show that V shapes the crystals or that structural change causes the PL changes. Raman and CPD maps show directional contrast, but its correlation with topography is judged by eye and no map measures V. Spatial composition mapping and a controlled growth series would settle these.

#### I-6: Transport trend from one device per type (G-03, G-04)

One contact pair on one tricorn and one star cannot separate composition from contacts and geometry. The paper says the ratio is not an intrinsic conductivity ratio, but the abstract and conclusions attribute the reduction to V. Both show a negative gate slope, consistent with acceptor-like behaviour, but the change in the star is 0.6 pA while gate current reaches tens of pA: a 0.5% share of the leakage rise (read from Fig. S9, about 50 pA) would remove the difference between 16.4% and 10.2%. In the tricorn, the hysteresis suggests leakage is too small to explain the slope.

## 4. Minor and cosmetic points

- A-02: EDS values have flake scatter only; no quantification procedure.
- A-04: one thickness profile supports "comparable thicknesses".
- B-04: strain attribution untested.
- B-07: ref 14 gives VS2 peaks at 263, 304, 379 cm-1, not 322.
- B-09: Fig. 4 caption says LA(M) is absent in triangles; Fig. 2a shows it in one.
- C-04, C-05: no VS2 calculation; bond lengths without a table.
- D-01: the reference A1g varies with angle.
- E-02, E-03: the star is fitted with a different model.
- E-06: static origin not isolated from overlapping transitions.
- E-07: PL spot is 1 µm in Methods, 5 µm in the SI.
- F-01: resemblance of Raman and AFM maps not quantified.
- G-02: conductances are 0.556±0.003 nS in the text, 0.55753±0.00035 nS in Table S3.
- H-03: the Miao edge-energy result could not be checked.
- H-04: segregation is a calculated tendency, not an observation.
- H-06: no result isolates spatial distribution.
- Wording: the SI calls the angular-profile figure S8 in the main text (it is S7); Table S1 refers to a scaling "described above" that is not described; "investiagating", "intensitfy", "corelation", "structrual".

## 6. References

Refs 3, 5, 4, 7, 15 support their uses (full text). Refs 12 and 22 support them on the abstract. Ref 14 supports 379 cm-1 but not 322 cm-1. Refs 9 and 13 were read in abstract only, which does not settle the specific statements attributed to them. No correction or retraction notice was found on the checked records of the paper's references. Cheng et al., cited by this review, has a 2022 Author Correction that was not read.

## 7. Methods

Composition is semi-quantitative with no structural probe; Raman positions and areas come from maxima and fixed windows; the polarization series has no rotation check or second flake, and its closure and repeat points disagree in several bands; the PL tail fit sits inside the LX band; spatial correlation is visual; transport has one device per type. Processing parameters, fit tables and leakage data are disclosed. No data or code statement.

## 8. What would settle the open questions

1. (Resolves the Critical finding) Polarization series over 0-360° with several repeats, rotated flake and retardance-checked optics, on several flakes per morphology.
2. STEM-EELS or XPS plus diffraction per morphology; spatial V mapping.
3. Multi-peak Raman fits across many flakes.
4. A V-precursor growth series with a V-free CVD control.
5. Several devices per morphology with settled gate steps and leakage monitoring.
6. PLE or absorption measurement of band tails.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: morphology tracks V fraction | established |
| H-05: V shapes morphology | established in part |
| C-01: both sublattices affected | established |
| B-02: enhanced disorder scattering | established |
| D-04: emergence of in-plane anisotropy | not established |
| E-01: strong PL quenching | established |
| E-05: increasing energetic disorder | established in part |
| H-02: structure causes PL changes | established in part |
| F-02: directional variations correlate with topography | established in part |
| F-03: preferential V incorporation | established in part |
| G-03: V reduces conductance | established in part |
| G-04: increasingly pronounced gate response | established in part |
| H-01: Mo-V-S alloy | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Morphology tracks V fraction | 2 | Supported | none | Medium |
| A-02 | EDS values | 1 | Partially Supported | Minor | Medium |
| A-03 | ToF-SIMS presence of V | 1 | Supported | none | High |
| A-04 | Flake thickness | 1 | Partially Supported | Minor | Medium |
| B-01 | MoS2 modes persist | 1 | Supported | none | High |
| B-02 | Disorder-activated scattering grows | 1 | Supported | none | Medium |
| B-03 | 8 cm-1 E2g softening | 2 | Unsupported | Major | Medium |
| B-04 | Cause of softening | 2 | Unsupported | Minor | Medium |
| B-05 | V1 assignment | 1 | Supported | none | High |
| B-06 | V2 and V3 | 1 | Supported | none | High |
| B-07 | VS2 frequencies | 1 | Cannot Evaluate | Minor | Medium |
| B-08 | Alloy rather than VS2 from polarization | 2 | Unsupported | Major | Medium |
| B-09 | Caption: LA(M) absent in triangles | 1 | Contradicted | Minor | High |
| C-01 | Both sublattices affected | 1 | Supported | none | High |
| C-02 | Positive mixing energies | 1 | Supported | none | High |
| C-03 | Dynamical stability | 1 | Supported | none | Medium |
| C-04 | States near V peaks imply alloy | 2 | Partially Supported | Minor | Medium |
| C-05 | Bond lengths | 1 | Cannot Evaluate | Minor | Medium |
| D-01 | Reference follows selection rules | 1 | Partially Supported | Minor | High |
| D-02 | Tricorn A1g and LA(M) anisotropy | 2 | Partially Supported | Major | Medium |
| D-03 | Star E2g and V3 180° periodicity | 2 | Partially Supported | Major | Medium |
| D-04 | Emergence of in-plane anisotropy | 2 | Unsupported | Critical | Medium |
| D-05 | Crossed 180° period not tensorial | 1 | Supported | none | High |
| E-01 | Order-of-magnitude PL quenching | 1 | Supported | none | Medium |
| E-02 | B share increases | 1 | Partially Supported | Minor | High |
| E-03 | LX blueshift and broadening | 2 | Partially Supported | Minor | Medium |
| E-04 | Linear power law | 1 | Supported | none | Medium |
| E-05 | Tail energy and disorder | 2 | Partially Supported | Major | Medium |
| E-06 | Static origin of broadening | 2 | Partially Supported | Minor | Medium |
| E-07 | PL spot size | 1 | Contradicted | Minor | High |
| F-01 | Raman maps resemble AFM | 1 | Partially Supported | Minor | Medium |
| F-02 | Directional variations correlate with topography | 2 | Partially Supported | Major | Medium |
| F-03 | Preferential V incorporation | 2 | Partially Supported | Major | High |
| F-04 | CPD contrast sign | 1 | Supported | none | High |
| G-01 | 15-fold conductance ratio | 1 | Supported | none | High |
| G-02 | Conductance uncertainties | 1 | Contradicted | Minor | High |
| G-03 | V restricts transport | 2 | Partially Supported | Major | High |
| G-04 | Stronger acceptor-like gate response | 2 | Partially Supported | Major | Medium |
| H-01 | Alloy formation | 2 | Partially Supported | Major | Medium |
| H-02 | Structure causes PL changes | 2 | Partially Supported | Major | Medium |
| H-03 | Miao DFT citation | 1 | Cannot Evaluate | Minor | Low |
| H-04 | Segregation and coexisting regions | 2 | Partially Supported | Minor | Medium |
| H-05 | V shapes morphology | 2 | Partially Supported | Major | Medium |
| H-06 | Control of spatial distribution | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zou et al. 2021 | full_text | confirmed |
| C-002 | Zheng et al. 2023 | full_text | confirmed |
| C-003 | Li et al. 2019 | full_text | confirmed |
| C-004 | Mignuzzi et al. 2015 | abstract | confirmed |
| C-005 | Liu et al. 2024 | abstract | confirmed |
| C-006 | Huang et al. 2026 | full_text | confirmed |
| C-007 | Li et al. 2021 | full_text | confirmed |
| C-008 | Lee et al. 2010 | full_text | confirmed |
| C-009 | Miao et al. 2024 | abstract | unverified |
| C-011 | Wang et al. 2021 | abstract | unverified |
| C-012 | Newbury and Ritchie 2015 | abstract | corrected |
| C-013 | Cheng et al. 2022 | full_text | confirmed |

## Appendix C: Limits of this review

Refs 9 and 13 read in abstract only (publisher refused or unreachable). Refs 12 and 22 read in abstract only. Preprint versions were read for refs 3, 4 and 15, and for Cheng et al. Other cited references were checked for their record only or not at all. Values read from figures carry the stated reading uncertainties; raw data were not available. The checklist benchmark items marked unverified judgement have no source.
