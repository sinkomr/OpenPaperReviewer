# Review of "Phase-stable voltage bias for Josephson photonics devices"

| | |
|---|---|
| Paper | arXiv:2609.17165v2 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper puts a Josephson voltage standard (JVS) on the same chip as a dc-biased inelastic Cooper-pair tunneling amplifier (ICTA) and reports that the locked standard gives the amplifier a phase reference. The central result holds: phase-sensitive gain appears when the standard locks, follows the degenerate-amplifier form, vanishes off lock, and its angle moves with the dc bias; gain near degeneracy also rises by about 14 dB and noise falls modestly. No Critical finding was made. Three things need revision. At low drive, the squeezing angle turns 2.5–3 times faster with bias than the inductance formula, which the paper says matches closely, predicts. The vacuum-squeezing evidence is a 2.8 % variance change whose statistical error is at least 1.25 %, not 0.6 %. The "0.5 photons at degeneracy" noise appears to result from the choice of reference gain. The most important point is the second, because squeezing is a headline first.

**In plain language.** An amplifier powered by a dc voltage normally cannot keep a steady timing reference. The authors add a second small junction, driven by a microwave tone, that supplies one, and the measurements show this works. The claim that the device reduces the quantum noise of empty space is only weakly supported by the data shown, and some quoted numbers disagree with the figures.

## 2. What the paper establishes

- The standard locks the Josephson frequency over a step, seen in the amplifier response, and higher drive widens it (B-02, A-05).
- Without the drive there is no phase-dependent feature, as phase diffusion predicts (B-01, B-03).
- With it, the gain is π-periodic in input phase, spans about ±17 dB and follows the ideal degenerate-amplifier curves, with an off-lock control (C-01). No earlier demonstration in a dc-biased amplifier was found in a limited search (C-03).
- The reference reaches the amplifier through the dc connection: the angle follows the dc bias, which a leaked fixed-phase tone would not do (C-04, C-09), and the angle is tunable (C-05).
- Gain at degeneracy rises by about 14 dB at fixed critical current (B-04); noise near degeneracy falls by about 0.2–0.3 photons (B-06). About 3 dB of the gain difference is phase-sensitive averaging.
- The noise calibration passes a useful check: off resonance it reads about 0.6 photons, as 1 − 1/G requires at that gain.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The inductance formula does not give the measured squeezing-angle slope (C-06)

The paper states 500 MHz of bias frequency per full turn of pump phase, "closely matching the experimental data". By its Eq. S15 the pump phase turns once when the gain pattern moves by π in input phase. Read from Fig. 3(a), this takes about 200 MHz; from the ellipse angles of Fig. 5(b–e), about 150–165 MHz. The formula predicts an ellipse rotation of 14° between 12.00 and 11.96 GHz; the figure shows 48°. The text is closer to the data at higher drive (Fig. 4(c): about 420–460 MHz), or if a "turn" is counted as 2π of input phase (about 400 MHz in Fig. 3(a)), which Eq. S15 does not support.

![Pump phase against bias: figure data, paper formula, reviewer hypothesis](figures/phase_vs_bias.png)

*What to look at: the data points against the red dashed line. Redrawn by the reviewer from Figs. 3(a) and 5(b–e) of Esmaeili et al., arXiv:2609.17165v2; the phase sign is chosen so that both rise with bias, and the offset is set to zero at 12 GHz.*

(Hypothesis) Part or all of the excess may come from the junction's own current–phase relation inside the step, arcsin(Δf/W) [C-004 for Adler-type locking], with W ≈ 55–65 MHz. The nearly linear Fig. 3(a) data neither clearly show nor exclude the curvature this implies, and Fig. 4(d), at the widest step, still averages about 250 MHz per turn rather than returning to 500 MHz. A larger inductance is the other reading: the three coils of Table S2 sum to 25 nH, which would give 200 MHz, although in the circuit of Fig. S2(b) only 10 nH of it should count. The slope measured against step width would separate the two. Tunability survives; the stated mechanism is not established as quantitative. A related point (C-07, Minor): at −43 dBm the pump phase advances about two turns per 500 MHz gain period, not one.

#### I-2: The vacuum-squeezing evidence is about 2σ, not the stated precision (D-02, D-03)

The squeezed-quadrature variance falls by 2.8 %. With 25,600 points in each of two independent histograms, the standard error of the ratio is √2 · sqrt(2/25,599) = 1.25 % (calculation), so the result is 2.2σ, not the 4.7σ that (2.8 ± 0.6) % implies. The quoted 0.6 % matches the error of the standard-deviation ratio, so it may not have been doubled for the variance (hypothesis). The off and on data are separate acquisitions, and a drift of 2 % (0.1 dB) in chain gain or noise would be as large as the effect. No repeat or interleaving is reported. The data are consistent with squeezing, which the model and earlier two-mode results [C-003] make physically expected, and the 91 % rise of the other quadrature is unambiguous. Repeated interleaved on/off acquisitions would resolve it.

