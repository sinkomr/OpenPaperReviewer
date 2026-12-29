# Review of "The heavy Fermi polaron III: Ramsey interferometry"

| | |
|---|---|
| Paper | arXiv:2612.11478v2 |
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

The paper reports Ramsey and spin-echo measurements of caesium impurities in a lithium-6 Fermi gas and compares them with static-impurity functional determinant (FDA) theory and with injection spectra. The data show the expected stages: fast initial decay, oscillation on the repulsive side and thermally dominated decay, with no visible Anderson power law. The theory reproduces their main shape. The stated level of agreement is stronger than the figures show: late-time amplitudes are often 10-40% below the plotted theory, the Fourier transform and the injection spectrum differ by a factor 1.8 in peak height at one of four settings, only one comparison is at matched interaction, and one of six dephasing rates is well below theory (another is moderately above). No headline claim is overturned; several need narrowing.

**In plain language.** The experiment watches, microsecond by microsecond, how heavy atoms get "dressed" by the gas around them. The measured curves look broadly as theory predicts and agree roughly with a second, independent kind of measurement. The match is looser than the text says, and some side conclusions drawn from it are not yet shown.

## 2. What the paper establishes

- The sample parameters and the fast-pulse, weak-reference design (A-02, A-03, A-04, A-05); the mass ratio of 22 (A-01).
- Time-domain data from below the Fermi time to many thermal times (A-07), with monotonic decay on the attractive side and reversed phase slope on the repulsive side (B-01, B-03); an offset of 2 pi is immaterial (B-06).
- Short-time data close to the two-body law (D-02) and a peak shift consistent with the phase slope (C-05).
- Thermal effects hide the Anderson power law (E-06, E-07), and the mass-gap model predicts a further cut-off from finite mass (E-10).
- Methods done well: interleaved bare-atom phase reference, measured coherence time folded into theory, finite temperature included, a parameter band on the theory, and errors carried into the Fourier transform. An independent transform of the plotted points reproduces the paper's Ramsey spectra closely (peaks within about 0.02 EF, heights within about 0.1/EF).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The time-frequency agreement is shown only in part (C-01, C-02)

Only the -0.01 column compares identical settings. Peak (position in EF, height in 1/EF), Ramsey against injection: (-0.27, 1.44)/(-0.29, 1.43), (-0.38, 1.11)/(-0.36, 0.90), (+0.27, 0.78)/(+0.25, 0.63), (+0.23, 1.38)/(+0.33, 0.78). In the last, broadening the Ramsey curve by the injection resolution still leaves 1.27 against 0.78. The interaction mismatch (+0.39 against +0.31) may explain part of it, but no calculation shows that it does (Fig. 3b).

![Ramsey transform and injection spectrum at the repulsive setting](figures/fig3b_right.png)

*Compare the yellow Ramsey transform with the black injection moving average near +0.25 to +0.35 EF. From Fig. 3b (rightmost panel) of Rautenberg et al., arXiv:2612.11478v2; cropped.*

To resolve: matched-field measurements, or theory at both settings passed through both analyses.

#### I-2: Agreement with theory is weaker than stated (B-04, E-05)

At -0.20 and -0.01 the median Ramsey amplitude for 10-22 Fermi times is 0.62 and 0.64 of theory, with 7 and 9 points wholly below the stated band. As plotted, spin-echo data at -1.08 and -0.62 lie typically 7-28% below the finite-temperature curves beyond 3 Fermi times (Figs. 3a, 6). Part of the echo deficit could be an echo contrast lower than the 0.93 built into the curves; the paper states no echo value. The theory still gets the shape and interaction dependence. To resolve: the echo normalisation, residual plots, and a fit with one extra decay rate or a free Fermi energy.

#### I-3: Dephasing rates do not uniformly match theory (E-02)

