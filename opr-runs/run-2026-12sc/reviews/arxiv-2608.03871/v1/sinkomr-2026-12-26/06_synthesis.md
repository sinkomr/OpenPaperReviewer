# Review of "Few-photon degenerate parametric resonance in a two-tone driven microwave resonator"

| | |
|---|---|
| Paper | arXiv:2608.03871v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper drives one Kerr resonator with two microwave tones and measures transmission near their midpoint. The data clearly show a bounded parametric window with sidebands. The paper then says that the usual single-mode model underestimates the AC Stark shift because it drops the drive tones' quantum fluctuations, and that a three-tone quantum model reproduces the experiment. Neither the second nor the third statement holds up. This review solved the paper's own Eqs. (1)-(2), one oscillator with two drives and no tone reduction. The result agrees with the paper's single-mode model and not with its three-mode model, and it keeps the Stark shift near 3 MHz against about 7 MHz measured (I-1). No three-tone spectrum is compared with the data (I-2). The data's lower-power panel suggests that the drive amplitude used in all the models is about 1.5 times too small (I-3); this does not by itself explain the narrow window, which remains open.

**In plain language.** The experiment sees an interesting resonance pattern. The simple theory puts it in the wrong place, and the paper blames missing quantum noise. An exact calculation of the paper's own equations does not produce that noise effect. A more likely part of the explanation is that the assumed drive strength is wrong.

## 2. What the paper establishes

- Two tones on a Josephson-junction resonator give Stark-shifted sidebands (B-01), an extra midpoint feature at intermediate power (B-02) and, at high power, a bounded parametric window with sidebands (B-03, B-05).
- The effective single-mode model and its mean-field structure are correctly written (C-01, C-02), predict a 3.2 MHz shift for the assumed drive (C-06), and classical back-action is negligible (C-07).
- The device and the general two-pump mechanism are as described (A-01, E-02).
- The two-tone parametric window makes amplification a fair prospect (E-03); no gain or noise is measured.
- Data, notebooks and scripts are openly archived, which made the checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The effect attributed to drive fluctuations is not in the paper's own equations (D-02, D-04, D-05, D-06, D-09)

The three-tone model treats the two drive components and the midpoint component of one resonator field as three independent quantum oscillators, each with its own vacuum noise. There is only one oscillator. An exact Floquet-Lindblad solution of Eqs. (1)-(2) at the paper's parameters gives a linear resonance at -3.0 to -3.5 MHz and a midpoint photon number that matches the paper's single-mode curve (with the same single-photon loss: 4.42, 4.75, 4.21, 2.30 at -7.26, -6.7, -6, -4 MHz against 4.52, 4.77, 4.22, 2.30). The stored three-mode curve gives 1.88, 2.02, 2.08, 0.42. Two numerical routes agree. The extra shift and the saturation come from pump-mode photons (1.3-1.7 against 0.77 for the coherent drive) that the single oscillator does not produce. The truncated-Wigner model has the same three vacua. The stored three-mode curve also contains a detuning term of about 1.05 MHz that is not in Eqs. (1)-(4). The ratio K/κ = 1.6 is correct but does not imply that the pump mean field fails at 100 MHz detuning. Details and the solver are in 05_methods.md, Topics 1 and 2 [C-008]. The multi-tone quantization method the paper relies on is listed as in preparation; the single-drive method it cites does not establish it [C-002].

![Measured spectrum and model photon numbers](figures/fig_model_check.png)

*(a) From Fig. 2(c) of Ameye et al., arXiv:2608.03871, redrawn from their raw array (Zenodo 10.5281/zenodo.21792957, CC BY 4.0) with a line added at the pump-only shift for F = 175 MHz. (b) Stored curves of Fig. 4(b) with this review's exact solution added.*

*What would resolve it:* the authors' own direct solution of Eqs. (1)-(2), including S21, compared with both reductions.

#### I-2: The three-tone model is not shown to reproduce the experiment (D-03)

Only photon numbers, which were not measured, are computed with the three-tone model. Its photon number is above half maximum from about -10.7 to -5.2 MHz, centred near the measured window (-9.1 to -6.7 MHz) but more than twice as wide, and that position includes the undisclosed term. Its pump occupations outside the window imply a resonance shift of about 3.6-4.5 MHz (4.7-5.5 MHz with the extra term) against 7.1-7.6 MHz measured. The paper itself says the three-mode treatment does not allow quantitative fits (p.5).

*What would resolve it:* a predicted S21 with calibrated parameters overlaid on Fig. 2(c).

