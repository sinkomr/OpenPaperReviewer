# Review of "Preformed excitons in the excitonic density-wave state of monolayer 1T'-MoTe2"

| | |
|---|---|
| Paper | arXiv:2611.22536v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two Raman modes in monolayer 1T'-MoTe2 that disappear near 80 K, and gap-like features in resistance and tunneling that set in near 100 K. It interprets the window between as preformed excitons without phase coherence, the lower mode as a pinned phason, and supports this with a mean-field plus phase-fluctuation model. The Raman observations stand. The excitonic and preformed-pair interpretation does not: no measurement separates an excitonic density wave from an ordinary charge density wave, and the two temperatures come from different devices, without uncertainties, in a material whose transport features vary between devices. In addition, the plotted density-wave order parameter does not follow from the paper's own equations and phason-gap curve.

**In plain language.** The measurements show that a ripple in the electron density of this one-atom-layer material fades out near 80 K, while some signs of an energy gap last a little longer. That pattern can happen for several ordinary reasons. The paper has not shown that it is caused by electron-hole pairs that have formed but not yet locked together.

## 2. What the paper establishes

- Two low-temperature Raman modes near 50 and 150 cm^-1 that are not primitive-cell phonons (B-04), undetectable above about 80 K (B-05, B-10).
- The lower mode softens by about 5% up to 70 K (B-08); the upper one does not move with temperature or annealing and matches a folded phonon branch (B-07).
- A resistance upturn below about 100 K in the device shown (B-01), consistent with a partial gap.
- DFT pockets whose separation is close to the 5b wave vector (A-01, D-06).
- Done well: low laser power, a polarization-resolved comparison with DFT phonons, repeated temperature series after two anneals, and a written-out derivation of the model.

## 3. Main problems

### 3.1 Critical

#### I-1: Excitonic, preformed-pair interpretation is not demonstrated (A-03, E-01, E-02)

The excitonic origin is stated in SIII to be assumed (p.18). The evidence for "preformed excitons" is that one set of signatures ends near 80 K and another near 100 K. Raman, transport and tunneling come from separate devices; neither temperature has an uncertainty; Raman is sampled in 10 K steps. In the companion study of the same material [C-001] the resistance minimum lies near 60-70 K in one device and, in another, between about 90 K and above 150 K depending on current direction. A minimum is not the same as the departure from linearity used here, but the spread shows that the comparison needs one sample. A fluctuating-CDW pseudogap, device spread, disorder broadening and localization are not excluded. What the data allow: a possible window of partial gapping without resolved long-range order.

### 3.2 Major

#### I-2: The 100 K gap scale is weakly constrained (B-03, D-01)

The R(T) and tunneling onsets lack uncertainties and raw spectra. The tunneling dip is marginal at 100 K and moves from near -35 mV (70 K) toward 0 (10 K). The model input 2|Delta| = 38 meV has no stated extraction from Fig. SV(c), where the dip extends to about ±50 mV or beyond; Tg scales nearly in proportion to it. A documented extraction and one-device measurement would resolve it.

#### I-3: M1 is not shown to be a phason (C-01, C-02)

Softening and an upward shift after annealing are consistent with several collective modes. The paper's energy-scale argument (2|Delta| near 306 cm^-1) disfavours an amplitude mode of the assumed excitonic condensate, but not a soft amplitude mode of a lattice-coupled density wave. Against the latter, Fig. SVI closes the gap at 100 K although M1 vanishes at 80 K. In reviewer estimates with the gap closing at 80 K (Eq. S72), a 12 meV gap gives 49.0 and 47.1 cm^-1 at 60 and 70 K, and the paper's 19 meV gives 49.6 and 48.75, against 48.35 ± 0.5 and 47.5 ± 0.8 measured. The test therefore depends on a CDW gap that is not fixed. The companion calls the peak a collective mode of the CDW order parameter [C-001] and does not call it a phason.

