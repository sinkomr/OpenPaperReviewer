# Review of "Porous Silicon Microcavities Coupling Resonant Raman Enhancement with Light-Driven Biomolecular Redox Control"

| | |
|---|---|
| Paper | arXiv:2611.37504v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

**Read this first.** The posted v1 file contains only the Supporting Information. The main article is absent, and the displayed equations are blank. Most headline claims come from the arXiv abstract and cannot be checked against data. The verdicts apply to what is posted.

## 1. Summary

The abstract reports a porous-silicon microcavity that enhances the Raman signal of cytochrome c and, under laser light, reduces it in a power-dependent way. The posted file supports the optical simulation: resonance positions and field shape are reproduced by an independent transfer-matrix calculation. It also contains one series of nine ratio-versus-power points that rise strongly with power, which the text describes as a dataset with greater scatter. It does not contain the enhancement, solution or control data. The most important reason the main conclusions are not established is that the evidence for them is missing. Where data are shown, they do not separate the proposed semiconductor mechanism from simpler ones, and in the model the narrow cavity resonance near 570 nm does not coincide with either Raman band used.

**In plain language.** The authors describe a layered silicon structure that they say strengthens a protein's optical signal and lets laser light change the protein's chemical state. The file that was posted is only the appendix, so most of the measurements cannot be seen. The one data set shown does change with laser power, but other causes besides the silicon could produce that.

## 2. What the paper establishes

- A-01: from the stated indices and thicknesses, the structure has simulated resonances near 588, 505 and 570 nm.
- A-03: the simulated 570 nm resonance lies within the Raman-scattered range for 532 nm excitation, though not on the two analysed bands.
- C-03: the one plotted series reads 15.4 at its highest power (no uncertainty or replicate).
- A-04, A-05: the simulated field has a node at the cavity centre and maxima at its edges; the water-filled cavity has the broadest, strongest transmission peak.
- D-05: the proposed saturation law and a Michaelis–Menten curve are the same function for practical purposes over the measured powers.

Narrower forms of some other claims also stand: in one series the plotted ratio rises from about 1 to about 15–26 with power (C-01), and a saturating curve follows the trend (C-04, D-01). The data are transformed as intended in Fig. S3, under a wrong axis label (D-09). The scattered dataset is shown openly, with its outlier.

## 3. Main problems

### 3.1 Critical

None. No finding shows a headline claim to fail in every form; several cannot be evaluated.

### 3.2 Major

#### I-1: Main article and equations are missing (A-02, B-01, B-02, C-02, C-05, D-10)

There are no Raman spectra, enhancement values, mapping, solution or noncavity data, measured cavity spectrum or legible derivation. The 14-fold enhancement, its location, the change from 0.5 to 7.1, the absence of the effect in solution and the placement of the fabricated resonance therefore cannot be judged. No point of Fig. S1a reads 7.1. Fig. S7 puts the simulated field node at the cavity centre, so "central cavity region" (B-02) needs defining. **To resolve:** post the main article with rendered equations.

#### I-2: In the posted file, photoreduction rests on one scattered ratio series (C-01, C-04)

The SI calls this a dataset "exhibiting greater scatter" (p. 6), so the missing main text may hold better data, spectra and the controls the abstract mentions. Fig. S1a has nine powers without error bars or stated replicates. The 14 mW point (25.9) is nearly twice its neighbours and well above the 15.4 at 24 mW. A straight line fits worse than a saturating curve (residual sum of squares 221 against 154; 31 against 13 without the 14 mW point), but the half-saturation power is poorly fixed. No spectra, time series or return to low power are shown. Heating and direct photoreduction of the protein are ordinary causes of reduction [C-006; that work used 266 and 403 nm]. The rise is in the expected direction for reduction [C-007]. **To resolve:** replicated up-and-down power cycles with spectra, and solution and silicon-free controls at matched irradiance.

#### I-3: The cavity resonance does not coincide with the analysed bands (A-06)

