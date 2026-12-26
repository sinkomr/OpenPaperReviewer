# Review of "Development of microwave multiplexed readout for athermal phonon TES-based detectors"

| | |
|---|---|
| Paper | arXiv:2610.24300, v1 |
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

The paper reports first tests of a microwave SQUID multiplexer (µmux) reading out athermal-phonon transition-edge sensors (TESs): resonator quality, readout noise, DC curves of six devices, coincident background pulses, a sweep of probe-tone power and filter transmission. The measurements of the readout itself and the proof-of-concept operation hold. The wider conclusions need narrowing: the <1 fW bound covers the tone-dependent load on one channel at an unstated confidence level; the ≳1000-channel figure applies to the present narrow resonators, not to the ten-times-wider ones cited for faster sampling; no device below about 10 fW bias power was shown working; and the 15% noise penalty depends strongly on frequency. The single most important reason is that the projections to the target detector are not tied to the conditions that detector would require.

**In plain language.** Many very sensitive cold sensors can be read through one microwave cable, and this work shows a first small version operating. It shows that the readout signal does not noticeably heat the one sensor tested, down to about a millionth of a billionth of a watt. Whether this stays true for more sensitive sensors, with a thousand channels and faster readout, has not yet been shown.

## 2. What the paper establishes

- Resonator internal quality factors stay above 1e5 and do not visibly change between 100 and 10 mK (B-01).
- Open-input white noise of 34 pA/√Hz, consistent with the chip's design coupling and with earlier systems (B-02, B-04, B-05).
- Five of six devices show superconducting transitions at bias powers of about 10 to 435 fW with the sensors in a separate box joined by twisted pair (A-02, C-01).
- A coincident pulse pair on two QET channels sharing a chip, read simultaneously (C-05, C-07).
- A probe-power sweep with a normal-state null, showing no power change within about 1 fW (D-02, D-04). The normal-state control is a well-chosen way to separate readout phase effects from heating.
- Practical starting solutions to several challenges: sensors separated from the multiplexer by about 10 cm of twisted pair, multiplexed pulse readout and a tone-loading test (E-07).
- The LFCN-1800D+ filter keeps more than 20 dB of rejection at 10 mK over 4-8 GHz (A-04).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The <1 fW bound is narrower than the abstract states (D-05)

The abstract bounds "the readout's contribution" to the background load. The measurement varies the probe-tone power on one QET channel. Refitting the plotted points as offset plus linear term gives a one-sided 95% limit of about 1.0 fW if the bars are 1σ; point by point the limit is about 1.5 fW (reviewer's calculations from values read off Fig. 5). The meaning of the bars is not stated. Loading that does not scale with the varied power is not tested, and finite loop gain would raise the number, perhaps by tens of percent. To resolve: state the confidence level, repeat on several channels with all tones on, and give the responsivity inputs.

#### I-2: Compatibility is shown above about 10 fW, not at the fW scale (E-05)

The lowest working transition in Fig. 4 is near 10 fW, one device shows none, and the paper puts the total background load at 10-100 fW. Its own example detector from reference 16 is biased at about 4 fW [C-012], below that background. The authors could answer that compatibility concerns the readout, whose tone loading is about 1 fW or less, and that part of the background is vibration and EMI; but the rest is not shown to be unrelated to the readout. The tone-loading bound does not rule fW devices out, but none was operated. To resolve: hold a few-fW device in transition with this readout.

#### I-3: The channel count and the bandwidth upgrade pull against each other (E-04)

65 channels in 150 MHz scales to about 1700 in 4-8 GHz, and 1820 have been demonstrated with this chip family [C-006]. But Sec. V says 7 kHz sampling is slow and proposes chips with 3-10 times the bandwidth. Reference 7's 1 MHz resonators (ten times wider) are spaced about 7.5 MHz [C-007], giving about 530 channels in the octave. At three times the bandwidth the count could stay above 1000 if resonators were spaced as closely in linewidths as reference 7's, and would be about 570 at the present chip family's spacing (reviewer's calculations). The authors could answer that the figure is for the system as built; the paper does not say that the upgrade it proposes can lower it. Loading and noise with many tones on are also untested. To resolve: a channel plan at the bandwidth that pulse rise times require.

## 4. Minor and cosmetic points

