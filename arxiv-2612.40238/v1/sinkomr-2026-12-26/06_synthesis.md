# Review of "Laser Spot Geometry Engineering for In-Situ Stoichiometry Tuning in Pulsed Laser Deposition"

| | |
|---|---|
| Paper | arXiv:2612.40238v1 |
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

The paper reports that changing the laser spot in pulsed laser deposition of SrCuO2 (focused ellipse or projected square) changes a plume emission ratio read as Sr/Cu, and the structure, spectra and resistivity of the films, and it offers a transport model for the two opposite trends. The changes in emission features, XRD intensities and resistivity are measured. That these changes are a tuning of cation stoichiometry is not shown: no film composition was measured. The emission feature used for copper (522.3 nm) sits on a tabulated neutral-strontium line at 522.2 nm, so the "cation-selective" sensor is not established. The model's opposite signs depend on an added strontium parameter and an initial velocity dispersion far below ablation values.

**In plain language.** The authors moved a lens to change the shape of the laser spot and saw that the glow from the plasma and the grown films changed. They say this adjusts the ratio of strontium to copper in the films. They did not measure that ratio, and part of the light they counted as copper is probably from strontium.

## 2. What the paper establishes

- One target and fixed gas and energy settings were used for all films (A-02); the ratio's integration-time scaling cancels (B-06).
- The image-mode fall of the measured feature ratio from 5.3 to 21.3e-2 cm2 is outside the scatter (B-04, in part), with replicated spectra and raw spectra shown.
- Infinite-layer reflections appear for all eight films (C-01); three films show epitaxial lattice contrast (D-02).
- All films are insulating-like (D-08), and the two films labelled Sr-deficient have lower resistivity than the reference (D-09).
- The model's contours are circular in (Lx, Ly), a property of the model (E-05); its Table S1 numbers reproduce in an independent re-implementation.
- Small cation deviations matter in oxides (A-04).
- In the model, mass and radius alone give Sr and Cu different spreading widths (E-02, in part).

## 3. Main problems

### 3.1 Critical

#### I-1: Cation stoichiometry is never measured (A-01, F-01, C-08, D-03)

No RBS, ICP, EDS or XPS composition appears anywhere. "Stoichiometric" and "Sr-deficient" are assigned from emission and XRD. Thickness varies from 3.4 to 46.7 nm at fixed pulse number (Fig. 3a), and oxygen content is not controlled; oxygen was not measured (the O2 pressure was fixed). Both can change SrCuO2 structure [C-006, C-007]. The claim of a stoichiometry actuator, and with it the basis for feedback control, is therefore not shown. Direct Sr/Cu measurement of the films would settle it.

#### I-2: The emission sensor is not shown to be element-selective (B-01, B-02)

The "Cu I 522.3 nm" feature is composite in Fig. 2a. Cu I has lines at 521.82 and 522.01 nm [C-002], and an Sr ablation spectrum lists Sr I at 522.2 nm (and 523.8 nm) [C-001]. After the roughly 1.2 nm offset of the Fig. 2a axis, the neighbouring peak marked Cu I near 527 nm matches Sr I 525.7 nm. The size of the Sr contribution is unknown: the NIST database could not be opened in this run, so line strengths were not compared. No time-resolved signal or composition calibration supports "real-time sensor". Re-fitting with Cu I 510.55 or 578.2 nm, or recording an Sr-only target, would decide it.

### 3.2 Major

#### I-3: A line ratio is read as a number ratio without temperature (B-09)

The upper levels differ by about 1.8 eV (6.19 eV for Cu I [C-002]; about 4.35 eV for Sr I, a recalled value). Then dln R/dln T = -1.8 at kT = 1 eV, so a 14-30 % change in excitation temperature would reproduce the whole 2.25 to 1.34 change [C-014], while fluence varies eightfold. This is an estimate, not a measurement of what happened.

#### I-4: "Opposite responses" and the shape explanation (B-04, B-07)

The focus-mode rise rests on one of four points. The two modes cover separate area ranges, so all eight ratios also fit one function of area that rises and then falls. Equal-area spots of different aspect ratio would separate the two readings.

#### I-5: XRD quantities are not calibrated as composition (C-04, C-06, C-07)

