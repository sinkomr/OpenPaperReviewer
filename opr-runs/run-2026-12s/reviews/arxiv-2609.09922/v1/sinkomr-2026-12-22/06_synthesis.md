# Review of "Apparent Zero-Momentum Signals from Magnon–Magnon Interference in Near-Field Spin-Wave Imaging"

| | |
|---|---|
| Paper | arXiv:2609.09922v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images spin waves in a 140 nm YIG film with a scanning NV magnetometer and reports FFT weight near k = 0, where no Damon–Eshbach (DE) mode exists at the drive frequency. It attributes this to interference between the directly excited wave and scattered waves, which puts weight at the difference wave vector. The general point is sound, and the measured FFT branches have the shape of an isofrequency contour shifted toward the origin, as that picture predicts. The quantitative link is not closed: the shift read from Fig. 2b is about 2.7 rad/µm, while the excited wave vector is 3.3 (plotted theory) to 3.76 rad/µm (measured), and they should be equal. Several supporting statements refer to data or simulations that are not shown (backward-volume null, dominance condition), and the antenna-roughness conclusions rest on simulation only.

**In plain language.** A tiny magnetic sensor scanned over a film sees ripples that seem to have almost no spatial variation in a certain direction. The paper says this is two sets of waves beating against each other, like a moiré pattern. That is very likely in outline, but the numbers do not quite match, and some of the promised cross-checks are missing.

## 2. What the paper establishes

- Fringes from interference of the spin-wave and antenna fields, and lift-height filtering of short wavelengths (A-03, B-02).
- At 50 nm lift, a butterfly-shaped FFT with strong weight near the origin that the single-mode contour cannot give (B-03, B-06, B-07).
- Oblique wave patterns at 1937 MHz, below the DE band (B-09).
- The cross term exceeds both antenna-referenced terms when the scattered field exceeds the antenna field and is weaker than the primary wave; this follows from Eq. (2), although the simulations cited for it are not shown (C-07).
- Interference of coherent waves puts Fourier weight at difference wave vectors (C-03), so such near-field spectra are interference spectra, not eigenmode maps (E-01). This agrees with earlier NV work [C-002], [C-001].
- In simulation, scattered amplitude grows with antenna corrugation width (D-01).

Done well: two lift heights, a drive below the DE band as a test of scattering, and a term-by-term decomposition in simulation.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The abstract says "frequencies" where the data show wave vectors (B-04)

The low-k signal is measured at 2426 MHz, where DE modes exist; only the region near k = 0 has none. Changing the wording to wave vectors resolves it.

#### I-2: The shifted contour does not match the excited wave vector (C-04, C-05)

Read from Fig. 2b, the dashed curve is the solid one shifted by 2.7 ± 0.2 rad/µm. Eq. (2) requires a shift of |kexc|: 3.3 ± 0.15 from the solid curve, 3.76 ± 0.1 from Fig. 2a. So the dashed curve does not pass through the origin (it misses by about 0.7 rad/µm). The paper gives neither the shift nor how it was chosen. The qualitative mechanism is the best explanation on offer; quoting the shift and showing that it follows the DE wave vector with field or frequency, plus a drive-power series, would settle it.

#### I-3: Model–data agreement is only qualitative (C-01)

Fig. 1c is simulated at 300 nm against a 200 nm measurement; the 50 nm pair differ visibly; no quantitative comparison or parameter list is given.

#### I-4: The backward-volume cross-check is not shown (C-08)

The text reports a backward-volume null "in both experiment and simulation" and takes it as confirmation of the mechanism, but no such data or simulation appears in the paper or supplement. Ref. [18], in backward-volume geometry, reports standing patterns from scattered waves [C-001], so the suppression cannot be assumed. Showing the maps, FFTs and simulations at matched height and power would resolve it.

#### I-5: Scattering source not isolated, and corrugation conclusion untested (B-11, D-04)

