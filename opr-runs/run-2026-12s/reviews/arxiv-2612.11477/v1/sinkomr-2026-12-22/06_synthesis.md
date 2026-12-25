# Review of "The heavy Fermi polaron II: injection and ejection spectroscopy"

| | |
|---|---|
| Paper | arXiv:2612.11477v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports injection and ejection spectra of 133Cs impurities in a degenerate 6Li Fermi gas (mass ratio 22) across a Feshbach resonance, and compares them with the functional determinant approach (FDA), a Chevy ansatz and a mass-gap model. The line shapes, branches and tails at T/TF = 0.19 are reproduced well, semi-quantitatively, by theory with no parameters fitted to the spectra, and the data set is broad. Several statements are stronger than the figures: ejection amplitudes differ by up to about 40% in places; the single saturation curve used to turn transferred fraction into a spectral function has systematic outliers and a correction of a factor 2 to 4 where the text says it is negligible; thermal equilibrium is not shown to have converged; and the small ejection peak shifts read as a possible polaron-to-molaron crossover are compared across different temperatures and without a systematic error budget. No finding was rated Critical: every headline claim is either supported or survives in a narrower form. The most important reason for caution is that the step in the peak residuals is not yet separated from mobility without a molecule, light shifts, saturation correction or other systematics.

**In plain language.** The experiment measures how a heavy atom behaves inside a cloud of much lighter fermions, and two standard theories describe what is seen reasonably well. Some finer claims, especially a hint that the atom changes from one kind of quasiparticle to another, are not yet established. The method used to correct strong signals also needs an independent check.

## 2. What the paper establishes

- The system is the heaviest stable-alkali mass ratio (A-01), with a well-characterised, nearly homogeneous bath (A-02, A-03, A-07), negligible finite-range and final-state corrections (A-04, A-05).
- Injection shows attractive and repulsive branches, and ejection an attractive peak with a long tail (C-04, C-05); injection agrees with theory within the scatter in the panels of Fig. 4 (C-02), and FDA and Chevy are nearly indistinguishable at the experimental resolution (C-07); resolution matters mainly at weak coupling (C-06).
- Cloud-size averaging and impurity momentum are small effects in the calculations shown (B-09, B-11).
- The injection–ejection relation is quoted correctly (C-11).
- The cited theories do not reproduce the equal-mass jump at unitarity, as the paper says (E-06).
- At high T/TF the measured ejection peak stays shifted by several kHz while FDA predicts almost none (E-04). Injection broadens and centres near zero as predicted (E-08); the structure stays a broad peak with a tail (E-01).
- The model's polaron–dimer splitting is small against kB T, so both would be populated (D-06, E-07).
- Raw transferred fractions for single realizations are shown, and no parameters are fitted to the spectra themselves (B-07, narrower form).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Saturation correction and inversion to the spectral function (B-03, B-05, B-06, C-01)

Figs. 3 and 8 show systematic spread between interactions (+0.96 saturates near 0.3 against a curve near 0.55), and the fit parameters differ between injection and ejection. Eq. (2) is calibrated only at the peak, with an abscissa from FDA. The text says the correction leaves strongly interacting spectra essentially unchanged because alpha < 0.3, but Figs. 4 and 7 have ejection peaks at 0.55 to 0.62, where alpha_cor/alpha is about 2.3 to 3.6 (B-05). The spectral function is therefore inferred, not directly measured. Resolution: weak-drive spectra compared with corrected strong-drive ones, and propagation of C0, C1.

#### I-2: Thermal equilibrium of the ejection initial state (B-01)

Only one hold series is shown (1/(kF a) = 0.48). Traces at 3 and 4 ms keep a feature near zero absent at 5 ms, and nothing later is shown, so convergence is not visible. The companion Letter states holds of 3 to 15 ms. Resolution: converged series per regime with atom number and temperature.

#### I-3: Stated level of ejection agreement with theory (C-03, C-09)

Line shapes and tails are reproduced, and injection agrees well (C-02), but ejection peak heights differ (-1.02: about 0.75 data against 0.53 theory; +0.69 and +0.96 in Fig. 7), so 'well captured' and the abstract's summary hold semi-quantitatively. No agreement measure is given, and the EF band cannot absorb amplitude differences. Resolution: residuals with uncertainties.

#### I-4: Peak deviations and the polaron-to-molaron reading (D-01, D-02, D-03)

The residual is positive up to 1/(kF a) = +0.20 and negative from +0.32; the step is not at the drawn crossing (+0.13). The inset carries no error budget, although the paper says the residuals are smaller than the EF uncertainty; Raman intensity rises threefold across the ejection data with no bound on a shift of the bare transition; the model splitting (below 0.05 EF) is smaller than both kB T and the step. Mobility alone improves agreement (r.m.s. residual read from Fig. 10a: 0.080 EF FDA, 0.063 Chevy, 0.045 mass-gap at T = 0) without identifying a crossover. Resolution: finite-temperature mobile-impurity calculation through the same pipeline, intensity and field controls.

