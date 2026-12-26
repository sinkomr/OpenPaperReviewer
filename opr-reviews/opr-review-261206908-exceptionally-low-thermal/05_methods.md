# Phase 5: Methods deep-dive

## Topic 1: TDTR measurement and fitting

**What the paper does.** Pt (~92 nm) transducer, 80.1 MHz laser, EOM modulation at five frequencies 5.4–12 MHz, phase signal fitted from ~1 to 12 ns with a multilayer diffusion model; Geff and κapp(Si) free, everything else fixed (Sec. 4.2–4.3, Fig. 2b). Frequency-by-frequency fits are averaged. Raw phase data are shown for the 4 nm pair only (Fig. 2b), with good visual fits.

**What standard practice requires.** A statement of every fixed input (spot sizes, Pt κ and heat capacity, film heat capacity), a sensitivity analysis showing which parameters the signal determines, and an uncertainty budget [C-009]. Spot size matters especially for κapp of Si, which depends on it at room temperature [C-008].

**Assessment.** Sound in design: using five modulation frequencies and showing Geff is frequency-independent (B-01) is a good self-consistency test, and the Geff–κapp correlation is examined and the problem sample named (B-05). Gap in disclosure: wavelength, spot sizes, pump power, Pt and SrTiO3 heat capacities and the sensitivity/correlation analysis are not in the main text (SI S3–S4 not supplied); the error bars' origin is not stated.

**Claims affected.** B-01, B-05, F-02, F-08.

**What would close it.** List the fixed inputs and spot sizes; show sensitivity curves and joint confidence regions for Geff and κapp; state how error bars were derived.

## Topic 2: Thickness-series (series-resistor) extraction of film κ and Gd=0

**What the paper does.** 1/Geff vs nominal thickness, line fit: c-SrTiO3 three points, a-SrTiO3 two points (8 nm excluded as partially crystalline) (Sec. 2.3, Fig. 3).

**What standard practice requires.** Several thicknesses per material so linearity and the intercept are tested, measured thicknesses, and uncertainties on slope and intercept; Peng and Wilson used four a-Ge and five a-Si thicknesses plus a wedge [C-001].

**Assessment.** Gap, and the central one. The a-SrTiO3 κ and Gd=0 come from a two-point line, which has no degrees of freedom: slope and intercept are fully anti-correlated and the constancy of the interface term is assumed, not tested (C-05, C-06, C-09). This review's sensitivity estimates (C-05, D-05): Geff error bars alone give κ = 0.265 ± 0.036 W m−1 K−1; ±0.5 nm thickness error gives 0.20–0.33; an interface-resistance difference of 4.1 or 5.4 m2 K GW−1 between the two films would raise κ to κdiff or κmin. For c-SrTiO3 the three-point fit is adequate for "~2".

**Claims affected.** C-02, C-05, C-06, C-09, D-05, E-01, E-05.

**What would close it.** At least four fully amorphous thicknesses (or replicates at 2 and 4 nm), each with TEM/XRR thickness and interlayer thickness, with a fitted uncertainty.

## Topic 3: Sample preparation and characterization

**What the paper does.** MBE growth with a SrSi2 passivation, crystallization anneal for c-films, low-temperature growth for a-films; TEM and diffraction shown for 4 nm films; EDX of interlayer and Pt in SI (Sec. 4.1, Fig. 1b).

**What standard practice requires.** Thickness measured on each film, composition measured on the film, interface width per sample (T-THIN-FILM-GROWTH items 2, 4, 6).

**Assessment.** Growth is described in enough detail to repeat (P-24, sound). Gaps: film thicknesses are nominal (method not stated), composition not reported, interlayer thickness per sample not given, 2 nm films not shown, film density not measured though the κmin calculation needs it (D-02). One film per condition.

**Claims affected.** A-01–A-05, C-05, D-02.

**What would close it.** XRR or TEM thickness and density and interlayer thickness for every sample; composition by XPS or RBS.

## Topic 4: Minimum-conductivity model evaluation

**What the paper does.** CWP and Agne et al. models evaluated with density scaled by 0.75 and velocities scaled by 0.7 (Sec. 2.4).

**What standard practice requires.** Measured or justified inputs, or a sensitivity range.

**Assessment.** Sound as arithmetic: this review reproduced κmin = 0.94 and κdiff = 0.59 for crystal-like velocities scaled by 0.7 (D-01, D-04). The 0.7 factor is unexplained (D-03), but the conclusion is insensitive to it: κmin reaches 0.26 only if velocities are a quarter of those assumed. The paper notes that applying bulk models to thin films is an assumption and argues for it (C-09, C-10).

**Claims affected.** D-01, D-03, D-04, D-05.

**What would close it.** Picosecond-acoustic sound velocity and XRR density of the a-films.

## Topic 5: κapp of the Si substrate

**What the paper does.** Treats κapp as a free fit parameter, compares samples and literature (Fig. 4).

**What standard practice requires.** κapp of Si in TDTR is known to depend on spot size, frequency and the transducer/interface [C-008]; spot sizes and repeat-measurement scatter should be reported, and a bare-substrate reference helps (P-28, P-34).

