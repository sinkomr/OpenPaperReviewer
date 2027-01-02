# Review of "Optical Calibration of a Frequency-Domain-Multiplexed X-Ray TES Microcalorimeter Array via Photon-Number-Resolved Statistics"

| | |
|---|---|
| Paper | arXiv:2610.40194v1 (journal layout of Sensors 2026, 26, 6788) |
| Notices on the paper | none found on the arXiv listing or in the Crossref record; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium. One source-retrieval sub-agent: claude-haiku-5-5, medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper sends attenuated 405 nm laser pulses down a fiber onto SRON transition-edge sensor (TES) microcalorimeters with large absorbers, read out by frequency-domain multiplexing, and resolves photon-number peaks from one photon to about 130 (400 eV). That demonstration holds: the combs and their Poisson envelopes are plain in the figures, on three pixels. The linearity statements are weaker than written. The centroid fit of Fig. 6d is linear largely by construction, because peaks are constrained to equal spacing and each dataset's energy axis is set from its own spacing. The efficiency test shows that detected photon number follows the power-meter estimate to a few per cent, but it has no uncertainty budget and barely probes the detector's pulse-height versus energy curve. The cross-pixel "no calibration bias" statement is likewise largely built into per-pixel calibration.

**In plain language.** The authors show that their detector can count individual violet photons, up to more than a hundred at once. This is a useful way to test it at low energies. The data do not yet show how exactly the detector's signal is proportional to energy, because the energy scale was set using the same peaks that were then checked against it.

## 2. What the paper establishes

- Resolved photon-number combs to about 400 eV at µ ≈ 102 on a large-absorber pixel under FDM readout (B-01, B-03, F-04).
- Photon-number probabilities of the six datasets in Fig. 5 match Poisson distributions with their own fitted means, residuals within 0.002 (B-02). The comb is visible in the histograms before any fit.
- The upper energy reached is not a detector limit (B-04), and the optical pulses are short compared with the detector response (A-02).
- Three multiplexed pixels give resolved combs at once (E-01), with a combined resolution consistent with the single ones (E-02).
- The processing chain is described step by step (A-04), and the use of an external photon flux with a single efficiency is a sensible design for a proportionality test.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The linearity evidence does not measure the detector's energy linearity (D-01, D-04, D-05)

The fit holds photon peaks to a common spacing, and that spacing defines each dataset's eV scale (p. 6). Centroids in eV then equal N × 3.06 eV plus an offset by construction, and any change of pulse height per photon between datasets is divided out. So the straight line of Fig. 6d, and the statement that the spacing matches the photon energy "throughout", cannot fail for a compressive response. What survives is that each spectrum is compatible with locally equal spacing.

The efficiency test (abstract) is independent of that scale and does stand in a narrower form. From the fidelities in Fig. 6c, detected means differ from η̂µ_sent by about 1-2 % at µ ≥ 59 (calculation, assuming both distributions are Poisson), which is far above counting error for 10⁴ or more events. At µ ≈ 1 a fidelity of 99.99 % bounds the mean only to about 3 %. Peak counting is also insensitive to a smooth gain change except through the assignment of the absolute photon index, which is not described.

Settled by: the peak spacing in raw pulse-height units against photon number from unconstrained fits, and µ_meas/(η̂µ_sent) per dataset with uncertainties.

#### I-2: The photon-flux reference has no stated uncertainty or full method (D-02)

No meter model, averaging, uncertainty or µ_sent table is given. The implied average powers run from about 1 to 120 pW if pulses were measured at the 20 ms repetition period. Because the efficiency is fitted and the meter sits just before the cryostat, the absolute meter scale does not matter; its linearity and repeatability do, and so does equal coupling into the in-cryostat splices for the direct-diode path used at the highest µ (p. 5). Which datasets used that path is not said.

Settled by: the µ_sent table with instrument, scaling, uncertainty and source configuration.

#### I-3: Cross-pixel calibration bias is not tested with useful sensitivity (E-03, E-04)

