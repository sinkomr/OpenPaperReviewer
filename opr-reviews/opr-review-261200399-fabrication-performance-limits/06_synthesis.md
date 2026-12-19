# Review of "Fabrication and performance limits of dc nanoSQUID-on-tip sensors"

| | |
|---|---|
| Paper | arXiv:2612.00399, v1 (30 Nov 2026) |
| Notices on the paper | none found (arXiv landing page checked 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes a cryogenic-evaporation process for indium nanoSQUID-on-tip (nSOT) sensors, characterizes the films and 47 sensors, reports white flux noise down to ~25 nΦ0 Hz−1/2 and 1 Hz flux noise of 0.5–0.6 µΦ0 Hz−1/2, and uses time-resolved bias steps to argue that the negative differential conductance of the sensor comes from self-heating, which also limits bandwidth. The fabrication description, the white-noise characterization of a large sensor population, and the time-domain experiment are solid and well documented. The weaker points are the headline comparisons and attributions: the 1 Hz value is the best working point of two sensors at an unstated temperature, "several times better than planar SQUIDs" holds against three of four plotted comparators but not the closest one, and an earlier nSOT paper the authors cite elsewhere had already reported ~0.5 µΦ0 Hz−1/2 at 1 Hz; the self-heating mechanism is shown convincingly for one sensor at one flux, but its link to the few-kHz bandwidth is inferred, not tested. The most important reason: the bandwidth was measured only at negative-slope working points, so the cause and the size of the "reduction" are not established.

**In plain language.** The authors make tiny magnetic sensors on the tip of a glass needle and show how to build them and how sensitive they are. The sensors are among the most sensitive of their kind, and their slow-drift noise is low, though an earlier study of similar sensors found about the same low level. The authors also show that the sensors heat themselves while operating, which explains an odd feature of their electrical behaviour, and they suggest this heating is why the sensors respond slowly; that last link is plausible but was not directly tested.

## 2. What the paper establishes

- **Fabrication process (A-01 in part, A-05, A-06).** A detailed, reproducible procedure (contacts, Pt shunt, ashing, cryogenic In evaporation, warm-up) that yields continuous, polycrystalline In films with ~50 nm domains and ~0.8 nm roughness, and working sensors in numbers (47 measured). The roughness-based finding that the film grows at an effective ~100–120 K, far above the 5 K cryostat, is a useful, candidly reported result (A-07 in its qualitative form).
- **Sensor calibration and white noise (B-01 to B-06).** The effective area from the interference period matches the SEM size (recomputed: 103 mT gives 160 nm); white-noise floors of 1–8 nT Hz−1/2 (30–200 nΦ0 Hz−1/2) for five sensors; across 47 sensors flux noise is roughly diameter-independent, so larger tips reach a few nT Hz−1/2; the best sensor reaches ~25 nΦ0 Hz−1/2, which the paper correctly calls a marginal improvement on the earlier 42 nΦ0 Hz−1/2 [C-002]. Showing the whole population, and labelling the best value as best, is good practice.
- **Self-heating experiment (D-01, D-03, D-06, D-07, D-09).** The time-domain measurement with a current-state control step shows a ≳10 µs relaxation only in the voltage state; the fast response at several bath temperatures serves as an internal thermometer. The frequency-response measurement with simultaneous noise shows the roll-off is in the sensor and that the referred flux noise is independent of working point; the practical advice to calibrate the transfer function at the measurement frequency is well founded.
- **Significance (E-01, E-02).** nSOTs are established scanning magnetometers [C-001, C-002], and the observed slow, dissipation-linked response is reason enough to pursue lower-dissipation readout.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

**The 1 Hz flux-noise headline (C-02, C-03).** The abstract's 500–600 nΦ0 Hz−1/2 are the best working points of two sensors; the text gives 600–1000 nΦ0 Hz−1/2 for the 340 nm sensor across working points (p. 3; Fig. 3(b)). No temperature is given for Fig. 3, and no uncertainty. Against the plotted literature (Fig. 3(c)) the improvement is 3–7× for three comparators but only 1.5–1.8× for Anton 2013. One comparator, Bylander 2011, is a flux qubit whose value is an equivalent amplitude extrapolated from MHz [C-006], not a planar dc SQUID as the caption says. Sendelbach's value is at millikelvin [C-003], Zakosarenko's at 4.2 K [C-005, abstract], and Anton 2013 shows the 1 Hz level depends strongly on temperature [C-004, abstract]. Ref 4, cited elsewhere in the paper, reported "very low 1/f noise of the order of 0.5 µΦ0/Hz1/2 at 1 Hz" in Pb nSOTs [C-001], the same level, and is absent from Fig. 3(c). Resolve by giving the temperature, all working points with uncertainties, more sensors, and a like-for-like comparison including ref 4.

**Self-heating as the cause of negative differential conductance (D-04).** For one 160 nm sensor at 0.25 Φ0 in exchange gas, the evidence (Fig. 4(c–e)) is strong and well controlled. The abstract's "reveal" and its generalization to "the regime" go beyond one sensor and one flux; the "intrinsic" I–V is not measured (the 7.5 µs sample is partly heated), and no thermal model checks the 10 µs time and 250 mK rise. The established hot-spot physics of weak-link SQUIDs [C-007] supports the interpretation but is not cited. Resolve with more sensors and fluxes and a thermal model.

**Self-heating as the cause of the reduced bandwidth (D-08).** The few-kHz roll-off (Fig. 4(f)) is measured only at three negative-slope working points and only in vacuum. Read from the figure, gain × cut-off is roughly constant across them, which fits electrothermal feedback near the stability boundary, but the paper does not measure the bandwidth at a positive-slope working point or in exchange gas, so neither the cause nor the size of the reduction ("dramatically", relative to what) is established. Resolve by measuring the same transfer function at positive-slope working points and in exchange gas.

**"Optimized" fabrication (A-01).** The procedure is described in detail and works, but no parameter is compared, no yield is given, and the In thickness is missing; the paper's own 114 K finding shows cooling of the tip during deposition is still far from the 5 K target. Resolve with yields and comparisons for the key steps.

## 4. Minor and cosmetic points

- A-02: ashing "increases the cumulative fabrication yield", with no data.
- A-03: Au shunt "effectively shorts the junctions", with no data; ref 6 used Au shunts with In SOTs [C-002].
- A-04: a Pb transition at 7.2 K bounds the apex temperature below 7.2 K; it does not establish 5–6 K.
- A-07: the 114 K estimate has no uncertainty and is measured 1 mm from the apex; substrate curvature and incidence angle are not calibrated.
- B-07: "below 5 nT Hz−1/2 … not previously reported" holds for nSOTs only (prior nSOT 5.1 nT Hz−1/2 [C-001]); Fig. 2(f) itself shows a planar nanoSQUID near 1 nT Hz−1/2.
- C-01: current-state control excludes readout noise but not critical-current noise; referred spectra differ ~1.7× between working points.
- C-04: the "universal" 1–4 µΦ0 range is inconsistent with the plotted Anton point (~0.9); ref 30 is a flux qubit; unit written as "Hz1/2" (should be Hz−1/2).
- C-05, C-06: the inconsistency with a "simple picture" and the geometric explanation are asserted without a model calculation or a geometry series.
- D-02: RCSJ inapplicability argued, not simulated with nSOT parameters.
- D-05: the 250 mK rise equals the span of the calibration range (1.59–1.85 K) and is measured in exchange gas; "typical operating conditions" undefined.
- D-10: calibration dependence on self-heating inherits D-08's gap.
- D-11: the summary says self-heating "induces hysteresis"; the body says it "may be responsible".
- Q-2: Fig. 2(f) values at 1.5 kHz, below the 2 kHz knee stated in the abstract.
- Q-12: Fig. 4(f) caption gives Ic ≈ 81 µA; the flux for panels f–h is not stated.
- Ref 5 lists a single author for a multi-author paper (Cosmetic).
- No uncertainties anywhere; no data-availability statement.

## 5. Concerns raised at intake

Not applicable: standard review, no concerns given.

## 6. References

Six references were read in depth (`04_references/`). Ref 4 (Vasyukov 2013) supports its uses, and contains a prior nSOT 1 Hz value (~0.5 µΦ0 Hz−1/2) and field noise (5.1 nT Hz−1/2) that bear on C-03 and B-07 [C-001]. Ref 6 (Anahory 2020) supports the 42 nΦ0 Hz−1/2 prior art and the cryogenic-deposition rationale [C-002]. Ref 29 (Sendelbach 2008) supports the 3 µΦ0 Hz−1/2 comparator [C-003]. Ref 30 (Bylander 2011) supports in part: it is a flux qubit and the value is extrapolated [C-006]. Refs 31 (Anton 2013) and 32 (Zakosarenko 2024) were reached only as abstracts, which give no absolute 1 Hz values to check the plotted points [C-004, C-005]. All 25 reference records with identifiers match; none carries a notice. Hazra et al. 2010 (uncited) was read as context for self-heating [C-007].

## 7. Methods

- Fabrication: sound and detailed; thickness and yield missing (Topic 1).
- Noise calibration: effective area from the period is sound; Fig. 2(f) values at 1.5 kHz use a dc calibration whose validity at that frequency is not shown for every working point; no uncertainties (Topic 2).
- 1/f noise: current-state control sound; temperature, working-point choice and the comparison set are gaps (Topic 3).
- Time-domain self-heating test: well designed with a control; one sensor, no thermal model (Topic 4).
- Bandwidth: signal and noise measured together (sound); only negative-slope points and vacuum (Topic 5).
- Statistics: 47-sensor population is a strength; 1 Hz and self-heating rest on two and one sensors; no uncertainties (Topic 6).
- Availability: no data statement (Topic 7).

## 8. What would settle the open questions

1. The frequency-dependent transfer function at positive-slope working points and in exchange gas, for the sensor of Fig. 4 (D-08, D-10).
2. 1 Hz flux noise at a stated temperature, for all working points and more sensors, with uncertainties, compared in a table with each comparator's device type, temperature and method, including ref 4 (C-02, C-03, C-04).
3. The transient/steady-state comparison on several sensors and fluxes, with a thermal model and a wider bath-temperature range (D-04, D-05).
4. Fabrication yield and the effect of the key process changes, plus the In film thickness (A-01, A-02, A-03).
5. A working point with zero flux responsivity but finite current responsivity, to separate flux from critical-current noise (C-01).

There are no Critical findings, so no minimal set is needed for them.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: optimized fabrication procedure for In nSOTs | established in part |
| A-05: polycrystalline film with nanoscale grains | established |
| B-03: white-noise floor 1–8 nT Hz−1/2 above 2 kHz | established |
| B-05: flux sensitivity as good as 25 nΦ0 Hz−1/2, a few nT for 150 nm | established |
| C-02: 1 Hz flux noise of 500–600 nΦ0 Hz−1/2 | established in part |
| C-03: several times better than planar SQUIDs | established in part |
| D-04: negative differential conductance from self-heating | established in part |
| D-08: self-heating dramatically reduces bandwidth | established in part |
| E-02: results motivate lower on-tip dissipation | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Optimized fabrication procedure | 1 | Partially Supported | Major | High |
| A-02 | Ashing increases yield | 1 | Unsupported | Minor | High |
| A-03 | Au shunt shorts junctions | 1 | Unsupported | Minor | Medium |
| A-04 | Apex 5–6 K from Pb transition | 1 | Partially Supported | Minor | High |
| A-05 | Polycrystalline film, nanoscale grains | 1 | Supported | none | Medium |
| A-06 | Rq = 810 pm | 1 | Supported | none | High |
| A-07 | Effective tip temperature 114 K | 2 | Partially Supported | Minor | Medium |
| B-01 | Period 103 mT gives 160 nm | 1 | Supported | none | High |
| B-02 | Modulation up to ~100 mT | 1 | Supported | none | High |
| B-03 | White floor 1–8 nT, 30–200 nΦ0 | 2 | Supported | none | Medium |
| B-04 | Flux noise diameter-independent (47 sensors) | 2 | Supported | none | Medium |
| B-05 | As good as 25 nΦ0; few nT at 150 nm | 2 | Supported | none | Medium |
| B-06 | Marginal improvement over 42 nΦ0 | 1 | Supported | none | High |
| B-07 | Below 5 nT not previously reported | 2 | Partially Supported | Minor | High |
| C-01 | Noise is input flux noise | 1 | Partially Supported | Minor | Medium |
| C-02 | 1 Hz noise 500–600 nΦ0 | 2 | Partially Supported | Major | Medium |
| C-03 | Several times better than planar | 2 | Partially Supported | Major | Medium |
| C-04 | "Universal" 1–4 µΦ0 bound | 1 | Partially Supported | Minor | Medium |
| C-05 | Inconsistent with uniform-spin picture | 2 | Unsupported | Minor | Medium |
| C-06 | Surface noise; geometry explains improvement | 2 | Unsupported | Minor | Medium |
| D-01 | I–V curves at three fluxes | 1 | Supported | none | High |
| D-02 | NDR not an RCSJ feature | 2 | Partially Supported | Minor | Medium |
| D-03 | Transient overshoot, ≳10 µs relaxation | 1 | Supported | none | High |
| D-04 | NDC results from self-heating | 2 | Partially Supported | Major | Medium |
| D-05 | Tip heats by up to 250 mK | 2 | Partially Supported | Minor | Medium |
| D-06 | Self-heating should add hysteresis | 1 | Supported | none | Medium |
| D-07 | 3 dB roll-off at a few kHz | 1 | Supported | none | High |
| D-08 | Self-heating reduces bandwidth | 2 | Partially Supported | Major | Medium |
| D-09 | Flux noise independent of working point | 1 | Supported | none | Medium |
| D-10 | Calibration depends on self-heating | 2 | Partially Supported | Minor | Medium |
| D-11 | Self-heating induces hysteresis | 2 | Unsupported | Minor | High |
| E-01 | nSOTs are excellent scanning magnetometers | 1 | Supported | none | High |
| E-02 | Motivates lower on-tip dissipation | 1 | Supported | none | Medium |

Totals: 15 Supported, 13 Partially Supported, 5 Unsupported, 0 Contradicted, 0 Cannot Evaluate (33 claims).

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vasyukov et al., Nat. Nanotechnol. 8, 639 (2013) | full text (arXiv) | confirmed |
| C-002 | Anahory et al., Nanoscale 12, 3174 (2020) | full text (arXiv) | confirmed |
| C-003 | Sendelbach et al., PRL 100, 227006 (2008) | full text (arXiv) | confirmed |
| C-004 | Anton et al., PRL 110, 147002 (2013) | abstract | confirmed |
| C-005 | Zakosarenko et al., SUST 37, 075024 (2024) | abstract | confirmed |
| C-006 | Bylander et al., Nat. Phys. 7, 565 (2011) | full text (arXiv) | confirmed |
| C-007 | Hazra et al., PRB 82, 184530 (2010) | full text (arXiv) | confirmed |
| C-008 | Skocpol, Beasley, Tinkham, J. Appl. Phys. 45, 4054 (1974) | metadata | unverified |
| C-009 | Clarke and Braginski, The SQUID Handbook Vol. 1 (2004) | none | unverified |
| C-010 | Faoro and Ioffe, PRL 100, 227005 (2008) | metadata | unverified |

Statements resting on unverified sources: C-008 is cited only as background for the hot-spot model (D-04), alongside C-007 which was read; C-009 is the benchmark for ad hoc checklist items P-43 and P-44, which stay unverified judgement; C-010 is the paper's ref 34, not opened, so C-05's verdict rests on the absence of a model calculation in the paper, not on the content of ref 34.

## Appendix C: Limits of this review

- No supplementary material exists; none was missing.
- Refs 31 and 32 were reached only as abstracts; the plotted literature values in Fig. 3(c) for them could not be checked.
- The paper's refs 34–40 were not opened (records of 34–37 and 39 match); ref 40 (Gubankov 1972) and ref 38 (thesis) have no identifier and were not checked.
- Values read from figures (Fig. 2(f), 3(b,c), 4(d,f)) are estimates from rendered images at 100–250 dpi.
- No raw data were available.
- The review ran in a single agent without sub-agents (no sub-agent tool was available in this session), so Phase 7 was not done in a fresh context.
