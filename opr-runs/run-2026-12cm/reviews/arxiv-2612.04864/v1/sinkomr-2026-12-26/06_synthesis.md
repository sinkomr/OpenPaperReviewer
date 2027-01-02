# Review of "Pressure-induced intrinsic electrical memory in the magnetic semimetal EuCd2P2"

| | |
|---|---|
| Paper | arXiv:2612.04864v1 |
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

The paper reports that EuCd2P2 under 4.5-6 GPa develops large open current-voltage loops, with about +-3 V at zero current, AC and DC resistances that differ, and delays of up to about 0.3 s. The loops, their frequency and field dependence and the absence of a room-temperature structural change are shown. The stronger reading, an intrinsic memory held by the crystal with a relaxation time tuned by pressure, is established only in part. The main reason is that the measurements show a delayed response in what the paper describes as one sample, without the tests that would place the delay in the crystal (contact resistances, dummy load, contact permutation, a hold-and-decay measurement), and the relaxation-time analysis has internal problems.

**In plain language.** A crystal squeezed to high pressure responds late to a changing electric current, so that some voltage is still there at the moment the current passes through zero. That lag is clearly measured. It has not been shown that the crystal itself "remembers", because wiring and contacts can also cause lags and were not fully tested.

## 2. What the paper establishes

