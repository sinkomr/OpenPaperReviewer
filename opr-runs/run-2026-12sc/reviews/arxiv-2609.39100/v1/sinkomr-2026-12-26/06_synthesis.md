# Review of "The Simons Observatory: Design and Initial Performance of the Detector Readout System for the Large-Aperture Telescope"

| | |
|---|---|
| Paper | arXiv:2609.39100, v1 |
| Notices on the paper | none found (arXiv abstract page) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes the microwave SQUID multiplexing readout of the Simons Observatory large-aperture telescope and reports first performance numbers: channel yield, bias-line noise and readout white noise. The installed system clearly works: resonators, SQUIDs and detectors are counted on 38 of 39 modules, open-SQUID noise is about 34 pA/√Hz, and readout noise is a percent-level part of on-sky noise. One headline result, the yield, is stated more strongly than the data allow. The 81.4% yield is described as a fraction of optically coupled bolometers, but Fig. 9's design line includes dark channels and leaves out one module (79.2% with it), and the count is not of detectors operating together. The median readout noise of 68.1 pA/√Hz is 5% above the nominal 65 pA/√Hz and has no uncertainty, but stays within the noise budget from which that target derives.

**In plain language.** The telescope's detector readout is installed and working. About four in five detector channels respond as they should, but the exact figure and what it counts are not quite as the summary states. The electronics noise is small compared with the sky noise; it is a little above the nominal design figure, which does not matter much.

## 2. What the paper establishes

- The receiver's readout is installed and takes tuning, tracking, I–V and noise data (F-05); module and crate arithmetic is consistent (A-02, A-03).
- 93.1% of resonators are located and 86.3% of SQUIDs tracked on 38 modules, best observation per module; both numbers recompute from Fig. 9 (C-01).
- Open-SQUID white noise is about 34 to 35 pA/√Hz on one module, dark and on sky, with knees of 0.18 and 0.13 Hz that recompute from the fits (E-01, E-02). The dark and on-sky pair is a direct test of scan pickup.
- The median inferred readout noise is 68.1 pA/√Hz on 37 modules (E-04). Eq. (1) is correct and the result is insensitive to the assumed temperature and resistance (about 1 pA/√Hz per 10%). It is within the 10% noise budget behind the 65 pA/√Hz target [C-002], so the specification claim stands (E-05).
- Readout is a percent-level contribution to on-sky noise (E-08), and the baseline yield and noise benchmarks are met (F-04).
- Per detector, TES bias-line noise at operating bias is far below the in-transition noise on the lines measured, with predicted knees of about 0.1 and 3 mHz (D-02, D-03, D-05). The zero-bias subtraction and the current-divider argument support this.
- The attenuation optimization shows a smooth minimum (E-07), and the UHF low-bias instability does not stop the transition being measured (B-07).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The yield figure is not the quantity the abstract names (C-02, C-03)

Read from the vector drawing of Fig. 9, the design line for detectors is at 62,190 and the measured line at 50,620 (±10), which is 81.4%. 62,192 is 35 × 1,756 + 3 × 244: all TES-coupled channels, **including dark ones**, on 38 modules. The optically coupled design count for those modules is 60,908. The per-passband lines confirm the dark-inclusive denominators and show that the omitted module is a UHF one. §6.1 says one module is omitted; the abstract and conclusion do not. With its 1,756 channels counted as not read out, the value is 50,620 / 63,948 = 79.2%. The dark channels are only 1,284, so by themselves they matter little: on 38 modules the optically coupled fraction lies between 81.0 and 83.1%. Over all 39 modules it lies between 78.8 and 80.8%.

The comparison with the 70% and 80% values is secure for 70%. The margin over 80% is 1.4 points and depends on the omission. The count is also of channels showing a transition in each module's best observation, which §6.1 says is not a simultaneous bias count. An earlier study of this system set the same kind of yield against these targets [C-004], but a companion commissioning paper uses them as live detectors [C-006]. The percentages were not found in the arXiv version of the cited forecast paper [C-003].

![Figure 9 of the paper: channel counts](figures/fig9_counts.png)

