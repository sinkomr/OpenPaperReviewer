# Review of "High-speed volumetric measurement in transparent soft solids with application to fracture"

| | |
|---|---|
| Paper | arXiv:2612.35691v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a scanned light-sheet microscope joined to a small tensile stage, with particle tracking, surface reconstruction and a time-skew correction, and shows it on a crack in a polyacrylamide gel. The apparatus exists and produces 3D data, the sensor calibrations are shown, and static rigid translations are tracked to about 10 um. The dynamic side is where the evidence is thin: no crack speed, frame time or force record accompanies the fracture data, the time-skew correction is never tested on a moving target, and the energy densities rest on a modulus of 20 kPa whose measurement is not described while cited works give about 30 to 35 kPa for the same recipe.

**In plain language.** The authors built a fast 3D microscope that watches a transparent gel crack. It works as an instrument and measures still displacements well. The paper does not yet show how fast a crack it can follow, or how accurate its energy maps are.

## 2. What the paper establishes

- An integrated scanned light-sheet and tensile platform was built (A-01), with two image contrasts for surface and particles (A-04) and 80-slice stacks every 20 ms by its settings (A-03).
- The LVDT, force sensor and magnetic background are calibrated with shown curves and a measured noise level (B-01 to B-04).
- The localization study is a clear piece of work: Gaussian refinement removes most pixel locking (C-07, C-10).
- Static translation gives median |det F - 1| of 1.4 % (C-05).
- The time skew of sequential scanning is correctly identified (D-01), and reference mapping follows from the tracking (E-05).
- Three states of an advancing crack are reconstructed with surface, particle displacements and point values of W (E-01, in that narrower form).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The dynamic capability has no time base (A-02, E-01, E-02)

Fig. 8 has three snapshots without times, loads or a crack speed, and no other result gives them. The rate claim rests on the settings (20 ms per volume) with no comparison, field of view or voxel size. This gel's Rayleigh speed is about 5.5 m/s [C-004]. By estimate, five volumes across a roughly 2 mm field need a front slower than about 2 cm/s, so what "rapid" means here matters. No deformation field is shown, although the abstract lists one. Resolve with front position against time, the number of fracture runs, field of view and voxel size.

#### I-2: No mechanical data for the dynamic phase (E-03)

Sec. 4 says the platform gives mechanical response during dynamic processes. Sec. 2.4 and Fig. 4 log force and gauge only in the pauses of the static mode, and no fracture force is reported. Resolve with time-aligned force and gauge traces, or limit the statement to the static regime.

#### I-3: Energy densities without an error estimate (E-04)

Eq. 8 assumes incompressibility but the measured F is not constrained to it. To first order W = mu (det F - 1) (calculation, in E-04), so the static det(F) errors of Fig. 7 correspond to about 0.3 kJ/m^3 (median) and 1.0 kJ/m^3 (95th percentile) at 20 kPa, of either sign, on a map scaled 0 to about 12 kJ/m^3. The rise near the tip exceeds this; weaker features may not. Resolve by applying Eq. 8 to the translation data, or using the isochoric invariant, and by stating the modulus uncertainty.

#### I-4: Modulus and mechanical benchmark (B-05, B-06, B-07)

The Fig. 6 caption calls mu = 20 kPa independently measured; no measurement is described. Cited works give 35.2 +/- 1.4 kPa [C-002], E = 105.6 kPa [C-003], E of about 90 kPa [C-004] and use 35 kPa [C-001] for this recipe. The gel here may well be softer (the index-matching solvent is not named), but then the agreement in Fig. 6b cannot be weighed: it tests force, area, gauge and modulus only together. The promised comparison of particle-tracked local stretch with the LVDT stretch is not reported. Resolve with the modulus data, sample dimensions, the reference loads and a local-against-LVDT stretch plot.

#### I-5: Motion correction untested (D-02)

Eq. 12 is correct for uniform motion within a stack period. All benchmarks are static, and no corrected and uncorrected fracture data are compared. Resolve with a moving target imaged in dynamic mode.

