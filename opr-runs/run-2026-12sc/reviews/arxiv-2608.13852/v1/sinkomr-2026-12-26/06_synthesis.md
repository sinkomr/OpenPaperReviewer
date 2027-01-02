# Review of "CCAT: a two-octave 1.024 GHz KID readout featuring an overlap-channel polyphase synthesis filter bank on RFSoC"

| | |
|---|---|
| Paper | arXiv:2608.13852v1 |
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

The paper presents a second-generation RFSoC readout for kinetic inductance detectors: a real-time synthesizer for the probe tones, a plain FFT receiver, resource and power figures, loopback tests, cryogenic measurements on two chips and a crosstalk test. The 1.024 GHz four-chain architecture is supported, and loopback noise is comparable to the first generation to within a few dB. The statement that most channels are detector-noise-limited is not established as written: the on/off ratio is formed from phase angle noise about the I/Q origin, so it contains the resonance dip depth even when the detector adds no noise. The spectral shape on the small TLS-noise chip does show detector noise dominating near 10 Hz. The receiver's alias rejection also holds only for tones at different offsets from their FFT bin centres; tones sharing an offset alias exactly onto each other's carrier, a case that is common with 1024 or more tones and that the loopback test cannot see.

**In plain language.** The electronics do cover a wider band than before. The main test meant to show that the detectors, not the electronics, set the noise is biased towards saying yes. The simpler receiver lets some tone pairs interfere, and the paper's loopback check could not have noticed.

## 2. What the paper establishes

- A parallel-by-four design giving 1.024 GHz per chain on four chains, with VNA sweeps over 200-1200 MHz (A-01).
- Resource use and wall power of the build, reported clearly and arithmetically consistent, including a report of faults at full load (C-01, C-02, C-04).
- Enough spare tone slots for the analysed schedule (A-07).
- Loopback noise comparable to the first generation over about 510 MHz, using an identical comb for both (D-04).
- Resonator counts of 272 and 22 on two chips, with most channels showing more phase angle noise on resonance than off (E-02, E-03).
- A correct scalar correction of the FFT-bin gain (B-04).
- Detector noise dominating near 10 Hz offset in typical channels of the 22-resonator TLS-noise chip, from the falling on-resonance spectra (part of E-04).

## 3. Main problems

No finding is Critical.

### 3.1 Major

#### I-1: The on/off noise ratio does not test for detector-noise-limited operation in most channels (E-04)

*Calculation.* The paper takes the noise of arg(I+jQ), relative to the carrier (Sec. 5.2). For voltage noise S beside a signal phasor V, this scales as S/|V|^2, so on/off = (1 + S_det/S_ro) x |V_off/V_on|^2, taking readout noise S_ro additive and unchanged by the 1 MHz shift. The last factor is the dip depth. Fig. 7 shows dips of about 5-25 dB (ch3) and 6-17 dB (ch4), the same size as the ratios in Fig. 8. For ch3, read from the histogram, the fraction of channels passing 3 dB after removing a common dip depth D is about 75-92 % (D = 0), 60 % (5 dB), 29 % (10 dB) and 8 % (15 dB). The dip depth differs between channels, so these are a sensitivity range, not a corrected result.

*What survives.* On ch4 (22 channels) the on-resonance spectra fall by about 4-5 dB from 10 to 100-200 Hz while the off-resonance spectra are flat, so near 10 Hz detector noise exceeds readout noise there, whatever the dip depth. This is not shown for the majority of the 294 channels.

*Established.* The cited method compares summed I and Q noise power, which is not divided by the carrier [C-001]; the paper says it departs from this. The comparison with the first-generation result therefore has no common metric (E-05, minor).

*Resolution.* Reanalyse the existing timestreams as summed I/Q power, or divide each channel's ratio by its dip depth. This would be falsified as a concern if the corrected ratios still exceed 3 dB in most channels.

#### I-2: Tones sharing a bin-centre offset are not rejected (B-01, B-05, D-02)

*Calculation, checked by direct numerical simulation.* The boxcar nulls repeat every 488.28 Hz except at multiples of 500 kHz, where they are pass bands. A tone p bins away with the same offset d (in units of 500 kHz) lands at 0 Hz with amplitude |d/(p+d)| relative to the wanted tone: -9.5 dB at d = 0.25, p = -1; -14 dB at p = +1; -46 dB at p = 50; zero at d = 0. So "every alias lands on a null" holds only for tones at different offsets (B-01). The loopback comb of Sec. 5.1 (510 kHz spacing) gives every tone with non-zero offset 19 such partners, summing to a median of -42 dB and a maximum of about -35 dB, all hidden under the carrier; the clean Fig. 5 sidebands cannot exclude them (D-02). Without a PFB the SNR for white noise entering before the FFT also varies by 0 to 3.9 dB with offset (mean signal-power loss 1.1 dB), which a scalar correction cannot restore (B-05).