Each pixel is calibrated with its own spacing before the spectra are summed, so gain differences are removed by construction. The paper says any miscalibration would have broadened the combined peaks "well beyond this level"; by this review's estimate a 1 % gain error at 30 eV raises a 2.30 eV width to 2.32 eV, and 3 % to about 2.5 eV, inside 2.61 ± 0.27 eV. The multiplexed operation itself is shown.

Settled by: a common external reference line on the pixels, or an injected-bias test.

## 4. Minor and cosmetic points

- The fiber is said to be aligned with pixel 36, yet in Fig. 8a the means are Px36 2.26, Px44 0.42, Px35 7.07, so Px35 receives 3.1 times more. The pixel used for Figs. 5-7 is not named, and three of the six biased pixels are not reported (A-01). No conclusion depends on the centring.

  ![Three spectra of Fig. 8a with their fitted mean photon numbers](figures/fig8a.png)

  *Compare µ in the three right-hand panels (top Px36, middle Px44, bottom Px35). From Fig. 8a of Gorla et al., arXiv:2610.40194v1 (Sensors 2026, 26, 6788), CC BY 4.0; downscaled.*

- Crosstalk is quoted as below 10⁻⁴; the cited preprint of [21] gives maxima of 1.4 to 4.3 × 10⁻⁴ (B-06). The effect at 400 eV is still under 0.2 eV.
- Absence of off-spacing peaks does not test coincident thermal crosstalk (B-05).
- The background limit rests on a rate whose energy band could not be checked (B-07).
- Two of six resolutions (2.56, 2.54 eV) sit just above the approximate 2.1 to 2.5 eV quoted (C-01, supported to rounding). Resolution does not rise monotonically with µ (C-03). All values exceed the stated 1.6-2.1 eV expectation at 6 keV (C-05). The stray-light explanation is untested (C-04).
- χ²/ν = 1.69 is above what counting noise explains for plausible ν (C-02).
- The template robustness check gives no numbers (A-03).
- The splice-loss explanation of η has no loss measurement (D-03).
- [16] does not report the X-ray cross-validation it is cited for together with [17] (F-02). [17]'s absorbers (290 µm) are nearly as large as these (F-03).
- Fig. 8's caption says all resolutions carry uncertainties; three do not (E-05).
- Fig. 3 labels a "405 nm notch filter" in the path of the 405 nm beam; a notch filter at that wavelength would block it, so a line or band-pass filter is presumably meant. The highest µ reads 101.80 in Fig. 5 and 101.96 in Fig. 7.

## 6. References

[15] supports its uses. [16] and [17] support theirs in part. [21] supports the order of magnitude of the crosstalk, not the bound. [22] could be read only as an abstract. [10], [11] and [23] were not opened; the statement [10,11] support is made by [15] and [17]. All 24 records match, with no notices found.

## 7. Methods

Reconstruction and fitting are sound in outline, with rejection rules, event counts and ν unstated. Energy calibration cannot test linearity as built. The flux test is a good idea without an error budget. There is no dark or unlit-pixel control. Resolution uncertainties are fit-only. Data are on request and no code is given.

## 8. What would settle the open questions

