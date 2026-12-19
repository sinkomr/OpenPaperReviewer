# Review of "Quantifying Electronic, Thermal, and Photonic Contributions to the Spatiotemporal Dynamics of Amorphous Silicon Thin Films"

| | |
|---|---|
| Paper | arXiv:2612.02024, v1 (1 Dec 2026), with Supplemental Material (arXiv ancillary file) |
| Notices on the paper | none found (arXiv abstract page, opened 2026-12-13) |
| Review | standard; 2026-12-13 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

Citation verification is partial. Nine outside sources are cited. Cocker et al. was read in full. Six others were read only as abstracts, because the publisher sites refused access, and each abstract confirms the specific statement this review attaches to it. Two references from the paper ([47] and [63]) are described here only from their bibliographic records and remain unverified. No negative verdict rests on them.

## 1. Summary

The paper combines broadband transient reflection and transmission on two PECVD a-Si:H films (233 and 355 nm) with a transfer-matrix optical model, a four-temperature/density rate model (eTTM) and three spectral terms. From this it reports recombination coefficients B and C, a band-gap temperature coefficient and a Smith localization parameter, and concludes that the depth profile of photocarriers homogenizes within ~100 ps. What holds: the measurements and their description (B-01 to B-04); the steady-state optical constants and generation profiles (A-02, A-05); and a demonstration that one fixed parameter set reproduces the spectral shapes of both films from 1 ps to 1-2 ns (D-08). What does not hold as written are the extracted parameters and the physical conclusions drawn from them. B and C were not fixed by the fluence series the text describes (E-01), and their uncertainties are ranges set by eye (E-02). The ± on dEg/dT is a preset fit bound (D-06). The stated "constant CS ≈ −0.4 after ~5 ps" contradicts the CS form the SM says was used (D-03). The time-dependent diffusion coefficient is imposed, not observed (C-06). The single most important reason is that the model has several coupled, partly imposed ingredients that act on the same observable. With two data sets, one fluence each, and no global fit, residuals or model comparison, the individual parameters and the claim that the paper resolves the recombination-order question (E-08) are not established; it holds only in the weak sense of contributing a new estimate.

**In plain language.** The authors shine short laser pulses on thin amorphous silicon films and watch how the reflected and transmitted light changes over a nanosecond. They build a detailed computer model of the electrons, the heat and the light bouncing inside the film, and the model's predictions match the measurements well. But the model has many adjustable parts, and only two measurements were used to tune it. So the specific numbers it produces, and the claim that this settles an old debate about how electrons and holes recombine in this material, are not yet pinned down.

## 2. What the paper establishes