- E-01: the 15% noise penalty holds near 100 Hz. With values from reference 16 [C-012], readout NEP is about 6.5e-19 to 7.2e-19 W/√Hz, which adds roughly 14-17% to that detector's total measured noise at 100 Hz, at least 19-23% at 1 kHz and at least 31-37% at 5 kHz (noise read from a log plot; load resistance assumed 0-10 mΩ). Against its modelled TES noise, without the excess events, the total rises about four-fold. The paper already calls the readout noise high and open; it should state the band.
- A-01: 0.361 eV is a baseline resolution, not a resolution at 3.06 eV.
- A-05: the Fig. 2 caption's ≳30 dB is not met between about 6.7 and 8 GHz (about -21 to -25 dB).
- A-06: the LFCN-2850D+ rejection is given without data.
- A-07: "O(1)Ω" should be O(0.1) Ω; the conclusion about 4 mΩ survives.
- A-08: no filter was tested in the TES circuit; the two Fig. 2 panels differ by tens of dB without explanation.
- B-03, C-08: the ramp-rate optimum and the ≳100 Hz event rate have no data.
- C-02, C-03: the 10-100 fW load and its vibration/EMI origin cannot be checked.
- C-06: Fig. 4 current steps of about 4 and 8 µA exceed the bias current expected near 0.1 R_N (about 2.7 µA even at 435 fW). The pulse bias point is not given; check the scale and the demodulation.
- D-01: the cited leakage estimate (a thesis) could not be opened.
- D-03: the responsivity omits finite loop gain; I and R are not given; the sign of ΔP appears opposite to the stated formula.
- D-06: "sufficiently small" holds against the present background, not against ≲fW sensors.
- E-02: tone tracking with overcoupled SQUIDs was not found in reference 18 (v1).
- Cosmetic: "noies", "responsitivity"; "Johnathon" and "Jonathan" Gard; chip band given as about 200 MHz (Sec. II) and 150 MHz (Sec. V).

## 6. References

References 5, 6, 7 and 9 support their use. Reference 2 supports the number but not the stated energy. Reference 16 supplies the example device but supports the 15% only near 100 Hz. Reference 13 was opened but no passage fixing the optimum power was checked, so it is unverified; reference 9 carries that point. Reference 18 supports two of three options. Reference 11 was searched but the device-specific numbers were not located. Reference 12 could not be opened; reference 14 was not obtained and reference 17 was not opened. All published versions were read as arXiv preprints.

## 7. Methods