#### I-5: Mass-gap agreement and the role of the dimer (D-04, D-07)

The mass-gap residual in Fig. 10a has the same broad sign pattern and a step, and is closer to the data in r.m.s., but differs by factors of 2 or more at many points (0.002 against 0.033 at -1.02), has the opposite sign at +0.20, steps at a different place and is computed at T = 0 against data at T/TF = 0.2. No calculation isolates the dimer. Resolution: finite-temperature mass-gap results with and without the dimer.

#### I-6: Benchmark status (F-01)

No data deposit, tabulated peak positions or uncertainties on spectra, and the conversion to I is heuristic. The data are a semi-quantitative test today. Resolution: deposit data with an error budget.

## 4. Minor and cosmetic points

- A-06 (Density ratio constant with temperature): The plotted density ratio varies about fourfold, though it stays small.
- B-02 (Wait compared with repulsive lifetime): No lifetime value is given.
- B-04 (Conversion formula to I): Algebra is right; the narrow-probe condition fails for the weak-coupling panels.
- B-07 (Predictions without free parameters): Theory curves use two fitted saturation parameters calibrated with FDA.
- B-08 (Ejection offset removed): Offset value and measurement are not reported.
- B-10 (Peak-extraction method irrelevant): No alternative-method peak positions are shown.
- B-12 (Ejection response formula): The occupation factor in Eq. (F10) is dimensionally inconsistent as written.
- C-08 (Residuals below EF uncertainty): True for most positions, not for amplitudes.
- C-10 (Agreement at all interactions): Most panels agree; several at large 1/(kF a) do not.
- D-05 (Chevy slightly better, no jump): True from +0.32 upward, not for all positive values.
- D-08 (Chevy can describe the molaron): The one particle-hole ansatz used captures only the bare dimer.
- E-02 (Theory captures shape and size): Above T/TF about 0.34 positions differ by 6 to 10 kHz and heights by up to about 80%; the paper states both kinds of mismatch.
- E-03 (Shifts approach bare transition): True in kHz above 0.34, opposite in units of EF.
- E-05 (Peak position constant at high T): Constant only above T/TF about 0.7.
- E-09 (Amplitude mismatch blamed on drive): The attribution is not tested.
- F-02 (Discrimination needs lower T): Better precision at present temperature could also discriminate.

## 6. References

- [40], [6], [5]: support the paper's use.
- [32], [33]: support the model; they are zero-temperature theory, and the drawn crossing value was not located in the passages read of [33].
- [47], [25]: support the statement that existing theory does not capture the equal-mass jump; [47] finds a jump-like transition only at stronger coupling (E-06).

## 7. Methods

Sample characterisation is consistent and the final-state interaction is negligible. Raw transferred fractions are shown. Gaps: validation of the saturation inversion, convergence before ejection, an error budget for peak positions, like-for-like and quantified theory comparisons, and data and code availability (05_methods.md).

## 8. What would settle the open questions

No finding is Critical. The first three items would resolve most of the Major ones.

