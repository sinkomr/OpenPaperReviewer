# Review of "Accurate noise spectroscopy using quantum sensing ensembles"

| | |
|---|---|
| Paper | arXiv:2609.16643v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes fitting ensemble dynamical-decoupling data with an average over the sensor depth distribution, tests this in simulation, and applies it to 2 keV and 4 keV NV ensembles calibrated by surface NMR. The averaging model, the timing-dependent sampling of the ensemble and the amplitude-depth ambiguity are sound. The accuracy and noise-tolerance statements are stronger than the simulations support. The single most important problem is that the experiment does not yet validate the method: the two source spectra differ by two to three times in amplitude at equal depth and by about four quoted standard errors in exponent.

**In plain language.** Many tiny sensors at different depths each hear surface noise at a different volume, and the paper shows how to untangle that on a computer. The idea is reasonable. In the real measurements the two sensor sets do not agree closely, so the experiment does not yet show how accurate the method is.

## 2. What the paper establishes

- Sequence timing changes both the probed frequency and which sensors contribute (A-02, A-03), and the short-time limit returns the spectral shape with a depth-averaged strength (A-04).
- Noise amplitude and depth scale cannot be separated without a depth calibration (A-05). This is derived correctly and demonstrated clearly.
- Ignoring the distribution biases the fitted exponent substantially in the simulated case (B-01), by enough to matter for critical-exponent work (E-02).
- A Lorentzian cut-off inside the band can be told from a power law in simulation, weakly at 2 % noise (B-07).
- A single Lorentzian fits the experimental data about twice as badly as a power law (D-04).
- The delta-filter inversion is standard (A-01).

Methods done well: repeated noisy realisations, several guess distribution shapes, a second depth law and alternative spectral shapes shown openly, and a global multi-N NMR fit against two known surface species.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The two ensembles do not confirm one another (D-06, D-07, D-08, D-10, D-12)

Exponents are 0.54(2) and 0.65(2); at a common depth of 8 nm the amplitudes differ by about 3 times at 1e6 and 2.2 times at 1e7 (Fig. S10c). The 4 keV double-Lorentzian spectrum differs from its power law by about 3 times near 1e7. The d^-4 law expected for a surface spin layer [C-002] fits the 4 keV data better (chi2 0.093 against 0.152) but moves the exponents apart (0.57, 0.76); d^-3 was retained partly for the closer agreement. The paper notes the 4 keV double-Lorentzian cut-off and suggests an untested bulk term (SI III C). What stands: both ensembles give a sublinear, broadband-like spectrum. The statement that their agreement shows the accuracy of the method does not. **Resolve:** a joint fit with one source spectrum, a measured or fitted depth law, and errors that include calibration and model choice.

#### I-2: The NMR depth calibration omits depth-dependent weighting (C-02)

Eq. S26 averages the NMR contrast with P(d) only, although each depth is also attenuated by its background decoherence, the effect the paper is about. The reviewer's rough estimate is that the signal-weighted mean depth of a 2 keV-like ensemble moves from 5.1 to 5.8-6.6 nm between N = 64 and 256, so fitted distributions are probably too deep (a second calculation in verification gave a mean about 28 % too deep for an assumed profile). Amplitude scales as depth cubed. **Resolve:** refit with the weighting, self-consistently, with parameter intervals.

#### I-3: Accuracy and noise tolerance are overstated (B-02, B-03, B-05, B-06)

At 2 % noise the exponent accuracy for widths of 1-5 nm has a median near 0.82-0.87 (Fig. S2). The amplitude score appears to be computed on C in 10^C (inferred from Fig. S1; no definition is given), so that 98 % allows a factor of 1.66. A 10 % depth-scale error alone gives up to 33 % amplitude error. The width and noise tolerances were never swept together. What stands: with a known distribution, depth law and spectral family, the exponent is recovered at low noise, and at 2 % for broad distributions. **Resolve:** a joint sweep with fractional errors.

## 4. Minor and cosmetic points

- First-point normalisation (D-02, D-03): each decay is referred to its first point, where coherence is already about 0.62 of its zero-time value. This produces the steep high-frequency roll-off in Fig. 5d, which Eq. 2 alone cannot. The fitted curves show the same roll-off, so the model was evidently treated alike; the paper should say so, and the plotted spectra are not the Eq. 1 ensemble spectra.
- The residual stops selecting accurate depth guesses at 2 % noise (Fig. S4d), which the SI acknowledges (B-04).
- Bias field: the data imply about 64 mT, not 70 mT (C-01).
- The frequency axis is angular (rad/s) though labelled Hz; "1 to 10 MHz" matches neither convention (D-01).
- Mean depths lack uncertainties (C-03).
- The comparison of the experimental residual ratio with the simulated distinction factor reverses truth and ratio (D-05).
- The bulk-noise explanation (D-09) and the distributed-Lorentzian mechanism (D-11) are untested.
- "Precluded" sensitivity gains (E-01) and "straightforward" extension (E-03) need narrower wording.
- Experimental-section references to Fig. 4a, 4b, 4d, 4e, 4f mean Fig. 5 (and "Fig. 4b" for the distinction factor means Fig. 4c).
- Fig. 5f legend labels the blue line S4 instead of S2. Fig. S5 caption says "amplitude" for both rows.
- The "close" guess is given as 85 % width accuracy (Fig. 4c caption) and over 96 % total accuracy (SI II G).
- Eq. 1 drops filter harmonics without saying so (A-01).

## 6. References

