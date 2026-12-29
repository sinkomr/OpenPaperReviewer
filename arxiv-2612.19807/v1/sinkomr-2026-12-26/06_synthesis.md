# Review of "Cyclotron-Resonant Control of Phonon Magnetism and Damping in PbTe"

| | |
|---|---|
| Paper | arXiv:2612.19807v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports circular-polarization THz spectra of a 520 nm PbTe film at 1.6 K up to 7 T, sweeping the hole cyclotron resonance (CR) through the soft TO phonon, and fits each channel with a Drude term plus a Fano phonon. The spectra clearly show the phonon, the CR and a σ+ lineshape that changes with field. The orbit geometry, the damped coupled-mode algebra and the admission that shifts need more than one coupling are sound. The quantitative headline results are only partly established. The main reason: the traces are multiplied by a Gaussian window (σ about 3.6 ps) that the fit ignores, and a synthetic film with a constant, uncoupled phonon processed the same way returns field- and channel-dependent parameters of the same size as several reported effects, and a zero-field width of 0.064 THz from a true 0.025 THz. This is a calculation on a model, not a reanalysis of the data. The model does not match the data quantitatively (it gives ten times the measured splitting at 1.6 T), so it shows that the test is needed, not how much of the data is affected. Separately, the counter-rotating channel carries a much stronger CR than the elliptical-orbit argument allows.

**In plain language.** The experiment shines circularly polarized terahertz light on a thin crystal in a magnetic field and watches one vibration of the crystal. Some of the reported changes in that vibration may partly come from how the signal was trimmed in time before analysis. That can be checked with the data the authors already have.

## 2. What the paper establishes
- A-01, C-05: standard circular analysis; the channels agree near zero field.
- B-03, D-04: orbit weights 0.86/0.14 and the ionic estimate g = 1.1×10^-5 recompute correctly.
- E-05, E-07: with the fitted values, one field-like coupling cannot give both damping and asymmetry, and more than one coupling is needed. The paper reports these failures of its own model openly, with χ² for each fit (Table S3).
- In narrowed form: sharp σ+ parameter changes between 0.9 and 1.4 T with no comparable change in σ− (C-01), which the window model does not reproduce.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Linewidths, shifts and the carrier share are not separated from the time window (A-03, E-02, E-01, C-04)

The window bias (05_methods.md, Topic 1) is not covered by the 3.35–3.85 ps spread (A-03). The 59% carrier share of the zero-field linewidth is not established, because its denominator and Γ0 are fitted widths that may contain window broadening; a carrier-dependent part of the width does survive, since the model reproduces only a small part of the regime-I ∆Γ (E-02). The single-Λ description (E-01) stands as a statement about the fitted widths, but a large part of the σ− narrowing can arise without coupling (C-04). The group's own windowing study reports that window length changes lineshapes, and judges 3.33 ps a credible compromise [C-001]. **Resolution:** fit with the window in the model, or vary σ_t widely with the substrate echo modelled or removed.

#### I-2: The anomaly and the splitting peak depend on the processing and parametrisation (C-01, D-01)

The fitted parameters have extrema spread over 0.9–1.4 T with fit correlations up to 0.90. g* = 0.25 at 1.2 T holds for Fano centres; line maxima give 0.07 there and 0.42–0.49 at 0.4–0.7 T (Sec. S6). The toy model gives a spurious splitting of the same sign, 0.013 THz at 1.2 T against the measured 0.008, although not a peak; at 1.6 T it gives 0.017 against 0.0017, so it overstates the bias or a real splitting cancels it. The sharpest features (Ωp jump, q^-1 dip) are not reproduced by the window and remain candidates for a real effect. The 0.043 comparison is from a different film at 50 K [C-002].

#### I-3: The counter-rotating channel is not explained by the elliptical orbits (B-02, C-02)

At 3–6 T the σ− CR has 0.35–0.7 of the σ+ amplitude and 0.26–0.74 of its area (my fits to the vector spectra of Fig. 2b) against 0.16 expected. Electrons or mixing between channels could do this; neither is excluded. The "replica with the orbit weight" appears in two correlated parameters (0.11±0.03, 0.10±0.03) but Γp (0.02±0.03) and Ωp (−0.04±0.06) exclude 0.16 at 4.7 and 3.3 standard errors (Sec. S7 B); the abstract does not say so. **Resolution:** channel-mixing calibration and Hall data.

#### I-4: The coupling model and strength (E-03, E-06)

The damped-mode algebra is right and the paper states that the carrier term has the wrong sign for the measured splitting (Sec. S7 A), so the abstract's damping statement holds as a model result only. The field-like vertex behind λ ≈ 0.1 is rejected by the paper's own asymmetry. Table S4 spans λ from −0.008 to 0.2; only one of these is compared with Cd3As2 [C-003].

