# Review of "Andreev Spectroscopy via Higher Levels of a Superconducting Gatemon Qubit"

| | |
|---|---|
| Paper | arXiv:2612.16620v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures up to five multiphoton transitions of an InAs-Al gatemon against gate voltage, fits channel transmissions to them, and derives formulas for the first three transmission moments. The spectroscopy, the derivation and the two-channel results at low frequency hold up. The main problem is that the individual high-frequency transmissions (110 of 140 gate voltages) are not fixed by the data: the plotted values are, to plotting precision, a two-number function of the first and second moments, and very different channel sets fit within the paper's own criterion. The data do exclude a collective opening, but not the particular sequence drawn. The third moment obtained from the data is, at most gates, incompatible with any set of transmissions.

**In plain language.** The junction carries current through a few parallel "channels", each more or less transparent. The experiment can tell how much gets through in total and that most of it goes through very transparent channels, which become transparent roughly one after another rather than all together. It cannot tell the exact value of each channel where there are four or more of them.

## 2. What the paper establishes

- Five transition lines are resolved and the anharmonicities are tracked against gate voltage (A-01, A-02, A-03).
- With two channels, the low-frequency regime shows one high and rising transmission and one low one (B-03). Refits reproduce the data to a few MHz, with values slightly different from those plotted (B-02).
- The perturbative relations are correct to their stated order (C-01), with the parameter size and accuracy as described (C-02, C-03). The simulated validity test is a sound piece of work and already warns about the third moment.
- The finite-length fit shares the broad evolution of the short-junction fit, with a different channel count, as the paper says (E-03).
- For a single channel, adding transitions lowers the uncertainty as simulated (A-04).
- The lowest transitions alone say little about the distribution (F-01).
- Given the assumed EC, Δ and short-junction form, total transmission and its concentration in near-open channels follow from f01 and α012.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: High-frequency channel values and their sequence are not fixed by the data (B-06, B-07, F-02)

Up to six transmissions are fitted to at most five frequencies, and at some six-channel gates to three (p. 3, Fig. 2b). In Fig. 2c all but one of the values at a gate nearly coincide. For four and five channels the plotted set equals "N-1 equal values plus one" computed from S1 and S2 alone, within 0.01 at 89 of 93 gates (median deviation 0.001). These equal values are where the fit reaches the lowest third moment the model allows. The five frequencies respond strongly to two combinations of the values only. Sets such as (1.00 ×3, 0.89, 0.39) fit the digitised frequencies about as well as (0.975 ×4, 0.38), RMSE 0.54 against 0.52 MHz; other examples, up to 0.7 MHz, are all within the paper's 1.5 MHz criterion (B-06). The smoothness of the curves follows from the smoothness of S1 and S2.

What stands: S1 - S2 lies between about 0.19 and 0.47, so no two channels can be near half transmission together while S1 rises from about 3.5 to 5. The opening is therefore not collective. What is not shown: the values, and the particular sequence of Fig. 2c. The claim that multilevel spectroscopy reveals transport beyond the lowest transitions is limited in the same way.

![Left: plotted high-frequency transmissions and the values computed from S1 and S2 only. Right: best fits and very different channel sets that also fit within 1.5 MHz.](figures/identifiability.png)

*Left: grey points are the values of Fig. 2c (right) of Feldstein-Bofill et al., arXiv:2612.16620v1, redrawn from the figure's vector coordinates; red crosses are computed by this review from the first two moments of each set. Right: this review's fits to frequencies digitised from Figs. 2b and 3, the best fit and a constrained alternative at four gates (offset horizontally for visibility), with their RMSE.*

Resolution: show recovery of known unequal channels from synthetic spectra with the measured noise, and report all solutions within noise; or restate the high-frequency result as S1 and S2 and what they exclude.

#### I-2: The third moment from the data is unphysical (C-04, C-05)

Any set of transmissions obeys S2² ≤ S1·S3. The plotted perturbative values break it at 107 of 110 high-frequency gates, and some low-frequency S3 values are negative (below the plotted axis). Truncation explains about a third of the gap to the fitted values. The paper warns of larger S3 errors at low frequency (p. 4) but not of this. Only S1 and, with a bias, S2 can be inferred without fitting, and two moments do not fix a channel structure.

## 4. Minor and cosmetic points

- B-02: with the stated EC and Δ, the plotted low-frequency values give f01 lower than measured by a median of about 45 to 49 MHz (at the Fig. 2a inset gate: 4.275 GHz computed, 4.31 measured), against residuals of about 1 MHz in Fig. S3b. A refit does reproduce the data, so either the plotted numbers or a stated input differs from what was fitted. Ten of 30 gates exceed the paper's 1.5 MHz criterion. Offset charge is not stated.
- B-05: the channel counts are minima under one criterion and one Δ.
- B-08: only compensated (EC, Δ) pairs are varied, all within one solution family.
- C-07, C-08: S2 shows dominance of open channels; it does not separate sequential opening from equal opening of the smallest possible number at all gates.
- D-01: EC and Δ of the additional devices are not given, no uncertainties are shown, the text says three devices and the supplement shows four called additional, and some Q3 points exceed the largest S2 allowed.
- B-01: only three (EC, Δ) pairs are shown; Ref. 10 lists 220 MHz (simulated) for its grounded design.
- A-05: an error evaluated on all five transitions is minimized by the five-transition fit by construction.
- C-06: below 3.85 GHz the perturbative S2 falls under the two-channel minimum.
- D-02: Q3 reaches S2 ≈ 5.4, which needs at least six channels, not about five.
- E-01: ℓ has no uncertainty; the fitted energy scale is 47.64 GHz against Δ/h = 43 GHz; the etched length is given as about 200 nm in Ref. 10 and 270 nm here.
- E-04: the attempt with independent lengths is not shown.
- Supp. p. 1: "ξ = ℏv∆F" should presumably read ℏvF/Δ.