At +0.39 the rate is 0.064(6) against about 0.089, and at -0.62 it is 0.071(3) against 0.062. Near resonance the fits use a few Fermi times; at -0.20 and +0.39 the fitted value changes by a factor of two or more with the start of the window. Theory rates come from Ramsey curves, which ref. [32] shows is valid asymptotically, but their fit window is not given (Fig. 5). To resolve: a stated window and the dependence of data and theory rates on it.

#### I-4: Exclusion of other dephasing and near-static behaviour (E-08, E-09)

The Ramsey deficits in I-2 (and any echo deficit not due to normalisation) are what additional dephasing would produce, and a spin echo cancels static detuning spreads by design. The agreement therefore bounds neither extra dephasing nor finite-mass effects at the level implied. To resolve: a quoted upper limit on an extra decay rate, and finite-mass finite-temperature predictions.

## 4. Minor and cosmetic points

- A Fourier transform of S(t) cannot resolve a 2 pi phase ambiguity (C-04).
- |S(t)| does not follow the unitary two-body curve at 2.5-3.3 Fermi times on the repulsive side; only |1 - S| does (D-03). S(t) is independent of interaction only up to about 1.2 Fermi times (D-01).
- Phase steps are 0.5-0.7 pi, partly gradual, not "around pi" (B-02).
- The plotted Ramsey spectra have about 0.18 EF resolution, not 0.023 EF (C-03); the paper does not show that field noise sets the resolution of the plotted spectra (C-06).
- Footnote [34] conflicts with the quoted +-0.04 on 1/(kF a) and with paper I (A-08).
- No concentration test supports the impurity-interaction explanation (B-07), and [9] found near-single-impurity behaviour at concentration 0.2 (B-08).
- The recoil time of 12 Fermi times is shorter than the measured range (E-01).
- The rates do not yet serve as a temperature check (E-03); the Fermi-liquid breakdown is not tested here (E-04).
- The bare-atom echo coherence data are not shown (A-06).

## 6. References

[15], [31], [36], [37] and [44] support their use. [9] supports the recoil argument but only partly the concentration comparison; [35] supports the existence of mediated interactions, not their size here. [29] does not support the footnote on 1/a. [8] supports its use. [32], cited in this review for the equality of long-time Ramsey and echo rates, supports that. All were read as arXiv versions, mostly by targeted search; published versions were not opened.

## 7. Methods

Readout and phase referencing are sound; the time origin and contrast normalisation are not stated. The Fourier processing is described and reproducible, but settings and resolutions are not matched. The theory comparison includes temperature and coherence, lacks residuals and states no echo contrast normalisation. Rate fits lack window tests. No data or code statement is given.

## 8. What would settle the open questions

Smallest set for the Major findings (there are no Critical ones): items 1-3.