## 4. Minor and cosmetic points
- A-02: the stated density 10^17 cm^-3 conflicts with the paper's conductivity; at least about 5×10^17 and about 10^18 are implied.
- B-01, B-04: mc and B× carry only statistical errors; the linear CR law crosses at 1.07 T, not 1.23 T.
- C-03: the narrow mode is an empirical seven-parameter description.
- D-02, D-03: c0 is called the field-linear part in the main text but S8 says it cannot be assigned; the fit extrapolates to g* near zero at 25 T, unlike [C-002].
- E-04: agreement of ∆Γ at B× is on a steep part of the curve.
- F-01: model arithmetic reproduces; it is not a test on Cd3As2 data. F-02: density tuning is not tested. F-03: depends on the σ− background.

## 6. References
Windowing [84], Baydin [32], Cheng [34] and Juraschek–Spaldin [16] were read as preprints; they support their uses, except that the Baydin main text states no film density (S1 A). [55] and [59], references of the paper, could not be opened (publisher hosts blocked here); no verdict or statement of this review rests on them, so they are not counted in the citation-verification line.

## 7. Methods
Sound: circular-basis analysis, both field polarities, tabulated fits with χ², stated failures. Gaps: window not modelled (Topic 1); channel mixing unbounded (Topic 2); no Hall data (Topic 3); real part only, 7-parameter correlated fits (Topic 4); one film, no deposited data (Topic 6).

## 8. What would settle the open questions
1. **(Smallest set for I-1)** Run the existing pipeline on a synthetic film with a constant phonon; then refit the measured data with the window in the model, or show parameters for σ_t = 3–10 ps with the substrate echo modelled or removed.
2. Fit Re and Im of both channels together with Eq. (S24).
3. Bound polarization mixing with a calibration sample; Hall measurement on this film.
4. A second film with a different density, and an n-type film, for which the handedness should reverse.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: four parameters change at the crossing | established in part |
| C-02: counter-rotating replica with orbit weight | established in part |
| D-01: g* peaks at 0.25, six times high field | established in part |
| E-01: one coupling constant describes the widths | established in part |
| E-02: 59% of linewidth from carriers | established in part |
| E-03: coupling appears in damping, not splitting | established in part |
| E-07: more than this coupling is needed | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Circular conductivities from THz-TDS | 1 | Supported | none | High |
| A-02 | Hole density | 1 | Contradicted | Minor | Medium |
| A-03 | Processing uncertainty from 60 windows | 1 | Unsupported | Major | Medium |
| B-01 | Cyclotron mass | 1 | Partially Supported | Minor | Medium |
| B-02 | Counter-rotating CR from ellipticity | 2 | Partially Supported | Major | Medium |
| B-03 | Orbit weights | 1 | Supported | none | High |
| B-04 | Crossing field | 2 | Partially Supported | Minor | High |
| C-01 | Four parameters change at the crossing | 2 | Partially Supported | Major | Medium |
| C-02 | Replica with orbit weight | 2 | Partially Supported | Major | Medium |
| C-03 | Anomaly confined by a narrow mode | 2 | Partially Supported | Minor | Medium |
| C-04 | Narrowing of the counter-rotating phonon | 2 | Partially Supported | Major | Medium |
| C-05 | Channels agree at 0.1 T | 1 | Supported | none | High |
| D-01 | g* peak | 3 | Partially Supported | Major | Medium |
| D-02 | Value at 7 T | 1 | Partially Supported | Minor | Medium |
| D-03 | Constant term as field-linear splitting | 2 | Unsupported | Minor | High |
| D-04 | Ionic estimate | 1 | Supported | none | High |
| E-01 | One coupling constant | 2 | Partially Supported | Major | Medium |
| E-02 | Carrier share of linewidth | 2 | Partially Supported | Major | Medium |
| E-03 | Damping rather than splitting | 2 | Partially Supported | Major | Medium |
| E-04 | Zero-parameter prediction at B× | 2 | Partially Supported | Minor | High |
| E-05 | Field-like vertex cannot give both | 2 | Supported | none | Medium |
| E-06 | Coupling strength like Cd3As2 | 2 | Partially Supported | Major | Medium |
| E-07 | Effects beyond one coupling | 1 | Supported | none | High |
| F-01 | Cd3As2 splitting reassessed | 2 | Partially Supported | Minor | Medium |
| F-02 | Tunability by field and density | 2 | Unsupported | Minor | High |
| F-03 | Contrast explains one phonon more affected | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Marulanda et al. 2025, windowing | full_text (arXiv) | confirmed |
| C-002 | Baydin et al. 2022 | full_text (arXiv) | confirmed |
| C-003 | Cheng et al. 2020 | full_text (arXiv) | confirmed |
| C-004 | Juraschek and Spaldin 2019 | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review
No raw data or code; the window test is a model calculation, not a reanalysis. Values from Fig. 2b were digitised from its vector paths (checked against one quoted value to 3%). References [47, 48, 55, 56, 57, 59, 33, 44, 60–64] were not used to decide any verdict and most were not opened. Published versions of the four sources were not opened. Verdicts based on recollection of standard practice (P-18 to P-20) are marked as judgement.
