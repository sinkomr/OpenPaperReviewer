# Review of "Field-induced phase-matching in Josephson traveling wave parametric amplifiers"

| | |
|---|---|
| Paper | arXiv:2611.13084v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that a SNAIL travelling-wave amplifier of uniform design gives three-wave-mixing (3WM) gain only at large flux offsets, with an onset that moves to higher flux as the pump frequency rises, and attributes this to phase matching by a non-uniform field. The measured appearance of about 10 dB gain and its dependence on flux and pump frequency stand. The attribution is plausible but not established: there is no uniform-field comparison, measured or simulated. The domain-by-domain (quasi-phase-matching) explanation conflicts with the paper's own numbers, since the main sign domains are about 2 to 8 times the quoted coherence length. "Quantitative" model agreement is not shown (only qualitative agreement is), and the data that exclude second-harmonic generation are not presented.

**In plain language.** The authors built a superconducting amplifier and found that one of its modes works only when the magnetic field on the chip is strong and uneven. The measurement of that behaviour is convincing. The explanation offered for it is reasonable but has not been tested against the alternative of an even field.

## 2. What the paper establishes

- A uniform SNAIL line with no resonators (A-01) shows 4WM gain at zero and half-integer flux (B-01) and, at large flux offsets, 3WM gain below the pump of about 10 dB mean, similar to 4WM (B-03, B-05).
- The 3WM onset rises strongly with pump frequency (B-06), and 4WM weakens as 3WM appears (B-08).
- The fitted profile implies 22 % less flux at the chain ends (A-04), and at large flux the sign of c3 must differ along the chain (E-01).
- Done well: the decaying phase oscillations are a direct in-situ probe of non-uniform flux; the noise measurement uses a calibrated thermal source and counts idler noise; two independent spatially resolved models are built.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Attribution to the inhomogeneity has no control (E-05, F-01, E-06)

Neither model is shown with a uniform field, and no experiment varies the inhomogeneity independently of the flux, which it scales with. "Stabilization" is neither defined nor measured. A calculation by this review suggests inhomogeneity can raise 3WM gain for 11 and 12 GHz pumps (methods topic 4), so the idea may well be right. Resolve with Δ0 = 0 simulations and, better, a second coil geometry.

#### I-2: The domain picture conflicts with the paper's coherence lengths (E-02, E-04)

Fig. 5b has single-sign stretches of about 800 cells at 1.74 Φ0 and 570 at 2.81 Φ0 against ℓc = 98 and 70, and interior lobes of about 90–180 cells at 6.29 Φ0 against 50 [C-001]. With the coherence lengths this review computes from the App. B values (175, 129, 97) the 12 GHz lobes come close to ℓc, but the 10 and 11 GHz domains still do not. Gain may come from the spatial spectrum of c3, but not from compensation in each domain.

#### I-3: Model agreement is qualitative and the parameters are not one set (F-02)

The text itself calls the three-mode result qualitative; model maps have features the data lack; the two models use different Cg and plasma frequency; the pump phase amplitude exceeds 1 rad with a third-order expansion.

#### I-4: The field profile and its origin are weaker than stated (D-01, D-02)

The fit departs from the data above about 4.5 Φ0, the region that matters for 12 GHz. The film origin is inferred against a coil estimate that is not shown; [38] does not report chip-scale focusing [C-003] and [39] shows a local effect [C-004].

#### I-5: Second-harmonic generation is not excluded by anything shown (C-01)

No broadband trace is given, and the quoted 18 GHz cut-off is also the upper limit of the room-temperature amplifier in the high-frequency chain (Fig. 6 caption). The App. B parameters imply the second harmonic would propagate at zero field.

#### I-6: Significance statements go beyond the data (G-03, G-04)

No comparison device supports a noise reduction, and one device at about 10 dB with peaky spectra does not establish a viable alternative to published methods [C-002], [C-005].

## 4. Minor and cosmetic points

- B-02: 4WM gain returns near 6.2 Φ0 (Fig. 2a), against "monotonically suppressed".
- E-04: the "negative area" account of the threshold is offered as intuition and is not derived.
- D-02 (under I-4): flux focusing as the dominant source is inferred against a coil estimate that is not shown.
- G-03 (under I-6): no comparison supports the suggested noise reduction.
- B-07: thresholds in Fig. 5 (1.74, 2.81, 6.29) differ from the arrows in Fig. 4 (about 2.0, 3.3, 5.9).
- B-04: Fig. 2b shows 3WM gain from about 4 Φ0, not only from 6.
- C-02: band-gap exclusion data not shown.
- E-03: coherence lengths not reproducible from stated parameters.
- F-03: no thresholds are extracted from the models.
- G-01: apparent floor at 0.5 photons; definition of ns + ni. G-02: gain peaks disagree.
- A-02: yield asserted. A-03: model values imply 59–96 Ω, not 50 Ω.
- D-03: magnitude and reproducibility of the inhomogeneity not supported by the citations.
- Eq. 4 sums 913 terms for 912 cells; Eq. B7 pump self-term uses i3/4 rather than i3/8.
- Pump power at the 4WM star implies a current close to the model's maximum supercurrent: 97 % in the model line impedance, above it in 50 Ω (methods topic 1).

