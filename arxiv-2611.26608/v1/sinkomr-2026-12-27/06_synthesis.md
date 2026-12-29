# Review of "Local velocimetry for atomic superfluids: from Riemann rarefaction waves to quantized vortices"

| | |
|---|---|
| Paper | arXiv:2611.26608v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper demonstrates a way to measure the velocity field of a two-dimensional atomic superfluid: a cloud is interfered with a displaced copy of itself, and the shift of the fringes gives the local phase gradient. All headline claims stand. The method recovers a 1D rarefaction flow to about 10% in velocity and the 1/r flow of a single vortex to about 5%, the latter with no free parameter. The remaining findings are all Minor: no velocity uncertainties or noise floor, an undescribed phase-unwrapping step, a charge-3 vortex dataset that reads about 9% low without comment, and "metastable multiply charged" vortices for which no core or lifetime is shown.

**In plain language.** The authors can map how a cold-atom fluid is flowing, point by point, by overlapping it with a slightly shifted copy of itself. Tests on flows whose answers are known in advance come out right. The paper does not say how precise a single map is, and one side result about "multiple" whirlpools is less certain than it reads.

## 2. What the paper establishes

- The fringe shift of the sheared interferometer maps to the local velocity component, with a stationary null (A-01) and quantitative recovery at about the 5–10% level for averaged data (A-02, A-03).
- The interaction-cancelling pulse and the pulse-duration corrections are derived correctly and recompute (A-04, A-05).
- The velocity field of the rarefaction wave is self-similar from 2 to 10 ms (B-01), measurable out to 1.5 c0 t (B-04), in a regime where quantum pressure is small (B-05), with a speed of sound consistent with the stated parameters (B-06).
- A single vortex gives speed ħ/(mr) and circulation h/m, and zero circulation away from the core (C-01, C-02). Both vortex-pair topologies are resolved (C-07).
- Context claims checked stand: the prior state of velocity mapping as far as searched (D-01), and the two cited uses (D-02, D-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

None.

## 4. Minor and cosmetic points

1. **Charge-3 vortex speeds are low (C-06).** Read from Fig. 7, the q = 3 points average 0.91 of 3ħ/(mr) between 6 and 22 µm (q = 1: 0.97; q = 2: 0.98; q = 4: 0.96). The azimuthal mean speed cannot fall below Γ/(2πr), so the enclosed circulation in that average is about 2.7 h/m. A vortex missing in a fraction of shots, or a calibration error in that dataset, would do this.
2. **Multiply charged vortices (C-05, Unsupported).** Far-field speeds cannot distinguish one q-charged core from a tight cluster of q single vortices, and no core image or lifetime is shown. A doubly quantized vortex in a trapped 3D condensate has been seen to split [C-004].
3. **Vortex preparation (C-04).** The cited chopstick method makes an opposite-charge pair and reported success in 26 of 30 trials [C-003]; how the lone +1 vortex is left, and how often, is not said.
4. **Fit to Eq. 6 (B-02, B-03).** Density lies above the prediction at x/(c0 t) ≳ 0.3 (√(n/n0) high by 10–35% between 0.8 and 1.5) and r+ rises to about 1.1 c0; no uncertainty bands are given.
5. **Circulation near the contour edge (C-03).** Contours enclosing the core by about 1 µm give 0.8–0.95 h/m, so "as long as the contour encloses the vortex" holds only beyond the resolution.
6. **vy timing (A-06).** T = 0.5 ms is said to be shorter than any other dynamics; ħ/µ from the paper's parameters is 0.14–0.24 ms.
7. **Processing and errors.** At 6.3 mm/s with |rT| ≈ 2.2 µm the phase is about 8.5 rad; the unwrapping is not described. No velocity or circulation carries an uncertainty, the single-shot noise is not given, and x and y components come from separate runs and different pulse sequences.
8. **Fig. 8c.** The opposite-sign pair profile is about 0.03–0.04 at y/d = −3 (theory 0.10) but on theory at +3; not discussed.
9. **Availability.** No data or code statement.

## 6. References

Sources [63], [70], [71], [96] and [99] support their use. [102] supports obstacle-based vortex creation but creates pairs, with less than full success. No cited source read here contradicts the paper. The Takeda fringe-analysis paper was checked only as a record. A preprint submitted four days after this paper reports a different route to 2D velocity fields [C-005]; it could not have been cited.

## 7. Methods

The interferometer design is sound and its main systematics are treated: mean-field phases are cancelled by pulse area, pulse durations are folded into the displacement, static beam patterns are measured and subtracted, and the carrier fringe fixes the sign. What is missing is the description needed to reuse it: the Fourier window, unwrapping, order of averaging, offset stability, noise floor, and vortex preparation statistics.

## 8. What would settle the open questions

No finding is Critical. In order of value:

1. Velocity noise on a stationary cloud, per shot and against number of shots, and the offset map.
2. Per-shot vortex counts for the q = 3 data, and its loop integral.
3. Core images of the "multiply charged" states against hold time.
4. The same flow measured at two interrogation times T.
5. Residuals of Fig. 3b with bootstrap bands.
6. The phase-retrieval code with sample raw interferograms.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: phase gradient mapped to fringes, velocity reconstructed | established |
| A-02: quantitative 2D reconstruction at micrometre scale | established |
| B-01: self-similar velocity field in rarefaction flow | established |
| C-01: velocity field and quantized circulation around vortices | established |
| C-02: speed agrees with ħ/(mr) | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase gradient to fringe shift | 2 | Supported |  | High |
| A-02 | Quantitative micrometre-scale 2D field | 2 | Supported |  | High |
| A-03 | Resolution π/q | 1 | Supported |  | Medium |
| A-04 | Mean-field cancellation | 1 | Supported |  | High |
| A-05 | Pulse-duration correction | 1 | Supported |  | High |
| A-06 | vy protocol faster than other dynamics | 1 | Partially Supported | Minor | Medium |
| B-01 | Self-similar velocity field | 2 | Supported |  | High |
| B-02 | Agreement with Eq. 6 | 2 | Partially Supported | Minor | Medium |
| B-03 | r+ conserved | 2 | Partially Supported | Minor | Medium |
| B-04 | Measurable to 1.5 c0 t | 1 | Supported |  | High |
| B-05 | Quantum pressure negligible | 1 | Supported |  | High |
| B-06 | c0 = 3.4(1) mm/s | 1 | Supported |  | Medium |
| C-01 | Quantized circulation mapped | 2 | Supported |  | High |
| C-02 | v = ħ/(mr) | 2 | Supported |  | High |
| C-03 | Γ on every contour | 2 | Partially Supported | Minor | High |
| C-04 | Deterministic single vortex | 1 | Partially Supported | Minor | Medium |
| C-05 | Metastable multiply charged vortices | 2 | Unsupported | Minor | Medium |
| C-06 | qħ/(mr) for q = 1–4 | 2 | Partially Supported | Minor | High |
| C-07 | Vortex pairs | 2 | Supported |  | Medium |
| D-01 | Full mapping was open | 2 | Supported |  | Medium |
| D-02 | Earlier interferometers | 1 | Supported |  | Medium |
| D-03 | Fermi-gas self-similarity | 1 | Supported |  | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Takeda et al. 1982 | metadata | unverified |
| C-002 | Rabga et al. 2024 [63] | full_text | confirmed |
| C-003 | Samson et al. 2016 [102] | full_text | confirmed |
| C-004 | Shin et al. 2004 | full_text | confirmed |
| C-005 | Kath et al. 2026 | full_text | confirmed |
| C-006 | Wolf and Zwierlein 2026 [96] | full_text | confirmed |
| C-007 | Sharan et al. 2025 [71] | full_text | confirmed |
| C-008 | Ville et al. 2018 [99] | full_text | confirmed |
| C-009 | Mkrtchyan et al. 2026 [70] | full_text | confirmed |
| C-010 | Brüggenjürgen et al. 2024 (preprint of [54]) | full_text | confirmed |

## Appendix C: Limits of this review

- No numerical data are available. Values were taken from the figures; in Phase 7 those for Figs. 3b, 4c, 6b, 7 and 8c were re-read from the vector graphics in the PDF.
- Sources were read as preprints where a preprint exists, and only the relevant passages; published versions were not opened.
- [90] (apparatus), [60], [62], [93], [94], [95], [97] and most background references were not opened or checked.
- The novelty search was limited to a few web searches.
- The preparation sequences, processing code and raw interferograms were not available.
