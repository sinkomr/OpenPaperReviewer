# Review of "Multiplexed Readout of Kinetic Inductance Detectors Based on Red Pitaya FPGA"

| | |
|---|---|
| Paper | arXiv:2612.20392v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper builds a frequency-multiplexed readout for microwave kinetic inductance detectors on a Red Pitaya board and tests it on an aluminium array. The signal chain is clearly described, its arithmetic holds, and three resonators read together respond to 1550 nm light. The claims about the whole 15-pixel array go further than the data: Red Pitaya results are shown for three pixels, and the stated usable IF bandwidth (about 50 MHz) is well below the roughly 180 MHz the fifteen resonances span. The validation against a network analyzer covers the amplitude of one resonator with offline demodulation, and the claim that multiplexing does not degrade the response rests on the phase step of one pixel.

**In plain language.** The authors use an inexpensive circuit board to listen to several light detectors at once. It works for three detectors. The paper does not show it working for all fifteen, and as described the board cannot listen to all of them at the same time. More tests are needed before it can be said that listening to several costs nothing in quality.

## 2. What the paper establishes

- The array shows fifteen of sixteen designed resonances on a network analyzer (A-01, A-03).
- The logic design generates a tone comb and demodulates up to 16 tones, one complex sample each 10 µs, within the chip's DSP slices (B-01, B-02, B-03, B-04, B-09). Behaviour with 16 active tones is not shown.
- For one resonator, the Red Pitaya chain (with offline demodulation) reproduces the analyzer's amplitude line shape: centre within 3 kHz, width within 6% (C-04).
- Under light the three resonances move down and lose depth, as expected (D-01, D-02, D-03).
- Three tones acquired together follow the laser pulses (D-05). The phase rotation and notch filtering are disclosed.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 15-pixel array is not shown to be read out, and cannot be read at once as described (C-03, C-02)

The abstract states that readout of a 15-pixel array is demonstrated, and Sec. IV-A that the Red Pitaya resolves all 15 resonances. The only figure referred to for this, Fig. 3, is from the network analyzer. Red Pitaya data exist for one resonator in Fig. 6 and pixels 5 to 7 in Figs. 7 and 8. Sec. III-B gives about 50 MHz of usable IF bandwidth; the resonances in Fig. 3b run from about 5.030 to 5.210 GHz. Even using both sidebands (at most 125 MHz) one board and one local oscillator would not cover them. Showing Red Pitaya sweeps of every pixel, and stating how many can be read simultaneously, would resolve this; otherwise the claim is one of three pixels.

#### I-2: The validation covers less than it says (C-01)

One resonator, amplitude only, in arbitrary units, with samples demodulated offline (Sec. IV-A). The on-board demodulator, the new element, is not compared, and no phase comparison is shown although Sec. I announces one. An on-board sweep in amplitude and phase overlaid with the analyzer would settle it.

#### I-3: "Multiplexing does not degrade the response" is tested only on the step size of one pixel (D-06)

Only pixel 5 has a single-tone record (Fig. 8a), with 10 ms pulses, compared with 2 ms pulses in the three-tone record. Its phase step agrees (5.9° and 5.8°), but noise, crosstalk and the other two pixels are not compared. Records of each pixel alone and together under identical drive, with noise spectra, would settle it.

#### I-4: The claim of a viable platform goes beyond a three-pixel test (E-01)

No readout noise spectrum, crosstalk or system cost is given. What is shown is a proof of concept with three tones. The title of a 2016 paper also describes a Red Pitaya readout for such detectors [C-003, title only, unverified]. Measuring the noise against that of the detectors and stating the cost would resolve this.

## 4. Minor and cosmetic points

- Loaded quality factors read from Figs. 6 and 7 are about 2 to 5 x 10^4, not 10^5, and linewidths 100 to 300 kHz, not 50 kHz; internal Q is of order 10^5 (A-02).
- The 14 MHz shift after installing the fibre is put down to heat load without thermometry. Thermal quasiparticles large enough to cause it would give an internal Q of about 10^3, against about 10^5 observed [C-001; estimate by this review] (A-05).
- The pixel at 5084.9 MHz steps by about 8°, outside the quoted 5 to 7° (D-04).
- The "path toward larger arrays" has no scaling plan: the design uses 64 of 80 DSP slices and its bandwidth is below the span of the present array (E-02).
- No recovery time or detection efficiency supports "no detector event is missed" (B-07).
- Image suppression of 20 dB (B-05), gap-free streaming (B-08) and rejection of "all others" (B-06) are not measured.
- The missing sixteenth resonance is attributed to a defect without a check (A-04).
- The cited readout papers do not give the electronics' share of system cost (A-06).
- The laser was not synchronized, so the shaded light-on intervals in Fig. 8 cannot be an independent timing record; the paper does not say how they were placed.

## 6. References

[9], [11] and [12] support the statement that dedicated hardware is used, but not a cost share. [15] supports the choice of platform (abstract only). [16] and the web pages [13], [14] were not read. Relevant work not cited: a 2016 Red Pitaya readout for kinetic inductance detectors [C-003] and a 15-resonator readout on a commercial FPGA board [C-004].

## 7. Methods

The signal chain is sound in design and well described. Gaps: no resonator fits, no noise spectrum or crosstalk, no reference tone or trigger record in the optical tests, unspecified notch filters, and no data or firmware statement.

## 8. What would settle the open questions

The first item addresses the most serious finding (there are no Critical ones).

