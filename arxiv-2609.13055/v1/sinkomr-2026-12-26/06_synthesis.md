# Review of "Unified scaling of transmon sub-resonant parametric drive strength limits"

| | |
|---|---|
| Paper | arXiv:2609.13055, v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures the drive amplitude at which 14 transmons leave the ground state under strong sub-resonant drives, compares it with Floquet and semiclassical models, and concludes that the threshold follows ηmax ∝ γ^0.61, from which it derives limits on parametric gate rates. The measurement set is wide, the model correspondence is sound, and the threshold clearly rises with γ in a way the models reproduce in trend and rough size. The quantitative statements are stronger than the evidence: the experimental points do not follow a single exponent, agreement with simulation loosens to 10–25% at high γ, and the tabulated maximum rates use a threshold law that sits 1.25–1.65 times below the paper's own measured thresholds at the drive frequency of Fig. 4a. The main reason is that one approximate law with one prefactor is carried into places where its spread matters.

**In plain language.** The authors find how hard a superconducting circuit element can be shaken by microwaves before it goes haywire, across 14 devices. The general trend holds. The simple formula is rougher than the paper says, by tens of percent, and the tabulated gate speeds could be 1.5 to 3 times higher than stated at some drive frequencies.

## 2. What the paper establishes

- A set of 14 transmons spanning γ ≈ 13–208 was measured (B-01), and their threshold maps look like the Floquet simulations (B-02).
- At fixed γ the isolated-transmon dynamics is the same in dimensionless variables, and one classical Poincaré map serves all γ (A-02, A-03). The semiclassical threshold matches the Floquet thresholds (B-04).
- The simulated MBC thresholds, divided by γ^0.61, collapse to a narrow curve in drive frequency (B-08). The printed fit exponents reproduce (B-05).
- Threshold-like population loss in the experiment corresponds to the onset of classical chaos in the model (B-12).
- Within the model, the chaos-limited beamsplitter rate depends weakly on anharmonicity (C-04) and varies only by a factor of a few with drive frequency (C-05); the ωq/20 ceiling on αηmax² is of the size the measured thresholds give (C-13); rates scale with coupler frequency at fixed γ (C-08, C-10), and fidelity is expected to be roughly frequency-independent at fixed Q (C-09).
- Methods done well: ac-Stark calibration independent of the threshold measurement, gate-charge-resolved heuristics, marked truncation regions, two levels of theory.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The single power law (B-06)

The text states ηmax ∝ γ^0.61, the simulated MBC exponent. A refit of the 14 measured points of Fig. 4a gives 0.585 ± 0.027 overall, as printed, but 0.71 ± 0.02 for γ ≤ 72 and 0.44 ± 0.06 for γ ≥ 55 (the ranges overlap). Residuals are curved, up to 16%, and no single point is responsible. The semiclassical curve's local slope also falls, from about 0.62 to 0.54. The simulations collapse well onto γ^0.61 (B-08), so the law stands as a model result and an effective description of the data, not as an established single exponent for the measurements. **What resolves it:** local exponents and residuals, with errors, for data and each model.

#### I-2: Strength of the experiment–simulation agreement (B-10)

At Ωd = 0.35 the measured thresholds for γ ≈ 100–150 are about 10–20% below the BC simulation and 16–25% below MBC (where those reach), and some points in Fig. 4d lie below the grey band, which is itself the maximum deviation over all simulations. The paper mentions outliers but not this one-sided offset. No experimental error bars are shown, pulse duration differs between devices (A-07), and drive linearity is not shown (A-05). The supported statement is agreement in trend and to within about 25% for most devices, mostly closer at low γ on the plotted axis. **What resolves it:** residuals with errors against γ and Ωd.

#### I-3: The maximum-rate estimates (C-02)

Table I uses ηmax = 0.1 γ^0.61 and names no drive frequency. All 14 measured thresholds at Ωd = 0.35 lie 1.25–1.65 times above that law, and Fig. 4c reaches about 0.1 only near Ωd ≈ 0.8. At the table's parameters the experimental fit gives rates about 1.5 (Fock state), 2.2 (beamsplitter) and 3.2 (single mode) times higher. The conclusion's "factor of a few" with drive frequency does not say which end the table is. **What resolves it:** rates quoted with drive frequency and range.