- Open, smooth, repeatable I-V loops with volt-scale zero-crossing values under microampere sweeps (C-01, C-02), non-monotonic in frequency (C-03) and continuous rather than switching (C-04).
- Strong suppression of the loops by fields below about 1 T and a pressure-dependent magnetoresistance (F-01, F-02), which makes ionic motion unlikely (F-03) and argues against domain switching (F-06).
- AC and DC readings that differ widely at 6 GPa (B-02).
- Ambient loops are closed at low frequency (C-06), with a weak few-ms phase component (E-08).
- A fixed capacitance across the sample voltage is bounded well below what would be needed (D-02). Self-heating and thermoelectric voltage are unlikely causes, by quantitative estimates (D-05, D-06, D-07).
- No symmetry change in room-temperature XRD (A-02); DFT puts the FM and A-type AFM orders very close (A-04, A-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The delay has not been placed in the crystal (D-03, F-04)

Four-terminal sensing does not exclude a capacitance on a current lead acting through contact resistance, and no contact resistance is given (D-03). The frequency dependence does not help exclude a lag: a resistor-capacitor lag gives a loop area that peaks and falls, as observed (D-04, listed in Section 4). The capacitance bound from the high-temperature phase remains a real constraint (D-02), and the tens-of-degrees phase where the sample resistance is only a few kOhm is hard to get from a small fixed capacitance unless contact resistance far exceeds the sample resistance. With one sample described, no dummy load and no permuted contacts, "intrinsic" and "well-defined state" are supported only as "reproducible in this sample and set-up" (F-04). Resolution: contact resistances, a dummy-load run, permuted contacts and a second crystal.

#### I-2: "Memory" is a lag under continuous sweep (C-05)

The zero-current voltage is read while the current is being ramped. The paper reports that the response relaxes within about 0.3 s and that slow sweeps retrace. No measurement stops the current at zero and follows the voltage. A decay transient would show what is retained and for how long.

#### I-3: The two transport branches are not shown to be reproducible states (B-05, B-06)

AC (10 uA, 1 Hz) and DC (0.5 uA) curves differ (B-02), but no run alternates between matched conditions and no repeated DC curve is shown. The quasi-static DC value at 39 K and 6 GPa in Fig S5 is 252 kOhm, near the AC curve, while the DC curve of Figs 2c and 4c reads about 170 kOhm. In the paper's favour, the DC valley appears at every field (Fig 4c,f); the Table S1 caption also says the high-resistance state returns at DC bias down to 10 nA, without data, which would make bias level part of what selects a branch. Resolution: interleaved, amplitude-matched AC and DC in one loading, with the run behind each figure identified.

#### I-4: The relaxation time and its pressure dependence (E-02, E-03, E-04, E-07)

- Fig 5d takes tau of about 0.3 s at 22-24 K, where Fig 5c shows almost no loop area. Where loops are largest the loop analysis gives about 0.01 s, while the AC phase gives about 0.07 s.
- A single 0.01 s lag would give about 0.1 V (a few tenths at most) at the zero crossing of the Fig S7 loop at 30 K, against about 2.5 V measured.
- Eq 1 is not the loop area of a Debye relaxation, and the phase formula is used at one unstated frequency with no frequency test.
- The "two orders of magnitude" compares a bound on another crystal in another set-up with these values; no intermediate pressure gives a tau, and 4.5 and 5.7 GPa give the same value.

What survives: delays of order 0.1 s appear under compression in this sample and are not seen at ambient pressure in the other. Resolution: Z(f) spectra and current-step transients, one sample across pressures.

## 4. Minor and cosmetic points

- A-03: "smoothly evolving structure" rests on 300 K diffraction.
- A-06: only FM and A-AFM are nearly degenerate, and they already are at 0.8 GPa.
- A-07: the plotted JS2 values are 60-100 times too small for the enthalpies of Fig 6b; check the normalization or axis label.
- B-01: the ambient crystal is strongly current-dependent (Fig S9b), so "ordinary conductor" is not apt, and the ambient control does not use the high-pressure protocol.
- B-03: show the in-phase AC data; say which AC quantity Fig 2c plots.
- B-04: "every ramp rate" covers 0.044-0.4 uA/s only.
- B-07: the negative DC reading (about 2.5 mV) is within recorded offsets of 1-17 mV.
- D-01: Fig S4a and S4b plot the same loops over different current ranges; Table S1 lists averaging times longer than loop durations.
- D-04: the statement that a fixed delay can only make loops grow with frequency is wrong for a resistor-capacitor lag (area proportional to w tau/(1 + (w tau)^2)); the capacitance-size bound does not depend on it.
- E-06: at 4.5 GPa the 0.3 s maximum of Fig S2d lies at 14-20 K, where Fig S2c shows no loop area; in the 22-27 K window the text names, the map shows mostly tens of ms. The headline factor uses 5.7 GPa.
- D-08: the phase beyond -90 degrees is not shown to be a sample property.
- E-01, E-05: the two tau analyses agree only near the peak, which is in the weak-loop region.
- F-05: percolation is not analysed. F-07: the outlook depends on a mechanism not yet identified.
- Cosmetic: both marker lines in Fig 5d are labelled "Tpeak,tau". The Fig S6a inset resembles the 0.5 T DC curve, not zero field. Note 3 says the 5 uA data are in Fig S9a, whose caption says 0.5 uA.

## 6. References

The twelve sources read support the uses made of them, three only in part ([30] is ambient pressure; [26] infers FM-AFM closeness from magnetization; [15] attributes its effect to self-heating). Eleven were read as abstracts, several with selected passages; only [31] was read through. The other references were checked for their records only; [21] has a year difference against its arXiv record, and [12], [13], [19] were not checked.

## 7. Methods

Sound: repeatability within a run, frequency and field maps, DC R(I), capacitance bound from the high-temperature phase, power and thermovoltage estimates, two-medium XRD. Gaps: contact resistances, dummy load, contact permutation, DC offset handling, replication, uncertainties, the relaxation models, DFT convergence and U tests, data available only on request.

## 8. What would settle the open questions

1. Dummy resistor-capacitor network and two-terminal contact resistances at the same T, f and current. (Smallest set for I-1, with item 2.)
2. Contact permutation and a second crystal and loading.
3. Voltage transient after holding the current at zero and after current steps.
4. Impedance spectra Z(f) at fixed T and pressure, with shown fits.
5. Interleaved amplitude-matched AC and DC.
6. Low-temperature XRD; DFT convergence and U sweep.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: no structural transition in XRD | established |
| A-05: closely competing FM and AFM configurations | established |
| B-05: distinct transport branches selected by AC or DC | established in part |
| C-01: open loops with about +-3 V at zero current | established |
| C-05: the crystal holds a memory of the last current | established in part |
| E-02: tau reaches about 0.3 s | established in part |
| E-07: slowing by at least two orders of magnitude | established in part |
| F-02: a modest field suppresses the effect | established |
| F-04: a well-defined intrinsic state | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | ambient properties of EuCd2P2 | 1 | Supported | none | Medium |
| A-02 | no structural transition in XRD | 1 | Supported | none | High |
| A-03 | structure stays smooth where transport is anomalous | 2 | Partially Supported | Minor | High |
| A-04 | FM and A-AFM enthalpy crossing | 2 | Supported | none | Medium |
| A-05 | closely competing FM and AFM configurations | 2 | Supported | none | Medium |
| A-06 | near-degeneracy created by pressure | 2 | Partially Supported | Minor | High |
| A-07 | plotted exchange constants | 2 | Contradicted | Minor | Medium |
| B-01 | ambient AC and DC follow similar curves | 1 | Partially Supported | Minor | High |
| B-02 | AC and DC curves separate at 4.5-6 GPa | 2 | Supported | none | Medium |
| B-03 | AC resistance exceeds DC despite larger current | 2 | Partially Supported | Minor | Medium |
| B-04 | quasi-static sweeps retrace at every rate | 1 | Partially Supported | Minor | High |
| B-05 | two distinct transport branches selected by excitation | 3 | Partially Supported | Major | Medium |
| B-06 | branches recur over repeated cycles | 2 | Unsupported | Major | Medium |
| B-07 | negative four-terminal DC voltage read as current redistribution | 2 | Unsupported | Minor | Medium |
| C-01 | open loops with about +-3 V at zero current | 3 | Supported | none | High |
| C-02 | sweeps of both signs settle onto one loop; ten cycles overlap | 1 | Supported | none | High |
| C-03 | loops depend on frequency and collapse at high frequency | 2 | Supported | none | High |
| C-04 | loop amplitude maximum near the anomaly and gradual current scale | 2 | Supported | none | Medium |
| C-05 | the crystal holds a voltage as memory of the last current | 3 | Partially Supported | Major | Medium |
| C-06 | ambient loops come from stray capacitance | 1 | Supported | none | Medium |
| D-01 | loop not set by amplifier gain | 1 | Partially Supported | Minor | Medium |
| D-02 | circuit capacitance bounded and too small | 2 | Supported | none | Medium |
| D-03 | slow response resides within the crystal | 3 | Partially Supported | Major | Medium |
| D-04 | a fixed delay can only make loops grow with frequency | 1 | Contradicted | Minor | High |
| D-05 | self-heating too small to make the loops | 2 | Supported | none | Medium |
| D-06 | loop area grows slower than current squared | 2 | Supported | none | High |
| D-07 | thermoelectric origin excluded by size | 2 | Supported | none | High |
| D-08 | phase beyond -90 degrees reflects the sample | 2 | Unsupported | Minor | Medium |
| E-01 | two tau analyses agree near the maximum | 2 | Partially Supported | Minor | High |
| E-02 | tau reaches about 0.3 s at 5.7 GPa | 3 | Partially Supported | Major | Medium |
| E-03 | loop-area fit as a Debye-like relaxation model | 2 | Unsupported | Major | High |
| E-04 | phase-derived tau | 2 | Partially Supported | Major | Medium |
| E-05 | tau maximum lies below the resistance maximum | 2 | Partially Supported | Minor | Medium |
| E-06 | 4.5 GPa: tau of 0.3 s from the 22-27 K loop window | 2 | Unsupported | Minor | Medium |
| E-07 | dynamics slowed by at least two orders of magnitude | 3 | Partially Supported | Major | Medium |
| E-08 | weak few-ms component at ambient pressure | 1 | Supported | none | Medium |
| F-01 | field reshapes the resistance anomaly | 2 | Supported | none | High |
| F-02 | a modest field suppresses the effect | 2 | Supported | none | High |
| F-03 | field and temperature dependence indicate electronic, not ionic, origin | 2 | Supported | none | Medium |
| F-04 | a well-defined intrinsic state of the crystal | 3 | Partially Supported | Major | Medium |
| F-05 | percolative transport consistent | 2 | Unsupported | Minor | Medium |
| F-06 | not simple ferromagnetic domain switching | 1 | Supported | none | Medium |
| F-07 | relaxation-tunable single-material memory | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Grafenhorst et al. 2026, thermopower of EuCd2P2 (arXiv:2602.09755) | full_text | confirmed |
| C-002 | Kopp et al. 2026, polaron percolation (arXiv:2503.24059) | abstract | confirmed |
| C-003 | Wang et al. 2021, CMR in EuCd2P2 (arXiv:2102.00204) | abstract | confirmed |
| C-004 | Chen et al. 2024, magnetism of EuCd2P2 (arXiv:2406.05823) | abstract | confirmed |
| C-005 | Sunko et al. 2023 (arXiv:2208.05499) | abstract | confirmed |
| C-006 | Usachov et al. 2024 (arXiv:2402.18911) | abstract | confirmed |
| C-007 | Gati et al. 2021, EuCd2As2 under pressure (arXiv:2108.01871) | abstract | confirmed |
| C-009 | Song et al. 2006 (arXiv:cond-mat/0607795) | abstract | confirmed |
| C-010 | Sun et al. 2020, non-zero-crossing loops | abstract | confirmed |
| C-011 | Valov et al. 2013, nanobatteries (arXiv:1303.2589) | abstract | confirmed |
| C-012 | Yang et al. 2006, La1.2Sr1.8Mn2O7 | abstract | confirmed |
| C-013 | Schmalian and Wolynes 2000 | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; all values are read from figures, with reading errors of a few percent.
- Instrument manuals for the PPMS options could not be reached (host blocked), so DC drive mode and ETO impedance limits were not checked.
- Abstract-level reading for most sources; no finding of Major severity rests on them.
- The lag and loop-area estimates assume linear single-time response; a nonlinear element changes the numbers but not the absence of a retention test.
- Supplementary material was part of the preprint and was read.