Film defects in the antenna near field can radiate without a primary wave, and Fig. 3b's caption itself names surface defects. The device antenna's roughness is not measured, and the 1 % result is a noiseless simulation with no detectability threshold. Antennas of controlled roughness with SEM images would settle both.

#### I-6: Generalizations from one device (E-02, E-03)

"Ubiquitous" mixing and the impossibility of a single pure mode are not shown by one film and antenna. Refs. [24] and [25] do not address ubiquity [C-005], [C-006].

## 4. Minor and cosmetic points

- High-k branches lie on the dashed curve, not the solid one as p. 2 says (B-05).
- Field "along the NV axis" of a (100) probe is about 35° out of plane unless the tip is tilted; in-plane field about 13.0 mT, not 15.9 (A-02). This matters for any quantitative dispersion and for whether backward-volume modes exist at 1937 MHz.
- Eq. S8 interchanges P and 1−P, giving a wrong resonance for any φ other than 90°, and writes Lex k² for Lex² k²; plotted curves appear correct (A-05).
- The simulations cited for the dominance condition are not in the supplement; the condition itself follows from Eq. (2) (C-07).
- Fig. 2c caption and panel label disagree; Fig. 2 k-axes are rotated 90° relative to Fig. 1; Fig. 4g axis reads "Ration".
- "Sub-100 nm" imperfections were not simulated; the smallest is 100 nm (D-03).
- Damping value not shown for this film (A-01); amplitude not calibrated (A-04).
- Single-height support for "above 200 nm" (B-01); "holes" not identified by topography (B-08); ideal-antenna statement holds only for an infinite line (B-10).
- Eq. (2) ignores polarization, phases and scattered × scattered terms (C-02); ghost-line attribution untested (C-06).
- Backward-volume efficiency cited from a CoFeB study (C-09); GSG extrapolation, "unambiguous", outlook, phase noise and "framework" go beyond the data (C-10, C-11, C-12, E-04, E-05).
- Ref. [28] is a placeholder "[URL r]"; no data or code statement.

## 6. References

