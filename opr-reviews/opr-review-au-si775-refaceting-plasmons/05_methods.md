# Phase 5: Methods deep-dive

## Topic 1: SPA-LEED facet identification

**What the paper does.** All diffraction data are at one primary energy, 138 eV (Figs. 1, 2, S1, S2). Facets are identified by the first-order step-train splitting along [11-2] (15.7, ~19, 22.6 %SBZ) and by the appearance of √3×√3 spots (Sec. III.B). The splittings for (775) and (553) agree with geometry (recomputed in group C) and with macroscopic Si(775)-Au/Si(553)-Au (Fig. 1). Profiles are shown, not fitted.

**What standard practice requires.** Facet orientation is determined from the variation of spot positions with electron energy, i.e. the inclination of facet rods in 3D reciprocal space; spot-profile analysis also gives terrace and domain size distributions [C-012]. A single-energy splitting gives a mean periodicity, not an orientation, and an intermediate splitting can come from a mixture of terrace widths.

**Assessment.** Sound for (775) and (553), where the full series of orders and an external reference agree. Gap for (332) and (331): one peak position (332) or unspecified "small peaks" (331), no energy series, no profile decomposition; the higher orders at 0.48 ML do not follow 19 %SBZ multiples (C-05).

**Claims affected.** C-03, C-05, C-12, C-14, E-01, E-03.

**What would close it.** An energy-dependent profile series (k⊥ vs electron energy) at 0.48 and 0.96 ML, or STM of those surfaces.

## Topic 2: Sample preparation and coverage calibration

**What the paper does.** Standard flash cleaning to 1200 °C, Au deposition at 630 °C at ~0.1 ML/min, 1 s post-anneal at 800 °C; coverage by two QMBs (Sec. II). A 700 °C anneal appears in Fig. 2(e) and S1 but not in the methods. Base pressure 5×10⁻¹¹ mbar; pressure during cooling < 2×10⁻¹⁰ mbar. Temperature measurement method (pyrometer or thermocouple) not stated. Whether each coverage is a fresh preparation or an addition to the previous one is not stated for the main series.

**What standard practice requires.** Coverage uncertainty and calibration against a known reconstruction; full thermal history of each sample; check of Au loss on flashing (P-17, P-18, P-29).

**Assessment.** Gap. The recipe follows established practice and the 0.32 ML optimum anchors the scale, but coverage uncertainty is unstated while Au-budget arguments (C-09, C-10) rely on 0.01–0.03 ML agreement and the Si(775)/Si(553) tolerance comparison (B-05) on 0.08 vs 0.03 ML.

**Claims affected.** A-01, B-05, C-09, C-10, C-13.

**What would close it.** Stated QMB calibration and uncertainty; statement of preparation sequence and temperature measurement.

## Topic 3: EELS acquisition, contamination and ageing

**What the paper does.** EELS-LEED at 20 eV, ~25 meV and 0.001 Å⁻¹ resolution, 1 mm spot (Sec. II). No measurement time per data set, no repeat spectra over time, no residual-gas or hydrogen check reported.

**What standard practice requires.** For Au-wire plasmons specifically, the earlier work from the same laboratory [C-004] states that hydrogen and water must be eliminated because, activated by the beam, hydrogen disorders the chains and produces losses at finite energy that increase with time. A time or dose check is normal (P-25, P-28).

**Assessment.** Gap (not enough detail to tell). The spectra look clean and consistent across coverages, but the ~240 meV non-dispersive loss (D-04) and the linewidths (E-04, E-05) are the quantities most exposed to contamination, and no check is reported.

**Claims affected.** D-04, E-04, E-05.

**What would close it.** Acquisition times, repeated spectra at the start and end of a series, and the residual-gas composition.

## Topic 4: Spectral fitting and linewidths

**What the paper does.** Loss spectra fitted with Gaussian zero-loss, exponential Drude background, Gaussian plasmon and linear background (Fig. 3b); HWHM taken from the Gaussian; Eq. (1) for intensity vs k∥; dispersions fitted with the model of Ref. [54]. Error bars "where available"; no parameter uncertainties; no residuals; resolution deconvolution not stated.

**What standard practice requires.** Stated fit uncertainties, residuals, robustness to background choice, and accounting for instrument resolution where widths are compared with zero (T-MODEL-FITTING 1, 4, 6, 7, 8; P-15, P-19, P-20).

**Assessment.** Gap for the linewidth claims. Dispersion positions are robust (large shifts relative to resolution and scatter). HWHM values, particularly their extrapolation to zero (E-04) and the change in slope above 230 meV (E-06), depend on how the Drude and linear backgrounds share intensity with a broad Gaussian, and this is not tested. The 0.40 and 0.96 ML widths are moved to the SI because of low signal-to-noise.

**Claims affected.** D-02, D-11, E-04, E-05, E-06, E-07.

**What would close it.** Fit uncertainties and intercepts with errors for each coverage; HWHM obtained with an alternative background model; statement of resolution treatment.

## Topic 5: Replication and uncertainty

**What the paper does.** One data set per coverage is shown; no number of preparations; no uncertainties on %SBZ positions, slopes, correlation lengths or coverages.

**What standard practice requires.** Number of independent preparations per coverage and uncertainties on derived quantities (P-16, P-17).

**Assessment.** Gap. The coverage series is internally coherent (LEED and EELS change together), which partly substitutes for replication, but comparisons at the level of tens of meV (D-06, D-08, E-07) cannot be judged without uncertainties.