## 6. References

Refs. 35 and 36 support their use. Ref. 4 supports the link between anharmonicity and transmission and a fourth-order expansion, not the sixth-order one for which it is also cited. Ref. 37 supports the velocity comparison only qualitatively. Ref. 10 describes the devices, with a junction length and simulated charging energy that differ from those used here. Ref. 39 is a related approach that the paper says it did not apply. Ref. 6 carries a publisher correction that does not bear on a claim reviewed here, as far as was checked (abstract only).

## 7. Methods

- Line extraction: clear and with small statistical errors; drive-power shifts untested.
- Inverse fit: identifiability not examined; this is the central gap. Fits from different starts converge (B-04).
- Global parameters and model: structured residuals, offset charge unstated.
- Moment analysis: correct derivation and useful simulation test; no error bars on data.
- Availability: no data or code statement.

## 8. What would settle the open questions

1. (settles I-1) Synthetic recovery with four to six unequal channels and measured noise; the solution set within noise at a few gates.
2. Per-gate table of line positions, fitted values and model frequencies, with EC, Δ and ng.
3. (settles I-2) S3 with propagated uncertainty and bias correction, tested against S2² ≤ S1·S3.
4. Line position against drive power.
5. EC, Δ and error bars for Q1-Q4.

No finding is Critical. Items 1 and 3 address the two Major issues.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: low-frequency trajectories | established |
| B-06: individual channel transmissions reconstructed | established in part |
| B-07: sequential opening at high frequency | established in part |
| C-01: analytical relations for three moments | established |
| C-04: channel structure without fitting | established in part |
| E-03: finite length does not change the evolution | established |
| F-02: transport beyond the lowest transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Five transitions resolved | 1 | Supported | none | High |
| A-02 | Anharmonicity evolution | 1 | Supported | none | High |
| A-03 | Lorentzian peak extraction | 1 | Supported | none | Medium |
| A-04 | Simulated gain from transitions | 1 | Supported | none | High |
| A-05 | Error falls with transitions | 1 | Unsupported | Minor | High |
| B-01 | Choice of EC and Δ | 1 | Partially Supported | Minor | Medium |
| B-02 | Two channels suffice | 2 | Partially Supported | Minor | Medium |
| B-03 | Low-frequency trajectories | 2 | Supported | none | Medium |
| B-04 | Convergence from different starts | 1 | Supported | none | High |
| B-05 | Channel numbers 93 and 17 | 2 | Partially Supported | Minor | High |
| B-06 | Individual transmissions | 2 | Partially Supported | Major | High |
| B-07 | Sequential opening | 2 | Partially Supported | Major | Medium |
| B-08 | Robust to EC and Δ | 2 | Partially Supported | Minor | High |
| C-01 | Analytical relations | 2 | Supported | none | High |
| C-02 | Expansion parameter | 1 | Supported | none | High |
| C-03 | Accuracy on simulations | 1 | Supported | none | High |
| C-04 | Inference without fitting | 2 | Partially Supported | Major | High |
| C-05 | S3 consistency | 2 | Partially Supported | Major | High |
| C-06 | S2 between limits | 1 | Partially Supported | Minor | High |
| C-07 | S2 near sequential | 2 | Partially Supported | Minor | High |
| C-08 | Distinguishing scenarios | 2 | Partially Supported | Minor | High |
| D-01 | Other devices differ | 2 | Partially Supported | Minor | Medium |
| D-02 | Five channels in Q3 | 1 | Contradicted | Minor | High |
| E-01 | Coherence length and velocity | 2 | Partially Supported | Minor | Medium |
| E-02 | Velocity comparison | 1 | Supported | none | Medium |
| E-03 | Finite length: same evolution | 2 | Supported | none | Medium |
| E-04 | Independent lengths | 1 | Cannot Evaluate | Minor | High |
| F-01 | Lowest transitions limited | 1 | Supported | none | High |
| F-02 | Beyond lowest transitions | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kringhøj et al. 2018 | full_text | confirmed |
| C-002 | Fatemi et al. 2025 | full_text | confirmed |
| C-003 | Abay et al. 2014 | full_text | confirmed |
| C-004 | Jünger et al. 2019 | full_text | confirmed |
| C-005 | Koch et al. 2007 | abstract | confirmed |
| C-006 | Feldstein-Bofill et al. 2025 | full_text | confirmed |
| C-007 | Schuster et al. 2005 | abstract | confirmed |
| C-008 | Willsch et al. 2024 | abstract | confirmed |
| C-009 | Akhmerov 2026 | abstract | confirmed |
| C-010 | Beenakker 1991 | metadata | unverified |
| C-011 | Krantz et al. 2019 | metadata | unverified |

## Appendix C: Limits of this review

- Raw data and code are not available. The recomputations use values digitised from the figures' vector paths, matched to f01 through the Fig. 3 points; not every gate could be matched.
- The computations assume ng = 0 and the Hamiltonian as written; the authors' numerical settings are unknown.
- The degeneracy tests were run at selected gates, not all. No non-sequential trajectory was constructed across the whole gate range.
- Fig. S5 values were read from the image.
- The finite-length model was not refitted.
- Most background references were not checked. Core-card benchmark sources were not used as evidence.
- Citation verification is partial: two background records (C-010, C-011) were not opened and no finding rests on them. See `07_verification.md`.
