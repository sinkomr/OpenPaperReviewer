# Review of "Nonlinear dynamics and mechanical frequency combs with a Meissner-levitated micromagnet"

| | |
|---|---|
| Paper | arXiv:2609.11668v2 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a mechanical frequency comb in a micromagnet levitated over a YBCO film, driven near the sum of two hybridised in-plane mode frequencies. The central observation holds: the sweep data (Fig. 3) show the two carriers locking to the drive, sidebands at their difference spacing, a plateau at ωd/ωcomb = 15 and extra lines near half that spacing. The attribution of the extra lines to parametric excitation of the γ libration is a plausible model, not a measurement. The main checkable error is that the Duffing and cross-coupling coefficients are about 55 times larger than the paper's own plots allow. Fig. 2b and the primary-comb row of Fig. 4 also need correction, though no conclusion changes.

**In plain language.** A tiny floating magnet, shaken at the right rate, vibrates at many evenly spaced frequencies at once, and that is well shown. The explanation for the finest of these frequencies has not been tested directly. Some numbers and some figure panels do not agree with the rest of the paper.

## 2. What the paper establishes

- Field-tunable hybridisation of two modes, with an independent check from the mode axes (A-03, A-04).
- High quality factors from ringdown (A-02).
- Softening Duffing response with hysteresis, and linear cross-mode frequency pulling (A-05, A-09).
- A drive-locked, tunable comb with a plateau at ratio 15, finer 1 kHz structure and an end at 30.03 kHz (B-01, B-02, B-03, B-05, B-06, B-11, C-02).
- The two-mode envelope theory, Eq. (3) and the odd-integer merging condition are algebraically correct (C-01, C-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Nonlinear coefficients are inconsistent with the paper's data (A-06, A-07, A-08)

Fig. S5b has slope ≈ −0.75 µm⁻². With Eq. (S.26) this gives λx/(2π)² = slope × 4f²/3 = −7.5×10¹¹ m⁻² × 4 × (16440 Hz)² / 3 = −2.7×10²⁰ Hz²/m². Fig. 1d (−1.0 kHz at 0.36 µm) with Eq. (S.25) gives −3.4×10²⁰. The paper quotes −1.5(3)×10²², which would imply a shift of about −44 kHz at that amplitude. g2 follows from λx through Eq. (S.36) and carries the same factor; λy comes from the same procedure with no data shown. A missing 4π² is a possible reading (λx itself would be −1.1×10²²). The qualitative softening is unaffected. Any model or sensitivity estimate using these numbers would be wrong.

#### I-2: γ-libration excitation is modelled, not observed (C-04)

The abstract and conclusion state that the γ mode is parametrically excited and phase locked; the body calls this a plausible mechanism. Fig. 3a marks an Ωγ position with a dashed arrow, but no extracted γ frequency, amplitude, phase or linewidth under drive is reported. The resonance 2ωγ = 5ωcomb needs γ to move from 5.16 to about 5.02 kHz, which is not measured. The simulation uses ωγ = 4.86 kHz with hardening γ, Q = 10⁴ against 3×10⁵ measured, modes at 14.09/16.03 kHz against 14.53/16.44 and half the measured coupling. Other routes (period doubling within the translational pair, z, α or β modes, readout intermodulation) are not excluded. What stands: a γ-coupled model can reproduce the structure.

## 4. Minor and cosmetic points

- B-08: Fig. 2b is captioned ωd/2π = 30.06 kHz but has no line there. Its strong lines fit 0.80 + n × 0.995 kHz, not multiples of ωd/30 = 1.002 kHz. A frequency-axis error (offset and about 0.7 % scale) or another acquisition would explain it. Figs. 3a and 4b still show the 1 kHz structure.
- D-02: the red g(2) trace beats near 550 µs as stated; a fit puts its drive at about 30.73 kHz, above the window of Fig. 3, and the spectrum beside it (14.16, 16.07 kHz) does not match its frequencies (14.45, 16.28 kHz).

![Fig. 2b with the stated drive frequency marked](figures/fig2b_drive_overlay.png)

*What to look at: no line at the dashed marker (30.06 kHz). From Fig. 2b of Wang et al., arXiv:2609.11668v2; cropped, with a dashed line added.*

- A-01: Fig. S4a's x and y frequencies (≈11.3, 11.8 kHz) are not those of Fig. 1b; state the conditions.
- A-10: the "independent calibration" of displacement is not shown.
- B-04: slope changes at five rationals are not tested with residuals.
- B-07: "more than 60 teeth" cites a 2–50 kHz panel holding about 48.
- B-09: Fig. 2a's drive frequency is not given; its 1.52 kHz spacing differs from the 1.9–2.0 kHz of the plotted sweep window.
- C-06: 0.5 kHz features are attributed to thermal sidebands measured at tens to about 150 Hz.
- D-01: the off-resonant spectrum's lines sit about 0.3 kHz above ω±, with the drive only about 0.5 kHz above their sum.
- D-04: a 2 ms window cannot show long-term stability for modes with seconds-long lifetime.
- E-03: a "universal route" is asserted without a test.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[24] (C-001), [27] (C-002), [47] (C-004), [40] (C-006) and [74] (C-007) support their use. [11] (C-008) and [76] (C-003) support it in part. [72] (C-009) was not read. Uncited prior work on Duffing dynamics of a magnet levitated over a superconductor: Druge et al., arXiv:1307.5155 (C-005). All were read as arXiv copies.

## 7. Methods

Sound: ringdown measurements, the mode-axis check of hybridisation, sweep-direction hysteresis, and the two-mode envelope analysis. Gaps: no stated control for readout nonlinearity, undescribed amplitude calibration, coefficient conversion, figure panels without drive frequency or run, a phenomenological three-mode simulation, one particle with no repeat count, and no data or code statement.

## 8. What would settle the open questions

No finding is Critical. In order of decisiveness:

1. Recompute λx, λy and g2 with the fit slopes and convention shown.
2. Track Ωγ and its amplitude through full-comb onset; tune ωγ with Bext and see whether the onset follows 2ωγ = 5ωcomb.
3. Rerun the simulation with measured frequencies, Q and coupling.
4. Check readout intermodulation at a second focal position.
5. Replot Figs. 2a, 2b and 4 from raw records with ωd and run stated.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: field tuning and avoided crossing | established |
| A-05: softening Duffing response | established |
| A-09: cross-mode frequency pulling | established |
| B-01: comb near the sum frequency | established |
| B-02: carriers lock to the drive | established |
| B-03: tunable comb spacing | established |
| B-06: fine structure at half spacing | established |
| C-02: parametric excitation and cascaded mixing | established |
| C-04: γ mode parametrically excited and locked | established in part |
| E-01: platform for nonlinear multimode mechanics | established |
| E-04: potential for sensing and metrology | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stable levitation in all six degrees of freedom | 1 | Partially Supported | Minor | Medium |
| A-02 | Mechanical quality factors | 2 | Supported | none | High |
| A-03 | Field tuning and avoided crossing | 1 | Supported | none | High |
| A-04 | Coupling rate g | 1 | Supported | none | Medium |
| A-05 | Softening Duffing response with hysteresis | 1 | Supported | none | High |
| A-06 | Duffing coefficient of the x-like mode | 2 | Contradicted | Major | High |
| A-07 | Duffing coefficient of the y-like mode | 2 | Unsupported | Major | Medium |
| A-08 | Cross-mode coupling coefficient g2 | 2 | Contradicted | Major | High |
| A-09 | Cross-mode frequency pulling | 1 | Supported | none | High |
| A-10 | Displacement sensitivity and independent calibration | 1 | Cannot Evaluate | Minor | High |
| B-01 | Comb emerges near the sum frequency | 2 | Supported | none | Medium |
| B-02 | Sum of carriers locks to the drive | 2 | Supported | none | High |
| B-03 | Comb spacing varies continuously with drive | 2 | Supported | none | High |
| B-04 | Linear ratio with slope changes at rationals | 1 | Partially Supported | Minor | Medium |
| B-05 | Plateau at ratio 15 | 2 | Supported | none | High |
| B-06 | Fine structure at half the spacing | 2 | Supported | none | Medium |
| B-07 | More than 60 resolved teeth | 2 | Partially Supported | Minor | High |
| B-08 | Fig. 2b as the spectrum at 30.06 kHz | 2 | Contradicted | Minor | High |
| B-09 | Primary-comb spectrum in Fig. 2a | 1 | Partially Supported | Minor | Medium |
| B-10 | Rectangular spatial envelope | 1 | Supported | none | Medium |
| B-11 | Comb ends below 30.03 kHz | 1 | Supported | none | High |
| C-01 | Parametric threshold, Eq. (3) | 1 | Supported | none | High |
| C-02 | Comb from parametric excitation of two translational modes | 2 | Supported | none | Medium |
| C-03 | Sidebands merge at odd integer ratios | 1 | Supported | none | High |
| C-04 | γ libration is parametrically excited and phase locked | 2 | Partially Supported | Major | Medium |
| C-05 | Simulation reproduces the progression | 2 | Supported | none | Medium |
| C-06 | 0.5 kHz structure from thermal sidebands | 2 | Unsupported | Minor | Medium |
| C-07 | Comb end from loss of the Adler fixed point | 1 | Supported | none | Medium |
| D-01 | Off-resonant g(2) has no persistent structure | 1 | Partially Supported | Minor | Medium |
| D-02 | 553 µs beating in the primary-comb regime | 2 | Partially Supported | Minor | Medium |
| D-03 | 499 µs repetition in the full comb | 1 | Supported | none | Medium |
| D-04 | Correlations show temporally stable nonlinear dynamics | 2 | Partially Supported | Minor | Medium |
| E-01 | Platform for nonlinear multimode mechanics | 2 | Supported | none | Medium |
| E-02 | Nonlinear dynamics largely unexplored in magnetic traps | 2 | Supported | none | Medium |
| E-03 | Universal route to phononic combs | 2 | Unsupported | Minor | Medium |
| E-04 | Potential for sensing and metrology | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Ochs et al. 2022 | full_text | confirmed |
| C-002 | Ganesan et al. 2017 | full_text | confirmed |
| C-003 | Huber et al. 2020 | full_text | confirmed |
| C-004 | Gieseler et al. 2020 | full_text | confirmed |
| C-005 | Druge et al. 2013 | full_text | confirmed |
| C-006 | Gutierrez Latorre et al. 2023 | full_text | confirmed |
| C-007 | Wang et al. 2026 | full_text | confirmed |
| C-008 | Margiani et al. 2026 | full_text | confirmed |
| C-009 | Kordyuk 1998 | metadata | unverified |

## Appendix C: Limits of this review

- No raw data or code; frequencies were read from the PDF's drawing data and figure images (about ±0.06 kHz). Axis tick positions were checked, but not how the plotting code mapped data onto them.
- Ref. [73] (the trapping-potential model) is unpublished, so SI Secs. 2a–d were not checked against it.
- Ref. [72] was not read; OpenAlex and arXiv title search gave no copy and the author's host is blocked.
- Sources were read as arXiv versions, not published versions.
- Most other references were not checked.