Romach et al. [C-001], Potts and Zhang [C-004] and Healey et al. 2021 [C-007] support their uses. Szankowski et al. [C-005], Pham et al. [C-003] and Shehata et al. [C-006] support them in part: the harmonics, the ensemble average and the diamond-surface attribution are not in those sources. One uncited work matters for the depth law: Myers et al. [C-002]. Johnston [C-009] and Feder et al. [C-010] were checked by abstract only. Other references were not read.

## 7. Methods

Depth calibration has a gap that affects the experimental amplitudes; the normalisation of the fitted model is not described. The spectral model tests are useful but their model dependence is not carried into the conclusions. Simulations are informative on ambiguity and bias; the metrics and tolerance statements need work. No error budget, known-source control, repeat spots, or data and code statement.

## 8. What would settle the open questions

1. Joint fit of both ensembles with one source spectrum and a free depth exponent, with a full error budget (I-1; there are no Critical findings).
2. Redo the NMR depth fit with background weighting and report intervals.
3. Test on an injected, known noise spectrum.
4. Show uncorrected against corrected experimental fits.
5. Sweep width error and noise together, quoting fractional errors in linear amplitude.
6. State the fitted model including normalisation, and compare with a free-amplitude fit to raw contrast.
7. Release raw decays and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: timing sets frequency selectivity and ensemble weighting | established |
| B-01: ignoring the distribution biases the exponent | established |
| B-02: including the distribution allows accurate extraction | established in part |
| B-06: 10 % width knowledge suffices up to 2 % noise | established in part |
| D-07: similar exponents reflect a common surface noise | established in part |
| D-08: consistent information from two distinct ensembles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Delta-filter inversion | 1 | Supported | none | High |
| A-02 | Ensemble coherence sum | 1 | Supported | none | High |
| A-03 | Dual role of timing | 1 | Supported | none | High |
| A-04 | Short-time limit | 1 | Supported | none | High |
| A-05 | Coupling ambiguity | 1 | Supported | none | High |
| B-01 | Error from ignoring the distribution | 2 | Supported | none | Medium |
| B-02 | Accurate parameter extraction | 2 | Partially Supported | Major | Medium |
| B-03 | Robust up to 2 % noise | 2 | Partially Supported | Major | High |
| B-04 | Residual as selector | 2 | Partially Supported | Minor | High |
| B-05 | Width is what matters | 2 | Partially Supported | Major | Medium |
| B-06 | 10 % width and 2 % noise | 2 | Partially Supported | Major | Medium |
| B-07 | Identifying a Lorentzian cut-off | 2 | Supported | none | Medium |
| C-01 | Bias field value | 1 | Contradicted | Minor | Medium |
| C-02 | NV-NMR depth distributions | 2 | Partially Supported | Major | Medium |
| C-03 | Mean depths | 2 | Partially Supported | Minor | Medium |
| D-01 | Stated frequency range | 1 | Contradicted | Minor | High |
| D-02 | First-point normalisation | 2 | Partially Supported | Minor | Medium |
| D-03 | Curvature not a cut-off; power law fits | 2 | Partially Supported | Minor | Medium |
| D-04 | Lorentzian residual ratio | 1 | Supported | none | High |
| D-05 | Match with distinction factor | 2 | Unsupported | Minor | High |
| D-06 | Power law and double Lorentzian agree | 2 | Partially Supported | Major | High |
| D-07 | Similar exponents | 2 | Partially Supported | Major | High |
| D-08 | Consistent information from two ensembles | 2 | Partially Supported | Major | High |
| D-09 | Bulk noise explanation | 2 | Unsupported | Minor | Medium |
| D-10 | Agreement shows accuracy | 2 | Unsupported | Major | High |
| D-11 | Power law from distributed Lorentzians | 2 | Unsupported | Minor | Medium |
| D-12 | Depth law d^-3 and its selection | 2 | Partially Supported | Major | Medium |
| E-01 | Gains previously precluded | 2 | Partially Supported | Minor | Low |
| E-02 | Error could mislead critical behaviour | 1 | Supported | none | Medium |
| E-03 | Extension to other platforms | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Romach et al., PRL 114, 017601 (2015) | full_text | confirmed |
| C-002 | Myers et al., PRL 113, 027602 (2014) | full_text | confirmed |
| C-003 | Pham et al., PRB 93, 045425 (2016) | full_text | confirmed |
| C-004 | Potts and Zhang, Nano Lett. 25, 17677 (2025) | full_text | confirmed |
| C-005 | Szankowski et al., J. Phys. Condens. Matter 29, 333001 (2017) | full_text | confirmed |
| C-006 | Shehata et al., PRB 108, 045305 (2023) | full_text | confirmed |
| C-007 | Healey et al., Phys. Rev. Appl. 15, 054052 (2021) | full_text | confirmed |
| C-008 | Ziffer et al., arXiv:2407.05614 (2024) | abstract | confirmed |
| C-009 | Johnston, PRB 74, 184430 (2006) | abstract | confirmed |
| C-010 | Feder et al., Nature 645, 73 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data and code were not available; the normalisation and weighting effects were estimated with the reviewer's own simplified forward model and an assumed distribution shape, not refitted to the data.
- Values read from plots carry roughly 10-20 % uncertainty on logarithmic axes.
- Sources were read as arXiv versions, not the journal versions; C-008 to C-010 by abstract only.
- References [1]-[8], [11]-[14], [17], [20]-[23], [25]-[31], [34]-[37] were not read. The checklist cards' own benchmark sources were not re-opened.
