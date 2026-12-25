# Review of "Field-free dual superconducting diode via photon-assisted interference"

| | |
|---|---|
| Paper | arXiv:2610.05536v1 |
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

The paper drives an Al/AlOx/Al tunnel junction with microwaves at 1.405 and 2.81 GHz and reports that the relative phase sets the direction of both a supercurrent diode and a quasiparticle diode, with near-unity efficiency, ac rectification and an "absolute diode". The core demonstration holds: both kinds of rectification appear in one junction and reverse with phase. Several framing claims are wider than the data. The stated drive amplitude for the quasiparticle traces cannot be right as defined, the model curve uses different parameters from the experiment, the rectification is reproduced by classical averaging over an asymmetric waveform without needing interference, and the reverse direction of the "absolute diode" conducts through a low-resistance branch for part of each cycle.

**In plain language.** A tiny superconducting junction can be made to pass current more easily one way than the other by shining two related microwave tones on it. That is convincingly shown. Claims that this needs quantum interference, beats other diodes, or blocks reverse current completely are weaker than presented.

## 2. What the paper establishes

- A characterised junction with symmetric undriven behaviour (A-01, A-02) and symmetric single-tone response, a useful control (B-08).
- Drive-induced, phase-reversible quasiparticle rectification with efficiency near 1 over roughly 17–130 µV (C-01, C-02, C-03, C-07).
- Drive-induced, phase-reversible supercurrent rectification with near-unity efficiency under an onset-of-voltage criterion, and a one-sided resistive branch (D-01, D-03, D-04, D-06).
- Low-frequency rectification under voltage and current bias, and gap-voltage clipping (E-01, E-03, E-04, F-06).
- Both behaviours in one device, selected by drive amplitude (F-02, F-04, F-05); no earlier experiment doing both was found in a limited search (F-01).
- The waveform-asymmetry optimisation is correct (B-01, B-05).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Labelled drive amplitude (B-03)

The quasiparticle traces are labelled V1 = 2V2 = 2.10 Δ/e. That waveform peaks near 595 µV, above 2Δ/e = 378 µV; by the paper's own Eq. (43) it would conduct at zero bias (about 560 nA), and the traces show none (Figs. 2b,c). The authors could reply that Vac denotes a different quantity; no definition in the paper gives both the label and zero current. The measured rectification does not depend on the label, but the stated operating condition and the model comparison do. Resolution: junction-level V1, V2 and θ per trace.

#### I-2: Model agreement rests on different parameters (B-07)

The curve shown against the data is called a "Numerical fit" and SI Fig. 12 lists V1 = 291, V2 = 58 (printed as mV), T = 200 mK, against 397, 198 µV and 80 mK in the experiment. With 291 and 58 µV the reviewer's calculation gives onset and breakdown near the data; with the stated values it does not. Only one trace is compared. The Gaussian broadening is stated, but not that amplitudes were adjusted.

#### I-3: Quantum interference is not needed for the rectification (B-09)

Single-tone photon steps are resolved (Suppl. Fig. 10d), so photon-assisted tunnelling is observed. For the biharmonic diode, however, a classical time average of the static I–V reproduces the multi-photon sum (after the sign correction, B-06) to within a few nA typically and about 30 nA at most, in the reviewer's calculation of the quasiparticle channel. The gap edge is sharp enough that this is not automatic (C-006), but no measured feature that requires interference is shown. The phase does break the symmetry, through the waveform shape.

#### I-4: Independence of the two channels (F-03)

One phase and amplitude set both; polarities are locked opposite; the channels are used at different amplitudes. "Selectable by amplitude" is what is shown.

#### I-5: "Absolute diode" (E-05)

Forward voltage is zero up to 0.45 µA. In reverse, the current rises to −0.45 µA at about −7 µV before switching, and the gap-voltage state holds only on the return quarter (Fig. 4c). This is hysteretic clipping under current bias, not static blocking.

#### I-6: Benchmarks against other diodes (F-07, C-05)