**Claims affected.** B-02, B-05, D-06, D-08, E-07, C-09.

**What would close it.** Repeat preparations at 0.48 and 0.64 ML, with uncertainties.

## Topic 6: Consistency between text, figures and supplement

**What the paper does.** Several cross-references do not show what they are cited for: Fig. 2(e) is cited for 0.56 ML but has no 0.56 ML curve (C-04); Fig. S1 is cited for Si(553) but shows only Si(775) (B-05); the abstract places (111) coexistence "above 0.40 ML, as evident from" √3×√3, whereas √3×√3 is seen from 0.56 ML (C-13); the summary states (553)+(111) "above … 0.50 ML", not a measured coverage; Fig. S2(c) reports a ×3 modulation at 0.96 ML, against its use as a (775) signature (B-06); "always found close to k∥ = 0.05 Å⁻¹" followed by the 0.031 Å⁻¹ exception (D-11). Geometric numbers (inclinations, area fractions, budgets) all recompute correctly.

**What standard practice requires.** P-3, P-5.

**Assessment.** Gap in cross-referencing; the computed numbers are sound.

**Claims affected.** B-05, B-06, C-04, C-13, D-11.

**What would close it.** Corrected figure references and the missing profiles.

## Topic 7: Independent techniques and theory

**What the paper does.** Two techniques (SPA-LEED, EELS), no real-space imaging, no ARPES/STS, no new calculations. Mechanistic and electronic claims (C-15, D-10, E-02, E-05, E-06) rest on qualitative arguments and cited DFT.

**What standard practice requires.** Real-space confirmation of new facets; an electronic probe for an "insulating" claim; a calculation for a damping mechanism (P-10, P-8).

**Assessment.** Gap for the new facets and the interpretive headlines; sound for the (775)→(553) change, where LEED and EELS corroborate each other.

**Claims affected.** C-05, C-14, C-15, D-10, E-02, E-05, E-06.

**What would close it.** STM at 0.48/0.96 ML; ARPES or STS of the √3×√3 areas; computed Landau damping.

## Topic 8: Data and code availability

**What the paper does.** "The primary data supporting the conclusions of this work are included in the paper"; other data on request; no code.

**What standard practice requires.** Deposited raw spectra and profiles (P-1, P-2).

**Assessment.** Gap: plotted data only; peak positions and widths could not be re-fitted, so values in this review were read from figures.

**Claims affected.** C-03, C-05, E-04.

**What would close it.** Deposit raw LEED profiles and EELS spectra with fit parameters.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data deposited | departs | Topic 8 |
| P-2 | Analysis repeatable | not enough detail to tell | Topic 4, Topic 8 |
| P-3 | Same value everywhere | departs | Topic 6; C-13, C-04, B-05 |
| P-4 | Derived numbers recompute | complies | C-06, C-09, C-10 |
| P-5 | Figures show what text says | departs | C-04, B-06, Topic 6 |
| P-6 | Separate data for separate panels | complies | Figs. 3–5, S3 inspected; no duplicated data seen |
| P-7 | Null comparison present | complies | D-03 (k⊥ vs k∥), D-07 (Si(553) reference) |
| P-8 | Alternatives tested | departs | C-05, D-04, E-02, E-05 |
| P-9 | Evidence proportionate to headlines | departs | C-15, E-02, E-05 |
| P-10 | Independent techniques | departs | Topic 7 |
| P-11 | Abstract no stronger than results | departs | C-13, C-14, C-18, E-05 |
| P-12 | Values beyond limits | complies | D-02 (no value beyond limits; comparison unquantified) |
| P-13 | Processing described | complies | Fig. 3(b) fit components listed |
| P-14 | Unprocessed data shown | complies | Fig. 3(c–f) raw spectra |
| P-15 | Robust to processing | not enough detail to tell | Topic 4 |
| P-16 | Number of samples | not enough detail to tell | Topic 5 |
| P-17 | Uncertainties stated | departs | Topics 2, 4, 5 |
| P-18 | Calibration described | departs | Topic 2 |
| P-19 | Model form justified | complies | Fig. 3(b); Eq. (1) phenomenological but stated |
| P-20 | Resolution in widths | not enough detail to tell | E-04, Topic 4 |
| P-21 | Facet orientation from energy dependence | departs | Topic 1 |
| P-22 | Intermediate periodicity vs mixture | departs | C-05 |
| P-23 | Transfer width with correlation length | departs | B-02 |
| P-24 | EELS k-scale and reference | complies | D-07 (Si(553) reference measured), A-02 |
| P-25 | Loss vs contamination | departs | D-04, Topic 3 |
| P-26 | Pressures stated | complies | Sec. II (base and preparation pressures) |
| P-27 | Preparation recipe complete | departs | Topic 2 (temperature measurement, 700 °C anneal not in methods) |
| P-28 | Ageing / beam effects | not enough detail to tell | Topic 3 |
| P-29 | Growth conditions complete | complies | Sec. II (rate, temperature, post-anneal) |
| P-30 | Substrate-only control | complies | Fig. 1(b,c) clean surfaces shown |
| P-31 | Transition vs crossover | not enough detail to tell | C-01 |
| P-32 | Analysis choices disclosed | complies | 0.40/0.96 ML moved to SI with reason stated |
| P-33 | Scatter vs uncertainty | not enough detail to tell | D-06, Topic 5 |

## Effect on verdicts

No verdict changed.
