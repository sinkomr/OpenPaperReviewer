# Review of "Active isolation of transmon readout with a tunable inductive bridge"

| | |
|---|---|
| Paper | arXiv:2610.27137v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper places a flux-pulsed cryogenic switch (a tunable inductive bridge, TIB) in the output line of one transmon's readout, reports that pulsing it open only for readout changes nothing measurable about the qubit, and that it suppresses injected noise by more than 30 dB, matching its on/off ratio. The main result holds: for the same added dephasing, pulsed operation needs about 35 to 41 dB more injected noise power than operation with the switch held transmitting (D-04). The agreement with the on/off ratio does not hold as stated: near the resonator that ratio reads about 25 dB (D-05). The conversion from dephasing rate to photon number omits a factor of 2π and is used far outside its range, so the absolute photon numbers, up to "∼200", and the sensitivity floor are wrong or unestablished (C-04). Readout is shown not to worsen, not to be unchanged (B-03), and replacing circulators is a prospect that no measurement here tests (E-01, E-02).

**In plain language.** A small electronic shutter was put between a quantum bit and the amplifiers that read it, so that noise from the amplifiers is blocked except during a reading. The shutter does block deliberately added noise very strongly. Some of the numbers used to describe that noise are computed incorrectly. Whether the shutter can replace the bulky magnetic parts used today has not been tested.

## 2. What the paper establishes

- The packaged switch works in the readout chain of a fixed-frequency transmon, with flux biases that let one pulse toggle it (A-01, A-02, A-04).
- Its on/off ratio in the assembled chain was measured from 3 to 8 GHz, about 20 to 42 dB over 5 to 8 GHz and about 25 to 30 dB near the resonator (A-05, A-06, A-09).
- Pulsing adds no resolved excited-state population, shown by two methods against the static mode (B-05, B-06, B-08), and no resolved change in T1, T2E or resonator photons at the stated sensitivity (B-07, B-10, B-11). The paper itself notes that circulators already hide any improvement (B-09).
- The drive through the feedline needs its own pi-pulse calibration in each mode (B-04).
- Noise entering between switch and circulators while the switch is isolating has its effect reduced by more than 30 dB (D-01, D-04). Gating the noise into the free-evolution window, with one source for both modes, is a well-designed comparison, and its source linearity is shown (C-01, C-02, C-03).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The photon-number conversion, and the 32 dB figure built on it (C-04, D-03; C-06 is Minor)

**Factor of 2π.** Eq. (1) gives n = Γφ (κ² + χ²)/(κχ²). With 0.11 and 0.240 the prefactor is 11.0. Fig. 3b puts n = 1 at Tφ ≈ 11 µs, and App. E turns a rate of 1.6e-3 per µs into 1.7e-2 photons. So the frequencies in MHz were used as rates. Fig. 4 shows they are ordinary frequencies, so the rates are 2π times larger. In the linear region every photon number is 2π too high: the floor is about 2.8e-3 photons (58 mK), not 1.7e-2 (84 mK).

**Range of validity.** The linear relation holds for n ≪ 1 [C-002]. At larger n the rate grows more slowly, as the square root in the limit [C-003], [C-007]. From the full expression, the linear form overstates the rate by a factor 1.35 at n = 1 and 2.9 at n = 10. Yet the static Γφ keeps rising about in proportion to power up to 13 per µs. Either those short-time fits are biased (delays of at least 10 µs against decays near 0.08 µs) or something besides thermal photons dephases the qubit; the paper does not distinguish.

**Effect on 32 dB.** The average reproduces (my reading: 32.6 dB over 11 pairs). Converted with angular rates and the full expression, the same pairs average about 40 dB (my calculation, assuming the static points are thermal), but the static points in that window are outside the linear regime, several pulsed points sit at the floor, and the pulsed data rise with a different slope. Other choices give 34 to 41 dB. The 2π cancels in ratios within the linear form, and the "more than 30 dB" result, which needs no conversion, survives. The claim that photon number rises linearly in static operation (C-06) is rated Minor on its own, since the headline comparison uses only low static powers.

**What would resolve it.** Plot Γφ against power, take the suppression from equal rates in the linear region, convert with angular rates and the full expression, and calibrate photon number from the Stark shift.

#### I-2: Suppression and on/off ratio do not agree quantitatively (D-05)

