# Review of "Quantum displacement sensing with a superconducting microwave cavity containing more than 1000 thermal photons"

| | |
|---|---|
| Paper | arXiv:2612.06205v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper heats a superconducting cavity with injected noise and senses small displacements of it with a cold transmon, for three tasks: estimating one quadrature, estimating intensity, and two-class discrimination. The central demonstration stands: a cat-state interferometer still produces resolved fringes at the highest noise setting, and the protocols beat ideal passive measurements by large margins. Several numbers need correction or qualification. The ideal heterodyne curve used as the classification baseline lies, above an occupation of about 1, far below what the paper's own model allows, which inflates the classification margins. The noise occupation, and with it "1400" and the advantage factors, rests on calibrations that the one simulation-free check does not support at its quoted precision.

**In plain language.** Sensors of this kind are usually cooled so that random thermal jiggling does not hide the signal. The authors show that a quantum trick lets the sensor keep working while very noisy. That result is convincing. Some of the "how many times better" figures are larger than the data justify, mostly because the ordinary method being compared against was drawn too weak in one of the three tests.

## 2. What the paper establishes

- A broadband noise bath can set the cavity occupation (A-01), and an ideal version of the protocol keeps sensitivity at any occupation (A-05, B-01).
- The transmon stays coherent and fringes remain visible at the highest noise setting (A-04, B-02).
- Squeezing-equivalent gain of about 19 to 21 dB at an occupation of about 300, and a 16n against 4n advantage over idler-only SU(1,1) in the ideal large-occupation limit (B-04, B-05).
- The limits for Gaussian probes and for passive detectors are correct (B-06, C-06), and intensity sensitivity stays above zero (C-02).
- Shallower classifiers do better at high noise (D-01).
- The protocols keep substantial advantages over ideal passive baselines, and point to sensing where the sensor cannot be cooled (E-02, E-04).

Methods done well: raw fringes are shown across the whole noise range; several calibration methods are reported, including one that needs no simulation; comparisons are made against lossless detectors.

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The ideal heterodyne baseline is too low (D-03, D-04, D-06, D-07)

Under the paper's model (noise variance occupation plus one, Eq. D6) a threshold on the heterodyne amplitude gives about 59% accuracy at occupation 10 and 55% at 19. Fig. 4c shows 50.7% and 50.1%. The excess over 50% must fall as one over (occupation + 1); the plotted curve falls much faster, and no noise variance linear in occupation reproduces its shape. Consequences, for a second class uniform over the area as Fig. 14a shows: the margin at occupation 10 is about 14 points, not 20; the "8 times weaker signal" figure is about 4.5; the "5 times" figure is about 4. The advantage itself remains. The recomputation assumes equal class priors. It does not reproduce the paper's 90.4% near zero occupation, which lies above the recomputed limit; rescaling to match it would shrink the factors further, to about 3 to 3.5. It would be overturned by the authors' baseline formula or code showing a different noise model.

