# Review of "Spatiotemporal imaging of microwave magnetic fields via magnonic coherent splitting"

| | |
|---|---|
| Paper | arXiv:2610.04618v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper uses the splitting of a Walker resonance in a 1 mm YIG sphere, induced by the field under test, as a scanned probe of microwave magnetic fields at about 3 GHz, and shows maps and time-resolved maps above a coplanar waveguide and an RF amplifier. The demonstration itself holds: the splitting, a 58 pT/√Hz single-point noise figure, discrimination of magnetic from electric field, stroboscopic reconstruction of microsecond envelopes and a clear open-circuit fault signature. The quantitative statements go further than the evidence. The 130 ns response time is not measured and its citation concerns a different material at 0.43 K; the field scale has no uncertainty and cannot report values below a 115.7 nT threshold; the 3.5 µs fall time is set by where the record ends; the amplifier "gain" is an unvalidated field ratio. The most important point is that the speed and field-accuracy figures a user would rely on are not established.

**In plain language.** The authors built a probe that "sees" microwave magnetic fields by how much they split a resonance in a small magnetic crystal. The pictures show that it works. Some numbers about how fast and how accurate it is are not yet backed by measurements in the paper.

## 2. What the paper establishes

- A drive-dependent doublet that can be read with microwaves only (A-01), consistent with earlier work [C-001].
- A noise-equivalent field of 58 pT/√Hz at 240 nT for a fixed-frequency readout (B-01).
- Relative phase recovery by interference over a full circle (B-03).
- Spatial patterns that match simulation and follow magnetic, not electric, standing-wave nodes (C-01, C-02).
- Stroboscopic reconstruction of repetitive microsecond envelopes that follow an independently recorded drive (D-01, D-04) and RF output (E-05).
- On an amplifier, input- and output-side fields that evolve differently (E-01, E-02) and a clear downstream loss when the output capacitor is lifted (E-09).
- A sphere with about 10^19 spins, as stated (A-05).

The node-position test of magnetic selectivity is a well-chosen control.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 130 ns response time is not demonstrated (D-02, D-03)

No step response is shown. The drive in Fig. 3k has edges of about 1.4 µs, so it cannot resolve 130 ns; it only shows that the response is not much slower than a few hundred ns. The citation [49] is about V[TCNE]x on a superconducting resonator at 0.43 K, with a 170 ns ring-down [C-003]. Earlier work with this method [C-002] shows the coupling building up over about 0.13 to 0.3 µs depending on drive power (different run, 3.6 GHz), so a single linewidth-set value is doubtful. A fast-edge measurement at several amplitudes would settle it.

#### I-2: The field values are quantitative only in a limited, unstated range (A-04)

The nT scale rests on a power-to-field conversion not given in the main text, with no uncertainty. The fitted law gives zero splitting below 115.7 nT, so weaker fields cannot be reported; the drive-off reading in Fig. 3k (about 115–145 nT by my estimate, against a drive trace near zero) and the map backgrounds look like that floor (D-05). The calibration curve ends near 630 nT while maps reach about 650–800 nT. Publishing the conversion, flagging below-threshold pixels and extending the calibration would resolve it.

#### I-3: The amplifier gain is a local field ratio (E-08)

G = 10 log10(B²(P2)/B²(P1)) is a power gain only if both points have equal line impedance and probe geometry and no standing wave. None is shown, and no port measurement is compared. Report it as a field ratio or validate it against time-resolved port gain.

#### I-4: Reach of the method is stated more broadly than shown (F-02)

Only about 3 GHz is demonstrated. Prior work on the same splitting finds it closes above a saturation or cutoff frequency of a few GHz [C-001, C-006], which the paper does not mention. Spatial resolution, scan step and time per map are not reported, and on the waveguide the source was retuned across the scan (total variation below 0.2%, comparable to the splitting). What is shown is a proof of principle for repetitive fields near 3 GHz.

## 4. Minor and cosmetic points

- The 3.5 µs fall time is set largely by the record window: the off interval is 5 µs and the trace is still falling steeply at 20 µs (Fig. 4c). No conclusion uses it (E-07).
- The frequency range over which the sensor can be tuned is not stated; prior work finds a ceiling [C-001, C-006] (A-06).
- g(B) is shown only as a curve over a colour map, with no points, residuals, A or uncertainties (A-02).
- "Square root of the field amplitude" omits the threshold (A-03).
- Recovered phase deviates from the set phase by up to about 12°, depending on attenuation, despite "unit slope and zero intercept" (B-04).
- "Temporal latencies" are mentioned but none is measured (E-03).
- The 9.5 µs rise time (about 9 µs as digitised here) is relative to levels that have not settled (E-06).
- The gap statement in the abstract is supported only by a 1961 letter on optically driven spin precession (F-01) [C-005, unverified: record only].
- The Allan plot, the no-sphere control, the orthogonal-plane scans and the 32.8% figure are not available (B-02, C-03, C-04, E-04).
- Fig. 3k: the measurement leads the drive by up to about 0.2 µs on the rise (offset time origins or a nonlinear amplitude response), so this comparison cannot support a 130 ns statement.
- Fig. 3e has unlabelled vertical ticks.
- Reference [18] is dated 2011; the publisher record says 2009.

## 6. References

[11] supports the mode and √field scaling but not the threshold form, and states a frequency limit. [3] supports the time-resolved method. [49] does not support the 130 ns sentence. [50] supports only the 10–90% convention. [43] supports a threshold and adds a frequency cutoff; [44] supports threshold behaviour in a disk. [9] could not be read. [38], [42], [48] and the other background references were not read.

