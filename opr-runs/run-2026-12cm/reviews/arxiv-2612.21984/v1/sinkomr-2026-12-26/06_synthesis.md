# Review of "Contrasting orbital and Zeeman responses of s- and p-shell excitonic transitions in a single GaAlAs quantum dot"

| | |
|---|---|
| Paper | arXiv:2612.21984v1 |
| Notices on the paper | none found on the arXiv landing page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows the neutral exciton line X and a p-shell line assigned to the triexciton, 3X, of one GaAlAs dot to 19 T. The measurements hold up: X shifts up monotonically, 3X redshifts to a minimum near 13.5 T and turns up, and their Zeeman splittings differ about threefold at low field and bend in opposite directions. A Fock-Darwin model with shared confinement energy and mass describes the mean energies. The main problem is what the fitted numbers mean. The quoted values are not those of an unweighted fit of the plotted data; they are recovered when the 3X residuals are multiplied by about 0.22, a weighting the paper does not mention. Depending on how much each line is allowed to set it, from X alone to an unweighted fit of both, ħω0 runs from about 17 to 20.4 meV, far outside the quoted ±0.12 meV, and the shared fit does not sharply test that the two lines see the same confinement.

**In plain language.** The researchers shone light on one tiny semiconductor "artificial atom" in a very strong magnet and watched how two of its colours moved. What they saw is clear. The numbers they extract about the size of the trap are much less certain than the stated error bars suggest, because they depend on choices in the curve fitting.

## 2. What the paper establishes