1. Peak spacing in raw pulse-height units against N, all datasets on one scale (smallest step for I-1).
2. µ_meas/(η̂µ_sent) with a flux uncertainty budget and source configuration (I-1, I-2).
3. µ for all six biased pixels and the identity of the pixel in Figs. 5-7 (A-01).
4. An independent reference (X-ray line) on several pixels, and a measured laser wavelength (I-3).
5. Dark and unlit-pixel records; zero-photon widths.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: resolved Poissonian peaks above 400 eV, µ > 100 | established |
| D-01: one efficiency confirms Poissonian, linear behaviour | established in part |
| E-04: extends to multiplexed pixels without cross-pixel bias | established in part |
| F-04: fiber photons probe few-eV to sub-keV response | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Fiber aligned to pixel 36 | 1 | Unsupported | Minor | Medium |
| A-02 | Pulses effectively instantaneous | 1 | Supported |  | High |
| A-03 | Per-dataset template gives consistent results | 1 | Unsupported | Minor | High |
| A-04 | Processing pipeline | 1 | Supported |  | High |
| B-01 | Comb spaced by one photon | 1 | Supported |  | High |
| B-02 | Poisson residuals below 0.002 | 1 | Supported |  | Medium |
| B-03 | Resolved Poissonian peaks to about 400 eV | 2 | Supported |  | High |
| B-04 | Upper bound is set by the optical setup | 1 | Supported |  | Medium |
| B-05 | Crosstalk and background would show as off-spacing peaks | 2 | Partially Supported | Minor | Medium |
| B-06 | First-neighbour crosstalk below 10⁻⁴ | 1 | Contradicted | Minor | Medium |
| B-07 | Background upper limit | 1 | Cannot Evaluate | Minor | Medium |
| C-01 | Resolution 2.1 to 2.5 eV in Fig. 5 | 2 | Supported |  | High |
| C-02 | χ² confirms the fit model | 1 | Partially Supported | Minor | Medium |
| C-03 | Degradation visible from the panel values | 1 | Unsupported | Minor | High |
| C-04 | Extra noise from stray laser light | 1 | Unsupported | Minor | Medium |
| C-05 | In line with expected resolution | 1 | Partially Supported | Minor | Medium |
| D-01 | One efficiency confirms linear behaviour | 2 | Partially Supported | Major | Medium |
| D-02 | µ_sent independently calibrated | 2 | Unsupported | Major | Medium |
| D-03 | Low efficiency mainly from splice losses | 1 | Unsupported | Minor | Medium |
| D-04 | Centroids follow the theoretical scale | 2 | Unsupported | Major | Medium |
| D-05 | Fitted spacing matches the photon energy | 2 | Unsupported | Major | High |
| E-01 | Three pixels show resolved Poisson combs | 1 | Supported |  | High |
| E-02 | Combined resolution matches the individual ones | 1 | Supported |  | Medium |
| E-03 | Any miscalibration would have broadened the peaks | 2 | Unsupported | Major | High |
| E-04 | Extends to multiplexed readout without cross-pixel bias | 2 | Partially Supported | Major | High |
| E-05 | Fig. 8 values include uncertainties | 1 | Contradicted | Cosmetic | High |
| F-01 | Fluorescence lines can be broader than the resolution | 1 | Supported |  | High |
| F-02 | Cross-validation against X-rays in [16,17] | 1 | Partially Supported | Minor | Medium |
| F-03 | Larger heat capacity than in previous demonstrations | 1 | Partially Supported | Minor | Medium |
| F-04 | Fiber photons can probe few-eV to sub-keV response | 2 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jaeckel 2019 [15] | full_text | confirmed |
| C-002 | Jaeckel 2021 [16] | full_text | confirmed |
| C-003 | Roy 2026 [17] | abstract | confirmed |
| C-004 | Vaccaro 2022 [21], arXiv v1 | full_text | confirmed |
| C-005 | D'Andrea 2021 [20], arXiv v1 | full_text | confirmed |
| C-006 | Vaccaro 2023 [22] | abstract | confirmed |
| C-007 | Brida 2012 [24], arXiv | full_text | confirmed |
| C-008 | JCGM 100:2008 (checklist benchmark) | full_text | confirmed |
| C-009 | Wilkinson 2016 (checklist benchmark) | full_text | confirmed |

## Appendix C: Limits of this review

- No pulse data or code; all numbers come from the text and figures. Fidelities were read from Fig. 6c (about ±0.01 %).
- The power-meter and laser details needed to judge D-02 are not in the paper.
- [17] and [22] were read as abstracts only; hosts holding open copies were refused by the network policy. [10], [11], [23] were not opened. [15], [16] were read as repository manuscripts and [20], [21], [24] as preprints.
- The publisher's landing page was not reachable.