No semiconductor diode was measured; the "Schottky" curve is fitted to the junction's own forward data. Supercurrent efficiency of 100% under biharmonic drive was already reported in the paper's reference [3] (C-001), so it is matched, not exceeded. The quasiparticle value does exceed the about 40% of [4] (C-002). A comparison table with definitions would settle it.

#### I-7: Low-power building block (F-09)

No power budget, speed, loading or cascading is measured. A laboratory proof of concept at 10–101 Hz signals is what is shown.

## 4. Minor and cosmetic points

- Calibration at 2f on Device 1 and phase calibration are not reported; P*mw is 0.23 √W, not 0.23 W (B-02).
- The phase-slip origin of the resistive branch rests on an RSJ simulation without capacitance (βC ≈ 200), with parameters that differ between captions and no quantitative comparison; Ext. Data Fig. 6, cited with it, is single-tone data (D-07).
- No qubit or RSFQ integration is measured or modelled; only dilution-refrigerator operation is shown (F-10).
- R□ in Methods (10 kΩ µm²) against RN A = 2560 Ω µm² (A-03).
- Retrapping estimate 144 nA called consistent with 50 nA (A-04); plasma frequency should be about 8.8 GHz, not 23 GHz (A-05).
- Sign slip between Eqs. (3), (4) and (1) (B-06); breakdown voltage given as 100 µV, plotted near 150 µV, derived as 190 µV (B-04).
- Exponential fit over a limited range (C-04); efficiency comparison is with a formula (C-06).
- η_S(θ) is peaked, not sinusoidal (D-02); opposite polarities need no distinct physics (D-05).
- Frequency and sample reproducibility rest on two points each, and Fig. 8d appears sign-inverted (E-02).
- No qubit dephasing evidence (F-11).
- Cosmetic: P*mw should be in √W units; duplicated reference entry and missing number 26; Kautz's co-author omitted.

## 6. References

[3] (C-001), [4] (C-002) and [1] (C-004) support their use. [22] (C-003) supports the supercurrent part only; it does not treat quasiparticles. [30] (C-007) was read as an abstract. C-005 and C-006 (not in the paper) give the condition for the classical limit; the C-006 statement was corrected in verification. Other references were checked for their records only.

## 7. Methods

Transport and Fraunhofer suppression are sound, and single-tone data are a good null. Gaps: two-tone amplitude and phase calibration reporting, model parameters, switching criterion, a capacitive junction model, repeats and uncertainties, and data and code deposit.

## 8. What would settle the open questions