1. Red Pitaya sweeps of all 15 resonances and a tone and LO plan showing how many are read at once.
2. On-board demodulated amplitude and phase against the analyzer.
3. One-tone and multi-tone records with identical drive: noise spectra and crosstalk.
4. Resonator fits and stage temperature before and after the fibre installation.
5. Recorded laser trigger, optical power, off-resonance tone, raw traces.
6. Release of firmware and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: readout of a 15-pixel array | established in part |
| B-02: 16 demodulation channels | established |
| B-03: one sample per tone every 10 µs | established |
| C-01: validated against a VNA | established in part |
| D-05: real-time, simultaneous readout of three pixels | established |
| D-06: multiplexing does not degrade the response | established in part |
| E-01: viable low-cost platform | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Array material and band | 1 | Supported | — | Medium |
| A-02 | Quality factors and linewidth | 1 | Partially Supported | Minor | Medium |
| A-03 | Fifteen of sixteen resonances | 1 | Supported | — | High |
| A-04 | Cause of the missing resonance | 1 | Unsupported | Minor | High |
| A-05 | Heat load and the 14 MHz shift | 2 | Unsupported | Minor | Medium |
| A-06 | Cost of existing readout electronics | 1 | Partially Supported | Minor | Medium |
| A-07 | Photon energy against the gap | 1 | Supported | — | High |
| B-01 | Comb generation and up-conversion | 1 | Supported | — | High |
| B-02 | Sixteen demodulation channels | 1 | Supported | — | Medium |
| B-03 | Sample interval | 1 | Supported | — | High |
| B-04 | Tuning resolution | 1 | Supported | — | High |
| B-05 | Image sideband suppression | 1 | Unsupported | Minor | High |
| B-06 | Channel selectivity | 2 | Partially Supported | Minor | Medium |
| B-07 | No missed events | 2 | Unsupported | Minor | High |
| B-08 | Gap-free acquisition | 1 | Unsupported | Minor | Medium |
| B-09 | DSP budget | 1 | Supported | — | High |
| C-01 | Validation against the VNA | 2 | Partially Supported | Major | High |
| C-02 | All fifteen resonances seen with the Red Pitaya | 2 | Unsupported | Major | High |
| C-03 | Readout of a 15-pixel array | 2 | Partially Supported | Major | High |
| C-04 | Same line shape on one resonator | 1 | Supported | — | High |
| D-01 | Shift and broadening under light | 1 | Supported | — | High |
| D-02 | Attribution to photon absorption | 1 | Supported | — | Medium |
| D-03 | Single-tone pulsed step | 1 | Supported | — | High |
| D-04 | Step sizes of the three pixels | 1 | Partially Supported | Minor | High |
| D-05 | Real-time, simultaneous three-pixel readout | 2 | Supported | — | Medium |
| D-06 | Multiplexing does not degrade the response | 2 | Partially Supported | Major | High |
| E-01 | Viable low-cost platform | 2 | Partially Supported | Major | Medium |
| E-02 | Path to larger arrays | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Noguchi et al., arXiv:1709.10421 | full_text | confirmed |
| C-002 | Arnaldi and Dellavale, arXiv:2611.17517 | full_text | confirmed |
| C-003 | Tomita et al., J. Low Temp. Phys. 184, 443 (2016) | metadata | unverified |
| C-004 | Yamada et al., J. Low Temp. Phys. (2018) | abstract | confirmed |
| C-005 | Fruitwala et al. 2020 [9] | full_text | confirmed |
| C-006 | McHugh et al. 2012 [11] | full_text | confirmed |
| C-007 | van Rantwijk et al. 2016 [12] | full_text | confirmed |
| C-008 | Ramos et al. 2023 [15] | abstract | confirmed |

Statuses are as checked in Phase 7. The sources listed on the checklist cards are the method's own.

## Appendix C: Limits of this review

- No data, code or firmware were available; values "read from the figures" come from the PDF's vector paths and assume a symmetric notch where widths are quoted.
- Vendor documentation for the board and chip could not be reached; the DSP count was checked against another paper [C-002].
- The Tomita paper was reached only as a bibliographic record. Theses [2], [3], [8], [16], web pages [13], [14] and book [17] were not read.
- The quasiparticle estimate uses approximate thin-film expressions and neglects the broadening term.

Source details for the citation ids: C-001 T. Noguchi, A. Dominjon, Y. Sekimoto, "Analysis of characteristics of Al MKID resonators", https://arxiv.org/abs/1709.10421 (eqs. 1-4); C-002 L. H. Arnaldi and D. Dellavale, "Oversampled Filter Bank Channelizer for Cryogenic Detectors", https://arxiv.org/abs/2611.17517 (Table II: "60 (75%)" DSP slices on a Red Pitaya 125-14); C-003 N. Tomita et al., "World's Cheapest Readout Electronics for Kinetic Inductance Detector by Using RedPitaya", doi:10.1007/s10909-016-1485-0; C-004 Y. Yamada et al., "Frequency-Domain Multiplexing Readout with a Self-Trigger System for Pulse Signals from Kinetic Inductance Detectors", doi:10.1007/s10909-018-1911-6 (abstract read at https://pmc.ncbi.nlm.nih.gov/articles/PMC6190614/: "can read out pulse signals of 15 resonators simultaneously"); C-005 doi:10.1063/5.0029457; C-006 doi:10.1063/1.3700812; C-007 doi:10.1109/tmtt.2016.2544303; C-008 doi:10.1109/cae56623.2023.10086976.
