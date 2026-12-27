# Review of "Quantum Hall Fabry-Pérot Interferometry in Monolayer WSe$_2$"

| | |
|---|---|
| Paper | arXiv:2611.14633v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a gate-defined quantum Hall Fabry–Pérot interferometer in one monolayer WSe2 device. The core observation holds: periodic conductance oscillations over a wide plunger-gate range, fringes in the field–gate plane with the Aharonov–Bohm slope sign, and a tilted checkerboard with bias. The quantitative layer built on it is not secure. The most important reason is that the gate fringes count an area change about 3.5 times larger than the areas obtained from the field periods allow (B-09), and the velocity, the coherence length and the identification of the bias scale with a ballistic Thouless energy all use those areas. Separately, the stated QPC transmissions cannot produce the measured conductance (A-05), the ideal visibility formula differs from the two-path result (D-06), and the claim of one size-independent coherence length is not tested (D-07).

**In plain language.** The device does show electrons interfering with themselves as they circle a small loop. The paper's figures for how big that loop is, how fast the electrons move and how far they stay coherent are much less certain than stated, because some of the paper's own data disagree with them.

## 2. What the paper establishes

- Interference is seen in a gate-defined WSe2 device and no earlier report was found (B-01, B-02).
- The oscillation period grows smoothly with plunger voltage (B-03); field periods are near 0.1 T (B-06); the slope sign is that of Aharonov–Bohm behaviour (B-05).
- The thermal length at 50 mK is large compared with the cavity, so thermal averaging is weak there (D-04).
- Oscillations fade by about 0.6 K (D-01) and form a tilted checkerboard with bias (E-01).
- A small electrostatic bulk–edge coupling estimate is consistent with that behaviour (C-01); Landau levels in monolayer WSe2 are non-degenerate as established earlier (A-01).
- The paper is appropriately cautious about which decoherence envelope applies (E-08).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loop area and perimeter are not established (B-09, B-07)

At fixed field each Aharonov–Bohm fringe in plunger voltage is one flux quantum. The field periods (86, 120 mT) predict 40 fringes between the large and small settings; Fig 2A shows about 147 between 0.6 and 2.15 V, an area change of 0.051 µm² against 0.014 µm². The areas may depend on field as well as gate voltage, a second effect may alter a period, or the loop may differ from the assumed one; the paper tests none of these. Compact devices are still shown; the 740–880 nm perimeters are not. Resolution: gate and field periods over a wide range, giving A(V, B).

#### I-2: QPC transmissions do not match the interferometer (A-05)

With T = 0.65 and 0.91 a single interfering channel must give 0.43–0.87 e²/h. Fig 2A and the Methods (R = 137 kΩ) give 0.14–0.24 e²/h. The single-QPC calibration therefore does not describe the working point. Resolution: calibrate both QPCs in situ.

#### I-3: Coherence length and its size independence (D-06, D-07)

Eq. S4 gives 0.63 for the ideal visibility; the two-path expression [C-005] gives 0.34, which moves the lengths from 280–310 nm to about 355–420 nm before the uncertainties of I-1, I-2 and the unstated FFT normalisation. Thermal averaging is weak at 50 mK and the visibility is only a few percent; how far that is below the ideal depends on the transmissions of I-2, so the length is not established. One length is compatible with the three cavities, but size independence is not tested. Resolution: in-situ transmissions, a stated normalisation and a wider range of sizes.

#### I-4: Temperature description and the headline velocity (D-02, E-06)

A joint fit reproduces 4.9×10⁴ m/s, but separate fits give 5.5, 5.9 and 4.3×10⁴ m/s and the small cavity deviates systematically. The abstract says temperature and bias both give 4.9; the bias analysis gives 5.6 ± 0.3. Both scale with the assumed L. What holds: both energy scales imply about 5×10⁴ m/s for that L.

#### I-5: Bias-derived velocity and Thouless energy (E-05, E-07)

The velocity rests on envelope-fit lobe widths, on L (I-1) and on a divider fraction fixed at zero bias, with no propagated uncertainty. The bias and thermal scales agree roughly, which supports a common scale; the 1/L trend that would identify it as ballistic is not resolved in the fitted widths (ratio 1.07 against 1.18), although the positive-side minima move in the expected direction. Resolution: resolved nodes on both sides, bias-dependent divider and a wider size range.

#### I-6: "Clean" platform (F-01)

One device with few-percent visibility, an unexplained conductance and area. Interference in this material is shown; cleanliness and readiness for fractional-statistics studies remain prospects.

## 4. Minor and cosmetic points

- Series resistance of 175 kΩ does not support "low-resistance" contacts (A-02).
- South-QPC plateaus are not quantized in e²/h (A-03).
- The density axis of Fig 1 gives ν ≈ 3.1 at the operating voltage, not 4 (A-04).
- The quoted 6–8 % visibilities are window extrema; fringes give about 3.5–5 % (B-04).
- The explanation of the area deficit is untested (B-08).
- The Δ range quoted for graphene differs from the source read (C-02); "factor of three" in velocity holds for one of two references (D-03).
- Coulomb modulations are not analysed (C-03).
- The assignment of the visibility shortfall to dephasing is made by subtraction (D-05).
- The lobe widths are fit values, not measured node separations (E-03); the stated π phase changes are not shown, the phase being plotted modulo π (E-04).
- Side lobes are one-sided or absent (E-02); [44] attributes the decay only tentatively (E-09); the asymmetry x is chosen, not fitted (E-10).
- Fig 4 caption gives fit-curve colours (green, purple) that differ from the legend (grey, red). S4.1 says three significant figures are kept and prints two.

