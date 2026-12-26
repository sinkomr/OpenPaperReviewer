# Review of "Autonomous cooling of Kerr-cat qubits to minutes-long bit-flip times"

| | |
|---|---|
| Paper | arXiv:2611.04868, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a Kerr-cat qubit whose bit-flip time reaches about 450 s at strongly detuned operating points where an intra-well transition can exchange energy with the readout resonator or its Purcell filter. The lifetime itself, the roughly exponential growth of lifetime along the chosen operating points, the hybridisation and faster relaxation of the first excited level, and the low readout-induced flip probability are well supported. The main weakness is attribution: no measurement or model compares the lifetime with and without the cooling at the same detuning and photon number, and the lifetime map shows no peak on the readout-resonance line (on the filter side there is a broad plateau that falls off at higher drive). How much of the minutes-long protection is due to cooling, and how much to the large detuning, is therefore not established (I-1).

**In plain language.** The device keeps one kind of error away for minutes, which is far longer than earlier devices of this type. The paper explains this by a built-in "cooling" effect, and it does show that the cooling exists. It does not show how long the device would last without it.

## 2. What the paper establishes

- Resonant hybridisation with the readout resonator and filter, and relaxation of the first excited level near the linewidth limit 2/κb (A-01, B-01, B-03, B-06).
- An idle bit-flip time of 448 ± 57 s at one operating point, from flip counting that reproduces independently (62 flips in 15 h give 435 ± 55 s) (C-03), more than 10⁵ times the best earlier Kerr-cat value found (C-04).
- Lifetime growing about 1.8-fold per photon over seven decades along the minimum-photon resonance points (C-05, C-06, C-07); a refit of digitized points gives 1.82.
- Readout-induced flip probability near 5×10⁻⁷, obtained from an interval sweep with the excess scatter carried into the error (D-07, D-08).
- A continuous Z drive leaves a 0.6 s lifetime unchanged (D-06), and no excess phase-flip rate is seen at the one point with TX above a second (D-01).
- No dedicated cooling drive or element is used (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The long lifetimes are not shown to be caused by the cooling (C-01, C-02)

**Observation.** No bit-flip time is measured with cooling suppressed at matched Δ and n̄, and no lifetime simulation is given. In Fig. 3a, colours digitized against the colour bar (about ±0.2 decade) rise or level off through the ω01 = δb markers with no local maximum; at δb/2π = 75 MHz, log10(TX/ms) is 2.5, 3.2, 4.2 and 4.7 at εsq = 0.27, 0.35, 0.45 and 0.80, with the resonance near 0.30. On the filter side (δb/2π = 31–39 MHz), TX is highest in a broad band around and just above the ω01 = δp line and then falls by orders of magnitude at higher drive (log10(TX/ms) ≈ 4.8, 2.5 and 1.0 at εsq = 0.45, 0.62 and 0.80 at 31 MHz). The 30-fold difference between the points at n̄ = 27.3 and 22.4 (Fig. 3b) is the order expected from photon number alone (about 19).

![Bit-flip time map with resonance markers](figures/fig3a_crop.png)

*Compare the colour along a vertical line through a teal marker: it keeps darkening above the marker. Above the purple markers at the left, it fades at high drive. From Fig. 3a of Hazanov et al., arXiv:2611.04868v1; cropped, otherwise unchanged.*

**Alternative (hypothesis).** Each Fig. 4a point sits near Δ = 3L/10, n̄ ≈ L/5K, so Δ/K ≈ 1.5 n̄. A deep detuned double well with thermal activation would also give an exponential. A crude reviewer estimate (barrier 0.75 Kα⁴, level spacing 2Kα², heating ratio 0.15 per rung) gives about 2.0-fold per photon against the measured 1.82. It neglects tunnelling from intermediate levels and anharmonicity, is not a prediction of the absolute lifetime, and would be falsified by a model that reproduces the data only with the exchange on. It also does not account for the fall of TX at high drive on the filter side.

**What the data still allow.** Cooling acts on the first excited level (Fig. 2d), engineered dissipation is known to help Kerr cats, and higher levels may stay cooled above the ω01 resonance. The paper notes that the long-lived region extends well beyond the readout resonance and assigns part of it to the filter resonance (p.5). The fall of TX above the filter line, where n̄ rises, shows that detuning and photon number do not control the whole map, and is what loss of cooling would look like; harmful resonances at high drive would also produce it. Cooling may well be essential; the paper has not measured its share.

**What would resolve it.** Constant-n̄ cuts in detuning through the resonances, or a validated master-equation TX model with g21 on and off.

## 4. Minor and cosmetic points

- B-04: the T1 dip shows faster relaxation; a lower excited population at resonance was not measured, and the readout thermal occupation is unmeasured.
- B-05: cooling of higher levels rests on spectroscopy and simulation.
- C-08: short exponential-like or staircase increases with photon number were reported before; the new element is the sustained range.
- D-02: "linear dependence" of the phase-flip rate is not tested by the data (rate/n̄ spans 0.19–0.42 µs⁻¹; χ² = 34/8 for a proportional law).
- D-03: TZ = 324 ± 20 ns at n̄ = 16.3 exceeds T1/2n̄ = 252 ns for the averaged T1; per-point T1 is needed.
- E-03: "promising platform" is not testable as written; TZ of order 100 ns is shorter than the 204 ns X(π/2) gate and the 4 µs readout.
- δb + 2Δ from Fig. S12 and S6 (223–224 MHz) differs from L = 216 MHz at the same nominal bias.
- The same point gives 519 ± 38 ms and 0.64 ± 0.03 s in two runs, so run-to-run spread exceeds fit errors.
- Data and code are on request only.

## 6. References

All 44 records match; [14] carries an Author Correction. [9] supports the 3.6 ms and 55.7 µs values (read as arXiv v2). [34] supports the breakdown statement. [7], [33] and [17] support their uses; [7] and [33] also show that earlier lifetimes rose exponentially or quasi-exponentially over short ranges. Published versions were not opened.

## 7. Methods

Sound: the two-mode calibration with a simulation cross-check, the click-record analysis, the two-gate cross-check of TZ, and the interleaved idle/driven comparison. Gaps: no cooling control, per-point parameters and repetition counts for the scaling not tabulated, one averaged T1 for the phase-flip limit, data not deposited.

## 8. What would settle the open questions

1. (Resolves I-1) TX against detuning at fixed n̄ across ω01 = δb and ω01 = δp.
2. (Resolves I-1) Lifetime master-equation model with and without the exchange, with measured T1, K, κb and a thermal occupation.
3. Excited population p1 at the resonance, and readout thermal occupation.
4. Per-bias table of L, K, T1, g21, hold ranges and shots; phase-flip rates normalised by that T1.
5. Deposit raw traces and click records.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: excitations transferred out and dissipated | established |
| A-04: no added drive or element | established |
| C-01: cooling brings minutes-long protection | established in part |
| C-03: 448 s bit-flip time | established |
| C-04: five orders beyond earlier Kerr cats | established |
| C-05: exponential scaling with photon number | established |
| D-01: phase flips consistent with loss at seconds-long TX | established |
| D-06: Z gates without degrading bit-flip protection | established |
| D-07: readout flip probability below 1e-6 | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | transfer and dissipation | 2 | Supported | | High |
| A-02 | identity on logical qubit | 1 | Supported | | High |
| A-03 | code space unaffected | 2 | Supported | | Medium |
| A-04 | no added elements | 1 | Supported | | High |
| B-01 | avoided crossings | 1 | Supported | | High |
| B-02 | n̄ from spectroscopy | 2 | Supported | | Medium |
| B-03 | T1 reaches 2/κb | 2 | Supported | | Medium |
| B-04 | relaxation shows cooling | 2 | Partially Supported | Minor | High |
| B-05 | higher levels cooled | 2 | Partially Supported | Minor | High |
| B-06 | filter anticrossings | 2 | Supported | | Medium |
| C-01 | cooling brings protection | 3 | Partially Supported | Major | Medium |
| C-02 | enhanced along resonances | 2 | Partially Supported | Major | Medium |
| C-03 | 448 s | 3 | Supported | | High |
| C-04 | five orders beyond | 3 | Supported | | Medium |
| C-05 | exponential scaling | 3 | Supported | | Medium |
| C-06 | 1.82 per photon | 2 | Supported | | High |
| C-07 | seven decades | 2 | Supported | | High |
| C-08 | not observed before | 2 | Partially Supported | Minor | Medium |
| C-09 | three-point lifetimes | 2 | Supported | | High |
| C-10 | ms near zero detuning | 1 | Supported | | Medium |
| C-11 | resonances degrade (cited) | 1 | Supported | | High |
| D-01 | TZ loss-consistent (abstract) | 2 | Supported | | Medium |
| D-02 | linear rate | 2 | Partially Supported | Minor | High |
| D-03 | TZ ≈ T1/2n̄ | 2 | Partially Supported | Minor | Medium |
| D-04 | noise bias | 2 | Supported | | High |
| D-05 | 8 ns Z(π) | 1 | Supported | | High |
| D-06 | Z drive harmless | 2 | Supported | | Medium |
| D-07 | flip probability | 2 | Supported | | High |
| D-08 | assignment infidelity | 2 | Supported | | Medium |
| E-01 | cooling conditions | 1 | Supported | | Medium |
| E-02 | dissipative-only regime | 2 | Supported | | Medium |
| E-03 | promising for QEC | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Adinolfi et al., arXiv:2511.01027 | full_text | confirmed |
| C-002 | Frattini et al., doi:10.1103/PhysRevX.14.031040 | full_text | confirmed |
| C-003 | Benhayoune-Khadraoui et al., doi:10.1103/z8jm-q289 | full_text | confirmed |
| C-004 | Berdou et al., doi:10.1103/PRXQuantum.4.020350 | full_text | confirmed |
| C-005 | Qing et al., doi:10.1073/pnas.2520479123 | full_text | confirmed |
| C-006 | Marquet et al., doi:10.1103/PhysRevX.14.021019 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the cited works were not opened; preprints were read, mostly in the relevant passages. [7] was read as an earlier v1 with a different title.
- Fig. 3a and Fig. 4a values were digitized from the PDF; raw data were not available.
- The search for longer prior Kerr-cat lifetimes was not exhaustive.
- The thermal-activation estimate under I-1 is a rough reviewer calculation and not a simulation.
- References not on the reading list were checked for record and notices only.
- Whether any person checked this review: none.