- The line shifts: B-01, B-02, B-03. The raw intensity map supports the extracted points.
- The Zeeman behaviour: D-01, D-02, D-03, D-05. The low-field g factors and both nonlinear fits (D-04, D-08) reproduce on independent refit.
- A compact description of both mean energies (C-01), with algebra that checks out (B-04, B-05, C-04), and within it an effective coupling of about 5.7 meV (C-03).
- The line assignments, by analogy with characterised dots of the same structure (A-04, A-05), and the larger 3X fine structure reported earlier (A-07).
- A difference between the Zeeman response of the s- and p-shell lines of this dot (E-05), with a valence-band origin offered as consistent and not as proven (E-02, E-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The fitted orbital parameters depend on an unstated weighting (C-02)

An unweighted least-squares fit of Eqs. (3) and (7) to the 78 points of Fig. 4 gives ħω0 = 20.39 meV, µ* = 0.0827 m0 and |Vmix| = 5.95 meV, against 19.74, 0.08426 and 5.67 quoted. All five quoted parameters are recovered when the 3X residuals are multiplied by 0.22. Over residual weights of 0.01 to 100 for 3X, ħω0 spans 17.3 to 20.4 meV; the extremes amount to fits of one line that miss the other, and X alone gives 17.2 ± 0.4 meV. The coupling is steadier: 5.5 to 6.0 meV in fits that describe both lines. The parameters are correlated at 0.97-1.00. The quoted uncertainties are therefore errors at a fixed weighting and model, not uncertainties of the physical quantities. Stating the weighting and giving ranges would resolve this.

#### I-2: The shared fit shows compatibility, not a measured common confinement (C-05)

Fitted alone, X gives ħω0 = 17.2 ± 0.4 meV and 3X gives 19.2 ± 0.7 meV. A shared value still fits (pooled rms 6.9 against 5.8 µeV for separate fits), because Eg, ΔC and the coupling move to compensate. The 3X curve by itself does not pin down the model: changing the assumed orbital moment of the pair from 0.9 to 1.2 moves ħω0 from 22 to 16 meV while the fit keeps improving. That one dot has one confining potential is reasonable beforehand; the fit is compatible with it to roughly 10-20 %.

## 4. Minor and cosmetic points

- C-03 (judged Supported): the quoted |Vmix| = 5.670 ± 0.055 meV is far more precise than the fit choices allow; about 5.7 meV holds within the two-level model.
- D-06: the 3X splitting is already sublinear well below 10 T.
- D-07: a quadratic fits 3X only modestly worse (15.8 against 12.6 µeV rms); residuals should be shown.
- C-07: the confinement energy is compared with a single-particle hole value in InAs dots.
- E-03: ref. [15] (arXiv version) shows no anticrossings or field-dependent g factor; ref. [16] could not be read. E-01 rests on [17], not [15].
- E-07: the closing statement generalizes from one dot.
- A-03: the excitation-condition statement could not be checked beyond the abstract of [26].
- A-06: no polarization analysis is described for separating σ+ and σ-.
- Not claims: the arXiv comments say 3 figures, the PDF has 5; the stronger line near 1.6112 eV in Fig. 2 is not discussed; the predicted upper 3X branch near 1.6217 eV is not addressed.

## 6. References

Supports its use: [21] (for the family of dots), [17] (X form and mechanism), [38] (abstract). Supports in part: [37], [7] (abstract). Does not support the specific statement, on the arXiv version: [15]. Could not access: [16], [26] (abstracts only).

## 7. Methods

The measurement is a standard one and the raw map is shown. Resolution, peak-position uncertainty, line shape, polarization analysis and fit weighting are not stated. No data or code statement. One dot.

## 8. What would settle the open questions

1. State the fit weighting and publish the peak positions; show residuals and separate fits beside the joint one, with parameter ranges (I-1, I-2). This is the smallest set for the Major findings, and needs no new measurement.
2. An independent measure of the confinement energy of this dot (d-shell lines or excitation spectroscopy) (I-2).
3. A power series and correlation data for this dot; identification of the 1.6112 eV line.
4. The same analysis on further dots.
5. A multiband calculation, or separate electron and hole g factors, for the valence-band interpretation.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: X is the s-shell exciton | established |
| A-05: 3X is a p-shell triexciton line | established |
| B-01: X rises monotonically | established |
| B-02: 3X redshifts, then turns up | established |
| C-01: shared-parameter fit describes both | established |
| C-02: ħω0 ≈ 19.7 meV, µ* ≈ 0.084 m0 | established in part |
| C-03: coupling ≈ 5.7 meV | established, as an effective value of the model |
| C-05: same lateral potential | established in part |
| D-02: 3X splitting about three times X | established |
| D-03: X superlinear | established |
| D-05: 3X sublinear | established |
| E-04: consistent with valence-band modification | established |
| E-05: shell dependence of Zeeman response | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sample structure | 1 | Supported | none | Medium |
| A-02 | Dot density and emission range | 1 | Supported | none | Medium |
| A-03 | Excitation condition | 1 | Cannot Evaluate | Minor | Low |
| A-04 | X line assignment | 1 | Supported | none | Medium |
| A-05 | 3X line assignment | 2 | Supported | none | Medium |
| A-06 | Polarization labels | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Fine structure of 3X | 1 | Supported | none | High |
| B-01 | X shifts up monotonically | 1 | Supported | none | High |
| B-02 | 3X redshifts then turns up | 1 | Supported | none | High |
| B-03 | Both 3X components are non-monotonic | 1 | Supported | none | High |
| B-04 | Minimum from Eq. (8) | 1 | Supported | none | High |
| B-05 | Diamagnetic coefficient | 1 | Supported | none | High |
| C-01 | Shared-parameter fit describes both curves | 2 | Supported | none | High |
| C-02 | Confinement energy and reduced mass | 2 | Partially Supported | Major | High |
| C-03 | Configuration coupling | 2 | Supported | none | Medium |
| C-04 | Negative shift is not negative diamagnetism | 1 | Supported | none | High |
| C-05 | Same lateral potential | 2 | Partially Supported | Major | High |
| C-06 | p-shell signature | 2 | Supported | none | Medium |
| C-07 | Confinement energy against literature | 1 | Partially Supported | Minor | Medium |
| C-08 | Reduced mass against quantum wells | 1 | Supported | none | Medium |
| D-01 | Low-field g factors | 1 | Supported | none | High |
| D-02 | Three times larger | 1 | Supported | none | High |
| D-03 | X superlinear | 1 | Supported | none | High |
| D-04 | X fit | 1 | Supported | none | High |
| D-05 | 3X sublinear | 1 | Supported | none | High |
| D-06 | Where sublinearity starts | 1 | Partially Supported | Minor | High |
| D-07 | Quadratic form rejected | 1 | Partially Supported | Minor | High |
| D-08 | 3X fit | 1 | Supported | none | High |
| E-01 | Multiband calculations and hole g | 1 | Supported | none | High |
| E-02 | X nonlinearity and HH-LH mixing | 2 | Supported | none | Medium |
| E-03 | Excited hole states in calculations | 1 | Cannot Evaluate | Minor | Medium |
| E-04 | Valence-band modification of s and p states | 2 | Supported | none | Medium |
| E-05 | Shell dependence | 2 | Supported | none | Medium |
| E-06 | Same-dot comparison | 1 | Supported | none | High |
| E-07 | Significance | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Molas et al., EPL 113, 17004 (2016) | full_text (arXiv) | confirmed |
| C-002 | Jovanov et al., PRB 85, 165433 (2012) | full_text (arXiv) | confirmed |
| C-003 | Climente et al., PRB 72, 233305 (2005) | full_text (arXiv) | confirmed |
| C-004 | Blokland et al., PRB 75, 233305 (2007) | abstract | confirmed |
| C-005 | Haldar et al., Sci. Rep. 7, 4905 (2017) | abstract | confirmed |
| C-006 | Reuter et al., PRL 94, 026808 (2005) | full_text (arXiv) | confirmed |
| C-007 | Babiński et al., PRB 74, 155301 (2006) | abstract | confirmed |
| C-008 | Piętka et al., PRB 87, 035310 (2013) | abstract | confirmed |

## Appendix C: Limits of this review

- Every source the review relies on was opened, but [7], [16], [26] and [38] only as abstracts, so statements resting on them are limited to what the abstracts say. The paper's refs. [25], [32], [33] and [35] were not opened and no finding relies on them.
- Refs. [15], [17], [21], [37] were read as arXiv versions.
- Data were read from vector figures, not obtained from the authors; the refits assume the plotted points are the fitted data.
- The fit weighting that reproduces the quoted values is an inference; the authors' procedure is not stated.
- No supplementary material exists or was supplied.