*Look at the dotted design line for detectors (right), near 62,200, above the 60,908 optically coupled channels of 38 modules. From Fig. 9 of Satterthwaite et al., arXiv:2609.39100v1; cropped, not otherwise changed.*

What would resolve it: optical and dark counts, numerator and denominator, for all 39 modules, and the simultaneously biased optical count.

## 4. Minor and cosmetic points

- **Readout noise against specification (E-05).** The median of 68.1 pA/√Hz is 5% above the nominal 65 pA/√Hz [C-002], with no uncertainty or module spread. It stays within the noise-degradation budget behind that figure (about 73 pA/√Hz), so the claim stands, but the text should state the excess. The knee of detector-coupled readout is not compared with 0.1 Hz, and the change from 57.3 pA/√Hz on 16 modules [C-004] is not discussed.
- **Fig. 2 is out of date (A-04).** It prints 6 optics tubes, 4 ATCA crates, 4 servers and 18 cryostat cards; the text describes 13, 7, 7 and about 37. It also shows a 1 dB attenuator at 100 mK while §3 calls the 4 K attenuator final.
- **Sub-linear bias scaling (D-01).** The 0.1 V spectra are flat at 85 to 87 pA/√Hz, almost the level at five times the bias. A simulation for this review shows that subtracting two noisy spectra of equal power with five averaged segments leaves a floor of 0.64 times their level, about 86 pA/√Hz for a plausible 135 total. The segment length is inferred from the figure. A zero-minus-zero subtraction would settle it. The conclusion on bias lines stands.
- **Common mode (D-05).** Bias-line noise is shared by all detectors on a line and does not average down across them.
- **Knee margin (D-04).** Against 0.1 Hz the margin is about 900 at 90 GHz and 30 at 150 GHz, so "several orders of magnitude" fits only the former.
- **Capacity (A-01).** 860 per line is the design capacity, not the number working.
- **Q degradation (E-06).** The cited work reports a 9% drop in Q with negligible effect on noise [C-005], so it does not explain the factor of two over open SQUIDs.
- **Spikes (E-03).** Their variance is stated to be small but not integrated.
- **Coax drift (B-02).** The cited study says the contribution is within the noise budget, not absent [C-007].
- **Unshown statements:** minimal intervention (B-03), I–V cadence (B-08), LF yield explanation (C-04), 20 kHz optimum resting on a thesis not opened (B-05).
- **Smaller items:** §2 says seven optics tubes came with the upgrade, Fig. 3 marks six; §6.3.2 writes "minimum" then "maximal" attenuation and "that that"; the 37 modules of Fig. 13 are not explained; the Dutcher et al. 2024 entry gives a preprint DOI with journal volume and pages; no data availability statement.

## 6. References

Dober et al. supports the multiplexing comparison. McCarrick et al. supports the 65 pA/√Hz value, adds a knee requirement and gives the noise budget behind both. Harrington et al., Yu et al., Moore et al. and Satterthwaite et al. 2024 support their uses. Satterthwaite et al. 2026 supports the thermal-drift statement in part. Dutcher et al. 2026 supports a Q decrease but not its use to explain the noise. The 2019 forecast paper's percentages could not be confirmed in the preprint read. Silva-Feaver's thesis was not opened.

## 7. Methods

Sound: written-down yield cuts, disclosure of the omitted module and best-case selection, a zero-bias control for bias noise, a dark and on-sky open-SQUID pair, and a correct Johnson subtraction. Gaps: yield denominator, spectral-subtraction estimator and its floor, no uncertainties on headline numbers, spike power not integrated, no data statement.

## 8. What would settle the open questions

1. Optical and dark channel counts per module for all 39 modules, and simultaneous biased counts (resolves I-1).
2. Median readout NEI with uncertainty and spread, and knee against 0.1 Hz (E-05).
3. Zero-minus-zero spectral subtraction, with the estimator stated.
4. A cross-channel (common-mode) spectrum on one bias line.
5. Spike-inclusive and spike-excluded integrated variance.