A stoichiometric-looking MBE film is reported with c = 3.48 A [C-005], the value of the paper's most "Sr-deficient" film, and oxygen uptake under ozone gives a longer-c phase [C-006]; the paper's films were grown in O2. The calculated I002/I001 depends strongly on dispersion, Lorentz factor and oxygen occupancy (15.7 to about 50 at full Sr occupancy), and measured values exceed the paper's own curve maximum. XRD and emission correspond at the extremes, not point by point.

#### I-6: Electronic structure and transport do not isolate Sr deficiency (D-05, D-06, D-07, D-10, D-11)

The two Cu L3 EELS maxima differ by about 1.1 eV and are noisy. In XAS, only the image-mode film shows a clear shoulder excess; the focus-mode film, the one compared in EELS, nearly overlaps the reference. The reference film is three times thicker than the other two, carriers are not measured, and oxygen doping (by ozone in [C-006]) can give the same trends. No trend with spot area in electronic properties is measured.

#### I-7: The model's agreement comes from chosen inputs (E-01, E-03)

With alpha_Sr = 1, where only mass and radius differ, the spot-size effect is below 0.01 % (Table S1). alpha_Sr = 14 is chosen; alpha below 1 reverses the signs. The initial velocity of 100 m/s corresponds to 4.5 meV for Sr, while ablation plumes carry electron-volts [C-003, C-004]; at 1-10 km/s the model gives the same sign in both modes for alpha = 14. Even as published, the changes (+1.6 %, -5.6 %) are 7 to 11 times smaller than the measured emission-ratio changes, which the paper's "not a quantitative prediction" allows for but does not test.

## 4. Minor and cosmetic points

- Fluence is computed from the laser setting, not energy at the target (A-03).
- The stated 0.1 nm resolution does not fit Fig. 2d, sampled every 0.27 nm with a line about 1.2 nm wide (B-03). The emission ratio does not use the number.
- Mass and radius give different spreading widths in the model, but the spot-size dependence comes from alpha_Sr (E-02).
- The expectation of greater Sr spreading is not found in the abstracts opened, which report stronger scattering of the lighter species [C-008, C-009]; the paper words it as an expectation (E-04).
- The 21.3e-2 ratio has no visible error bar (B-05).
- Focus-mode c changes of 0.005 A have no uncertainty (C-02); image-mode I002/I001 is not monotonic (C-05).
- "c is largest where fSr/fCu is lowest" is not so in focus mode: the lowest ratio is at 3.1e-2, not 2.7e-2 cm2 (C-03).
- STEM does not cover the 21.3e-2 film (D-01); one O K spectrum per film (D-04).
- "Sr-deficeint" typo in the Fig. 4e legend.

## 6. References

Full text read: [48] (arXiv), which does not support Sr deficiency expanding c; [43] (arXiv; the record carries a correction not read), which supports the caveat on emission; [39] (arXiv), which supports its use. Abstract only: [31] does not support the heavier-species statement; [34], [29], [42] support in part; [25] and [50] support; [21] does not settle the point. Not read: [6], the source of the Sr-content mapping and the most important one for a human to check, and [44].

## 7. Methods