Ref. [11] supports its use. Refs. [18], [29], [30] support narrower statements (Zhou et al.'s scatterer is a deposited NiFe disk). Refs. [24], [25] do not support ubiquity. Ref. [18] already reports standing patterns from scattered waves filling the isofrequency contour in YIG; the paper could say what it adds (the shifted-contour analysis).

## 7. Methods

NV coherent-reference imaging is used in its established way. Gaps: field angle and NV settings, FFT processing, fit offset, simulation parameters, missing controls, simulation-only roughness study, no data or code.

## 8. What would settle the open questions

No Critical findings. Most decisive first:

1. Quote the branch offset and show it equals the DE wave vector at several fields or frequencies.
2. Drive-power series at fixed frequency.
3. Show the backward-volume data and the field-ratio simulations.
4. State the field angle and all model parameters; release maps and code.
5. Antennas of controlled roughness, with SEM.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-04: low-k signals where no propagating mode exists | established in part |
| C-01: model accurately reproduces the experiment | established in part |
| C-04: cross term reproduces shifted contour and k ≈ 0 signal | established in part |
| C-05: origin is DE–scattered wave mixing | established in part |
| D-04: 1 % edge corrugations give observable patterns | established in part |
| E-01: near-field spectra are interference spectra | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Film and damping | 1 | Cannot Evaluate | Minor | Medium |
| A-02 | Field along the NV axis, parallel to the antenna | 1 | Partially Supported | Minor | High |
| A-03 | Contrast from antenna–spin-wave interference | 1 | Supported | none | High |
| A-04 | Amplitude and phase | 1 | Partially Supported | Minor | High |
| A-05 | Printed susceptibility matrix | 1 | Contradicted | Minor | High |
| B-01 | Single mode above 200 nm | 1 | Partially Supported | Minor | High |
| B-02 | Lift height filters high k | 1 | Supported | none | High |
| B-03 | Butterfly spectrum at 50 nm | 2 | Supported | none | High |
| B-04 | Low-k signal "at frequencies with no propagating mode" | 2 | Partially Supported | Major | High |
| B-05 | High-k features follow the solid curve | 2 | Contradicted | Minor | High |
| B-06 | Anomalous k ≈ 0 signal | 2 | Supported | none | High |
| B-07 | Contradiction with the single-mode contour | 1 | Supported | none | High |
| B-08 | Holes act as scatterers producing caustics | 2 | Partially Supported | Minor | Medium |
| B-09 | Waves seen below the DE band | 2 | Supported | none | Medium |
| B-10 | A perfect antenna could not excite anything | 1 | Partially Supported | Minor | High |
| B-11 | The signal must come from antenna corrugations | 2 | Partially Supported | Major | High |
| C-01 | The model accurately reproduces the experiment | 2 | Partially Supported | Major | High |
| C-02 | Three interference terms | 1 | Partially Supported | Minor | High |
| C-03 | The difference vector can approach zero | 1 | Supported | none | High |
| C-04 | The cross term reproduces the shifted contour | 2 | Partially Supported | Major | Medium |
| C-05 | Origin of the low-k signal | 2 | Partially Supported | Major | Medium |
| C-06 | Ghost lines arise from anharmonicity and nonlinearity | 1 | Unsupported | Minor | Medium |
| C-07 | Dominance when scattered field exceeds antenna field | 2 | Partially Supported | Minor | High |
| C-08 | Low-k features absent in backward-volume geometry | 2 | Unsupported | Major | High |
| C-09 | Backward-volume excitation efficiency | 1 | Partially Supported | Minor | High |
| C-10 | Same dominance with GSG transducers | 2 | Unsupported | Minor | Medium |
| C-11 | "Unambiguous" standing-wave signature | 2 | Partially Supported | Minor | Medium |
| C-12 | Perspective for addressing NV centres | 2 | Unsupported | Minor | High |
| D-01 | Scattered amplitude grows with corrugation width | 1 | Supported | none | Medium |
| D-02 | Why narrow corrugations scatter less | 1 | Partially Supported | Minor | Medium |
| D-03 | Sub-100 nm imperfections | 2 | Unsupported | Minor | High |
| D-04 | 1 % corrugations suffice | 2 | Partially Supported | Major | High |
| E-01 | Near-field spectra are interferometric | 1 | Supported | none | High |
| E-02 | Momentum mixing is ubiquitous | 3 | Unsupported | Major | Medium |
| E-03 | No single pure mode can be excited | 2 | Unsupported | Major | High |
| E-04 | Insertion loss and phase noise | 2 | Unsupported | Minor | Medium |
| E-05 | A framework for identifying scattering processes | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Simon et al. 2022, arXiv:2207.02798 | full_text | confirmed |
| C-002 | Bertelli et al. 2020, arXiv:2004.07746 | full_text | confirmed |
| C-003 | Zhou et al. 2021, arXiv:2004.07763 | full_text | confirmed |
| C-004 | Bhaskar et al. 2020, arXiv:2001.05221 | full_text | confirmed |
| C-005 | d'Allivy Kelly et al. 2013, arXiv:1308.0192 | full_text | confirmed |
| C-006 | Makartsou et al. 2024, arXiv:2404.13006 | full_text | confirmed |

## Appendix C: Limits of this review

- Values from plots were read from raster figures; the offset in I-2 should be checked against the raw FFT.
- Dispersion calculations assume A = 3.7 pJ/m, µ0Ms = 170–180 mT, γ/2π = 28 GHz/T; the paper states none of these. No anisotropy was included.
- Refs. [22], [23], [26], [27], [33] were not read; for these only the bibliographic record was checked.
- For arXiv sources, the journal versions were not compared; relevant sections were read.
- Citation verification: every outside source the review relies on was opened; most of the paper's other references were checked only as records.
