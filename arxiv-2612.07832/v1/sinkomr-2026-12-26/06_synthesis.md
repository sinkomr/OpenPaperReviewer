# Review of "Three-Wave-Mixing Kinetic-Inductance Traveling-Wave Parametric Amplifier with Integrated Diplexers and Bias Tees"

| | |
|---|---|
| Paper | arXiv:2612.07832v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a three-wave-mixing NbTiN kinetic-inductance traveling-wave amplifier with diplexers and bias tees on the same chip, with component measurements at 4 K and amplifier measurements at 10 mK. The integration, the mean true gain (13.4 dB over 1.63 GHz), the mean SNR improvement (6.1 dB) and the attribution of the main limitation to saturable dielectric loss are supported by the data. The one headline value that needs narrowing is the added noise: 1.3 ± 0.1 photons is established for a single-frequency measurement at 5.489 GHz, but the swept SNR improvement in the same paper, averaged over 200 MHz around that frequency, is about 1 dB lower, which corresponds to about 2 photons if the two measurements are comparable (an estimate made in this review). The remaining findings are minor.

**In plain language.** The authors built a very low-noise microwave amplifier with its plumbing (the parts that add the power it runs on) on the chip itself. It works, and most of what they say about it holds. Much of the signal is absorbed inside the chip's insulating layer, which limits it. The quoted noise figure was taken at one frequency and may be better than what a user would see across the working range.

## 2. What the paper establishes

- **The integrated device works** (B-05, D-01, E-01, E-04): gain with pump and dc supplied through on-chip networks, referred to a matched through line, with raw and smoothed traces shown.
- **Component characterization** (A-01, A-02, A-04, B-01–B-04, C-01, C-03, C-07): probe-tip-calibrated 4 K measurements give material and cell parameters that recompute from the printed values. A Bloch calculation in this review from Table I reproduces the stopband and phase-matching frequencies (C-03, C-06).
- **Loss is saturable and dominates** (F-01, F-05, F-03): 15.3 of 16.8 dB recovers with signal power.
- **Gain expansion is explained** (G-01, G-03, G-04): TLS parameters taken from zero-bias sweeps predict the gain rise up to −110 dBm. This is a strong test.
- **Novelty** (H-03): no earlier three-wave-mixing kinetic-inductance TWPA with on-chip diplexers was found. An earlier device cited as [21] already had on-chip bias tees with a directional coupler.
- A distributed-loss noise estimate made in this review gives 1.30 photons for 16.8 dB loss at 14.8 dB true gain (about 0.5 for a lossless line), so the single-frequency noise value is physically sensible.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The added noise is shown at one frequency and operating point only (E-03)

Eq. (13) uses system noise of 2.2 photons (TWPA) and 13.0 (through), a ratio of 7.7 dB; Fig. 5(e) shows 7.5 dB at 5.489 GHz. The swept trace of Fig. 5(d), smoothed over 200 MHz, reads 6.47 dB at 5.489 GHz (unsmoothed points there scatter from about 4.7 to 7.5 dB, so the single-frequency value is at the top of the scatter). Using the through-line noise of 13.0 photons and the swept true gain of 14.2 dB, 6.47 dB corresponds to about 2.0 photons; the band means (6.1 dB, 13.4 dB) give about 2.1. These conversions assume the through-line noise is flat across the band. Ripple, drift near the instability point, or the sweep's different estimator (variance with the tone on and an unstated number of repeats, Eqs. 10–12, against tone off in Eq. J4) could explain the difference; the paper does not discuss it, and the ±0.1 does not include it. Added noise against frequency from the same calibration, with a repeat at 5.489 GHz, would resolve it.

## 4. Minor and cosmetic points

- C-05: the model reproduces the short-line dispersion by fitting χf, and the amplifier only after χf is reset from 0.66 to 0.50 and L scaled by 1.055. "Predict" is stronger than that.
- D-02: on–off minus true gain is not 16.81 dB across the band; Fig. 5(c) gives about 14 dB at 4.56 GHz and 20 dB at 6.18 GHz. 16.81 dB is about the value at ωq.
- D-07: the narrow line is one reason for the low pump power; I*² scaling against the 2.1 mA measured in [32] gives about 3 dB of a 12–16 dB difference.
- G-02: the "26 to 29 dB" margin uses the small-signal true gain in a lossless formula; with the true gain at compression it is about 16–22 dB, and with the small-signal on–off gain about 11–13 dB.
- F-02: witness resonators are from an earlier run; the TWPA's effective loss tangent is 19–28 % above theirs, which is not discussed.
- F-04: pump heating of TLSs is one candidate; direct off-resonant saturation is not considered.
- C-02: the 8 % inductance offset is put down to EM geometry without measuring the line width.
- D-05: "device-to-device variation" for the model adjustments is untested.
- H-06: the wider-line suggestion has no pump-power trade-off analysis.
- Presentation: the headline means are of 200 MHz-smoothed traces over a ripple of several dB; the 1 dB linear range ends near −120 dBm (G-04), which the abstract does not mention; there is no data availability statement; only one amplifier chip is reported.
- A small open point: Table I's Ip = 29.5 µA corresponds to about −46.6 dBm in 50 Ω, against −47.5 dBm quoted (within the ±2 dB).