#### I-4: The decoherence mechanism rests on an approximate, incompletely specified model (D-03)

The stiffnesses that set Tc are not given. A rough reviewer estimate (D as a density of states, velocities from Fig. 3c) loses the solution anywhere from about 57 K to 84 K depending on how the velocities are taken, so the paper's Tc cannot be checked. A harmonic loop cannot describe the intermediate quasi-ordered regime expected for a 2D phase with five-fold anisotropy [C-006, C-007].

#### I-5: "Quantitatively captures" overstates the test (D-04)

The zero-temperature gap and pinning are inputs, the intensity law is phenomenological, parameters needed to reproduce the curves are missing, and see I-6.

#### I-6: Plotted order parameter disagrees with the stated equations (D-02)

Equations (4) and (8) give rho_Q/rho_Q(0) = (Delta/Delta0)(m/m0)^(2/25). At 80 K this is 0.68 against 0.57-0.59 plotted; at 82-83 K it is 0.63-0.65 against 0.45-0.50 (reading uncertainty about ±0.02, Figs. 3c, 3d, SVIII). The jump near 84 K still follows from the self-consistent loop, but the plotted curve, and with it the intensity comparison (C-03), does not follow from the stated equations. The authors should give x(T), or correct the equation or the plot.

![Figure SVIII of the paper: pairing amplitude and density-wave order parameter of the model against temperature](figures/fig_sviii.png)

*Model curves, shown for issue I-6. From Fig. SVIII of Yang et al., arXiv:2611.22536v1 (arXiv non-exclusive licence); cropped and rescaled.*

## 4. Minor and cosmetic points

- B-02: tunneling onset at 100 K is at the noise level.
- B-09: annealing shift lacks error bars and a disorder measure; "three samples" are one flake; [62] (abstract) does not show added disorder at these temperatures [C-009].
- C-03, C-04: intensity scaling does not discriminate; stiffness unreported.
- C-05: Goldstone argument used where the paper says order is lost.
- D-05: the anisotropy follows from the choice of q; not spontaneous nematicity of a lattice without rotational symmetry.
- A-02: the preprint of [19] reports bidirectional order [C-002].
- E-03: earlier exciton-gas report in ZrTe2 [C-005] not discussed.
- E-04: [36] concerns coherent condensates [C-008].
- M2 is plotted at 80 K (Fig. SV(a)); wrong figure and section cross-references (methods, topic 5).

## 6. References

[21] and [38] support their use; [40] supports the STM statement but reads the 50 cm^-1 mode and the gap differently; [19] (preprint) supports 5b but reports bidirectional order; [36] does not support its use; [62] could not be judged from its abstract. Other references were checked for record only or not at all.

## 7. Methods

Raman measurement is sound in outline. Gaps: no one-device comparison, no raw tunneling spectra, no gap criterion, missing model parameters and code, no data statement.

## 8. What would settle the open questions

The first two form the smallest set that addresses the critical issue.