**Assessment.** Gap. Between-sample differences are mostly near the error bars (F-02); spot size and repeat scatter are not reported; no bare-Si reference; the sample with the largest κapp anomaly is the one with a −0.8 Geff–κapp correlation (F-08). The prior work [C-008] that shows interface-dependent κapp in Si is not cited.

**Claims affected.** F-02, F-03, F-06, F-08, G-02.

**What would close it.** Repeat measurements with stated spot sizes, a Pt/processed-Si reference, and joint confidence regions.

## Topic 6: Statistics, replication and uncertainty

**What the paper does.** One sample per thickness and phase; five-frequency averages with min–max bars; no uncertainty on any derived quantity.

**What standard practice requires.** Uncertainty on each headline quantity with its components (C-UNCERTAINTY); independent replicates for claims that rest on a few samples (T-REPRODUCIBILITY).

**Assessment.** Gap: the headline κ(a) and its comparison with κmin carry no uncertainty and rest on two samples.

**Claims affected.** C-05, C-06, D-05, F-02.

**What would close it.** Combined uncertainties and replicate films.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI "available upon request".

**Assessment.** Gap: SI S1–S5 and Table S2 hold all or part of the evidence for A-01–A-05, B-01, B-04, B-05, D-01, D-04 and D-06.

**Claims affected.** A-02, A-03, A-04, A-05, B-05, D-06.

**What would close it.** Post the SI and the data behind Figs. 2–4 (e.g., in the arXiv record or a repository).

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 7 |
| P-2 | Analysis reproducible | not enough detail to tell | Topics 1, 7 |
| P-3 | One value per quantity | complies | 0.26 text vs ≈0.25 bar (Fig. 3c), ~150 vs ≈157 (Fig. 3b): rounding only |
| P-4 | Derived numbers recompute | complies | C-02, C-05, C-06, D-01, D-04; except penetration depths (B-04) |
| P-5 | Figures match text | complies | B-02, F-01, F-04 |
| P-6 | Separate panels separate data | complies | Fig. 2b c vs a traces differ; Fig. 4a–b curves differ |
| P-7 | Control comparison | departs | no interface-only or replicate reference; C-05, Topic 2 |
| P-8 | Blinding/randomization | not applicable | not expected here |
| P-9 | Alternatives tested | departs | C-04, C-05, D-05, E-01, F-03, F-06, F-08 |
| P-10 | Tier-3 evidence strength | departs | D-05 |
| P-11 | Independent methods | departs | D-05 (TDTR only) |
| P-12 | Conclusions match results | departs | D-05, E-05, F-02 |
| P-13 | Values beyond limits acknowledged | complies | D-05 (acknowledged; not tested against error) |
| P-14 | Processing steps described | complies | five-frequency averaging and exclusion described |
| P-15 | Unprocessed data shown | not enough detail to tell | Fig. 2b for 4 nm only |
| P-16 | Robust to processing choices | departs | inclusion of 8 nm point changes κ(a) strongly; C-05 |
| P-17 | Number of independent samples | departs | one per condition; Topic 6 |
| P-18 | Effect sizes with uncertainties | departs | C-05, C-06 |
| P-19 | Exclusions disclosed | complies | 8 nm a-film exclusion stated; evidence in missing SI (A-02) |
| P-20 | Scatter fits measurement | complies | Figs. 2c–d, 4a–b scatter comparable to bars |
| P-21 | Uncertainty stated | departs | C-02, C-05, D-05 |
| P-22 | Uncertainty propagated | departs | Topic 6 |
| P-23 | Calibration described | not enough detail to tell | A-04 (SI S1) |
| P-24 | Growth conditions given | complies | Topic 3 |
| P-25 | Thickness determination | departs | A-01, C-05 |
| P-26 | Film composition measured | departs | C-04, Topic 3 |
| P-27 | Interface width measured | not enough detail to tell | A-03 |
| P-28 | Signal from film, not substrate | departs | F-03 (no bare-Si reference) |
| P-29 | TEM preparation, coverage | not enough detail to tell | A-01 |
| P-30 | EDX quantification, limits | not enough detail to tell | A-03, A-05 |
| P-31 | TDTR inputs and sensitivity | not enough detail to tell | Topic 1, B-01 |
| P-32 | Thickness series adequate | departs | C-05, C-09, Topic 2 |
| P-33 | Lumped-layer criterion | complies | B-04 (criterion holds; quoted depths not reproducible) |
| P-34 | Si κapp spot-size/interface dependence | departs | F-02, Topic 5 |
| P-35 | Fit model matched to data | departs | C-05, C-06 (two-point line) |
| P-36 | Parameter correlations | not enough detail to tell | B-05, F-08 |
| P-37 | Fixed parameters varied | departs | D-03, A-04 |
| P-38 | Fitted uncertainties method | not enough detail to tell | B-01 |
| P-39 | Samples made vs measured | not enough detail to tell | Topic 6 |
| P-40 | Independent replicates | departs | Topic 6 |
| P-41 | Variation related to sample properties | departs | F-02, C-05 |
| P-42 | Comparison with other labs | not enough detail to tell | C-07, C-08, F-05 |

## Effect on verdicts

No verdict changed.