The abstract says the suppression is consistent with the independently measured on/off ratio, and the conclusion says it matches. Fig. 1c reads about 25 dB (±1 dB) at 7.14 to 7.17 GHz. The dephasing data give 32 dB (text), about 40 dB (Fig. 3a caption) and 35 to 41 dB (equal rates in Fig. 3b, ±2 dB). The difference of 7 to 16 dB (2 to 7 dB if the text's 25 to 30 dB is set against 32 dB) is not discussed. What stands is that the suppression is at least as large as the ratio and of the same order. One possibility, a hypothesis only, is that the network-analyser measurement drove the switch into compression: the source was 0 dBm and the level at the switch is not stated, while the cited 1 dB point is about -98 dBm [C-001]. A drift of the flux bias is another, and so is a change in the noise's coupling to the resonator when the isolating switch makes the feedline end reflect. Measuring the ratio against drive level in the same cooldown would tell; a ratio that rises toward 35 to 40 dB at low drive would support the first.

#### I-3: Readout is shown not to worsen, not to be unchanged (B-03)

The quoted fidelities, 99.07% static and 99.82% pulsed, are errors of 0.93% and 0.18%, a factor of about 5, with no uncertainty. Fig. 5 also shows Rabi contrast of about 0.96 static and 0.82 pulsed, not discussed. The narrower statement that stands is that pulsing shows no larger readout error than static operation. Repeated interleaved runs would settle it.

#### I-4: Replacing isolators is a prospect, not a demonstrated result (E-01, E-02)

The switch isolates while the qubit idles. It transmits during readout. All data keep three circulators in the line, the injected noise is introduced past them, and there is no insertion loss, no readout-efficiency comparison with the switch absent, and no measurement of the switch's heat load or field sensitivity. The abstract's "potential replacement" stands as a candidate for idle-time protection; the conclusion's removal of footprint, thermal load and magnetic shielding is not shown. A test with circulators removed and a working amplifier chain would settle most of this.

## 4. Minor and cosmetic points

- "Within 5 ns" is not resolved by Fig. 1d, where turn-on takes about 35 to 40 ns (A-07); the 1.2 dB deficit's cause is asserted (A-08).
- Unchanged readout settings are asserted without data (B-01).
- "∼200 photons" is not established (C-05); the floor should be restated with angular rates (C-09).
- Ramsey and echo differ by up to about 2 (C-07); pulsed points are consistently above the floor only from about -4 dBm, not -10 dBm (C-10).
- "Both datasets vary linearly" does not hold for the pulsed data (D-02); the cancellation of the delay-time bias is not shown, and the bias is called both over- and underestimation (D-06).
- The higher-frequency benefit is a forecast; the cited work has no switch (E-03).
- Fig. 3a has no points between about -10 and +8 MHz, unexplained. The text places the Ramsey crosses in Fig. 3a; they are in Fig. 3b. Fig. 5 labels a fraction as per cent. Reference 1 reads "G. Quantum" and reference 34 "D. S. I".

## 5. Concerns raised at intake

None: standard review (the run was automated).

## 6. References

Ref. 22 supports the contrast and compression figures (its contrast is larger than quoted) and the integration with amplifiers. Ref. 27 supports the noise-injection method but states the linear photon formula only for n ≪ 1, and its residual figures are resonator photons rather than qubit population. Ref. 25 supports an effective temperature near 35 mK. Ref. 31 supports the thermal-occupation part of the outlook only. Ref. 32 describes the two-Rabi-amplitude population method the paper adapts. Clerk and Utami (2007), not cited by the paper, gives the dephasing rate at any occupation. Most other references were checked by record only or not at all.

## 7. Methods

Sound: static mode as an internal reference; two independent population measurements; gated noise from one source for both modes; on/off ratio measured in the assembled chain. Gaps: photon conversion; no device-level photon calibration; drive level, insertion loss and switching time of the switch; delay sampling at short coherence times; no uncertainty on fidelity; data on request only.

## 8. What would settle the open questions

1. Reanalyse Fig. 3 with angular rates and the full expression, and quote the suppression from equal rates with an uncertainty (smallest set for I-1; no new data needed).
2. Measure the on/off ratio against drive level at the operating flux points (I-2).
3. Interleaved repeats of readout fidelity and Rabi contrast in both modes (I-3).
4. Operate with circulators removed and an amplifier running; measure insertion loss and heat load (I-4).
5. Show raw decay traces at high noise power and a Stark-shift photon calibration.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: switch integrated into the readout chain | established |
| B-03: readout error unchanged by pulsing | established in part |
| B-08: no added qubit temperature | established |
| B-10: coherences unchanged | established |
| D-04: suppression above 30 dB | established |
| D-05: consistent with the on/off ratio | established in part |
| E-01: potential isolator replacement | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | TIB placed in the readout chain | 1 | Supported | none | High |
| A-02 | Operating principle | 1 | Supported | none | High |
| A-03 | Published performance of the TIB | 1 | Supported | none | High |
| A-04 | Single-pulse toggling | 1 | Supported | none | High |
| A-05 | On/off ratio over 5 to 8 GHz | 1 | Supported | none | Medium |
| A-06 | On/off ratio near the resonator | 1 | Supported | none | High |
| A-07 | Switching speed | 2 | Partially Supported | Minor | Medium |
| A-08 | Cause of the 1.2 dB deficit | 1 | Unsupported | Minor | Medium |
| A-09 | Contrast across several GHz | 1 | Supported | none | Medium |
| B-01 | Readout settings unchanged | 2 | Unsupported | Minor | Medium |
| B-02 | Readout fidelity values | 2 | Supported | none | Medium |
| B-03 | Readout error said to be unchanged | 2 | Partially Supported | Major | Medium |
| B-04 | Separate pi-pulse calibration | 1 | Supported | none | High |
| B-05 | Excited population, single shot | 1 | Supported | none | Medium |
| B-06 | Excited population, e-f Rabi | 2 | Supported | none | Medium |
| B-07 | Coherence times | 1 | Supported | none | Medium |
| B-08 | No added qubit heating | 2 | Supported | none | Medium |
| B-09 | No improvement expected | 1 | Supported | none | Medium |
| B-10 | Coherence unaffected by pulsing | 2 | Supported | none | Medium |
| B-11 | No added resonator photons | 2 | Supported | none | Medium |
| B-12 | Residual population agrees with others | 1 | Supported | none | Medium |
| C-01 | Noise source linearity | 1 | Supported | none | High |
| C-02 | Noise as a thermal proxy | 1 | Supported | none | Medium |
| C-03 | Detuning sweep shape | 1 | Supported | none | Medium |
| C-04 | Photon number from dephasing rate | 2 | Contradicted | Major | High |
| C-05 | Highest photon number reached | 2 | Unsupported | Minor | High |
| C-06 | Linear rise in static operation | 2 | Partially Supported | Minor | Medium |
| C-07 | Echo and Ramsey equivalent | 1 | Partially Supported | Minor | High |
| C-08 | Minimum resolvable dephasing rate | 1 | Supported | none | Medium |
| C-09 | Photon and temperature floor | 1 | Contradicted | Minor | High |
| C-10 | Leak-through onset | 1 | Partially Supported | Minor | High |
| D-01 | Matched traces 40 dB apart | 2 | Supported | none | Medium |
| D-02 | Both datasets linear | 1 | Contradicted | Minor | High |
| D-03 | 32 dB from averaged ratios | 2 | Partially Supported | Major | High |
| D-04 | Suppression above 30 dB | 2 | Supported | none | Medium |
| D-05 | Agreement with the on/off ratio | 2 | Partially Supported | Major | Medium |
| D-06 | Fit bias cancels | 1 | Unsupported | Minor | Medium |
| E-01 | Potential isolator replacement | 2 | Partially Supported | Major | Medium |
| E-02 | Removes size, heat and shielding | 2 | Unsupported | Major | Medium |
| E-03 | Benefit at higher frequency | 2 | Unsupported | Minor | Medium |
| E-04 | Cascading and routing | 1 | Supported | none | Medium |
| E-05 | Prior integration with amplifiers | 1 | Supported | none | High |
| E-06 | Why isolators are needed | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Rosenthal et al. 2021 | full_text | corrected |
| C-002 | Wang et al. 2019 | full_text | confirmed |
| C-003 | Clerk and Utami 2007 | full_text | confirmed |
| C-004 | Chapman et al. 2016 | full_text | confirmed |
| C-005 | Jin et al. 2015 | full_text | confirmed |
| C-006 | Anferov et al. 2024 | full_text | confirmed |
| C-007 | Yan et al. 2016 | full_text | corrected |
| C-008 | Geerlings et al. 2013 | full_text | confirmed |

## Appendix C: Limits of this review

- All outside sources in Appendix B were read as arXiv versions; published versions were not opened.
- The sources the review relies on were opened; most of the paper's other references were checked by record only or not at all, and no search for prior or concurrent work beyond the cited papers was made.
- Values read from figures carry the stated reading uncertainties; raw data are not available.
- The review's recomputations use the printed κ and χ. The full thermal expression assumes Gaussian noise that is flat across the resonator line.
- The paper has no supplementary material beyond its appendices.