![Paper's heterodyne curve and recomputed curves](figures/fig4c_heterodyne.png)

*The dots fall to chance roughly ten times earlier in occupation than the recomputed curves. From Fig. 4c of Prabhu et al., arXiv:2612.06205v1; the curve was read as points and redrawn, with recomputed curves added.*

#### I-2: The occupation scale carries an unresolved offset (A-02, A-03, B-03, C-03)

The characteristic-function calibration reads 0.6 to 0.75 of the Hahn-echo value at 15 to 18 dB of attenuation (Fig. 7d), while the text says the methods generally agree. The appendix notes that this method loses fidelity at high occupation, without quantifying it. Results use the Hahn-echo scale, about 1400 at the top, where two other simulation-based methods give about 1200. With the characteristic-function scale the 130x factor becomes about 80x and the 200x about 110x. If the same ratio held at the top, 1400 would be about 850 to 1050; that is an extrapolation with no data behind it. The advantages survive; their sizes and the headline occupation are uncertain at the 20 to 40% level. Resolving it needs the calibration values, the beta calibration, and an error budget.

#### I-3: "Effective up to 1400" holds for one protocol (E-01)

Only the single-quadrature protocol was run to about 1400. Intensity data stop at 74. The classifier reaches about 1000, where its accuracy is within error of 50%, and is clearly useful to a few hundred.

## 4. Minor and cosmetic points

- The SU(1,1) comparison "for all the tasks" is not shown for classification: Fig. 4c puts ideal SU(1,1) at photon number 1 (90%) above the ideal depth-5 circuit (80%), and the circuit's photon number is not given (E-03). No conclusion in the abstract or discussion rests on it.
- "More than 20 dB" of equivalent squeezing is about 19 dB on the lower calibration (B-04).
- Deep circuits' dark count rises before occupation 10 (C-01).
- The advantage "above 500" depends on the calibration and is quoted in the appendix at an occupation of 100 while data stop at 74 (C-04).
- Convergence to 2n+1 is not reached by N = 10, and the large-occupation line sits at about 40% of the bound (C-05).
- "No further improvement beyond N = 5" has no data shown (D-02).
- Above-chance accuracy at occupation 1000 is not resolved (D-05).
- The dark-matter scan-rate remark has no estimate behind it (E-05).
- The definition of theta after Eq. (G20) is off by factors of two; the sign of the dispersive term differs between Eqs. (2), (B1) and (G34); epsilon and its conjugate appear swapped in Eq. (G58) relative to Eq. (2).
- The abstract names heterodyne as the intensity baseline and the body number-resolving detection; the two differ by about 1% at the occupation quoted.

## 6. References

The seven references examined ([23], [25], [33], [38], [43], [49], [50]) support the uses the paper makes of them. Each was read in its arXiv version, in the passages bearing on that use. Other references were not examined.

## 7. Methods

The noise-injection and fringe measurements are well designed. The main gaps are the calibration offset, the unreproducible heterodyne baseline, missing shot numbers and error-bar definitions for classification, best-depth selection from the quoted data, and missing photon numbers and cycle times for resource comparisons. The data deposit was not opened.

## 8. What would settle the open questions

1. The class sampling, formula and code for the heterodyne curves in Fig. 4c (settles I-1).
2. Calibration values with uncertainties for all four methods at 14 to 26 dB, and the beta calibration; ideally an independent occupation measurement nearer 0 dB (I-2).
3. Advantage factors with uncertainties, depth chosen on held-out data.
4. Shot numbers and a significance test at occupation 1000; classifier photon number against SU(1,1) (E-03, D-05).

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: occupation up to 1400, above 300 K | established in part |
| B-03: 130 times fewer rounds than homodyne | established in part |
| C-03: 200 times fewer rounds than number-resolving detection | established in part |
| D-06: signal 5 times weaker than heterodyne needs | established in part |
| E-01: protocols effective up to about 1400 | established in part |
| E-02: substantial advantage on three tasks | established |
| E-04: a path to sensing without isolation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | engineered Markovian bath | 1 | Supported | none | High |
| A-02 | agreement of the nth calibrations | 2 | Partially Supported | Major | Medium |
| A-03 | nth up to 1400 ± 100 and more than 300 K | 2 | Partially Supported | Major | Medium |
| A-04 | transmon stays coherent above 1000 photons | 2 | Supported | none | High |
| A-05 | ideal protocol keeps sensitivity at any nth | 1 | Supported | none | High |
| B-01 | cat-protocol phase independent of the initial state | 1 | Supported | none | High |
| B-02 | small cats remain sensitive to nth of about 1400 | 2 | Supported | none | Medium |
| B-03 | 130 times fewer rounds than ideal homodyne at nth of about 300 | 2 | Partially Supported | Major | Medium |
| B-04 | equivalent squeezing above 20 dB | 1 | Partially Supported | Minor | Medium |
| B-05 | ideal F = 16n against 4n for idler-only SU(1,1) | 1 | Supported | none | High |
| B-06 | Gaussian probes are limited to sensitivity falling with nth | 2 | Supported | none | High |
| C-01 | dark count robust to nth of about 10 | 2 | Partially Supported | Minor | High |
| C-02 | sensitivity falls with nth but stays above zero | 1 | Supported | none | Medium |
| C-03 | 200 times fewer rounds than ideal number-resolving detection | 2 | Partially Supported | Major | Medium |
| C-04 | advantage above 500 at ncutoff = 1 | 2 | Partially Supported | Minor | Medium |
| C-05 | optimized sensitivity converges to 2n + 1 | 1 | Partially Supported | Minor | High |
| C-06 | thermal photons degrade even an ideal detector | 1 | Supported | none | High |
| D-01 | shallower circuits win at high nth | 1 | Supported | none | High |
| D-02 | no improvement beyond N = 5 | 1 | Cannot Evaluate | Minor | High |
| D-03 | heterodyne degrades rapidly to chance | 2 | Partially Supported | Major | High |
| D-04 | 20 percentage points at nth of about 10 | 2 | Contradicted | Major | High |
| D-05 | statistically above chance up to nth = 1000 | 2 | Unsupported | Minor | Medium |
| D-06 | same accuracy as heterodyne on a signal 5 times stronger | 2 | Partially Supported | Major | Medium |
| D-07 | 8 times weaker at nth of about 300 | 2 | Contradicted | Major | High |
| E-01 | protocols effective up to nth of about 1400 | 2 | Partially Supported | Major | Medium |
| E-02 | substantial advantage for each of three tasks | 2 | Supported | none | High |
| E-03 | higher sensitivity than SU(1,1) at the same n for all tasks | 2 | Partially Supported | Minor | Medium |
| E-04 | a path for sensing where the sensor cannot be isolated | 2 | Supported | none | Medium |
| E-05 | would substantially increase dark-matter scan rate | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Eickbusch et al., arXiv:2111.06414 | full_text | confirmed |
| C-002 | Gorecki et al., arXiv:2208.09386 | full_text | confirmed |
| C-003 | Grochowski and Filip, arXiv:2505.20832 | full_text | confirmed |
| C-004 | Gilmore et al., arXiv:2103.08690 | full_text | confirmed |
| C-005 | Grochowski, arXiv:2606.13650 | full_text | confirmed |
| C-006 | Prabhu et al., arXiv:2604.13177 | full_text | confirmed |
| C-007 | Yang et al., arXiv:2406.03389 | full_text | confirmed |
| C-008 to C-014 | Refs. [21], [30], [40], [45], [65], [68], [75]: records checked in triage only; no finding rests on them | metadata | unverified |

## Appendix C: Limits of this review

- The Zenodo data deposit was blocked by the network policy and not opened.
- Values from plots were read from page renders and embedded rasters; typical uncertainty 5% on calibration points and 0.5 to 1.5 points on accuracies.
- Circuit simulations and training were not reproduced. The heterodyne baseline was recomputed independently.
- References outside the seven listed were not read; those read were read in part.
- Sources are arXiv versions; publisher versions and notices on them were not checked.
- No person has checked this review.