1. Peak position and line shape against Raman intensity (including the bare transition) at three interaction strengths, giving a systematic budget for Fig. 5.
2. Finite-temperature mass-gap (and Chevy) spectra passed through the same pulse, saturation and fit pipeline, with residuals.
3. Weak-drive spectra to validate Eq. (2), especially on the repulsive side.
4. Converged hold-time series with atom number and temperature.
5. Public spectra, settings and code.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Heaviest alkali mass ratio | established |
| B-06: Spectral function extractable beyond linear response | established in part |
| C-01: Spectral function measured | established in part |
| C-02: Injection agrees within uncertainties | established |
| C-03: Ejection also well captured | established in part |
| C-07: FDA and Chevy indistinguishable | established |
| C-09: Both agree well with data | established in part |
| D-01: Sign-changing peak deviations | established in part |
| D-03: Deviations might indicate crossover | established in part |
| E-04: Measured shift stays sizable | established |
| F-01: Benchmark for polaron theories | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heaviest alkali mass ratio | 1 | Supported | none | High |
| A-02 | Nearly homogeneous Fermi sea | 1 | Supported | none | Medium |
| A-03 | Impurity limit from density ratio | 1 | Supported | none | High |
| A-04 | Finite-range effects negligible | 1 | Supported | none | Medium |
| A-05 | Nearly non-interacting reference | 1 | Supported | none | High |
| A-06 | Density ratio constant with temperature | 1 | Contradicted | Minor | High |
| A-07 | T/TF set mainly through TF | 1 | Supported | none | High |
| B-01 | Thermal equilibrium before ejection | 2 | Partially Supported | Major | Medium |
| B-02 | Wait compared with repulsive lifetime | 1 | Unsupported | Minor | High |
| B-03 | One saturation response for all data | 2 | Partially Supported | Major | High |
| B-04 | Conversion formula to I | 2 | Partially Supported | Minor | High |
| B-05 | Correction negligible at strong coupling | 1 | Contradicted | Major | High |
| B-06 | Spectral function extractable beyond linear response | 2 | Partially Supported | Major | Medium |
| B-07 | Predictions without free parameters | 2 | Partially Supported | Minor | High |
| B-08 | Ejection offset removed | 1 | Cannot Evaluate | Minor | High |
| B-09 | Cloud-size averaging negligible | 1 | Supported | none | Medium |
| B-10 | Peak-extraction method irrelevant | 2 | Unsupported | Minor | High |
| B-11 | Impurity momentum negligible | 1 | Supported | none | Medium |
| B-12 | Ejection response formula | 1 | Contradicted | Minor | High |
| C-01 | Spectral function measured | 2 | Partially Supported | Major | Medium |
| C-02 | Injection agrees within uncertainties | 2 | Supported | none | Medium |
| C-03 | Ejection also well captured | 2 | Partially Supported | Major | High |
| C-04 | Attractive and repulsive branches | 1 | Supported | none | High |
| C-05 | Ejection shows attractive branch and tail | 1 | Supported | none | High |
| C-06 | Resolution matters only when weak | 1 | Supported | none | Medium |
| C-07 | FDA and Chevy indistinguishable | 2 | Supported | none | Medium |
| C-08 | Residuals below EF uncertainty | 2 | Partially Supported | Minor | High |
| C-09 | Both agree well with data | 2 | Partially Supported | Major | High |
| C-10 | Agreement at all interactions | 2 | Partially Supported | Minor | High |
| C-11 | Injection–ejection identity | 1 | Supported | none | High |
| D-01 | Sign-changing peak deviations | 2 | Partially Supported | Major | Medium |
| D-02 | Sharp change at predicted crossing | 2 | Partially Supported | Major | Medium |
| D-03 | Deviations might indicate crossover | 3 | Partially Supported | Major | Medium |
| D-04 | Mass gap agrees across range | 2 | Partially Supported | Major | High |
| D-05 | Chevy slightly better, no jump | 2 | Partially Supported | Minor | High |
| D-06 | Both states thermally populated | 2 | Supported | none | Medium |
| D-07 | Dimer description essential | 2 | Unsupported | Major | Medium |
| D-08 | Chevy can describe the molaron | 1 | Partially Supported | Minor | Medium |
| E-01 | Spectral structure persists | 1 | Supported | none | Medium |
| E-02 | Theory captures shape and size | 2 | Partially Supported | Minor | High |
| E-03 | Shifts approach bare transition | 1 | Partially Supported | Minor | High |
| E-04 | Measured shift stays sizable | 2 | Supported | none | Medium |
| E-05 | Peak position constant at high T | 1 | Partially Supported | Minor | High |
| E-06 | No model captures equal-mass jump | 2 | Supported | none | Medium |
| E-07 | Molaron populated at lowest T/TF | 2 | Supported | none | Medium |
| E-08 | Injection broadens as predicted | 1 | Supported | none | Medium |
| E-09 | Amplitude mismatch blamed on drive | 2 | Unsupported | Minor | Medium |
| F-01 | Benchmark for polaron theories | 2 | Partially Supported | Major | Medium |
| F-02 | Discrimination needs lower T | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rautenberg et al., arXiv:2608.27322 | full_text | confirmed |
| C-002 | Chen et al., arXiv:2507.15957 | full_text | confirmed |
| C-003 | Ramos Rodríguez et al., arXiv:2608.30539 | full_text | confirmed |
| C-004 | Ness et al., arXiv:2001.10450 | full_text | confirmed |
| C-005 | Tajima and Uchino, arXiv:1812.05889 | full_text | corrected |
| C-006 | Liu et al., arXiv:2002.01224 | full_text | confirmed |
| C-007 | Yan et al., arXiv:1811.00481 | full_text | confirmed |
| C-008 | Hu and Liu, arXiv:2201.07872 | full_text | confirmed |
| C-009 | Krom et al., arXiv:2612.16534 | full_text | confirmed |
| C-010 | Rautenberg et al., arXiv:2612.11478 | full_text | confirmed |
| C-012 | Liu et al., arXiv:2002.01211 | full_text | confirmed |

## Appendix C: Limits of this review

- The sources above, which are those the review relies on, were opened (relevant passages, not every page). The paper's other references were checked, where identifiers were found, for bibliographic records only; several had none.
- C-009 and C-010 are companion preprints by overlapping authors, not independent confirmation.
- Values read from figures carry the stated reading uncertainties. No raw data or code were available, so fits, residual statistics and the saturation inversion were not reproduced.
- The checklist benchmarks of the core cards were not reopened.
- This draft should be checked by a qualified person.