#### I-3: "0.5 photons at degeneracy" is not a measured noise limit (B-08)

The noise trace has a narrow dip at 6.000 GHz to about 0.65 photons (read). The paper's Eq. S20 says output noise does not depend on pump phase. The constructive-gain trace there is at least 2.6 dB above the average trace, and dividing the neighbouring 1.2 photons by 1.8 gives 0.66, the dip. The paper does not state which gain it used. Referred with the best-phase gain an ideal amplifier in the paper's model would tend to 1/4; with the phase-averaged gain, to 1/2. Neither is the noise of a quadrature. Quadrature-resolved noise referred with the same quadrature's gain would settle it.

## 4. Minor and cosmetic points

- **A-01** (JVS plasma frequency): The stated Ic and capacitance give 2.4 GHz, not 1.5 GHz.
- **A-02** (RF power window of the first step): The step is clear from about −57 to −43 dBm; near −65 dBm it is barely visible, and the data are from a standalone device.
- **A-03** (Stop-band rejection of the filter): The average is near 50 dB, but the measured trace also stays near 35–40 dB over roughly 10–11.5 GHz.
- **A-04** (Isolation at 12 GHz): The plotted trace reads about 46 dB at 12.0 GHz; the deep minimum of about 62 dB lies near 11.8 GHz.
- **B-05** (Bandwidth at 27 dB): The −3 dB width of the plotted average trace is about 10–18 MHz, not below 5 MHz.
- **B-07** (Noise falls to about one photon): The average near degeneracy is about 1.15–1.2 photons; values near 1 occur only on one side.
- **C-02** (Off-lock gain value): The plotted red trace sits near 4 dB, not 7 dB.
- **C-07** (500 MHz period and 2π drop): The gain period is 500 MHz, but the gain-minimum input phase moves by about 2π per period, which by Eq. S15 is 4π of pump phase.
- **C-08** (Leakage explains the modulation): The simulation shows that leakage of −95 dBm can modulate the gain with leak phase; it does not reproduce the fdc dependence of Fig. 4.
- **D-01** (Gains in phase space): The plotted ellipse reaches about 14 dB over the reflected ring; how 17 dB was obtained is not stated.
- **D-05** (Edge-of-step behaviour): The lower anisotropy at 11.96 GHz is seen; phase noise is not measured or separated from a lower squeezing parameter.
- **E-01** (Injection locking limits): The cited works read are theory and proposals; they motivate locking but do not report that its weakness prevented experiments.
- **E-03** (Stability across the chip): Transfer across the chip is shown; stability over time is not quantified.
- **E-04** (Platform for high-purity processes): Phase-coherent operation is shown; Kerr-freeness, purity and robustness are not measured.
- Cosmetic: "sqeezing", "Jospehson", "whcih", "refereed", "quadarature"; S4 B cites Fig. 3(b,d), which has no panel (d).
- Cosmetic: the PDF hyperlink on reference [6] leads to an unrelated article; the printed reference is correct.
- Values that differ within the supplement: dc series resistor (1 MΩ / 500 kΩ), input attenuation (≈100 / ≈90 dB), JVS line attenuation, HEMT model.

## 6. References

Sources read (arXiv versions) [C-001, C-002, C-003, C-007, C-008] support the paper's use of them. [C-004] and [C-006] support the case for injection locking but not the statement that weak locking has prevented experiments (E-01). [15] in the paper's list carries a publisher correction; no claim depends on it. [19], [21], [24], [25] and other background references were checked by record at most. The statements here about [6] and [15], and the identifier of [24], rest on registry records only [C-009 to C-012].

## 7. Methods

- **Phase model:** the junction's in-step phase is left out (I-1).
- **Calibration:** a sound multi-step procedure with no uncertainty budget; the reference gain for noise at degeneracy is not stated.
- **Squeezing statistics:** error below the sampling floor; no drift control.
- **Controls:** tone-off and off-lock controls are good; no control separates leakage from the dc path, though the bias dependence largely does.
- **Consistency:** several quoted values disagree with the figures or tables.
- **Availability:** no data or code statement.

## 8. What would settle the open questions

1. Interleaved, repeated on/off quadrature measurements with a drift control (D-02, D-03).
2. A model with inductive and junction phase overlaid on Figs. 3–5, plus a dc measurement of the integrated JVS step width against power (C-06, C-07).
3. Quadrature-resolved noise at degeneracy with raw spectra (B-08).
4. A statement of averaging method, noise-referral gain, bandwidth definition and PJVS reference plane.
5. Correction of the values in the Minor list.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: reference transferred via the order parameter | established |
| B-04: 14 dB enhancement in averaged gain | established |
| B-06: better noise performance | established |
| C-03: first phase-sensitive gain in a dc-biased amplifier | established |
| D-02: vacuum-noise squeezing | established in part |
| C-05: angle tunable by the bias-induced current | established |
| C-09: order parameter dominates at low power | established |