#### I-6: Translation benchmark narrower than stated (C-01)

The benchmark covers static rigid motion only. Digitizing Fig. 5b gives departures up to about 10 um and slopes of 0.956 +/- 0.010 (x), 1.002 +/- 0.011 (y) and 0.962 +/- 0.016 (z); the "true" displacement's accuracy is not given. F is judged through det(F) alone, for one data set. Resolve with residuals, stage accuracy and component-wise errors.

## 4. Minor and cosmetic points

- No PSF width or sheet thickness is given (A-05).
- One tensile test lies about 16 % above the neo-Hookean line at its largest stretch (B-08).
- Translation agreement is to about 10 um (C-02) and was tested to about 200 um, while fracture displacements reach 400 um (C-03).
- Fig. 7a shows negative det(F) - 1 on the left and positive on the right (C-04).
- det(F) is a partial measure of the noise floor (C-06).
- "Does not improve PL" holds for x and y, not z (C-08); the chosen setting keeps fewer particles than unfiltered (5,7,7) (C-09).
- Link reliability is asserted (C-11); the 10 um neighbour filter might remove real near-surface gradients (C-12, low confidence).
- Surface correction by interpolating distance fields is untested (D-03); the sign of d differs between App. G and Fig. 17.
- The advance over the quasi-static version is speed, not quantitative 3D fields as such (F-03).
- [28] is a wetting study cited in a sentence about crack reconstruction (F-02). References [4] and [17] print "???", and [7] drops "van" from the first author's name.
- No data or code statement.

## 6. References

[34], [42], [30], [46], [48] and [51] support their uses; [28] supports in part. All were read as open copies (versions in the deep-dive files); [51] was reached at abstract level, with only excerpts and summaries of its body. [42], [30], [34], [46] and [48] carry a modulus different from the paper's.

## 7. Methods

Sound: the sensor calibrations, the localization sweep and the static null test. Gaps: optical parameters, link statistics, component errors and W uncertainty, motion-correction validation, modulus documentation, replication of the fracture run, and data availability.

## 8. What would settle the open questions