## 5. Concerns raised at intake

None; standard review.

## 6. References

Deep-dives on [14], [21], [29], [32], [33], [38] and [41] found that each supports its use, with two qualifications: [14]'s compression formula is for a lossless line, and the permittivity trend attributed to [37, 38] rests mainly on [37], whose data are at 1 Hz–1 kHz. [21] already integrated bias tees and a directional coupler on a three-wave-mixing kinetic-inductance TWPA, which the paper would help readers by stating. [33] carries a correction notice that was not read. Bibliographic records of 52 of 55 references with identifiers matched; two differences are formatting, and the Zenodo record [40] could not be confirmed by the script's registry.

## 7. Methods

On-wafer metrology and parameter extraction are sound (Topic 1). Gain referencing and raw data display are sound; ripple and device count are gaps (Topic 2). The noise calibration is sound at one frequency (Topic 3). The loss attribution is well supported, with co-fabricated witnesses and a temperature sweep missing (Topic 4). Model adjustments are disclosed (Topic 5). No data or code statement (Topic 6).

## 8. What would settle the open questions

1. Added noise against frequency, 4.56–6.18 GHz, with a repeat at 5.489 GHz (resolves I-1).
2. Loss against temperature with the pump off; resonators on the amplifier wafer.
3. SEM line-width metrology and test lines next to the amplifier chip.
4. A second amplifier chip; a blind model prediction for it.
5. A lower-loss-dielectric version of the same design.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: components characterized and separated from the chain | established |
| B-05: integrated diplexers and bias tees demonstrated | established |
| D-01: 13.4 dB mean true gain over 1.63 GHz | established |
| E-01: 6.1 dB mean SNR improvement | established |
| E-03: 1.3 ± 0.1 photons near 5.5 GHz | established in part |
| F-05: TLS dielectric loss is the primary limitation | established |
| H-03: first with on-chip diplexers and bias tees | established (to the extent searched) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | On-chip calibration separates device from chain | 1 | Supported | — | High |
| A-02 | Sheet kinetic inductance 9.5 pH/□ | 1 | Supported | — | High |
| A-03 | Kinetic inductance constant to mK | 1 | Supported | — | Medium |
| A-04 | SiNx permittivity 6.2 ± 0.3 | 1 | Supported | — | High |
| A-05 | Permittivity range in the literature | 1 | Supported | — | Medium |
| B-01 | Filter cutoffs | 1 | Supported | — | Medium |
| B-02 | Mismatch accounts for filter loss | 1 | Supported | — | Medium |
| B-03 | DC block performance | 1 | Supported | — | High |
| B-04 | Simulated diplexer performance | 1 | Supported | — | Medium |
| B-05 | Amplifier with integrated diplexers and bias tees | 2 | Supported | — | High |
| C-01 | Cell L and C against simulation | 1 | Supported | — | High |
| C-02 | Cause of the 8 % inductance offset | 1 | Unsupported | Minor | Medium |
| C-03 | Stopband centres agree | 1 | Supported | — | High |
| C-04 | Fitted finger-inductance factor | 1 | Supported | — | Medium |
| C-05 | Model reproduces dispersion and predicts phase matching | 2 | Partially Supported | Minor | High |
| C-06 | Predicted phase-matching frequency | 1 | Supported | — | High |
| C-07 | Scaling currents | 1 | Supported | — | High |
| D-01 | Mean true gain 13.4 dB over 1.63 GHz | 2 | Supported | — | High |
| D-02 | On-off minus true gain | 1 | Partially Supported | Minor | High |
| D-03 | Simulation agreement 0.4 dB rms | 1 | Supported | — | Medium |
| D-04 | Simulated map reproduces measured map | 1 | Supported | — | Medium |
| D-05 | Adjustments attributed to device variation | 1 | Unsupported | Minor | Medium |
| D-06 | Pump-line attenuation estimate | 1 | Supported | — | Medium |
| D-07 | Low pump power attributed to linewidth | 2 | Partially Supported | Minor | Medium |
| E-01 | Mean SNR improvement 6.1 dB | 2 | Supported | — | High |
| E-02 | Input attenuation from the qubit | 2 | Supported | — | Medium |
| E-03 | Added noise 1.3 ± 0.1 photons | 2 | Partially Supported | Major | Medium |
| E-04 | Maxima of gain and SNR improvement | 1 | Supported | — | High |
| F-01 | Insertion loss 16.8 dB | 1 | Supported | — | High |
| F-02 | Resonator loss tangents on the same dielectric | 1 | Partially Supported | Minor | High |
| F-03 | Saturation more gradual than the standard model | 1 | Supported | — | Medium |
| F-04 | Pump heating of TLS | 2 | Partially Supported | Minor | Medium |
| F-05 | TLS dielectric loss is the primary limitation | 2 | Supported | — | High |
| G-01 | Gain expansion 7 to 11 dB | 1 | Supported | — | High |
| G-02 | Distance from pump-depletion limit | 1 | Partially Supported | Minor | Medium |
| G-03 | TLS model reproduces gain expansion | 2 | Supported | — | High |
| G-04 | Linear range ends near −120 dBm | 1 | Supported | — | High |
| H-01 | KI-TWPAs are broadband and near quantum limited | 1 | Supported | — | High |
| H-02 | Off-chip bias networks limit performance | 1 | Supported | — | High |
| H-03 | First 3WM gain with on-chip diplexers and bias tees | 2 | Supported | — | Medium |
| H-04 | Practical basis for design | 1 | Supported | — | Medium |
| H-05 | Lower-loss dielectric route | 1 | Supported | — | Medium |
| H-06 | Higher sheet inductance allows wider lines | 1 | Unsupported | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | L. Howe, A. Giachero, M. Vissers, J. Wheeler, J. Austermann, J. Hubmayr, J. Ullom, Compact superconducting kinetic inductance traveling wave parametric amplifiers with on-chip rf components, IEEE Trans. Appl. Supercond. 35, 1701107 (2025) | full_text | confirmed |
| C-002 | C. Denney et al., A traveling-wave parametric amplifier with integrated diplexers (2026) | full_text | confirmed |
| C-003 | A. Giachero et al., Kinetic inductance traveling wave amplifier designs for practical microwave readout applications, J. Low Temp. Phys. 215, 152 (2024) | full_text | corrected |
| C-004 | L. Howe et al., Kinetic inductance traveling-wave parametric amplifiers near the quantum limit: Methodology and characterization, Phys. Rev. Appl. 25, 044027 (2026) | full_text | confirmed |
| C-005 | H. Paik and K. D. Osborn, Reducing quantum-regime dielectric loss of silicon nitride for superconducting quantum circuits, Appl. Phys. Lett. 96, 072505 (2010) | full_text | confirmed |
| C-006 | T. Al Moussi et al., Structural, optical and electrical properties of Si-rich and N-rich PECVD silicon nitride films, Sci. Rep. 15, 33646 (2025) | full_text | confirmed |
| C-007 | V. Gaydamachenko, C. Kissling, L. Grünhaupt, rf-SQUID-based traveling-wave parametric amplifier with input saturation power of −84 dBm across more than one octave in bandwidth, Phys. Rev. Appl. 23, 064053 (2025) | full_text | confirmed |
| C-008 | M. Scigliuzzo et al., Primary thermometry of propagating microwaves in the quantum regime, Phys. Rev. X 10, 041054 (2020) | full_text | confirmed |
| C-009 | M. Malnou et al., Three-wave mixing kinetic inductance traveling-wave amplifier with near-quantum-limited noise performance, PRX Quantum 2, 010302 (2021) | full_text | confirmed |
| C-010 | T. Capelle et al., Probing a two-level system bath via the frequency shift of an off-resonantly-driven cavity (2018) | abstract | confirmed |
| C-011 | M. S. Khalil, F. C. Wellstood, K. D. Osborn, Loss dependence on geometry and applied power in superconducting coplanar resonators, IEEE Trans. Appl. Supercond. 21, 879 (2011) | abstract | confirmed |
| C-012 | J. Wheeler et al., Sub-kelvin thermometer for on-chip measurements of microwave devices utilizing two-level systems in superconducting microresonators, Appl. Phys. Lett. 117, 192601 (2020) | abstract | confirmed |
| C-013 | S. Hähnle et al., Superconducting microstrip losses at microwave and submillimeter wavelengths, Phys. Rev. Applied 16, 014019 (2021) | abstract | confirmed |
| C-014 | F. Defrance et al., Characterization of the low electric field and zero-temperature two-level-system loss in hydrogenated amorphous silicon, Phys. Rev. Materials 8, 035602 (2024) | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data; values read from plots carry the stated reading uncertainties.
- The added-noise conversions, the distributed-loss noise estimate, the Bloch recomputation and the saturation-law integration are this review's own simple calculations, not the paper's models.
- Preprint versions were read for [14], [21], [32], [33]; the correction to [33] was not read.
- Background references were checked for their records only. The novelty search was two web queries.
- The Zenodo record of [40] could not be opened.
- One amplifier chip and no supplementary material beyond the appendices.