With 532 nm excitation, 750 and 1635 cm⁻¹ scatter at 554 and 583 nm; 570 nm corresponds to 1253 cm⁻¹. The calculated resonance is 6–10 nm wide. In a normal-incidence transfer-matrix model the excitation lies in the stop band (reflectance 0.86), and the cavity mean |E|² is about 4 at 570 nm against 0.4 at 554 nm and 0.6 at 583 nm. The cavity can also change the ratio between the two bands (about 0.2 to 1.7 for resonances from 575 to 566 nm), which affects comparisons with solution. The resonance does lie in the Raman range (A-03) and near cytochrome bands at 1127 and 1313 cm⁻¹ [C-007]; which bands were enhanced is not stated. These are this review's calculations; collection angle and the real device could differ. **To resolve:** measured cavity spectrum in the collection geometry, and a correction of the band ratio using a non-redox reference.

#### I-4: The kinetic fits do not test the mechanism (D-01, D-02, D-06, D-07)

At the fitted values αP stays below 0.001, so the model reduces to an ordinary saturating hyperbola with one half-saturation constant, 2β/α. α and β are not separately determined. The paper also fits with the offset fixed at zero (p. 7), which does not remove the degeneracy. The linear plots re-use a fitted constant on the same points, and their slopes and intercepts give β values that differ from the nonlinear ones by factors of about 0.6 and 2 (within the large intercept uncertainty in S3b). The square-root form is known from photocatalysis kinetics [C-003]. Cytochrome c can be photoreduced without a semiconductor [C-006], and at a laser-power-dependent rate with an added donor [C-008]. **To resolve:** a test that changes the semiconductor or the carrier chemistry, such as a silicon-free cavity, different surface termination or a hole scavenger.

#### I-5: The stated potential goes further than the file shows (E-02)

Active redox control with enhanced readout needs measured enhancement, controls and reversibility, none of which is in the file.

## 4. Minor and cosmetic points

- E-01: the fits are compatible with a photocarrier mechanism, as the text says, and equally with direct photoreduction or heating [C-006]; say so.
- D-03: Fig. S1b reaches about 3.5e-4, above the stated 1e-4.
- D-04: Fig. S2b reaches 1.0e-4, above the stated 1e-5.
- C-06: the stable reduction level at each power is asserted without a time trace.
- D-08: the P^−1/2 approach needs αP ≫ 1, about 40–50 W or more.
- D-09: the Fig. S3 abscissa label should be 1/(sqrt(1+αP) − 1).
- Methods (not tied to a claim verdict): plotted transmission exceeds 1 in Fig. S5a and S5c; field values are not referred to the incident field.
- The ratio name is garbled in the arXiv listing abstract.

## 6. References

All five records match. [5] (full text of the main article) confirms the etching currents and layer design, not the quoted index values, and reports other cavities with measured resonances. [3] (abstract) gives the same functional form for a different reaction. [1], [2] and [4] (abstracts) are background that is consistent with their use.

## 7. Methods

Sound: simulation inputs are complete enough to reproduce positions and field shape; fits can be reproduced from the figures; the scattered dataset is shown. Gaps: missing main text and equations; no replicates, uncertainties or power reversal; non-identifiable fit parameters; no cavity-response correction; transmission above 1; no measured resonance in the file.

## 8. What would settle the open questions

1. A complete version of the article (smallest set for I-1).
2. Up-and-down power series with spectra and replicates on cavity, solution and a silicon-free control at matched irradiance (I-2, I-4).
3. Measured cavity spectrum and band-by-band response correction (I-3).
4. Time traces at fixed power; temperature estimate.
5. Fits in offset, amplitude and half-saturation power with uncertainties.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: device resonance near 570 nm | not established |
| A-03: overlaps Raman range | established (simulation) |
| B-01: about 14-fold enhancement | not established |
| B-02: maximum in central region | not established |
| C-01: power-dependent redox signatures | established in part |
| C-02: ratio 0.5 to 7.1 | not established |
| C-03: 15.4 at higher power | established as one unreplicated point |
| C-04: nonlinear saturating response | established in part |
| C-05: absent in solution, attenuated in control | not established |
| D-01: kinetic model describes the data | established in part |
| E-02: potential as photochemical interfaces | established in part |