1. Crack-front position and frame times for the fracture sequence, with force and gauge on the same clock (the first two, with item 2, settle most Major points).
2. The modulus measurement, solvent, sample dimensions and force-sensor reference loads.
3. A moving target through the dynamic pipeline, with and without correction.
4. W and each component of F computed on the translation data.
5. Particle-tracked stretch against LVDT stretch.
6. Residuals for Fig. 5b with stage accuracy.
7. Data and code release.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: The integrated platform | established |
| A-02: Volume rate beyond conventional imaging | established in part |
| B-05: Tensile benchmark verifies force and displacement | established in part |
| C-01: Translation benchmarks validate tracking | established in part |
| E-01: Fields resolved during crack propagation | established in part |
| E-03: Mechanical response during dynamic processes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The integrated platform | 1 | Supported | none | High |
| A-02 | Volume rate beyond conventional imaging | 2 | Partially Supported | Major | Medium |
| A-03 | 80 slices per 20 ms volume | 1 | Supported | none | Medium |
| A-04 | Two contrast channels | 1 | Supported | none | High |
| A-05 | Resolution from the PSF | 1 | Unsupported | Minor | High |
| B-01 | Force sensor is linear | 1 | Supported | none | Medium |
| B-02 | LVDT calibration | 1 | Supported | none | High |
| B-03 | Force noise | 1 | Supported | none | High |
| B-04 | Magnetic background force | 1 | Supported | none | High |
| B-05 | Tensile benchmark verifies force and displacement | 2 | Partially Supported | Major | Medium |
| B-06 | Independently measured modulus | 2 | Unsupported | Major | High |
| B-07 | Local against average stretch and stress | 2 | Unsupported | Major | High |
| B-08 | Neo-Hookean description | 1 | Partially Supported | Minor | High |
| C-01 | Translation benchmarks validate tracking | 2 | Partially Supported | Major | Medium |
| C-02 | Close agreement in three directions | 1 | Partially Supported | Minor | Medium |
| C-03 | Resolves motion at the fracture scale | 1 | Partially Supported | Minor | High |
| C-04 | No systematic bias in det(F) | 1 | Partially Supported | Minor | Medium |
| C-05 | Error percentiles | 1 | Supported | none | High |
| C-06 | Noise floor of local kinematics | 2 | Partially Supported | Minor | Medium |
| C-07 | Gaussian refinement reduces pixel locking | 1 | Supported | none | High |
| C-08 | Mass threshold does not improve PL | 1 | Partially Supported | Minor | High |
| C-09 | Chosen setting retains more particles | 1 | Partially Supported | Minor | High |
| C-10 | Final localization metrics | 1 | Supported | none | High |
| C-11 | Adjacent-stack links are reliable | 1 | Unsupported | Minor | Medium |
| C-12 | Neighbour filter preserves deformation | 2 | Unsupported | Minor | Low |
| D-01 | Sequential scan skews times | 1 | Supported | none | High |
| D-02 | Particle motion correction | 2 | Partially Supported | Major | High |
| D-03 | Surface motion correction | 2 | Partially Supported | Minor | Medium |
| E-01 | Fields resolved during crack propagation | 2 | Partially Supported | Major | High |
| E-02 | Rapid crack evolution resolved | 2 | Partially Supported | Major | High |
| E-03 | Mechanical response during dynamic processes | 2 | Partially Supported | Major | High |
| E-04 | W as a quantitative field | 2 | Partially Supported | Major | Medium |
| E-05 | Mapping to the reference configuration | 1 | Supported | none | Medium |
| F-01 | Conventional 3D imaging is slow | 1 | Supported | none | Low |
| F-02 | Volumetric crack measurements exist | 1 | Partially Supported | Cosmetic | High |
| F-03 | Advance over existing methods | 2 | Partially Supported | Minor | Medium |
| F-04 | Hydrogel used widely | 1 | Supported | none | High |
| F-05 | Relevance beyond fracture | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wei and Kolinski, Falling through the cracks, arXiv:2507.19406 (cited as PRL 136, 198201, 2026) | full_text | confirmed |
| C-002 | Livne, Bouchbinder, Fineberg, The breakdown of linear elastic fracture mechanics near the tip of a rapid crack, PRL 101, 264301 (2008) | full_text | confirmed |
| C-003 | Wang, Adda-Bedia, Kolinski, Fineberg, How hidden 3D structure within crack fronts reveals energy balance, JMPS 161, 104795 (2022) | full_text | corrected |
| C-004 | Li, Wei, Wang, Adda-Bedia, Kolinski, Crack tip kinematics reveal the process zone structure in brittle hydrogel fracture, JMPS 178, 105330 (2023) | full_text | corrected |
| C-005 | Li, Zubko, Delespaul, Kolinski, 3D characterization of kinematic fields and poroelastic swelling near the tip of a propagating crack in a hydrogel, Int. J. Fract. 248, 221 (2024) | full_text | confirmed |
| C-006 | Benkley, Li, Kolinski, Estimation of the deformation gradient tensor by particle tracking near a free boundary with quantified error, Exp. Mech. 63, 1255 (2023) | abstract | confirmed |
| C-007 | Kim, Heyden, Gerber, Bain, Dufresne, Style, Measuring surface tensions of soft solids with huge contact-angle hysteresis, PRX 11, 031004 (2021) | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited papers were not opened, except [51] (PubMed Central); the others were read as arXiv versions. For [51] only the abstract is counted as read: its body was seen only as excerpts and summaries from a fetch tool.
- [17] and [18] (F-01) were not opened; the judgement rests on general knowledge and has low confidence.
- The index-matching solvent, sample dimensions and raw data are not available, so the modulus question cannot be decided.
- Values from Figs. 5b, 6b and 8 were read or digitized from the rendered PDF.
- No search was made that could establish novelty against all existing high-speed volumetric methods.