*The paper's caveats.* Sec. 5.3 names equal offsets as a concern and Sec. 3.3 says suppression is not perfect. The conclusions (Sec. 6) still state that aliases are suppressed by the null grid, without this exception.

*Consequence.* In a detector array this is a path by which one resonator's signal appears in another's timestream. Test: modulate one tone of such a pair in loopback and watch the other.

#### I-3: The measured crosstalk level does not bound the leakage (F-05)

![Fig. 9b](figures/fig9b_crosstalk.png)

*The two DC points on the -74.2 dB line (orange, cyan) are channels 3 and 7; channels 4 and 6 (green, red) lie at or below the zero-tone reference. From Fig. 9 of Xie et al., arXiv:2608.13852v1; middle panel only, resized.*

The -74.2 dBc level is one DC point per channel, after PCA, at an unstated offset. Predicted leakage is -60 dBc at one grid step and one bin, and -9.5 dBc at d = 0.25. The nearest channels at the reference level are consistent with the stated receiver only if the offset there was zero, where no digital alias exists, or if PCA removed the leakage. The text also says the largest rise is in the two nearest channels, which the figure does not show (F-01, minor).

#### I-4: Capacity of 2048 tones per chain and runtime control are designed, not shown (A-02, A-03)

No run exceeds 1024 tones per chain, and four such chains already give intermittent faults. No measurement changes a tone during operation, and how the receive side follows a moving tone is not described. Runtime adjustment was listed for the earlier one-sample-per-clock transmitter [C-002].

#### I-5: The filtered loopback traces do not coincide (D-03)

In Fig. 6 the filtered second-generation trace lies about 1.5-2.5 dB (+-1 dB, read from pixels) above the first-generation one from about 2 to 244 Hz. The abstract's "comparable" stands, but Sec. 3.3's statement of no elevated noise floor relative to the first generation needs weakening. The offset is of the order of the 1.1 dB FFT penalty of I-2, which is a hypothesis, not a demonstrated cause. Tabulated noise levels would settle it.

## 4. Minor and cosmetic points

- A-05: flat placement rests on earlier simulation, with a tone-spacing condition the text omits.
- A-06: the 83.39 dB SNR has no spectrum or settings; the 2024 single-tone value was 92.36 dB under other conditions.
- A-08: three resonators in 500 kHz need not overlap.
- B-02: the simulation covers one channel; a -62 dB residual at 0 Hz is unexplained.
- B-03: the null grid does align with bin centres (ratio exactly 1024); the roll-off is from off-centre tones.
- B-06: jitter as the cause of the residual is untested.
- C-03: power per tone roughly doubled (about 20 against under 10 mW); no expectation is calculated.
- C-05: 16 MB/s corresponds to 4096 tones; 8192 tones give 32 MB/s.
- D-01: -92 dB is an envelope without a bin width.
- E-05: the first-generation comparison rests on a different noise metric.
- F-01: the largest rise is two channels from the energized one (Fig. 9b), not in the nearest.
- F-03: identical offsets are rare for a given near pair but certain to occur across an array (about 63 % of tones share one).
- F-04: distinct offsets for all tones are impossible above 1024; a near-neighbour rule would leave distant partners (estimated -46 to -52 dBc).
- E-01: the chip's resonators span 295-1089 MHz (1.9 octaves), not the full band.
- E-06: the cited source implies linewidths of 40-145 kHz, not 10 kHz; 1 MHz is still many linewidths.
- F-02: one-step separation rests on single points with about 10 dB scatter.
- References 17 and 19 carry the same arXiv identifier; ref. 17 is arXiv:2305.00928.

## 6. References

Ref. 4 supports the synthesizer design [C-002]; ref. 3 the first-generation specifications [C-003]; ref. 17 the under-40 W figure, at the DC input and under a wrong identifier [C-005]; ref. 18 supports the on/off approach only for I/Q noise power, and not the 10 kHz linewidth [C-001]. Ref. 2 could not be accessed [C-007].

## 7. Methods

Sound: identical combs for the generation comparison, a zero-tone reference for crosstalk, clear resource and power tables, all channels shown in the on/off plots. Gaps: the on/off metric, leakage for equal offsets, a loopback test blind to carrier-position aliases, single-point crosstalk values after PCA, unstated tone powers and offsets, and no data archive.

## 8. What would settle the open questions