1. M1/M2 Raman and gap measurement on the same device from 60 to 130 K, with onset criteria and uncertainties, on more than one device.
2. A discriminator of excitonic origin (screening or carrier-density tuning, or electronic versus lattice time scales) and a direct probe of fluctuating order above 80 K.
3. Raw dI/dV and the extraction of 2|Delta|.
4. Table of D, f, cutoff, x(T), with code; a corrected Fig. 3d or Eq. (4).
5. Amplitude-mode comparison with the gap closing at the Raman Tc; M1 linewidths.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: excitonic density wave | not established |
| B-03: gap persists to 100 K | established in part |
| B-05: density-wave modes vanish above 80 K | established |
| C-01: M1 is a pinned phason | established in part |
| D-03: phason softening drives decoherence | established in part |
| D-04: model quantitatively captures observations | established in part |
| E-01: preformed-exciton regime | not established |
| E-02: excitonic preformed pairing | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Band pockets | 1 | Supported | none | High |
| A-02 | Previously observed 5b modulation | 1 | Partially Supported | Cosmetic | Medium |
| A-03 | The density wave is excitonic | 3 | Unsupported | Critical | Medium |
| B-01 | Resistance departs from metallic behaviour | 1 | Supported | none | High |
| B-02 | Weak tunneling suppression from 100 K | 1 | Partially Supported | Minor | Medium |
| B-03 | A single-particle gap persists up to 100 K | 2 | Partially Supported | Major | Medium |
| B-04 | Two modes beyond the DFT phonons | 1 | Supported | none | Medium |
| B-05 | Modes vanish above 80 K | 2 | Supported | none | Medium |
| B-06 | STM sees the 5b order only below 80 K | 1 | Supported | none | High |
| B-07 | M2 is a folded phonon | 1 | Supported | none | Medium |
| B-08 | M1 softens on warming | 1 | Supported | none | High |
| B-09 | Disorder-induced hardening | 2 | Partially Supported | Minor | Medium |
| B-10 | Intensity disappears near 80 K in all three | 1 | Supported | none | Medium |
| C-01 | M1 is a pinned phason | 3 | Partially Supported | Major | Medium |
| C-02 | M1 is unlikely to be an amplitudon | 2 | Partially Supported | Major | Medium |
| C-03 | Intensity follows rho_Q^4 | 2 | Partially Supported | Minor | Medium |
| C-04 | Calculated gap agrees with M1 | 2 | Partially Supported | Minor | Medium |
| C-05 | Gapless phason above 80 K guaranteed by Goldstone | 2 | Unsupported | Minor | Medium |
| D-01 | Mean-field gap closes at 104 K | 2 | Partially Supported | Major | Medium |
| D-02 | Density-wave order vanishes at 84 K from phase fluctuations | 2 | Partially Supported | Major | Medium |
| D-03 | Phason softening drives decoherence above Tc | 3 | Partially Supported | Major | Medium |
| D-04 | Calculation quantitatively captures the observations | 2 | Partially Supported | Major | Medium |
| D-05 | Excitonic nematicity | 2 | Partially Supported | Minor | Medium |
| D-06 | Calculated wave vector close to measured | 1 | Supported | none | High |
| E-01 | An intermediate regime of preformed excitons | 3 | Unsupported | Critical | Medium |
| E-02 | Excitonic realization of preformed pairing | 3 | Unsupported | Critical | Medium |
| E-03 | Signatures of preformed excitons remain elusive | 1 | Partially Supported | Minor | Medium |
| E-04 | Citation on how preformed excitons manifest | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Qiu et al., arXiv:2611.07302 | full_text | confirmed |
| C-002 | Cheng et al., PRL 135, 166201 (read as preprint) | full_text | confirmed |
| C-003 | Wei et al., PRB 112, L060503 (preprint) | full_text | confirmed |
| C-004 | Yang et al., PRL 137, 206001 (preprint) | full_text | confirmed |
| C-005 | Song et al., Nat. Commun. 14, 1116 (preprint) | full_text | confirmed |
| C-006 | Jose et al., PRB 16, 1217 | abstract | confirmed |
| C-007 | Borisenko et al., Z(5) model, arXiv:1011.5806 | full_text | corrected |
| C-008 | Hui and Jiang, arXiv:2602.02643 | full_text | confirmed |
| C-009 | Wang et al., Nanoscale 9, 13910 | abstract | confirmed |

## Appendix C: Limits of this review

- Values from figures were read or digitized from rendered pages; uncertainties are stated where used.
- The stiffness estimate in I-4 depends on an assumed normalization and on how velocities are taken; the model was not reimplemented.
- [19], [21], [36], [38] and the ZrTe2 study read as preprints; Jose et al. and [62] as abstracts only; the companion's supplement was not available in the file read.
- Most background references were not opened. No raw data or code was available.