## 6. References

[9], [5] and [24] support their use. [27] and [26] support the comparisons only in part; [44] supports a weaker statement than cited. [36] was read at abstract level. No record mismatch or notice was found that affects a claim.

## 7. Methods

Sound: standard geometry, slope-sign test, standard thermal form, a simple reproducible capacitance estimate, bias spectroscopy. Gaps: in-situ QPC calibration, joint use of gate and field periods, stated FFT normalisation, per-size fits, unwrapped phase, uncertainties, a one-QPC control and public data.

## 8. What would settle the open questions

1. Gate and field periods over wide ranges at several settings (I-1).
2. Both QPCs calibrated at the interferometry voltages (I-2, I-3).
3. Per-cavity temperature and bias fits with uncertainties and resolved nodes (I-4, I-5).
4. A trace with one QPC fully open, and a second device or cool-down (I-6).

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: first WSe2 QH FP interferometer | established |
| B-02: robust AB interference | established |
| B-07: compact cavities, 740–880 nm | established in part |
| C-01: AB predominance consistent with small Δ | established |
| D-02: common thermal-averaging description | established in part |
| D-06: coherence length 280–310 nm | established in part |
| E-05: bias-derived velocity | established in part |
| E-06: consistent velocity 4.9×10⁴ m/s | established in part |
| E-07: ballistic Thouless energy | established in part |
| F-01: clean platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single-component Landau levels | 1 | Supported | none | Medium |
| A-02 | Low-resistance contacts | 1 | Partially Supported | Minor | High |
| A-03 | QPC quantization | 1 | Partially Supported | Minor | High |
| A-04 | Filling factor at the operating point | 1 | Unsupported | Minor | Medium |
| A-05 | QPC transmissions during interferometry | 2 | Contradicted | Major | High |
| B-01 | First QH FP interferometer in WSe2 | 2 | Supported | none | Medium |
| B-02 | Robust AB interference | 2 | Supported | none | Medium |
| B-03 | Period grows with plunger voltage | 1 | Supported | none | High |
| B-04 | Quoted visibilities | 1 | Partially Supported | Minor | High |
| B-05 | Positive slope as AB signature | 1 | Supported | none | High |
| B-06 | Field periods | 1 | Supported | none | Medium |
| B-07 | Cavity areas and perimeters | 2 | Partially Supported | Major | Medium |
| B-08 | Explanation of the area deficit | 1 | Unsupported | Minor | Medium |
| B-09 | Areas from field periods | 2 | Contradicted | Major | Medium |
| C-01 | Bulk-edge coupling estimate | 2 | Supported | none | Medium |
| C-02 | Comparison with graphene coupling | 1 | Partially Supported | Minor | Medium |
| C-03 | Modulations attributed to Coulomb effects | 1 | Unsupported | Minor | Medium |
| D-01 | Thermal suppression | 1 | Supported | none | High |
| D-02 | Common thermal-averaging model | 2 | Partially Supported | Major | High |
| D-03 | Velocity versus graphene | 1 | Partially Supported | Minor | Medium |
| D-04 | Thermal length at base temperature | 1 | Supported | none | High |
| D-05 | Dephasing dominates the reduction | 1 | Partially Supported | Minor | High |
| D-06 | Phase-coherence length | 2 | Partially Supported | Major | Medium |
| D-07 | Size-independent coherence length | 2 | Partially Supported | Major | Medium |
| E-01 | Tilted checkerboard | 1 | Supported | none | High |
| E-02 | Lobes and side lobes | 1 | Partially Supported | Minor | High |
| E-03 | Central-lobe width | 2 | Partially Supported | Minor | Medium |
| E-04 | π phase slips | 2 | Unsupported | Minor | Medium |
| E-05 | Bias-derived velocity | 2 | Partially Supported | Major | Medium |
| E-06 | Consistent velocity from T and bias | 2 | Partially Supported | Major | High |
| E-07 | Ballistic Thouless energy | 2 | Partially Supported | Major | Medium |
| E-08 | Envelope forms indistinguishable | 1 | Supported | none | Medium |
| E-09 | Attribution to interaction dephasing in GaAs | 1 | Partially Supported | Minor | High |
| E-10 | Asymmetry simulation | 1 | Partially Supported | Minor | Medium |
| F-01 | Clean platform for interferometry | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Déprez et al. 2021 (arXiv:2008.11222) | full_text | confirmed |
| C-002 | Ronen et al. 2021 (arXiv:2008.12285) | full_text | confirmed |
| C-003 | McClure et al. 2009 (arXiv:0903.5097) | full_text | corrected |
| C-004 | Halperin et al. 2011 (arXiv:1010.4598) | full_text | confirmed |
| C-005 | Chamon et al. 1997 (arXiv:cond-mat/9607195) | full_text | confirmed |
| C-006 | Zhang et al. 2009 (arXiv:0901.0127) | full_text | confirmed |
| C-008 | Shi et al. 2020 (arXiv:1911.04428) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data and code were not available. Fringe counts, visibilities and fit points were read from the published figures.
- Comparisons with [26] and [27] use the arXiv versions; supplements of [26] were not read.
- [32]–[35] and most background references were checked as records only.
- The novelty search was a single web search; it cannot prove priority.
- Citation verification covers the outside sources the review relies on; the paper's other references were not checked for content.