- **Measurements and their description.** The transient ΔR/R, ΔT/T and ΔAbs maps show dispersive reflection, negative transmission, positive absorption, and fringe-modulated features that blueshift after ~10 ps (B-01, B-02, B-03). The fringe modulation of ΔAbs points to a partly photonic origin (B-04).
- **Steady-state optics.** Ellipsometric constants with a Cody-Lorentz model reproduce independent near-normal R/T spectra (A-02). Eg = 1.72 eV and Eu = 0.05 eV are typical (A-03). The TMM generation profile shows the expected ~60 nm standing-wave modulation on the absorption decay (A-05). Treating thin-film interference explicitly, both in the steady state and in the transient analysis, is a strength of the paper.
- **A forward model that reproduces the data without per-delay retuning.** With all parameters fixed (SM Figs. S2, S3), the combined model follows the 233 nm data from 1 ps (free-carrier dominated) to 2000 ps (thermal-shift dominated) (D-08). It also reproduces the shapes for the 355 nm film (D-09, in part). The SM lists the model parameters in enough detail that a reader can check them (C-01).
- **Internally consistent derived numbers.** Spot areas, lateral uniformity (C-02), τc ≈ 10-12 ps near the surface (C-03), the factor 65 relative to Scholz et al. (E-06), the surface versus average decay factors (F-04), and the diffusion-length behaviour as a model output (C-07) all recompute. The comparison of dEg/dT with Park and Han lies within their range (D-07). The optical-phonon and lattice-heating timescales follow from the stated constants (C-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**(a) B and C are not determined as described, and their uncertainties are not evaluated (E-01, E-02, E-03, E-04).** The text says a fluence series from 12.5 to 50 µJ/cm² fixes B and C (p. 6). Only one fluence per film is shown (50 µJ/cm² at 233 nm, 21 µJ/cm² at 355 nm), and SM III B says a global fit over multiple data sets "is beyond the scope of this initial study". The ± 0.5 ranges are "the range of values that still reproduce the measured kinetics of both films". There is no objective function, no B-C correlation, and no fit with only a second- or only a third-order term. The same decay is also shaped by the density scale (floated ±10% in Figs. S4/S7), the imposed CS(t) and the imposed D(t). The 355 nm free-carrier peaks are overestimated by ~30-40% (D-09), which suggests a calibration or model offset that would bias B and C. *Resolve with:* the fluence-series data and a global fit on both films, with nested-model comparison and a joint confidence region.

**(b) The claim to address the recombination-order debate holds only in a weak form (E-08, E-07, F-06).** The paper supplies a new model-based estimate near 10¹⁸ cm⁻³ but does not resolve the earlier disagreement. Any model with both BN and CN² terms has a density-dependent dominant order. The data have not been shown to require both. The paper's densities (≤ ~7 × 10¹⁸ cm⁻³ at the surface) are below or at the edge of the regimes where Esser et al. [C-001] reported quadratic recombination (> 5 × 10¹⁸) and where Scholz et al. [C-004] reported third order. The paper's C is 65 times Scholz's, and this is noted but not reconciled. That evolving CS "avoids overestimation of decay rates" (E-07) is not shown: no constant-CS fit is given. *Resolve with:* the same analysis extended to 10¹⁹-10²⁰ cm⁻³ on these films, and B, C refitted with CS fixed at 0 and from single-wavelength kinetics.

**(c) The Smith-parameter result in the Conclusions contradicts the model the SM describes (D-03, D-02, D-04).** The main text and conclusions report CS ≈ −0.4 constant after ~5 ps. The SM gives CS = −0.4(1 − ΔTp_norm), used for "all results shown". Fig. 6(a) has Tp − Tl at its maximum at ~2-10 ps, so CS ≈ 0 at 5 ps, ≈ −0.18 at 30 ps, and reaches ≈ −0.4 only after ~100 ps. The same form gives CS ≈ −0.3 at 0.1 ps, at odds with the stated Drude-like early regime (D-02). The value −0.4 is imposed, not fitted, and its link to localization cannot be separated from a reduction of N (D-04). *Resolve with:* per-delay fits with CS free, and a plot of the CS(t) actually used.

**(d) Transport and "hot-carrier" statements describe imposed model forms (C-05, C-06, F-03, F-02).** The diffusion coefficient follows exactly from the assumed µ = µd + a(Te − Tl), with a = 0.5 cm² V⁻¹ s⁻¹ K⁻¹ (recomputed: 18, 7 and 2.5 nm²/ps at the three plateaus of Fig. 6b). "We observe a time-dependent diffusion coefficient" is not supported (C-06). Te is set by Ce = 4 × 10⁴ J m⁻³ K⁻¹, ~280 times the carriers' own heat capacity. As a result ΔTe peaks at ~12 K rather than the ~5000 K a carrier gas with 0.67 eV excess energy would reach, and "elevated over 100 ps" means ~3 K above the lattice (C-05). The homogenization headline holds in narrower form. In the model, the depth contrast falls from ~7× at 1 ps to ~1.6× at 100 ps and to near-uniform by ~1 ns. The split between recombination and diffusion is not quantified, and the diffusion part rests on the imposed D(t) (F-03). The depth-resolved evolution is a model inference from depth-integrated data (F-02). *Resolve with:* model runs with D = 0 and constant D; an independent depth-sensitive measurement (back-side excitation or a second pump wavelength).

**(e) dEg/dT uncertainty is a preset bound, and the value is degenerate with the computed heating (D-06).** Only (dEg/dT)·ΔTp enters, with ΔTp ≈ 1 K at late times, computed from the absorbed energy and an assumed heat capacity. The ± 1 × 10⁻⁴ eV/K equals the float window in SM Figs. S4/S7. *Resolve with:* a static temperature-dependent R/T or ellipsometry measurement of the same films.

**(f) Generality is shown in narrow form (F-01, D-09).** The model reproduces two thicknesses from one recipe, at one fluence each, with visible amplitude misfits, and without residuals or a fit metric. Whether the separation into electronic, thermal and photonic parts is unique is not tested. *Resolve with:* residual maps for every data set and an independent determination of one contribution (thermal or electronic).

## 4. Minor and cosmetic points

- Identifying the CL transition energy Et with the mobility edge is asserted, not argued (A-04).
- Several eTTM inputs (Ce, Cp, the mobility slope) and spectral forms are the authors' estimates or choices, not literature values (C-01). "Largely from first principles" overstates this (D-01).
- The sub-picosecond cooling is a model input (τep = 0.3 ps) and is not compared with sub-ps data (C-04).
- The verification of the band-filling approximation is not shown. With EF = 2.8 eV the Fermi factor is ≈ 1, so the term is a scaled ε2 bleach. Its decay is built from Tp, not Te (D-05).
- The crossover density N* = B/C ranges over 0.4-1.8 × 10¹⁸ cm⁻³ within the stated uncertainties (E-03).
- The comparison with Esser's B (6 ± 0.5 × 10⁻⁹ cm³/s, fit window < 20 ps) could not be checked from the abstracts (E-05).
- The "net rise after 100 ps" at 200 nm depth is not visible in Fig. 6(c) (F-05).
- Applicability to other growth conditions (F-07) and extension to nanoresonators (F-08) are untested.
- Not stated: the repetition rate, the fluence definition, the IRF and chirp treatment, sample-stability checks, deposition temperature and pressure, and how thickness was measured (Methods Topics 1, 5).
- Ref. [44] still carries the publisher placeholder "[URL will be inserted by publisher]".
- Data are available only on request, and there is no code statement (Topic 7).

## 5. Concerns raised at intake

None: standard review.

## 6. References

- Esser et al. 1990 [21] (C-001, abstract): supports the second-order assignment above 5 × 10¹⁸ cm⁻³. The B value was not visible. Verdict: Supports in part.
- Esser et al. 1993 JAP [32] (C-002) and PRB [31] (C-003), abstracts: neither confirms nor excludes B = (6 ± 0.5) × 10⁻⁹ or the < 20 ps fit window. [32] reports measurements up to 200 ps. Could not access.
- Scholz et al. 2019 [24] (C-004, abstract): confirms k3 = (2.3 ± 0.6) × 10⁻²⁹ cm⁶ s⁻¹ and the third-order conclusion. Supports. The 10¹⁹-10²⁰ cm⁻³ range quoted by the paper was not checked.
- Park and Han 1989 [36] (C-005, abstract): 4-8 × 10⁻⁴ eV/K. Supports the consistency claim, at the upper edge.
- Ferlauto et al. 2002 [41] (C-006, abstract): supports using the CL model and its Urbach-tail region. Whether Et is a mobility edge was not addressed in the abstract. Supports in part.
- Cocker et al. 2017 [60] (C-007, full text): gives c in [0, −1], with 0 = Drude. Supports. Its context is THz conductivity of confined nanomaterials.
- Bibliographic records: 58 references with DOIs were checked (56 matches, 2 name-format mismatches that are in fact matches). No notices were found.

## 7. Methods

- Pump-probe (Topic 1): the geometry is well described and the spot areas recompute. The repetition rate, fluence definition, IRF/chirp and stability checks are missing.
- Steady-state optics (Topic 2): sound, with the independent R/T cross-check. Ellipsometry fit statistics are missing.
- Model fitting (Topic 3): the most consequential gap. There is no global fit, no residuals, no correlations and no model comparison. The fixed-parameter reproduction across 1 ps to 1-2 ns is a genuine strength.
- Physical consistency of the model (Topic 4): Te, D(t), CS(t) and the band-filling decay are imposed phenomenological forms, which the main text sometimes presents as findings.
- Samples (Topic 5): two films from one recipe. Growth details are incomplete.
- Main text vs SM (Topic 6): three discrepancies (fluence series, CS timing, band-filling decay).
- Availability (Topic 7): data on request only. The SM parameter listing makes the forward model largely reimplementable.

## 8. What would settle the open questions

1. A global fit of fluence-series data (12.5-50 µJ/cm², as the text describes) on both films, with residual maps, a joint B-C confidence region, and comparison against B-only, C-only, constant-CS and constant-D models. This would settle E-01, E-02, E-04, E-07, C-06 and D-03, and much of F-01.
2. Per-delay fits with CS free, plus a plot of the CS(t) actually used (D-03, D-02).
3. Static temperature-dependent R/T or ellipsometry of the same films, fixing dEg/dT independently (D-06, F-01).
4. Measurements on the same films at 10¹⁹-10²⁰ cm⁻³ analysed with the same model, compared directly with Esser's and Scholz's regimes (E-08).
5. Back-side excitation or a second pump wavelength fitted with the same parameters (F-02, F-03).
6. Reporting the repetition rate, fluence formula, IRF and stability checks (Topic 1).

No finding is Critical, so no minimal set for Critical findings is needed.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: transferable model separating electronic, thermal, photonic contributions | established in part |
| F-02: depth-resolved carrier evolution properly extracted | established in part |
| F-03: homogenization within 100 ps by recombination and diffusion | established in part |
| E-02: B = (1.3 ± 0.5) × 10⁻⁹ cm³/s, C = (1.5 ± 0.5) × 10⁻²⁷ cm⁶/s | established in part |
| D-06: dEg/dT = −(8 ± 1) × 10⁻⁴ eV/K | established in part |
| E-04: dominant order depends on density | established in part |
| E-08: addresses long-standing uncertainties on order and rate | established in part |
| D-08: reproduces data early to late without adjustment | established |
| D-09: reproduces all wavelengths and times | established in part |
| F-06: single-wavelength kinetics can mislead | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Our samples include 233 nm and 355 nm a-Si:H films on fused silica… | 1 | Supported | none | High |
| A-02 | The validity of our εr determination (Fig. 2(b)) was confirmed by… | 1 | Supported | none | High |
| A-03 | In agreement with commonly reported values, a-Si:H exhibits a… | 1 | Supported | none | Medium |
| A-04 | We find that the mobility edge is located 0.04 eV above Eg (Fig.… | 2 | Partially Supported | Minor | Medium |
| A-05 | At photon energies above the bandgap, the generation profiles… | 1 | Supported | none | High |
| B-01 | The ∆R/R spectra exhibit dispersive-type lineshapes while the ∆T/T… | 1 | Supported | none | High |
| B-02 | The positions of these features are relatively constant over the… | 1 | Supported | none | High |
| B-03 | The ∆Abs signal is positive over the measured temporal window,… | 1 | Supported | none | High |
| B-04 | The ∆Abs spectrum is modulated at the spectral positions of the… | 1 | Supported | none | High |
| C-01 | In Eq. (4), we use previously reported parameters [19, 23, 44–58]… | 2 | Partially Supported | Minor | High |
| C-02 | We restrict our diffusion model for carrier transport (Eq. (4a))… | 1 | Supported | none | High |
| C-03 | we find that the effective charge carrier lifetime (τc−1 = A + BN… | 2 | Supported | none | Medium |
| C-04 | As expected, our modeling indicates that this process primarily… | 1 | Partially Supported | Minor | Medium |
| C-05 | Importantly, the electronic temperature remains elevated over a… | 2 | Partially Supported | Major | Medium |
| C-06 | Hence, we observe a time-dependent diffusion coefficient (D),… | 2 | Unsupported | Major | High |
| C-07 | the calculated carrier density-dependent diffusion length LD =… | 2 | Supported | none | Medium |
| C-08 | We find that the optical phonon dynamics evolve on 1–10 ps… | 1 | Supported | none | Medium |
| D-01 | The frequency-dependent ∆εr can be reconstructed, largely from… | 2 | Partially Supported | Minor | Medium |
| D-02 | For carriers with excess kinetic energy that are populated at… | 2 | Partially Supported | Minor | Medium |
| D-03 | We find that after a delay time of approximately 5 ps the data can… | 2 | Contradicted | Major | Medium |
| D-04 | consistent with carrier relaxation into the tail states (Fig. 1(b)) | 2 | Partially Supported | Minor | Medium |
| D-05 | We verified that this approximation had minimal effect on the… | 1 | Unsupported | Minor | Medium |
| D-06 | We determine the bandgap temperature coefficient dEg /dT = −(8 ±… | 2 | Partially Supported | Major | Medium |
| D-07 | Our result is consistent with previous findings on the temperature… | 1 | Supported | none | Medium |
| D-08 | Importantly, our functional form for ∆εr reproduces the… | 2 | Supported | none | Medium |
| D-09 | The calculated εr (z, λ, t) is able to simultaneously reproduce… | 2 | Partially Supported | Major | High |
| E-01 | we determine B and C using a set of transient optical measurements… | 2 | Unsupported | Major | Medium |
| E-02 | we extract recombination coefficients of B = (1.3 ± 0.5) × 10−9… | 2 | Partially Supported | Major | Medium |
| E-03 | second-order free carrier recombination with B = (1.3 ± 0.5) ×… | 2 | Partially Supported | Minor | Medium |
| E-04 | Our model retains both the second- and third-order terms and shows… | 2 | Partially Supported | Major | Medium |
| E-05 | Our value of B is lower than the reported value by Esser et al. of… | 2 | Cannot Evaluate | Minor | Low |
| E-06 | Scholz et al. concluded that third-order recombination was the… | 1 | Supported | none | Medium |
| E-07 | In our model, evolving the Smith parameter (CS ) to account for… | 2 | Unsupported | Major | Medium |
| E-08 | This addresses long-standing uncertainties concerning the dominant… | 2 | Partially Supported | Major | Medium |
| F-01 | we use hydrogenated amorphous silicon (a-Si:H) as a model system… | 2 | Partially Supported | Major | Medium |
| F-02 | our model accounts for progressive carrier localization in time… | 2 | Partially Supported | Major | Medium |
| F-03 | determine that both higher-order recombination and carrier… | 2 | Partially Supported | Major | Medium |
| F-04 | after a delay time of 100 ps, the carrier density near the surface… | 1 | Supported | none | Medium |
| F-05 | As a consequence, we observe that the local carrier density in… | 1 | Unsupported | Minor | Medium |
| F-06 | Our results demonstrate that interpreting single-wavelength decay… | 2 | Partially Supported | Major | Medium |
| F-07 | Hence, our approach is applicable to various thin films of… | 2 | Partially Supported | Minor | Medium |
| F-08 | Furthermore, this methodology can be extended to treat more… | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Esser et al., Phys. Rev. B 41, 2879 (1990) | abstract | confirmed |
| C-002 | Esser et al., J. Appl. Phys. 73, 1235 (1993) | abstract | confirmed |
| C-003 | Esser et al., Phys. Rev. B 47, 3593 (1993) | abstract | confirmed |
| C-008 | Lin et al., ACS Energy Lett. 9, 298 (2024) (paper ref. [63]) | metadata | unverified |
| C-009 | Liu, Xiang and Zhou, Phys. Rev. B 112, 155301 (2025) (paper ref. [47]) | metadata | unverified |
| C-004 | Scholz et al., ACS Appl. Electron. Mater. 1, 2396 (2019) | abstract | confirmed |
| C-005 | Park and Han, J. Appl. Phys. 65, 4456 (1989) | abstract | confirmed |
| C-006 | Ferlauto et al., J. Appl. Phys. 92, 2424 (2002) | abstract | confirmed |
| C-007 | Cocker et al., Phys. Rev. B 96, 205439 (2017); arXiv:1705.10350 | full_text | confirmed |

## Appendix C: Limits of this review

- Six of the nine outside sources were read as abstracts only, and two (C-008, C-009) only as bibliographic records. Publisher sites (journals.aps.org, pubs.acs.org, pubs.aip.org) returned HTTP 403, and repository copies (hal.science, RWTH, UWO) were not reachable through this session's network. So E-05 could not be evaluated, and the density regime attributed to Scholz et al. and the CL definition of Et were not checked in full text.
- The fluence-series data the paper says it used are not in the paper or the SM. Raw data and code are not public.
- Values read from figures (Fig. 6 at 250 dpi; SM Figs. S3, S6 at 160 dpi) carry reading uncertainties of roughly ±10%.
- The review was run by a single agent. Phase 7 was not done in a fresh context, because no sub-agent tool was available.
