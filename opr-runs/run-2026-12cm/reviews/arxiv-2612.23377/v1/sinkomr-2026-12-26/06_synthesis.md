# Review of "Two-dimensional coherent spectroscopy of semiconductor Rydberg excitons"

| | |
|---|---|
| Paper | arXiv:2612.23377v1 |
| Notices on the paper | none found (arXiv listing) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports rephasing two-dimensional coherent spectra of the 4P to 7P excitons of an 8 µm Cu2O crystal at 5 K, a coherent-interaction model, and linewidths. The measurement itself stands: diagonal and off-diagonal peaks are clearly resolved, including 4P–5P and 5P–6P on both sides of the diagonal. The interpretation and the extracted numbers are stated more strongly than the data carry. The simulation produces strong above-diagonal peaks that the data do not show, and its asymmetry runs opposite to the measured one (C-05). The "about 20% inhomogeneous broadening" is a 20% difference between two slice widths, not a 20% inhomogeneous width (D-07). The coherence times depend on a line-shape assumption that differs from the model's own (D-06). The single most important reason for caution is that one power, one waiting time and one line-shape assumption carry every quantitative conclusion.

**In plain language.** The researchers hit a copper-oxide crystal with short laser pulses and saw that different excited states of the material influence each other. That observation is convincing. Their computer model matches it only roughly, and the numbers for how long the states stay in step are less certain than presented.

## 2. What the paper establishes