## 7. Methods

Calibration lacks uncertainty and a valid range. The sensitivity analysis is sound for one operating point. The CPW node test is sound; resolution and amplitude comparison are missing. Time resolution is adequate for microsecond envelopes only. Amplifier transition times and gain need settled levels and port references. Supplementary Notes 1–5 and both videos were unavailable; data are on request only.

## 8. What would settle the open questions

Most decisive first. There are no Critical findings; items 1 and 2 address the most consequential Major ones.

1. Step response with a sub-100 ns drive edge at several field amplitudes, with probe-pulse width.
2. The power-to-field conversion with uncertainty, g(B) points and residuals up to the largest mapped field, and a per-pixel threshold flag.
3. Amplifier record with on and off times long enough to settle, plus port gain.
4. Splitting against frequency, to give the operating band.
5. Spatial resolution on a known narrow feature, and time per map.
6. The supplement, including the no-sphere control and Allan plot.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: field-dependent splitting read by microwaves | established |
| A-04: quantitative field reconstruction | established in part |
| B-01: 58 pT/√Hz CW sensitivity | established |
| B-03: phase recovery across powers | established |
| C-01: maps agree with simulation | established |
| C-02: magnetic selectivity | established |
| D-01: transient reconstruction | established |
| D-02: 130 ns response time | established in part |
| D-04: field follows drive envelope | established |
| E-02: nonuniform switching dynamics | established |
| E-09: open-fault suppression detected | established |
| F-02: scalable route for device imaging | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Splitting from pump-induced mode | 2 | Supported | none | High |
| A-02 | Square-root-with-threshold law | 2 | Partially Supported | Minor | High |
| A-03 | √field scaling | 1 | Partially Supported | Minor | High |
| A-04 | Quantitative field maps | 2 | Partially Supported | Major | Medium |
| A-05 | Spin number and damping | 1 | Supported | none | Medium |
| A-06 | Tunable to target frequency | 2 | Partially Supported | Minor | Medium |
| B-01 | 58 pT/√Hz | 2 | Supported | none | Medium |
| B-02 | Allan T^-1/2 | 1 | Cannot Evaluate | Minor | High |
| B-03 | Phase recovery | 2 | Supported | none | High |
| B-04 | Unit slope phase | 1 | Partially Supported | Minor | High |
| C-01 | Agrees with simulation | 1 | Supported | none | Medium |
| C-02 | Magnetic selectivity | 2 | Supported | none | High |
| C-03 | No-sphere control | 1 | Cannot Evaluate | Minor | High |
| C-04 | xz, yz scans | 1 | Cannot Evaluate | Minor | High |
| D-01 | Transient reconstruction | 2 | Supported | none | High |
| D-02 | 130 ns response | 2 | Partially Supported | Major | Medium |
| D-03 | Linewidth sets response | 2 | Unsupported | Major | Medium |
| D-04 | Follows drive | 1 | Supported | none | High |
| D-05 | Rises from noise floor | 1 | Partially Supported | Minor | Medium |
| E-01 | Amplifier maps | 1 | Supported | none | High |
| E-02 | Nonuniform switching | 2 | Supported | none | Medium |
| E-03 | Temporal latencies | 2 | Unsupported | Minor | High |
| E-04 | Output maximum, 32.8% | 1 | Cannot Evaluate | Minor | Medium |
| E-05 | Follows RF envelope | 1 | Supported | none | High |
| E-06 | 9.5 µs rise | 1 | Partially Supported | Minor | High |
| E-07 | 3.5 µs fall | 1 | Unsupported | Minor | High |
| E-08 | Gain from field ratio | 2 | Partially Supported | Major | Medium |
| E-09 | Fault detection | 1 | Supported | none | Medium |
| F-01 | Combination is rare | 2 | Unsupported | Minor | Medium |
| F-02 | Scalable route | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rao et al., PRL 130, 046705 (2023) | full_text | confirmed |
| C-002 | Rao et al., PRL 135, 066704 (2025) | full_text | confirmed |
| C-003 | Xu et al., Adv. Sci. 11, 2310032 (2024) | full_text | confirmed |
| C-004 | Hu et al., Nat. Commun. 15, 7050 (2024) | full_text | confirmed |
| C-005 | Bell and Bloom, PRL 6, 280 (1961) | metadata | unverified |
| C-006 | Qu et al., PRB 111, L180410 (2025) | full_text | confirmed |
| C-007 | Arfini et al., PRL 135, 166703 (2025) | full_text | confirmed |
| C-008 | Barry et al., arXiv:1903.08176 | full_text | confirmed |
| C-009 | Ott, Electromagnetic Compatibility Engineering (record) | metadata | unverified |
| C-010 | Erratum to Wolf et al., PRX 13, 029903 (2023) | metadata | unverified |
| C-011 | Publisher's Note to Woltersdorf and Back, PRL 99, 249901 (2007) | metadata | unverified |
| C-012 | Herb et al., Nat. Commun. 16, 822 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Supplementary Notes 1–5 and videos 1–2 were not available.
- Values read from figures were digitised from embedded raster images or read by eye; colour-scale readings are coarse (about ±50 nT or more).
- Sources were read as preprints where stated, and for long ones only the passages bearing on the point.
- Checklist items P-14 to P-16 are unverified judgement, with no external benchmark.
- [9] was not read; most background references were checked only for their records.
- No raw data or code were available.