"Not established" for the Cannot Evaluate claims means the posted file does not let them be judged, not that they are wrong.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Simulated resonances | 1 | Supported | none | High |
| A-02 | Device resonance placement | 2 | Cannot Evaluate | Major | High |
| A-03 | Overlap with Raman range | 1 | Supported | none | High |
| A-04 | Field profile in the cavity | 1 | Supported | none | High |
| A-05 | Contrast and linewidth | 1 | Supported | none | High |
| A-06 | Electromagnetic basis for enhancement | 2 | Partially Supported | Major | Medium |
| B-01 | 14-fold enhancement | 2 | Cannot Evaluate | Major | High |
| B-02 | Central-region maximum | 2 | Cannot Evaluate | Major | High |
| C-01 | Power-dependent redox signature | 2 | Partially Supported | Major | Medium |
| C-02 | Ratio from 0.5 to 7.1 | 2 | Cannot Evaluate | Major | High |
| C-03 | Ratio 15.4 at higher power | 2 | Supported | none | Medium |
| C-04 | Nonlinear saturating response | 2 | Partially Supported | Major | Medium |
| C-05 | Controls | 2 | Cannot Evaluate | Major | High |
| C-06 | Stationary state at each power | 1 | Cannot Evaluate | Minor | High |
| D-01 | Kinetic model describes the data | 2 | Partially Supported | Major | High |
| D-02 | Physically meaningful parameters | 2 | Unsupported | Major | High |
| D-03 | Model difference below 1e-4 | 1 | Contradicted | Minor | High |
| D-04 | Difference below 1e-5 | 1 | Contradicted | Minor | High |
| D-05 | Forms indistinguishable | 1 | Supported | none | High |
| D-06 | Linearised data as support | 2 | Unsupported | Major | High |
| D-07 | Distinct physical origin | 2 | Unsupported | Major | Medium |
| D-08 | Square-root approach to saturation | 1 | Partially Supported | Minor | Medium |
| D-09 | Linearisation figure | 1 | Partially Supported | Cosmetic | High |
| D-10 | Derivation from photophysics | 2 | Cannot Evaluate | Major | High |
| E-01 | Photocarrier-mediated mechanism | 2 | Partially Supported | Minor | High |
| E-02 | Potential as interfaces | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Srinivasan 2022 | abstract | confirmed |
| C-002 | Tran et al. 2023 | abstract | confirmed |
| C-003 | Mills & O'Rourke 2015 | abstract | confirmed |
| C-004 | Nosaka & Nosaka 2018 | abstract | confirmed |
| C-005 | Granizo et al. 2025 | full_text | confirmed |
| C-006 | Löwenich et al. 2008 | abstract | confirmed |
| C-007 | Brazhe et al. 2013 | full_text | confirmed |
| C-008 | Malyshka & Schweitzer-Stenner 2018 | abstract | confirmed |

## Appendix C: Limits of this review

- The main article was not available (arXiv listing, source link, Crossref title query and a web search). The run was automated, so it could not be requested.
- Equations (1)–(32) are blank; the model form used here is reconstructed from the text and Fig. S3 and checked against the plotted curves.
- Data points were read from figures (about ±0.2 in ratio).
- The optical estimates use a normal-incidence transfer-matrix model with wavelength-independent indices and an assumed silicon substrate index of 4.15 + 0.04i; they are not a full emission calculation.
- Six sources were read as abstracts only (C-001 to C-004, C-006, C-008); "all" verification means each was opened at least at that level. The supplement of [5] was not opened.
- Data and code are not provided.