## 4. Minor and cosmetic points

- A-01: γ = sqrt(8EJ/EC) differs from ωq/α by about 3–4 units (ωq/α = 9.2 at sqrt(8EJ/EC) = 13), and no conversion between the experimental and simulated axes is stated. If the experimental γ is ωq/α, converting it moves the refitted exponent from 0.585 to 0.63 and widens the low-γ gap to simulation.
- A-04: replacing ωp by ωq changes η by about 10% at γ = 13.
- A-05: drive-chain linearity is asserted, not shown.
- A-06: the cited preprint's text says slower ramps lower the threshold; only its measured curves at fixed duration show little effect.
- A-07: "no more than 10%" has no shown basis; the cited preprint's Fig. 4 suggests roughly 11–18%.
- B-03: heuristics differ by about 10–20% away from resonances and much more near 1/3.
- B-07: experiment/nzpf ranges from 0.71 to 1.06.
- B-09: the factor of two applies to the main MBC band; BC and experiment dip far lower near 1/3.
- B-11: cause of the variance near resonances is in the unavailable supplement.
- C-03: the Stark shift "≈ ωq/8, independent of anharmonicity" uses ηmax = nzpf; the measured thresholds give ωq/16 to ωq/7, and the fitted law retains a weak γ dependence.
- C-13 (Supported): the derivation of ωq/20 and its drive frequency are not shown, and it bounds αηmax², not a rate at realistic g/Δ.
- C-06: the arithmetic is 4.5 orders of magnitude, far beyond the tested range.
- C-11: no gate rate was measured, so no roll-over could have been observed.
- C-14: the ceiling for other couplers is a speculation.
- D-02: the design figures apply to isolated, ground-state transmons in the studied ranges.
- Reference [38]'s listed arXiv title differs from the title cited.

## 6. References

[31] supports its use. [40] supports the prior observation and mechanism but only in part the ramp-time statement. [29] and [28] support in part (related setting; calibration and DUST). [26] supports the Bessel-function statements. All five were read as arXiv copies. Records of the other references with identifiers matched apart from collaboration-name and year formatting; [5] and [20] carry corrections, with no claim resting on them.

## 7. Methods

Threshold definition is clear, but pulse duration varies and no uncertainties are given. Calibration method is standard; linearity is not shown. The experiment-to-model mapping uses approximations that matter at low γ. Simulation practice is sound, with convergence evidence in the missing supplement. The power-law form was not tested over sub-ranges. No data or code statement.

## 8. What would settle the open questions

Smallest set for the Major findings (there are no Critical ones): items 1–3.