- Frequency-tagged 2DCS resolves P-exciton Rydberg states of Cu2O (A-01, A-02, A-04, B-01). No earlier pulsed-excitation experiment on P-state couplings was found in this run (E-01).
- Off-diagonal peaks between 4P–5P and 5P–6P on both sides; below-diagonal peaks about twice as strong (B-08). Read as interaction-related coupling, this is sound, mainly because uphill population transfer is small at 5 K (B-06, Medium confidence).
- Line energies sit 0.06 to 0.14 meV below published positions (B-02); diagonal strength falls with n (B-04).
- The model's equations are complete enough to reproduce its figure; they give vanishing signal without interaction and produce long dispersive tails (C-01, C-08).
- Slice widths fall more slowly than n⁻³, and the diagonal-to-cross ratio is about 1.2 for n = 4–6 (D-01, D-03, D-04).
- The demonstration that 2DCS gives access to many-body effects in this system holds (E-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 6P–7P coupling is not shown on both sides (B-05)

In Fig. 2 the upper 6/7 box contains scattered fragments of the lowest contour level and no resolved peak. The statement holds for 4P–5P and 5P–6P. A cut through that row with a noise level would settle it.

![Enlarged region of Fig. 2 around the upper 6P–7P box](figures/fig2_67box.png)

*What to look at: the red box holds only small fragments, unlike the peaks elsewhere. From Fig. 2 of Harati et al., arXiv:2612.23377v1; cropped and enlarged.*

#### I-2: The model reproduces the presence of cross-peaks, not the spectrum (C-05, C-06)

Re-evaluating Eq. (1) reproduces Fig. 3. Relative to 4P, it predicts 0.71 and 0.62 for emission at 6P and 7P with absorption at 4P, where Fig. 2 shows less than 0.05, and below/above ratios of 0.74 to 0.95 where the data give 1.7 or more. The paper notes missing peaks and an unreproduced asymmetry, but still describes a close reproduction and takes it as strong support for predominantly coherent origin. A peak-by-peak table and a waiting-time series would settle how much is coherent.

#### I-3: The mismatch does not identify inelastic scattering (C-07)

No inelastic process is calculated or measured, yet p. 4 says the asymmetry "strongly suggests" one and the Summary attributes the discrepancies to nonradiative processes. Plausible changes to the model's own parameters did not remove the asymmetry in this review's re-evaluation, so something does appear to be missing; the pulse spectrum, pulse overlap, reabsorption and phase-space filling are untested alternatives. A power series would test the density dependence.

#### I-4: Linewidths, inhomogeneity and T2 rest on an untested line-shape analysis (D-02, D-06, D-07)

The diagonal width is the total width, not the inhomogeneous one: a ratio of 1.2 corresponds, in this review's calculation, to an inhomogeneous width of roughly 0.6 to 0.9 of the homogeneous width, and n = 7 has a ratio of 1.85. With that inhomogeneity, converting width to T2 gives about 0.85 of the quoted value with the model's line shape and about 1.26 times with a Lorentzian response (n = 4, 5), more possible at n = 7; the error bars do not include this. The paper does state that excitation may broaden the lines, so the widths apply to these conditions. A joint fit of both slices would settle it.

## 4. Minor and cosmetic points

- A-03: density estimate is in unavailable supplementary material (Cannot Evaluate).
- C-02: the justification of the dilute-limit self-energy is in the same material (Cannot Evaluate). With the whole 10¹⁵ cm⁻³ in each state, as the model uses it, n a³ reaches 1.6 and 5.6 at n = 6, 7; shared by oscillator strength it stays below about 0.3. The simulated ratios barely change if the density is ten times lower.
- B-03, D-05: strain attribution untested; excitation shifts and heating are alternatives.
- B-07: a below-diagonal position does not show incoherent transfer; the paper's own T2 makes transfer too slow to produce most of the 4P/6P peak.
- B-09: stripes continue past the band-gap line, not only "slightly below" it.
- C-04: widths fall as about n^(−1.6), not n⁻¹.
- D-08: extra broadening is real relative to literature; its cause is untested.
- E-03: the abstract of [31] concerns 1S orthoexcitons, not P excitons.
- The 700 fs pulse, the T = 200 fs delay and the roughly 10 meV pulse spectrum are not reconciled (Q-2).
- Eq. (1): the exponent lacks 1/ħ. Reference [44] lacks a year. No data statement.

## 5. Concerns raised at intake

Standard review; none.

## 6. References

[8], [22], [29], [30], [32] support their use; [41] and [7] support it in a different system or dimensionality; [45] supports the statement it is cited for (abstract only). [31] could not be read beyond its abstract, which points to 1S. [44] could not be read. [39] had no open copy.

## 7. Methods

Detection is sound and well described, and the model is specified fully enough to re-evaluate. Gaps: no power or waiting-time dependence, no noise or replication information, no processing parameters, amplitude only (no phase), no data availability.

## 8. What would settle the open questions

1. Power series (slice widths, cross-peak ratios, χ(3) scaling).
2. Waiting-time series from about 1 to 10 ps (beats, transfer).
3. Joint two-slice lineshape fit with stated uncertainties.
4. Quantitative model–data table including the measured pulse spectrum.
5. Noise level and repeat maps for 6P–7P and n = 7.

No finding is Critical; items 1 to 3 address most Major ones.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-05: adjacent cross-peaks on both sides | established in part |
| B-06: coherent couplings observed | established |
| C-05: model reproduces main features | established in part |
| C-06: cross-peaks predominantly coherent | established in part |
| C-07: deviations point to inelastic scattering | established in part |
| D-02: homogeneous linewidths | established in part |
| D-06: T2 of 4–9 ps | established in part |
| D-07: about 20% inhomogeneous broadening | established in part |
| E-05: 2DCS gives many-body access | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | frequency-tagged detection | 1 | Supported |  | High |
| A-02 | spectral resolution | 1 | Supported |  | High |
| A-03 | excitation density | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | laser bandwidth covers n = 3–7 | 1 | Supported |  | High |
| A-05 | thinning to reduce reabsorption | 1 | Supported |  | Medium |
| B-01 | diagonal and off-diagonal peaks | 1 | Supported |  | High |
| B-02 | line energies redshifted | 1 | Supported |  | Medium |
| B-03 | redshift ascribed to strain | 2 | Unsupported | Minor | Medium |
| B-04 | diagonal amplitude falls with n | 1 | Supported |  | High |
| B-05 | adjacent couplings on both sides | 2 | Partially Supported | Major | High |
| B-06 | observation of coherent couplings | 2 | Supported |  | Medium |
| B-07 | below-only peaks as incoherent transfer | 2 | Unsupported | Minor | Medium |
| B-08 | below-diagonal peaks twice as strong | 1 | Supported |  | Medium |
| B-09 | vertical stripes and their range | 1 | Partially Supported | Minor | Medium |
| C-01 | signal vanishes without self-energy | 1 | Supported |  | High |
| C-02 | low-density two-body self-energy | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | C6 scaling from [22] | 1 | Supported |  | High |
| C-04 | 1/n scaling of widths | 1 | Partially Supported | Minor | High |
| C-05 | model reproduces the main features | 2 | Partially Supported | Major | High |
| C-06 | cross-peaks predominantly coherent | 2 | Partially Supported | Major | Medium |
| C-07 | deviations point to inelastic scattering | 2 | Partially Supported | Major | Medium |
| C-08 | stripes from coherent interactions | 1 | Supported |  | High |
| D-01 | peaks not strongly elongated | 1 | Supported |  | Medium |
| D-02 | homogeneous linewidths determined | 2 | Partially Supported | Major | Medium |
| D-03 | widths fall slower than n^-3 | 1 | Supported |  | High |
| D-04 | ratio of widths | 1 | Supported |  | High |
| D-05 | inhomogeneity from strain | 2 | Unsupported | Minor | Medium |
| D-06 | coherence times 4 to 9 ps | 2 | Partially Supported | Major | Medium |
| D-07 | inhomogeneous broadening about 20% | 2 | Partially Supported | Major | Medium |
| D-08 | excitation-induced broadening | 2 | Partially Supported | Minor | Medium |
| E-01 | couplings unexplored under pulsed excitation | 2 | Supported |  | Medium |
| E-02 | S–D coherences | 1 | Supported |  | High |
| E-03 | P-exciton coherence times from [31] | 1 | Unsupported | Minor | Medium |
| E-04 | only time-integrated work on P couplings | 1 | Supported |  | Medium |
| E-05 | 2DCS gives access to many-body physics | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [8] Kazimierczuk et al. 2014 | full_text | confirmed |
| C-002 | [45] Siemens et al. 2010 | abstract | confirmed |
| C-003 | [41] Wheaton et al. 2026 | full_text | confirmed |
| C-004 | [22] Heckötter et al. 2021 | full_text | confirmed |
| C-005 | [31] Zhou et al. 2025 | abstract | confirmed |
| C-006 | [7] Hao et al. 2016 | full_text | confirmed |
| C-007 | [29] Chakrabarti et al. 2025 | full_text | confirmed |
| C-008 | [30] Farenbruch et al. 2025 | abstract | confirmed |
| C-009 | [32] Grünwald et al. 2016 | full_text | confirmed |
| C-010 | [44] Borca et al. 2005 | metadata | unverified |
| C-011 | Zielińska-Raczyńska and Ziemkiewicz 2025 | abstract | confirmed |
| C-012 | [33] Smallwood and Cundiff 2018 | metadata | unverified |
| C-013 | [39] Heckötter et al. 2025 | metadata | unverified |

## Appendix C: Limits of this review

- The Supplemental Material [38] was not available (pulse measurement, density estimate, model derivation).
- [45] read as abstract only (publisher PDF request blocked); the lineshape findings use this review's own numerical calculation.
- [31] read as abstract only; [44], [39], [33] not read.
- Sources read as arXiv versions: [8], [22], [29], [32], [7].
- Fig. 2 amplitudes were read from contour colours (about ±0.1); no raw data.
- Blockade volume extrapolated from n = 12–24.
- The numerical checks (Eq. (1) re-evaluation, lineshape convolutions, truncation estimate) are this review's calculations, recomputed independently in Phase 7; the scripts are not part of the output folder.
- One model did the review; no person has checked it.