### 3.2 Major

#### I-3: The model-data mismatch is not yet a test of the single-mode reduction (D-01, C-04)

F = 175 MHz is not tied to the applied power. Scaling the shift in the Fig. 2(b) setting (0.40 ± 0.10 MHz) by the power and tone-separation ratio gives 6.4 ± 1.6 MHz for Fig. 2(c), consistent with the 7.3 MHz measured, so a larger coherent drive (about 265 MHz) is the ordinary explanation for the shift; the exact one-oscillator model at that drive puts the resonance near -6.7 MHz. It does not explain everything: equal tones give a pair drive of half the shift, while the flat baseline and narrow window suggest one near 1 MHz. So some disagreement between the data and the two-tone models is real, but its size and origin are not established. *What would resolve it:* a single-tone Stark calibration of each tone's intraresonator amplitude, then a joint comparison of shift, window edges and sidebands.

#### I-4: Statements that go beyond what was measured (B-04, D-07, E-04)

Transmission spectra cannot by themselves show a phase-space topology; no quadrature or switching data are given. No nonclassicality is measured, and "fluctuation-stabilized" rests on the model of I-1. The tones do hold few photons, but dominance of drive fluctuations over dissipation is not shown.

*What would resolve it:* midpoint-field quadrature histograms, and a nonclassicality witness.

## 4. Minor and cosmetic points

- C-04: Fig. 3(c) is displaced from the data by about 4 MHz; "excellent" agreement overstates it, though the paper itself notes the offset.
- A-02: fits and uncertainties for K, κe, κi are not shown.
- A-03, C-03: simulations use nth = 0.01 (about 70 mK) and, for the single mode, two-photon loss κ/10, neither stated; "precisely matches" has no numerical comparison.
- B-06: the data give 7.1-7.6 MHz; the quoted 6.8 MHz has no procedure or uncertainty.
- C-05, D-08: rest on the Supplemental Material, which is not available.
- D-10: "might not be fully physical" cannot be tested as written.
- E-01: the cited works concern pump-power heat load, not flux-bias lines.

## 6. References

[38] and [37] support their use. [59] supports counting drive photons for a single drive, not the three-mode construction; the multi-mode method [60] is unpublished. [55], [75], [32] and [33] support in part. All 82 DOIs were looked up; no mismatch of substance was found. [10] carries a published correction and is background only.

## 7. Methods

Sound: a clear power series of spectra with a low-power control; openly archived data and code; correct truncated-Wigner ordering shift. Gaps: no drive calibration; three-mode quantization of one oscillator; unstated terms in the numerics; no uncertainties; one device; supplement missing.

## 8. What would settle the open questions