Readout characterization is adequate for a functionality check (Topic 1). The loading measurement uses a sound null but lacks a confidence level and responsivity inputs (Topic 3). DC curves are clear while the load inference is not reproducible (Topic 2). Pulse bias point and processing are not described (Topic 4). Filters were tested only as bare components (Topic 5). No data or code statement (Topic 6).

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. State the confidence level of the Fig. 5 bars and the channel, current, resistance and loop gain used (D-05, D-03).
2. Repeat the sweep on several channels with all tones on.
3. A channel budget at the resonator bandwidth that pulse timing needs (E-04).
4. Operate a few-fW device (E-05).
5. Baseline resolution of a reference detector with and without the readout noise over the full band (E-01).
6. Give the bias point and raw phase for the Fig. 4 pulses (C-06).
7. Test a filter in the TES loop (A-08).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: 34 pA/√Hz median white noise | established |
| B-05: readout performs as expected | established |
| C-01: a range of low-power devices operates | established |
| C-05: multiplexed correlated pulses | established |
| D-04: no power change over the sweep | established |
| D-05: readout load below 1 fW | established in part |
| E-04: ≳1000 TESs per cable | established in part |
| E-05: compatible with ≳fW TESs | established in part |
| E-07: practical solutions to key challenges | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Resolution quoted from reference 2 | 1 | Partially Supported | Minor | High |
| A-02 | Extended wiring is tolerable | 1 | Supported | none | High |
| A-03 | Probe power at the readout-noise optimum | 1 | Supported | none | Medium |
| A-04 | LFCN-1800D+ rejection above 20 dB | 1 | Supported | none | High |
| A-05 | Caption value of 30 dB | 1 | Partially Supported | Minor | High |
| A-06 | LFCN-2850D+ reaches 30 dB | 1 | Unsupported | Minor | High |
| A-07 | Filter series resistance is small enough | 1 | Partially Supported | Minor | High |
| A-08 | LTCC filters are viable inline filters | 2 | Partially Supported | Minor | Medium |
| B-01 | Qi unchanged from 100 to 10 mK | 1 | Supported | none | High |
| B-02 | White readout noise of 34 pA/√Hz | 1 | Supported | none | High |
| B-03 | Noise minimum at 7.1 kHz ramp rate | 1 | Unsupported | Minor | High |
| B-04 | Noise comparable to earlier systems | 1 | Supported | none | High |
| B-05 | Readout performs as expected | 1 | Supported | none | High |
| C-01 | Devices with low saturation power operate | 2 | Supported | none | High |
| C-02 | Background load of 10-100 fW | 2 | Cannot Evaluate | Minor | Medium |
| C-03 | Vibration and EMI contribute | 1 | Cannot Evaluate | Minor | Medium |
| C-04 | Parasitic resistance 4-7 mΩ | 1 | Supported | none | Medium |
| C-05 | Multiplexed pulses on two QET channels | 2 | Supported | none | Medium |
| C-06 | Operating point of the pulse amplitudes | 1 | Partially Supported | Minor | Medium |
| C-07 | Shared-absorber pulses as expected | 1 | Supported | none | Medium |
| C-08 | Rate of low-energy events | 1 | Unsupported | Minor | High |
| D-01 | Analytic leakage estimate | 1 | Cannot Evaluate | Minor | Low |
| D-02 | Phase effect removed with normal-state data | 2 | Supported | none | High |
| D-03 | Conversion from current to power | 2 | Partially Supported | Minor | Medium |
| D-04 | No power change seen over the sweep | 2 | Supported | none | High |
| D-05 | Readout parasitic load bounded below 1 fW | 2 | Partially Supported | Major | Medium |
| D-06 | Leakage sufficiently small in this setup | 2 | Partially Supported | Minor | Medium |
| D-07 | Uncertainty set by the pulse rate | 1 | Supported | none | Medium |
| E-01 | Noise penalty of 15 percent | 2 | Partially Supported | Minor | Medium |
| E-02 | Routes to lower noise in reference 18 | 1 | Partially Supported | Minor | High |
| E-03 | Chips with greater bandwidth exist | 1 | Supported | none | Medium |
| E-04 | Direct scaling to 1000 TESs per cable | 2 | Partially Supported | Major | Medium |
| E-05 | Compatibility with fW-scale TESs | 2 | Partially Supported | Major | Medium |
| E-06 | Topology plausible for sub-GeV searches | 2 | Supported | none | Medium |
| E-07 | Practical solutions to key challenges | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | J. A. B. Mates, The Microwave SQUID Multiplexer, PhD thesis, University of Colorado (2011) | none | unverified |
| C-002 | T. K. Bui et al., Phys. Rev. Lett. 135, 161002 (2025) | full_text | confirmed |
| C-003 | D. Jones et al., Qualification of microwave SQUID multiplexer chips for Simons observatory, J. Low Temp. Phys. 216, 50 (2024) | none | unverified |
| C-005 | H. McCarrick et al., Astrophys. J. 922, 38 (2021) | full_text | confirmed |
| C-006 | J. C. Groh et al., Appl. Phys. Lett. 127 (2025) | full_text | confirmed |
| C-007 | P. Szypryt et al., IEEE Trans. Appl. Supercond. 33 (2023) | full_text | confirmed |
| C-009 | B. Dober et al., Appl. Phys. Lett. 118 (2021) | full_text | confirmed |
| C-010 | S. L. Watkins, Athermal Phonon Sensors in Searches for Light Dark Matter (2023) | full_text | confirmed |
| C-011 | C. Schuster, M. Wegner, S. Kempf, J. Appl. Phys. 133, 044503 (2023) | full_text | unverified |
| C-012 | R. Anthony-Petersen et al., Appl. Phys. Lett. 126, 102601 (2025) | full_text | confirmed |
| C-013 | N. Ferreiro Iachellini et al., A microwave SQUID multiplexing concept for macro-cryogenic calorimeter arrays (2026) | full_text | confirmed |
| C-014 | J. A. B. Mates et al., Appl. Phys. Lett. 111, 062601 (2017) | metadata | unverified |

## Appendix C: Limits of this review

- No supplementary material exists; raw data and code are not available.
- Sources were read as arXiv versions; published versions were not opened. Most were searched and read in the relevant passages, not read through.
- Reference 12 (thesis) was refused by the network policy or behind a subscription. Reference 14 was not obtained. References 8 and 17 were not opened.
- The finite-loop-gain correction uses the responsivity of Eq. (2.35) in reference 11 [C-010] with assumed values of loop gain and resistances.
- Values from plots carry the reading uncertainties given; the recalculations of the Fig. 5 limit treat bars as 1σ and independent, which the paper does not state.
- The 50 Ω filter-measurement environment is an assumption.