1. Ramsey and injection at identical fields, or one theory passed through both pipelines at each setting.
2. The echo contrast normalisation, and residuals for Ramsey and echo data with a fitted upper limit on extra decay and on EF offset.
3. Rate fits to data and theory with a stated window, shown against window start.
4. A concentration scan at one setting.
5. Finite-mass, finite-temperature predictions.
6. Deposited S(t) data and the bare-atom echo trace.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: access from formation to thermal dephasing | established |
| B-04: good overall agreement of Ramsey data with FDA | established in part |
| C-01: Fourier transform matches injection spectra | established in part |
| C-02: time and frequency domain consistent with Eq. (1) | established in part |
| E-05: spin echo very well reproduced by FDA | established in part |
| E-07: thermal effects mask the Anderson power law | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Heaviest stable alkali Fermi polaron | 1 | Supported | none | High |
| A-02 | Sample parameters | 1 | Supported | none | High |
| A-03 | Pulses short compared with tauF | 1 | Supported | none | Medium |
| A-04 | Reference state weakly interacting | 1 | Supported | none | High |
| A-05 | Coherence time exceeds polaron timescales | 1 | Supported | none | Medium |
| A-06 | Spin-echo coherence time | 1 | Cannot Evaluate | Minor | Medium |
| A-07 | Access to formation and dephasing regimes | 2 | Supported | none | Medium |
| A-08 | Uncertainty on 1/a | 1 | Contradicted | Minor | High |
| B-01 | Attractive side: monotonic decay, linear phase | 2 | Supported | none | High |
| B-02 | Phase plateaux and jumps of about pi | 2 | Partially Supported | Minor | High |
| B-03 | Repulsive side: negative slope | 2 | Supported | none | High |
| B-04 | Overall agreement of Ramsey data with FDA | 2 | Partially Supported | Major | Medium |
| B-05 | Largest phase-slope deviation at +0.4 | 2 | Supported | none | Medium |
| B-06 | 2 pi offset at +0.2 | 1 | Supported | none | Medium |
| B-07 | Impurity interactions as cause of deviations | 2 | Unsupported | Minor | Medium |
| B-08 | Comparison with K-Li concentration study | 1 | Partially Supported | Minor | Medium |
| C-01 | Fourier transform of Ramsey matches injection | 2 | Partially Supported | Major | High |
| C-02 | Equivalence of time and frequency domain confirmed | 2 | Partially Supported | Major | High |
| C-03 | Resolution from coherence time | 1 | Partially Supported | Minor | High |
| C-04 | Fourier transform resolves the 2 pi ambiguity | 1 | Contradicted | Minor | High |
| C-05 | Slope deviation appears as peak shift | 1 | Supported | none | High |
| C-06 | Field noise limits both domains | 2 | Partially Supported | Minor | Medium |
| D-01 | Early-time dynamics independent of interaction | 2 | Partially Supported | Minor | High |
| D-02 | Agreement with the two-body law | 2 | Supported | none | Medium |
| D-03 | Magnitude follows the two-body curve at later times | 2 | Contradicted | Minor | High |
| E-01 | Recoil time explains FDA accuracy | 2 | Partially Supported | Minor | Medium |
| E-02 | Dephasing rates match FDA | 2 | Partially Supported | Major | High |
| E-03 | Independent confirmation of temperature | 2 | Unsupported | Minor | High |
| E-04 | Quasiparticle reading of the rates | 2 | Partially Supported | Minor | Medium |
| E-05 | Spin echo very well reproduced by FDA | 2 | Partially Supported | Major | Medium |
| E-06 | No extended Anderson window in FDA | 2 | Supported | none | High |
| E-07 | Thermal effects mask the Anderson power law | 2 | Supported | none | High |
| E-08 | Additional inhomogeneous dephasing excluded | 2 | Unsupported | Major | High |
| E-09 | Behaviour close to an infinitely heavy impurity | 2 | Partially Supported | Major | Medium |
| E-10 | Finite mass would cut off the power law | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Cetina et al. 2016, arXiv:1604.07423 | full_text | confirmed |
| C-002 | Knap et al. 2012, arXiv:1206.4962 | full_text | confirmed |
| C-003 | Rautenberg et al. 2026, arXiv:2608.27322 | full_text | confirmed |
| C-004 | Krom et al. 2026, arXiv:2612.11477 | full_text | confirmed |
| C-005 | Parish and Levinsen 2016, arXiv:1608.00864 | full_text | confirmed |
| C-006 | Cetina et al. 2015, arXiv:1505.00738 | full_text | confirmed |
| C-007 | Drescher et al. 2021, arXiv:2011.06385 | full_text | confirmed |
| C-008 | Baroni et al. 2024, arXiv:2305.04915 | full_text | confirmed |
| C-009 | Rodriguez et al. 2026, arXiv:2608.30539 | full_text | confirmed |
| C-010 | Schmidt et al. 2018, arXiv:1702.08587 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; arXiv versions were read, mostly by targeted search of their text.
- References [1]-[7], [10]-[14], [16]-[28], [30], [33], [38]-[43], [45]-[47] were not read for content; [43], [16] and [2] could not be record-checked from the identifiers tried.
- Values read from figures depend on the plotted points; raw magnetization data were not available. Theory curves were not recomputed.
- No FDA calculation was run, so the effect of the interaction mismatch in Fig. 3b was not quantified.