"Established" for C-03 means shown, with no earlier report found in a limited search.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | JVS plasma frequency | 1 | Contradicted | Minor | High |
| A-02 | RF power window of the first step | 1 | Partially Supported | Minor | Medium |
| A-03 | Stop-band rejection of the filter | 1 | Partially Supported | Minor | Medium |
| A-04 | Isolation at 12 GHz | 1 | Contradicted | Minor | High |
| A-05 | Power broadens the locking range | 1 | Supported | none | High |
| B-01 | Baseline with the JVS off | 1 | Supported | none | Medium |
| B-02 | JVS locks the Josephson frequency | 2 | Supported | none | High |
| B-03 | No degenerate feature without the JVS | 1 | Supported | none | Medium |
| B-04 | 14 dB more gain | 2 | Supported | none | Medium |
| B-05 | Bandwidth at 27 dB | 1 | Contradicted | Minor | High |
| B-06 | Better noise performance | 2 | Supported | none | Medium |
| B-07 | Noise falls to about one photon | 1 | Partially Supported | Minor | Medium |
| B-08 | 0.5 photons at degeneracy | 2 | Unsupported | Major | Medium |
| C-01 | Ideal degenerate-amplifier response | 2 | Supported | none | High |
| C-02 | Off-lock gain value | 1 | Contradicted | Minor | High |
| C-03 | First phase-sensitive gain | 3 | Supported | none | Medium |
| C-04 | Transfer via the order parameter | 2 | Supported | none | Medium |
| C-05 | Angle tunable through dc current | 2 | Supported | none | Medium |
| C-06 | 500 MHz per turn matches data | 2 | Contradicted | Major | Medium |
| C-07 | 500 MHz period and 2π drop | 2 | Partially Supported | Minor | Medium |
| C-08 | Leakage explains the modulation | 2 | Partially Supported | Minor | Medium |
| C-09 | Order parameter dominates at low power | 2 | Supported | none | Medium |
| D-01 | Gains in phase space | 1 | Partially Supported | Minor | Medium |
| D-02 | Vacuum-noise squeezing | 3 | Partially Supported | Major | Medium |
| D-03 | Stated uncertainty of the variance reduction | 3 | Unsupported | Major | High |
| D-04 | Ceiling on observable squeezing | 1 | Supported | none | Medium |
| D-05 | Edge-of-step behaviour | 2 | Unsupported | Minor | Medium |
| E-01 | Injection locking limits | 1 | Partially Supported | Minor | Medium |
| E-02 | No phase-coherent use so far | 1 | Supported | none | Medium |
| E-03 | Stability across the chip | 2 | Partially Supported | Minor | Medium |
| E-04 | Platform for high-purity processes | 2 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Nehra et al., DC-powered broadband quantum-limited microwave amplifier, Phys. Rev. Applied 25, 064009 (2026) | full_text | confirmed |
| C-002 | U. Martel et al., Influence of bias-voltage noise on the inelastic Cooper-pair tunneling amplifier (ICTA), Appl. Phys. Lett. 126 (2025) | full_text | confirmed |
| C-003 | A. Peugeot et al., Generating two continuous entangled microwave beams using a dc-biased Josephson junction, Phys. Rev. X 11, 031008 (2021) | full_text | confirmed |
| C-004 | L. Danner et al., Injection locking and synchronization in Josephson photonics devices, Phys. Rev. B 104, 054517 (2021) | full_text | confirmed |
| C-006 | T. Aissaoui et al., Cat-qubit-stabilization scheme using a voltage-biased Josephson junction, Phys. Rev. Applied 25, 044046 (2026) | full_text | confirmed |
| C-007 | J.-L. Smirr et al., Tunable Josephson voltage source for quantum circuits, Phys. Rev. Applied 24, 054003 (2025) | full_text | confirmed |
| C-008 | M. Paradina et al., Engineering multi-photon dissipation with a dc-voltage-biased Josephson junction, arXiv:2608.31154 (2026) | full_text | confirmed |
| C-009 | R. Albert et al., Microwave Photon-Number Amplification, Phys. Rev. X 14, 011011 (2024), and its correction notice | metadata | unverified |
| C-010 | W.-L. Ma et al., Quantum control of bosonic modes with superconducting circuits, Science Bulletin 66, 1789 (2021) | metadata | unverified |
| C-011 | Dong et al., the unrelated article behind the hyperlink of [6], Science Bulletin (2021) | metadata | unverified |
| C-012 | F. Höhe et al., Quantum synchronization in presence of shot noise, New J. Phys. 27 (2025) | metadata | unverified |

## Appendix C: Limits of this review

- All outside sources were read as arXiv versions, by searching and reading the relevant passages, not every page; published versions were not opened.
- [21], [24], [25] and background references were not opened.
- Checklist items P-18 to P-20 rest on reviewer judgement, not a verified benchmark.
- Values "read" from figures use embedded colour-map images or high-resolution renders; no raw data were available.
- The benchmark documents behind the standard checklist cards are part of the method, are not cited for any statement here, and were not re-checked in this run.
- The novelty search was two web searches and the cited literature; it cannot exclude an earlier result.