1. (Resolves the Critical findings.) Solve Eqs. (1)-(2) directly, including the probe response, and compare with the single-mode and three-mode models.
2. (Resolves I-3.) Calibrate each tone's intraresonator amplitude in situ and refit.
3. State every term and dissipator used, and regenerate Figs. 3 and 4.
4. Measure the midpoint field (quadratures, gain, noise).
5. Post the Supplemental Material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: instability lobe seen | established |
| B-04: bistable phase-space topology | established in part |
| D-01: single-mode reduction fails quantitatively | established in part |
| D-02: failure due to dropped drive fluctuations | contradicted |
| D-03: three-tone model reproduces experiment | not established |
| D-04: three-mode Lindblad recovers shift and saturation | contradicted |
| D-05: TWA recovers enhanced shift | contradicted |
| D-06: K/κ invalidates mean field | contradicted |
| D-07: deep few-photon limit, fluctuations dominant | established in part |
| D-09: pump variance dictates steady state | contradicted |
| E-03: potential parametric amplifiers | established |
| E-04: fluctuation-stabilized nonclassical states | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device | 1 | Supported | — | Medium |
| A-02 | Device parameters | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Stated master equation | 1 | Partially Supported | Minor | High |
| B-01 | Low-power Stark side-peaks | 1 | Supported | — | High |
| B-02 | Onset of midpoint response | 1 | Supported | — | High |
| B-03 | Instability lobe seen | 2 | Supported | — | High |
| B-04 | Bistable phase-space topology | 2 | Partially Supported | Major | Medium |
| B-05 | Baseline shift near -8 MHz | 1 | Supported | — | High |
| B-06 | Measured 6.8 MHz shift | 1 | Partially Supported | Minor | Medium |
| C-01 | Effective KPO | 1 | Supported | — | High |
| C-02 | Mean-field phase diagram | 1 | Supported | — | High |
| C-03 | Quantum single-mode boundaries | 2 | Partially Supported | Minor | Medium |
| C-04 | Simulated spectrum agrees | 2 | Partially Supported | Minor | High |
| C-05 | Origin of the central feature | 2 | Cannot Evaluate | Minor | Medium |
| C-06 | Predicted 3 MHz shift | 1 | Supported | — | High |
| C-07 | No classical back-action | 1 | Supported | — | High |
| D-01 | Single-mode reduction fails quantitatively | 2 | Partially Supported | Major | Medium |
| D-02 | Failure caused by dropped drive fluctuations | 3 | Contradicted | Critical | High |
| D-03 | Three-tone model reproduces experiment | 3 | Unsupported | Critical | High |
| D-04 | Three-mode Lindblad recovers shift and saturation | 3 | Contradicted | Critical | High |
| D-05 | TWA recovers enhanced shift | 3 | Contradicted | Critical | Medium |
| D-06 | K/κ invalidates mean field | 3 | Contradicted | Critical | High |
| D-07 | Deep few-photon limit | 2 | Partially Supported | Major | High |
| D-08 | Spectral density discrepancy | 2 | Cannot Evaluate | Minor | Medium |
| D-09 | Quantum variance dictates steady state | 3 | Contradicted | Critical | High |
| D-10 | Physicality of distributions | 2 | Unsupported | Minor | Medium |
| E-01 | Flux-line costs | 1 | Partially Supported | Minor | Medium |
| E-02 | Two tones as parametric drive | 1 | Supported | — | High |
| E-03 | Potential parametric amplifiers | 2 | Supported | — | Medium |
| E-04 | Fluctuation-stabilized nonclassical states | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. Boutin et al., Effect of higher-order nonlinearities on amplification and squeezing in Josephson parametric amplifiers, Phys. Rev. Applied 8, 054030 (2017) | full_text | confirmed |
| C-002 | K. Seibold, O. Ameye, O. Zilberberg, Floquet expansion by counting pump photons, Phys. Rev. Lett. 134, 060401 (2025) | full_text | confirmed |
| C-003 | A. Kamal, A. Marblestone, M. Devoret, Signal-to-pump back action and self-oscillation in double-pump Josephson parametric amplifier, Phys. Rev. B 79, 184301 (2009) | full_text | confirmed |
| C-004 | T. Sépulcre, Analytical phase boundary of a quantum driven-dissipative Kerr oscillator from classical stochastic instantons, Phys. Rev. Research 8, L012058 (2026) | full_text | confirmed |
| C-005 | D. I. Schuster et al., ac Stark shift and dephasing of a superconducting qubit strongly coupled to a cavity field, Phys. Rev. Lett. 94, 123602 (2005) | full_text | confirmed |
| C-006 | A. Sinatra, C. Lobo, Y. Castin, The truncated Wigner method for Bose-condensed gases: limits of validity and applications, J. Phys. B 35, 3599 (2002) | full_text | confirmed |
| C-007 | J. Gambetta et al., Qubit-photon interactions in a cavity: measurement-induced dephasing and number splitting, Phys. Rev. A 74, 042318 (2006) | full_text | confirmed |
| C-008 | O. Ameye, J. Koenig, C. Potts, O. Zilberberg, G. Steele, data and code archive for the reviewed paper, Zenodo (2026) | full_text | confirmed |
| C-009 | N. M. Hougland et al., Pump-efficient Josephson parametric amplifiers with high saturation power, Phys. Rev. A 111, 022611 (2025) | full_text | confirmed |
| C-010 | W. Dai et al., Optimizing the pump coupling for a three-wave-mixing Josephson parametric amplifier, Phys. Rev. Applied 23, 054069 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- The Supplemental Material [40] is not in the PDF, the arXiv files or the Zenodo archive; no published version exists. It could not be requested in an automated run. Claims C-05 and D-08 cannot be evaluated, and the authors' calibration of F may be described there.
- [60] is unpublished and unread. Sources were read as arXiv preprints, mostly by targeted search.
- The exact calculation is this review's own, made with NumPy/SciPy, mainly at F = 175 MHz. Verification repeated it with a second, independent solver; it has not been checked by a person. No conclusion rests on bright-state photon numbers at 265 MHz.
- The three-mode check used small pump cutoffs; it reproduces the stored values closely at -6 and -4 MHz, not at all detunings.
- The attribution of the three-mode behaviour to duplicated vacuum noise is an interpretation.
- Citation verification is "all": every outside source this review relies on was opened. The paper's background references, on which no finding rests, were checked only as records.