1. A device table with ωq, α, fitted EJ and EC, plotted γ, pulse duration and threshold with error (I-1, I-2; also A-01).
2. Local exponents and residuals for experiment, BC, MBC and PM using one γ definition (I-1, I-2).
3. Rates and figure of merit against drive frequency, with the prefactor used (I-3); the ωq/20 derivation.
4. Duration sweeps on a low-γ and a high-γ device.
5. Drive-chain linearity traces.
6. Gate-rate measurements up to threshold.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 14 transmons over a wide range | established |
| B-04: semiclassical threshold matches Floquet | established |
| B-06: ηmax ∝ γ^0.61 | established in part |
| B-08: simulated thresholds collapse to one curve | established |
| B-10: experiment agrees with simulation over the full range | established in part |
| C-02: maximum rate estimates | established in part |
| C-04: rates insensitive to anharmonicity | established |
| C-05: rates insensitive to drive frequency and anharmonicity | established |
| C-13: upper limit of ωq/20 | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Definition of γ and its approximation | 1 | Partially Supported | Minor | Medium |
| A-02 | Same γ gives identical dynamics | 1 | Supported | none | High |
| A-03 | Classical map is independent of γ | 1 | Supported | none | High |
| A-04 | Neglect of ωq versus ωp | 1 | Partially Supported | Minor | Medium |
| A-05 | Linearity of drive electronics | 1 | Cannot Evaluate | Minor | Medium |
| A-06 | Ramp time effect taken from earlier work | 1 | Partially Supported | Minor | High |
| A-07 | Duration effect bounded at 10% | 1 | Unsupported | Minor | Medium |
| A-08 | Hybridization starts high in the well | 1 | Supported | none | High |
| A-09 | Heuristics extract the threshold | 1 | Supported | none | Medium |
| B-01 | Fourteen devices over a wide range | 1 | Supported | none | High |
| B-02 | Experiment and simulation maps look alike | 1 | Supported | none | High |
| B-03 | Heuristics agree at all frequencies | 1 | Partially Supported | Minor | High |
| B-04 | Semiclassical threshold matches Floquet | 2 | Supported | none | High |
| B-05 | Fitted exponents | 1 | Supported | none | High |
| B-06 | Power-law scaling with γ | 2 | Partially Supported | Major | High |
| B-07 | Closeness to zero-point charge number | 2 | Partially Supported | Minor | High |
| B-08 | Simulated thresholds collapse to one curve | 2 | Supported | none | Medium |
| B-09 | Weak dependence on drive frequency | 2 | Partially Supported | Minor | High |
| B-10 | Experiment agrees with simulation over the full range | 2 | Partially Supported | Major | High |
| B-11 | Cause of variance near resonances | 1 | Cannot Evaluate | Minor | High |
| B-12 | Classical chaos appears in the experiment | 2 | Supported | none | Medium |
| C-01 | Scaling exponents of the figures of merit | 1 | Supported | none | High |
| C-02 | Estimated maximum rates | 2 | Partially Supported | Major | High |
| C-03 | Stark shift at threshold | 2 | Partially Supported | Minor | High |
| C-04 | Insensitivity to anharmonicity | 2 | Supported | none | Medium |
| C-05 | Insensitivity to drive frequency | 2 | Supported | none | Medium |
| C-06 | Ten-fold rate needs five orders in α | 1 | Partially Supported | Minor | High |
| C-07 | Which processes favour which anharmonicity | 1 | Supported | none | High |
| C-08 | Higher coupler frequency raises rates | 1 | Supported | none | High |
| C-09 | Fidelity roughly independent of frequency | 1 | Supported | none | Medium |
| C-10 | Bessel rates keep the frequency scaling | 1 | Supported | none | High |
| C-11 | No gate-speed roll-over in the data | 1 | Unsupported | Minor | High |
| C-12 | Chaos comes before the roll-over | 1 | Supported | none | Medium |
| C-13 | Upper limit of ωq/20 | 2 | Supported | none | Medium |
| C-14 | Ceiling for other couplers | 2 | Unsupported | Minor | High |
| C-15 | Coupler frequency is the main lever | 1 | Supported | none | Medium |
| D-01 | Gap in earlier work | 1 | Supported | none | Medium |
| D-02 | Figures give the threshold for any design | 2 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Xia et al., arXiv:2506.03456 | full_text | confirmed |
| C-002 | Cohen et al., PRX Quantum 4, 020312 (read as arXiv:2207.09361v2) | full_text | confirmed |
| C-003 | Dumas et al., PRX 14, 041023 (read as arXiv:2402.06615v2) | full_text | confirmed |
| C-004 | Dai et al., PRX 16, 011011 (read as arXiv:2506.24070v3) | full_text | confirmed |
| C-005 | Baskov et al., PRApplied 24, 054038 (read as arXiv:2501.07784v2) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement (Secs. I, II, IV, VI, VIII, IX) and Video 1 were not available: not in the arXiv PDF, no ancillary files, no published version listed.
- Raw data and code were not available. Values from figures were read from 600 dpi renders (about ±0.5 in γ and ±0.03 in η); Phase 7 re-read the Fig. 4a points and the BC and MBC curves from the PDF's vector coordinates and obtained the same fits.
- The γ-definition finding (A-01) depends on an unstated choice by the authors.
- References read as arXiv preprints; published versions were not opened. "Read" means the passages relevant to the claims were searched and read, not every page.
- No systematic literature search for other multi-device threshold studies was made.
