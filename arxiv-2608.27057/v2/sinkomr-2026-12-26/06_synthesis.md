# Review of "Fast On-Chip Thermometry with TiN Kinetic Inductance Resonators in 22 nm Process Technology"

| | |
|---|---|
| Paper | arXiv:2608.27057v2 |
| Notices on the paper | none found (https://arxiv.org/abs/2608.27057v2) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports TiN kinetic-inductance thermometers on a 22 nm FDSOI chip and uses them to follow heating by an on-chip transistor at three distances. The platform works: resonances shift with temperature, repeatable transients are resolved on microsecond scales, fitted late-time cooling speeds up from 100 to 400 mK, and the onset of heating arrives later at larger distance. Several headline statements hold only in narrower form. "sub-millikelvin temperature sensitivity" at 100 mK is a noise density of 0.18 mK per root hertz; a single 30 kHz spectrum resolves about 31 mK. The substrate-limited and Kapitza-limited labels do not follow, because the paper gives both conductances the same T^3 law. The velocity of 3.9 ± 0.1 mm/µs depends on where the onset is placed, and its quoted uncertainty does not follow from the three plotted points. No finding is Critical: each affected headline statement survives in a weaker form.

**In plain language.** The authors built tiny thermometers into a computer-style chip and watched heat spread from one spot. The thermometers respond quickly and clearly. They are much less precise in a single quick reading than the headline suggests. The explanations of what limits cooling, and the exact speed of the heat, are not yet shown.

## 2. What the paper establishes

- A working time-resolved resonator thermometer in this process (F-01, F-02), following Eq. 1 qualitatively (A-01), with responsivity that rises steeply with temperature (B-04).
- Late-time cooling is faster at 400 mK than at 100 mK at all three positions (C-04, D-03); it depends on distance at 100 mK and is about uniform at 400 mK (C-06, C-07). These are statements about the time constant fitted from 26 µs after the pulse (I-3).
- The first detectable response arrives later at larger distance, nearly linearly over three points (E-02), compatible with quasi-ballistic flight (E-04).
- Method strengths: dense calibration of one device, full-resonance reconstruction during transients, a long repetition period (C-01), a loopback measurement and an RF-gating control of the timing offset.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Sensitivity is a noise density, not a resolution (B-01, B-02)

At 100 mK the plotted data give σf = 3.0e5 Hz and dT/df = 1.0e-7 K/Hz, so one spectrum has 31 mK noise; divided by sqrt(30 kHz) this is δT = 1.8e-4 K/sqrt(Hz), matching Fig. 2b. A 1 mK resolution at 100 mK needs about 31 Hz of bandwidth. At 1 MHz the noise is about 0.18 K. Sub-mK with sub-microsecond response is available only near 0.7 K, or by averaging many repeats, which the quoted figure does not include. Resolution: quote units and the measured noise at each integration time.

#### I-2: Calibration of the thermometers and the temperature scale (A-03, C-02)

Calibration is shown only for the 0.2 mm device. All three respond to pulses in the same qualitative way, but the paper gives 131 and 149 nH variants without saying which is where; the source it cites assigns the 149 nH film a Tc of 0.75 K, not 1.1 K [C-006]. Separately, at a nominal 100 mK base, the peak temperatures of Fig. 4b exceed the peak rises of Fig. 3 by about 220 mK at both high and low power and at all three distances. Fig. 3 does not state its base temperature. A chip warmer than the mixing chamber is one possible reason; [C-006] reports such an offset on another chip. Resolution: all three calibrations and tabulated baseline temperatures.

#### I-3: The cooling time describes only the late tail (C-03)

The fit starts 26 µs after the pulse. By then the 32 µW trace has lost 61% of its rise at 0.2 mm, 34% at 1.6 mm and 26% at 2.5 mm (Fig. 3). The time constant is therefore not an average relaxation rate, and comparisons between distances compare different parts of the decay. Resolution: fit the whole decay with two or more time constants and show τ against window start.

#### I-4: The thermal mechanism is not shown (D-04, D-08)

The paper gives substrate and Kapitza conductances both as T^3, as does its source [C-005], so their ratio cannot change between 100 and 400 mK. No coefficient is fitted or estimated, so no contribution is isolated. Resolution: G(T) from the pulse plateaus (P/ΔT) and a thermal-network fit.

#### I-5: Quasiparticle relaxation is not excluded near 100 mK (D-09, D-11)

The paper calls published TiN recombination times "substantially faster (< 100 µs)" than its 75 to 150 µs. In the cited work, at reduced temperatures matching this window, they are much faster (about 35 µs down to a few µs, read by eye, for films with Tc of 1.5 K and above) and approach 100 µs only at lower T/Tc [C-003]. But maximum lifetimes of 100 µs at Tc = 1.1 K and 200 µs at 0.8 K are reported for other TiN films [C-004]. The distance dependence at 100 mK points to a thermal contribution, but the three devices are not shown to be alike (I-2). Resolution: measure this resonator's relaxation after a direct pair-breaking stimulus.

#### I-6: Velocity and residual delay (E-03, E-07)

An unweighted fit to the plotted onsets gives 4.1 ± 0.2 mm/µs and 284 ± 21 ns; the drawn line misses the 2.5 mm point by 33 ns. Onsets taken at 10, 25 and 50% of the plotted maximum give 2.9, 2.0 and 1.7 mm/µs. A detection-time velocity is known to depend on drive power [C-002]. The RF-gating control, which launches no substrate phonons, shows the same offset of about 280 ns, so the 80 ns excess over the loopback budget need not come from quasiparticle generation; the heater drive line was not timed. Resolution: power and threshold dependence and end-to-end latency calibration.

## 4. Minor and cosmetic points

- Lk is 131 nH in the text and 123 nH in Fig. 1d (A-02).
- Monotonicity does not by itself confirm depairing below 250 mK (A-04).
- Tc = 1.1 K is not reproduced by Eq. 1 with a BCS gap; the plotted points give about 1.0 K (A-05).
- σf is not "essentially flat" (B-03); the √33 gain is untested (B-05).
- "120−150 µs" should read about 105 to 150 µs (C-05).
- Eq. 5 adds conductances while the text says series (D-01).
- T^3 conductance alone cannot make τ fall: from Eq. 6 a linear heat capacity is required, so the second "or" route should be removed (D-02).
- Isothermality at 400 mK is not shown (D-05); the stored-energy explanation does not fit a linear model (D-06); τ at 0.2 mm rises somewhat with Tmax (D-07).
- A wide temperature window argues against exponential recombination only (D-10).
- At the far thermometers the rise is much slower than 1 µs (E-01); 3.9 mm/µs is below the quoted transverse speeds (E-05); the control does not use the heater line (E-06).
- Fig. 2's caption names dfr/dT while the axis shows dT/dfr (cosmetic).

## 5. Concerns raised at intake

None: standard review.

## 6. References

[37] and [15] support their use. [23] supports the inductance values but shows two different Tc for the two variants. [44] supports a detection delay, not a fixed offset or a threshold-independent speed. [43] supports faster times at matched T/Tc, for higher-Tc films; its longest times reach 100 µs. [19] is as cited. Of [15] and [19] only the abstract and named passages were read. [36] and [45] were not opened.

## 7. Methods

Calibration is dense but shown for one device; noise is computed consistently but described loosely; the transient temperature scale needs a baseline; the fit window omits the fast part; the thermal model is qualitative; the timing measurement includes a useful control but no power or threshold study; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major findings, most decisive first:

1. State TMXC and baseline temperature for Figs. 3 and 5, with calibration curves for all three devices.
2. Measure onset delay against heater power and threshold, and time the heater drive line.
3. Fit the whole decay; extract G(T) from the plateaus and fit a thermal network.
4. Measure quasiparticle relaxation directly.
5. Report noise against integration time.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-01: time-resolved platform | established |
| F-02: probes non-equilibrium dynamics | established |
| B-01: sub-mK sensitivity to 100 mK | established in part |
| E-03: 3.9 ± 0.1 mm/µs | established in part |
| E-04: consistent with quasi-ballistic | established |
| D-03: conductance rises with temperature | established |
| C-04: shorter relaxation times | established (late-time constant) |
| C-06: distance dependence at 100 mK | established (late-time constant) |
| C-07: uniform at 400 mK | established (late-time constant) |
| D-04: substrate and Kapitza regimes | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Kinetic inductance expression | 1 | Supported | none | Medium |
| A-02 | Low-temperature inductance | 1 | Partially Supported | Minor | High |
| A-03 | Same behaviour in all three thermometers | 2 | Partially Supported | Major | High |
| A-04 | Monotonic response and depairing | 1 | Partially Supported | Minor | High |
| A-05 | Critical temperature from the fit | 1 | Partially Supported | Minor | Medium |
| B-01 | Sub-millikelvin sensitivity | 2 | Partially Supported | Major | High |
| B-02 | Sub-mK resolution with sub-microsecond response | 2 | Partially Supported | Major | High |
| B-03 | Flat frequency noise | 1 | Contradicted | Minor | High |
| B-04 | Origin of the improvement | 1 | Supported | none | High |
| B-05 | Single-tone improvement estimate | 1 | Partially Supported | Minor | Medium |
| C-01 | Repetition period | 1 | Supported | none | High |
| C-02 | Temperature scale of the transients | 2 | Partially Supported | Major | Medium |
| C-03 | Single time constant as a measure | 2 | Partially Supported | Major | High |
| C-04 | Shorter relaxation at higher temperature | 1 | Supported | none | High |
| C-05 | Range of cooling times | 1 | Partially Supported | Minor | High |
| C-06 | Distance dependence at 100 mK | 2 | Supported | none | Medium |
| C-07 | Uniform cooling at 400 mK | 2 | Supported | none | Medium |
| D-01 | Series resistances and summed conductances | 1 | Contradicted | Minor | High |
| D-02 | Condition for falling time constant | 2 | Contradicted | Minor | High |
| D-03 | Conductance rises with temperature | 1 | Supported | none | Medium |
| D-04 | Substrate-limited and Kapitza-limited regimes | 2 | Partially Supported | Major | High |
| D-05 | Isothermal chip at 400 mK | 2 | Partially Supported | Minor | Medium |
| D-06 | Why near-heater cooling is faster | 2 | Unsupported | Minor | High |
| D-07 | Independence of peak temperature at 400 mK | 1 | Partially Supported | Minor | Medium |
| D-08 | Isolation of the contributions | 2 | Unsupported | Major | High |
| D-09 | Published TiN recombination times | 2 | Partially Supported | Major | Medium |
| D-10 | No exponential signature | 2 | Partially Supported | Minor | Medium |
| D-11 | Rate-limiting step | 2 | Partially Supported | Major | Medium |
| E-01 | Fast initial rise | 1 | Partially Supported | Minor | High |
| E-02 | Delay grows linearly with distance | 2 | Supported | none | Medium |
| E-03 | Propagation velocity | 2 | Partially Supported | Major | High |
| E-04 | Consistent with quasi-ballistic transport | 2 | Supported | none | Medium |
| E-05 | Explanation of the low speed | 2 | Partially Supported | Minor | Medium |
| E-06 | RF control shows a shared offset | 2 | Partially Supported | Minor | Medium |
| E-07 | Residual delay from quasiparticle generation | 2 | Unsupported | Major | Medium |
| F-01 | Platform demonstrated | 2 | Supported | none | High |
| F-02 | Ability to probe non-equilibrium dynamics | 2 | Supported | none | Medium |
| F-03 | Limits of existing thermometry | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Noah et al. 2024 | abstract | confirmed |
| C-002 | Moshel et al. 2024 | full_text | confirmed |
| C-003 | Coumou et al. 2013 | full_text | confirmed |
| C-004 | Leduc et al. 2010 | full_text | confirmed |
| C-005 | Savin et al. 2006 | full_text | confirmed |
| C-006 | Swift et al. 2025 | full_text | confirmed |
| C-007 | Champain et al. 2024 | abstract | confirmed |
| C-008 | McSkimin 1953 | none | unverified |
| C-009 | Kittel 2004 | none | unverified |

## Appendix C: Limits of this review

- Read only as arXiv versions: [15], [19], [23], [37], [43], [44] and Leduc et al.; published versions not opened. For [15] and [19] only the abstract and named passages were read.
- Lifetimes from Fig. 5 of [43] were read by eye.
- [36], [45] (sound velocities) and the other background references were not opened.
- No raw data or code. Values were taken from the figures' vector drawing commands or read from rendered panels; the threshold, fit-window and BCS-fit analyses use plotted points only.
- The BCS fit assumes an interpolation form for the gap.
- No supplementary material exists for this version.