## 5. Concerns raised at intake

None (standard review).

## 6. References

All 45 records match. [18], [17], [37], [42] support their use; [41] and [39] support it in part; [38] (preprint read) does not report the focusing it is cited for.

## 7. Methods

Gain mapping is adequate for onset behaviour but lacks calibration statements. The phase probe is a sound idea with an untested profile shape. The models need a null case, one parameter set and validity checks. The noise method is sound in design with unexplained features. Alternative-exclusion data and code are not provided.

## 8. What would settle the open questions

Items 1–3 address I-1, I-2, I-3 and I-5; I-4 and I-6 also need items 4–6.

1. Both models with Δ0 = 0, plus signal amplitude against position (I-1, I-2).
2. One stated parameter set with convergence in expansion order and harmonics (I-3).
3. Referenced broadband transmission to beyond 24 GHz, or 2fp power (I-5).
4. A second coil or chip to vary the inhomogeneity (I-1, I-4).
5. Multi-frequency profile fits with uncertainties; pump-power calibration (I-4).
6. A comparison device for noise; compression and ripple data (I-6).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: 3WM gain absent at low flux, emerges at high | established |
| B-06: onset depends on pump frequency | established |
| D-01: Δ0 = 0.15 profile | established in part |
| E-05: phase matching by inhomogeneity demonstrated | established in part |
| E-06: sign reversal and stabilization | established in part |
| F-02: quantitative model reproduction | established in part |
| G-04: viable alternative | established in part |

For F-02 the narrower statement, qualitative reproduction, stands.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Uniform design | 1 | Supported | none | High |
| A-02 | Yield near 100 % | 1 | Unsupported | Minor | High |
| A-03 | 50 Ω match | 1 | Unsupported | Minor | Medium |
| A-04 | 22 % less flux at ends | 1 | Supported | none | High |
| B-01 | 4WM sweet spots | 1 | Supported | none | High |
| B-02 | 4WM monotonic suppression | 2 | Contradicted | Minor | High |
| B-03 | 3WM onset at high flux | 2 | Supported | none | High |
| B-04 | Onset at 6 Φ0 | 1 | Partially Supported | Minor | Medium |
| B-05 | Gain similar to 4WM | 1 | Supported | none | High |
| B-06 | Onset depends on pump | 2 | Supported | none | Medium |
| B-07 | Threshold values | 2 | Contradicted | Minor | High |
| B-08 | 4WM fades, 3WM appears | 2 | Supported | none | Medium |
| C-01 | SHG excluded | 2 | Unsupported | Major | High |
| C-02 | Band gap excluded | 2 | Unsupported | Minor | High |
| D-01 | Δ0 = 0.15 | 2 | Partially Supported | Major | Medium |
| D-02 | Film focusing dominant | 2 | Unsupported | Minor | Medium |
| D-03 | Reproducible tens of percent | 2 | Partially Supported | Minor | Medium |
| E-01 | c3 sign change | 1 | Supported | none | High |
| E-02 | Domain compensation | 2 | Contradicted | Major | Medium |
| E-03 | Coherence lengths | 2 | Unsupported | Minor | Medium |
| E-04 | Smaller negative areas | 2 | Partially Supported | Minor | Medium |
| E-05 | Phase matching demonstrated | 2 | Partially Supported | Major | Medium |
| E-06 | Sign reversal, stabilization | 2 | Partially Supported | Major | High |
| F-01 | Three-mode validates | 2 | Partially Supported | Major | High |
| F-02 | Quantitative model | 2 | Partially Supported | Major | High |
| F-03 | Models predict Φt | 2 | Partially Supported | Minor | Medium |
| G-01 | Added noise values | 2 | Partially Supported | Minor | Medium |
| G-02 | Gain methods agree | 1 | Partially Supported | Minor | High |
| G-03 | Noise reduction | 2 | Unsupported | Minor | High |
| G-04 | Viable alternative | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zorin 2021, arXiv:2101.11697 | full_text | confirmed |
| C-002 | Ranadive 2022, arXiv:2101.05815 | full_text | confirmed |
| C-003 | Kapur 2026, arXiv:2506.01906 | full_text | confirmed |
| C-004 | Shulga 2025, arXiv:2512.00790 | full_text | confirmed |
| C-005 | Fadavi Roudsari 2023, arXiv:2209.07551 | full_text | confirmed |
| C-006 | Renberg Nilsson 2023, arXiv:2205.07758 | full_text | confirmed |
| C-007 | Gandorfer 2025, arXiv:2308.02389 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions were not opened; preprints were read, and in long sources only the parts bearing on the cited point.
- [40], [10], [28], [44], [21] and background references were checked as records only. No verdict rests on them.
- Checklist benchmarks named in the core cards were not opened; no verdict rests on them.
- Plot values were read from 300 dpi renders; no raw data were available.
- The reviewer's numerical checks use App. B parameters and a digitized profile and omit loss, reflections and Kerr phase terms.
- Citation verification is "all" for the sources this review relies on (C-001 to C-007, read as preprints). Named standards that had not been opened were removed (C-008, C-009).