1. Junction-level V1, V2, θ from calibration at both frequencies on Device 1 (resolves I-1, and with model curves I-2). There are no Critical findings.
2. Model and classical time average plotted together against several traces, or a measurement where they differ (I-3).
3. A demonstration that one channel can be changed with the other fixed (I-4).
4. Reverse current and voltage over the full half-cycle into a defined load (I-5).
5. A benchmark table and a measured semiconductor characteristic (I-6).
6. Power delivered to the chip and dissipation per signal (I-7).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-09: Quantum interference mechanism | established in part |
| D-03: η_S ≈ 1 | established |
| E-05: Absolute diode | established in part |
| F-02: Dual diode demonstrated | established |
| F-03: Independent channel control | established in part |
| F-04: Amplitude-driven transition | established |
| F-05: Phase reverses polarity | established |
| F-06: AC rectification both biases | established |
| F-07: Exceeds other diodes | established in part |
| F-09: Low-power building block | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetric undriven Isw | 1 | Supported | none | High |
| A-02 | Gap and subgap resistance | 1 | Supported | none | High |
| A-03 | R□ 10 kΩ µm² | 1 | Contradicted | Minor | High |
| A-04 | Ir estimate consistent | 1 | Partially Supported | Minor | High |
| A-05 | Plasma frequency 23 GHz | 1 | Contradicted | Minor | High |
| B-01 | V1 = 2V2 optimal | 1 | Supported | none | High |
| B-02 | Amplitude calibration | 2 | Partially Supported | Minor | High |
| B-03 | Vac = V1 = 2V2 labels | 2 | Contradicted | Major | High |
| B-04 | VBD ≈ 100 µV | 2 | Contradicted | Minor | High |
| B-05 | pn ≠ p−n | 1 | Supported | none | High |
| B-06 | Biharmonic Tien-Gordon form | 1 | Partially Supported | Minor | High |
| B-07 | Model agreement | 2 | Partially Supported | Major | High |
| B-08 | Single tone reciprocal | 1 | Supported | none | High |
| B-09 | Quantum interference mechanism | 2 | Partially Supported | Major | Medium |
| C-01 | Drive makes QP diode | 2 | Supported | none | High |
| C-02 | Phase reverses QP diode | 1 | Supported | none | High |
| C-03 | Ideal efficiency window | 2 | Supported | none | High |
| C-04 | Schottky-like forward | 1 | Partially Supported | Minor | High |
| C-05 | Better than semiconductors | 2 | Unsupported | Major | High |
| C-06 | η reaches 1 at lower V | 2 | Partially Supported | Minor | High |
| C-07 | Zero field similar | 1 | Supported | none | High |
| D-01 | Supercurrent asymmetry | 2 | Supported | none | High |
| D-02 | Sinusoidal in θ | 1 | Contradicted | Minor | High |
| D-03 | η_S ≈ 1 | 2 | Supported | none | Medium |
| D-04 | Opposite polarities | 1 | Supported | none | High |
| D-05 | Complementary physics | 2 | Unsupported | Minor | High |
| D-06 | Dissipative branch | 2 | Supported | none | High |
| D-07 | Phase-slip origin | 2 | Partially Supported | Minor | Medium |
| E-01 | Current half-wave | 1 | Supported | none | High |
| E-02 | Frequency and sample reproducibility | 1 | Partially Supported | Minor | High |
| E-03 | Voltage half-wave | 1 | Supported | none | High |
| E-04 | Square-wave clipping | 1 | Supported | none | High |
| E-05 | Absolute diode | 3 | Partially Supported | Major | High |
| F-01 | Novelty | 2 | Supported | none | Medium |
| F-02 | Dual diode demonstrated | 2 | Supported | none | High |
| F-03 | Independent channel control | 2 | Partially Supported | Major | High |
| F-04 | Amplitude-driven transition | 2 | Supported | none | Medium |
| F-05 | Phase reverses polarity | 1 | Supported | none | High |
| F-06 | AC rectification both biases | 1 | Supported | none | High |
| F-07 | Exceeds other diodes | 3 | Partially Supported | Major | High |
| F-08 | Semiconductor diodes degrade | 1 | Supported | none | High |
| F-09 | Low-power building block | 2 | Partially Supported | Major | High |
| F-10 | Qubit and RSFQ compatibility | 2 | Unsupported | Minor | High |
| F-11 | Removes flux dephasing | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Borgongino et al. 2025 | full_text | confirmed |
| C-002 | Strambini et al. 2022 | full_text | confirmed |
| C-003 | Scheer et al. 2025 | full_text | confirmed |
| C-004 | Nadeem and Wang 2026 | full_text | confirmed |
| C-005 | Natelson et al. 2018, arXiv:1804.09757 | full_text | corrected |
| C-006 | Kopnin et al. 2007, arXiv:0712.3204 | full_text | corrected |
| C-007 | Deppe et al. 2004 | abstract | confirmed |
| C-008 | Tucker and Feldman 1985 (dropped) | none | removed |

## Appendix C: Limits of this review

- Raw data and code were not available. Plot readings carry a few per cent to about 10 µV uncertainty.
- The reviewer's calculations assume identical BCS electrodes and an ideal voltage drive (quasi-static or Tien-Gordon), cover the quasiparticle channel only, and ignore circuit impedance at microwave frequencies.
- Journal versions of [3] and [22] were not read; most background references were checked by record only.
- The novelty search was not exhaustive.
- Benchmarks for several ad hoc checklist items are the reviewer's unverified judgement.