Replicated spectra, raw spectra in the supplement, a published model with stated equations and a sensitivity table, dual EELS with zero-loss alignment and an XAS cross-check are sound practice. The gaps are direct composition, line identification and temperature, matched thickness and oxygen, XRD uncertainties, spectrum repeats and independently fixed model parameters. Data are available on request; code is not offered. See `05_methods.md`.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) and (2).
1. RBS or ICP Sr/Cu of the films at all settings.
2. An Sr-only target in the 521-524 nm window, or re-analysis with isolated Cu I lines.
3. Excitation temperature per setting from several lines.
4. Equal-thickness films, with an oxygen anneal control and Hall measurement.
5. Equal-area spots of different aspect ratio.
6. Measured plume velocities and angular distributions, then the model re-run.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: spot geometry tunes stoichiometry | not established |
| B-01: OES is a cation-selective real-time sensor | not established |
| B-04: opposite emission-ratio trends | established in part |
| C-07: crystal structure follows the same trends | established in part |
| D-11: electronic structure follows the same trends | established in part |
| E-01: simulation reproduces the inversion | established in part |
| F-01: key components for feedback are established | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | laser spot geometry is shown to act as a… | 2 | Unsupported | Critical | Medium |
| A-02 | it enables tuning without target exchange or changes to… | 1 | Supported | none | High |
| A-03 | the average fluence at the target ranged from about… | 1 | Partially Supported | Minor | High |
| A-04 | Even small cation deviations critically alter physical properties | 1 | Supported | none | Medium |
| B-01 | we demonstrate that in-situ OES functions as a cation-selective… | 2 | Unsupported | Critical | High |
| B-02 | The peaks observed at 496.6 and 522.3 nm were… | 2 | Unsupported | Critical | Medium |
| B-03 | The optical resolution, defined as the full width at… | 1 | Contradicted | Minor | High |
| B-04 | fSr/fCu shows an overall increase with spot area in… | 2 | Partially Supported | Major | High |
| B-05 | The data are presented as mean ± standard deviation… | 1 | Partially Supported | Minor | Medium |
| B-06 | the common intensity scaling associated with integration time cancels… | 1 | Supported | none | High |
| B-07 | The opposite trends show that the plume composition is… | 2 | Unsupported | Major | High |
| B-09 | The ratio of the integrated peak intensities, fSr/fCu, serves… | 2 | Unsupported | Major | Medium |
| C-01 | All films retain the infinite-layer SrCuO2 phase across the… | 1 | Supported | none | Medium |
| C-02 | The c-axis lattice parameter exhibits opposite overall trends with… | 2 | Partially Supported | Minor | Medium |
| C-03 | Within each mode, c is largest where fSr/fCu is… | 1 | Contradicted | Minor | High |
| C-04 | Because Sr deficiency expands the c-axis of SrCuO2, a… | 2 | Unsupported | Major | Medium |
| C-05 | It generally increases with spot area in the focus… | 2 | Partially Supported | Minor | High |
| C-06 | The decreasing ratio in the image mode is thus… | 2 | Partially Supported | Major | Medium |
| C-07 | The crystal structure and electronic structure of the deposited… | 2 | Partially Supported | Major | Medium |
| C-08 | the OES and XRD results support a correlation between… | 2 | Unsupported | Major | Medium |
| D-01 | the infinite-layer framework is preserved at the local scale… | 1 | Partially Supported | Minor | High |
| D-02 | All three films show sharp film–substrate interfaces and clearly… | 1 | Supported | none | Medium |
| D-03 | In image mode, the film grown at 5.3 ×… | 2 | Unsupported | Major | High |
| D-04 | the O K-edge pre-peak near 528–529 eV is more… | 2 | Partially Supported | Minor | Medium |
| D-05 | The Sr-deficient film exhibits enhanced spectral weight in the… | 2 | Unsupported | Major | Medium |
| D-06 | X-ray absorption spectroscopy (XAS) shows a weak shoulder peak… | 2 | Partially Supported | Major | High |
| D-07 | Sr deficiency induced by spot geometry enhances the hole-related… | 2 | Unsupported | Major | Medium |
| D-08 | In all films, the resistivity increases with decreasing temperature | 1 | Supported | none | High |
| D-09 | the Sr-deficient films show systematically lower resistivity than the… | 2 | Supported | none | Medium |
| D-10 | consistent with enhanced hole carrier formation through Sr deficiency | 2 | Unsupported | Major | Medium |
| D-11 | The crystal structure and electronic structure of the deposited… | 2 | Partially Supported | Major | Medium |
| E-01 | A collision-mediated plume transport simulation reproduces this inversion through… | 2 | Partially Supported | Major | High |
| E-02 | The simulation captures how Sr and Cu develop distinct… | 2 | Partially Supported | Minor | High |
| E-03 | set to a reference value of 10² m/s, representative… | 2 | Contradicted | Major | Medium |
| E-04 | A longer spot is expected to promote greater lateral… | 2 | Unsupported | Minor | Medium |
| E-05 | the contours form nearly circular arcs around the origin… | 1 | Supported | none | High |
| F-01 | this work establishes the key components for feedback-guided stoichiometry… | 2 | Unsupported | Critical | Medium |