Item 1 resolves the Major finding. Items 1 and 2 need only data already taken.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: 81.4% of optically coupled bolometers read out | established in part |
| C-03: yield exceeds projections | established in part |
| D-05: bias lines do not significantly add low-frequency noise | established |
| E-05: readout noise consistent with specifications | established |
| E-08: percent-level readout contribution | established |
| F-02: largest deployment to date | established |
| F-04: meets key benchmarks | established |
| F-05: deployment and commissioning | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 860 bolometers per line | 2 | Partially Supported | Minor | High |
| A-02 | Harness capacity | 1 | Supported | none | High |
| A-03 | Crate capacity | 1 | Supported | none | High |
| A-04 | Block diagram counts | 1 | Contradicted | Minor | High |
| B-01 | Cold-rated components | 1 | Supported | none | Medium |
| B-02 | Coax thermal drift | 2 | Partially Supported | Minor | Medium |
| B-03 | Minimal intervention | 2 | Unsupported | Minor | Medium |
| B-04 | Tuning once per cooldown | 1 | Supported | none | Medium |
| B-05 | 20 kHz modulation rate | 1 | Cannot Evaluate | Minor | Low |
| B-06 | Tracking setup time | 1 | Supported | none | High |
| B-07 | UHF instability | 2 | Supported | none | Medium |
| B-08 | I–V cadence | 2 | Unsupported | Minor | Medium |
| C-01 | Resonator and SQUID yield | 2 | Supported | none | High |
| C-02 | 81.4% of optical bolometers | 2 | Partially Supported | Major | Medium |
| C-03 | Yield exceeds projections | 2 | Partially Supported | Major | Medium |
| C-04 | LF yield improvement | 2 | Unsupported | Minor | Low |
| D-01 | Sub-linear scaling with bias | 2 | Partially Supported | Minor | Medium |
| D-02 | Five-fold reduction in operation | 2 | Supported | none | Medium |
| D-03 | Predicted knee frequencies | 2 | Supported | none | Medium |
| D-04 | Margin on knee frequency | 2 | Partially Supported | Minor | Medium |
| D-05 | Bias-line noise is negligible | 2 | Supported | none | Medium |
| E-01 | Open-SQUID white noise | 2 | Supported | none | High |
| E-02 | Knee under scanning | 2 | Supported | none | High |
| E-03 | Spike contribution | 2 | Unsupported | Minor | Medium |
| E-04 | Median readout NEI | 2 | Supported | none | Medium |
| E-05 | Readout noise meets specification | 2 | Supported | none | Medium |
| E-06 | Q degradation explanation | 2 | Unsupported | Minor | Medium |
| E-07 | Attenuation optimization | 1 | Supported | none | High |
| E-08 | Percent-level contribution | 2 | Supported | none | High |
| F-01 | Nearly 100,000 deployed | 2 | Supported | none | Medium |
| F-02 | Largest deployment | 2 | Supported | none | Low |
| F-03 | Multiplexing factor comparison | 2 | Supported | none | Medium |
| F-04 | Meets key benchmarks | 2 | Supported | none | Medium |
| F-05 | Deployment and commissioning | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dober et al. 2021 | full_text | confirmed |
| C-002 | McCarrick et al. 2021 | full_text | confirmed |
| C-003 | Simons Observatory Collaboration 2019 | full_text | unverified |
| C-004 | Satterthwaite et al. 2024 | full_text | confirmed |
| C-005 | Dutcher et al. 2026 | full_text | confirmed |
| C-006 | Harrington et al. 2026 | full_text | confirmed |
| C-007 | Satterthwaite et al. 2026 | full_text | confirmed |
| C-008 | Yu et al. 2023 | full_text | confirmed |
| C-009 | Moore et al. 2022 | full_text | confirmed |

## Appendix C: Limits of this review

- All cited sources were read as arXiv versions; published versions were not opened. "Full text" means the text of the copy was downloaded and the relevant passages were searched and read, not every page.
- The percentages attributed to the 2019 forecast paper were not found in the preprint read (C-003).
- Silva-Feaver's 2023 thesis and Mates 2011 were not opened; background references were checked only as records.
- The Fig. 9 counts rest on its vector drawing; the spectral floor rests on a simulation with inferred estimator settings.
- The priority claim (F-02) rests on field knowledge, not a survey of sources.
- No data or analysis files were available.