1. Reanalyse Fig. 8 timestreams as summed I/Q power or dip-corrected (no new cooldown needed).
2. Loopback modulation test of two equal-offset tones in adjacent bins at d = 0.25.
3. Crosstalk table against offset and bin distance, unfiltered and averaged.
4. A 2048-tone-per-chain run, and a retuning demonstration.
5. Per-channel noise densities for Fig. 6.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: four chains of 1.024 GHz | established |
| A-02: up to 2048 detectors per chain | established in part |
| A-03: on-the-fly tone control | established in part |
| B-01: aliases rejected on nulls | established in part |
| D-04: loopback noise comparable | established |
| E-04: detector-noise-limited for most channels | established in part |
| F-05: crosstalk -74.2 dBc | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Four chains at 1.024 GHz each | 2 | Supported | none | Medium |
| A-02 | Up to 2048 detectors per chain | 2 | Partially Supported | Major | High |
| A-03 | Runtime control of each tone | 2 | Partially Supported | Major | Medium |
| A-04 | About 15 Hz placement resolution | 1 | Supported | none | Medium |
| A-05 | Tones anywhere with uniform response | 1 | Partially Supported | Minor | Medium |
| A-06 | Measured SNR of at least 83.39 dB | 2 | Unsupported | Minor | Medium |
| A-07 | Spare slots suffice for the schedule | 1 | Supported | none | High |
| A-08 | Three in a channel are collisions | 1 | Unsupported | Minor | Medium |
| B-01 | Grid snapping puts aliases on nulls | 2 | Partially Supported | Major | High |
| B-02 | Simulation confirms suppression | 2 | Partially Supported | Minor | Medium |
| B-03 | Cause of scalloping | 1 | Contradicted | Minor | High |
| B-04 | Scalar correction leaves SNR unchanged | 1 | Supported | none | High |
| B-05 | PFB not needed | 2 | Partially Supported | Major | Medium |
| B-06 | Residual blamed on jitter and resolution | 2 | Unsupported | Minor | Medium |
| C-01 | BRAM binds | 1 | Supported | none | High |
| C-02 | 82 W, 20 mW per tone | 1 | Supported | none | High |
| C-03 | Power rise as expected | 1 | Partially Supported | Minor | High |
| C-04 | Faults at full load | 1 | Supported | none | Medium |
| C-05 | 16 MB/s payload | 1 | Partially Supported | Minor | Medium |
| D-01 | Flat floor at -92 dBc | 1 | Partially Supported | Minor | Medium |
| D-02 | Clean spectrum confirms all aliases on nulls | 2 | Contradicted | Major | High |
| D-03 | Gen1 and Gen2 traces indistinguishable | 2 | Contradicted | Major | Medium |
| D-04 | Comparable loopback noise | 2 | Supported | none | Medium |
| E-01 | Two-octave chip and full-band sweep | 1 | Partially Supported | Minor | High |
| E-02 | 272 and 22 dips | 1 | Supported | none | Medium |
| E-03 | Most channels above 3 dB | 1 | Supported | none | High |
| E-04 | Detector-noise-limited operation | 2 | Partially Supported | Major | Medium |
| E-05 | Matches Gen1 findings | 2 | Unsupported | Minor | High |
| E-06 | Off-resonance shift and linewidth | 1 | Partially Supported | Minor | Medium |
| F-01 | Largest rise in the nearest channels | 2 | Contradicted | Minor | High |
| F-02 | One grid step captures the reduction | 2 | Partially Supported | Minor | Medium |
| F-03 | Identical offsets improbable | 2 | Partially Supported | Minor | Medium |
| F-04 | Software fix by one-step separation | 2 | Partially Supported | Minor | Medium |
| F-05 | Crosstalk level of -74.2 dBc | 2 | Partially Supported | Major | Medium |
| G-01 | Gateway to tone tracking | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Sinclair et al. 2024, arXiv:2406.14892 | full_text | confirmed |
| C-002 | Xie et al. 2024, arXiv:2502.00231 | full_text | confirmed |
| C-003 | Sinclair et al. 2022, arXiv:2208.07465 | full_text | confirmed |
| C-004 | Price 2016 (v2 2018), arXiv:1607.03579 | full_text | corrected |
| C-005 | Sinclair et al., arXiv:2305.00928 | full_text | confirmed |
| C-006 | Patel et al. 2025, arXiv:2510.06491 | full_text | confirmed |
| C-007 | Vaskuri et al. 2025, doi:10.1117/1.JATIS.11.2.026005 | metadata | unverified |

## Appendix C: Limits of this review

Published versions of refs 3, 4, 17 and 18 were not opened; arXiv copies were read. Ref. 2 was not readable (no arXiv copy found; a repository host was blocked). Other references were not checked. Values read from Figs. 6-9 carry the stated reading uncertainties; no timestreams or code were available, and the gateware repository was not opened. The alias analysis assumes the receiver operates as Sec. 3.3 describes. The dip-depth argument assumes readout noise is unchanged between on and off states, as the paper does.
