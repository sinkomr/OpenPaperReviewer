# Review of "PRIMA prototype spaceflight KID readout electronics laboratory characterization"

| | |
|---|---|
| Paper | arXiv:2610.24337v1 |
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

The paper reports laboratory tests of a prototype KID readout for the PRIMA mission concept: loopback phase noise in the first and second Nyquist zones, a cross-talk test, sweeps of a prototype detector array and an on-board glitch filter. The demonstrations hold: the two instrument modes have median loopback noise within about 1 dB, one modulated tone leaks into no other channel above about -60 dB, the array sweep works, and the filter removed large pulses in real time. The main gap is the conclusion that the noise meets the median requirement. The paper states no requirement, and measures 410 tones. Against the -95 dBc/Hz at 1008 detectors given in the earlier design paper, the data comply only through a tone-count extrapolation, with about 1.3 dB (FIRESS mode) and 0.4 dB (PRIMAger mode) to spare.

**In plain language.** The team built a test version of the electronics that will read thousands of tiny far-infrared detectors, and showed that its main functions work on the bench. The noise is low, but it was measured with fewer than half the signals the flight system must carry at once. Whether it will still be low enough with all of them is a calculation the paper does not show.

## 2. What the paper establishes

- Loopback noise is similar in both instrument modes, and the common-mode-removed spectra are flat down to about 0.15 Hz (B-07, B-08, B-10).
- The DAC response figures and the choice of RF mode for the second zone agree with the ideal converter transfer functions (B-01, B-03).
- With one modulated tone among 512, the other channels, neighbours included, are at least about 60 dB down at the modulation line (C-02, C-03).
- The prototype swept a FIRESS prototype array with resonators resolved (D-02, D-03).
- A threshold-and-hold filter ran in gateware on a live detector channel, with an unfiltered copy of the same channel beside it, which makes the comparison direct (E-05, E-12).
- The mission, hardware and software descriptions are consistent with the sources consulted (A-01 to A-07, D-01, E-01, E-11).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Compliance with the noise requirement is asserted, not shown (B-09)

The conclusion says both modes have a noise level "that meets the median noise requirements". No requirement value, tone count or margin appears in the paper. The authors' earlier paper [C-001], cited here only for architecture and earlier measurements, requires digital system noise, excluding the bias-power-variation term, below -95 dBc/Hz while each chain reads 1008 detectors, and writes noise as rising with 10 log10 of the tone count.

Calculation: levels read from Fig. 1 right are about -100.2 dBc/Hz (FIRESS) and -99.3 dBc/Hz (PRIMAger) at 410 tones, ±0.2 dB. Adding 10 log10(1008/410) = 3.9 dB gives -96.3 and -95.4 dBc/Hz. The claim is therefore plausible and not contradicted, but it rests on a scaling the paper does not apply, and for PRIMAger the margin is about twice the reading uncertainty. The median also leaves half of the channels noisier. The paper does not say whether the RF boards were in this loopback. In the authors' favour, [C-001] extrapolates its own 100-tone FIRESS loopback to -95 dBc/Hz at 1008 tones, at the requirement, and the new data do about 1.3 dB better than that. The same difference shows that the scaling holds only roughly between the two data sets, and it exceeds the PRIMAger margin. A loopback at the flight tone count with the RF path included, quoted against the stated requirement, would settle it.

![Median loopback phase noise in the two modes, from the paper](figures/fig1_right_loopback_noise.png)

*What to look at: the white levels near -100 and -99 dBc/Hz were taken with 410 tones, and no requirement line is drawn; the first measured bin is near 0.14 Hz. From Fig. 1 of Sinclair et al., arXiv:2610.24337v1; cropped to the right panel and resized.*

## 4. Minor and cosmetic points

- B-02: that the ADC, not the DAC, limits the noise is not measured. A level sweep or noise budget would show it.
- B-03 (supported): "approximately 3 dB" is the peak-to-peak difference; comparing band medians the ideal responses differ by nearer 1.7 dB.
- B-04: the white levels agree to about 1 dB, but the raw curves differ by up to about 1.8 dB near 2 Hz, and a 1/f knee cannot differ "by dB".
- B-05: comparable performance is shown for warm loopback at 410 tones only.
- B-06: "below 0.1 Hz" cannot be read from spectra whose first nonzero bin is about 0.14 Hz. "No rise down to about 0.15 Hz" is what is shown.
- C-01: the -40 dB figure is the value the cited study assigned to isolated detectors in another array [C-002]; that array's measured coupling was often above -20 dB. It works as a strict target, not as a measured intrinsic level.
- C-03 (supported): the margin over 60 dB is small, one aggressor was used, and a faint rise at the modulation frequency in the other channels (visual reading, about -63 dB) deserves a look.
- E-02: the cited works support the mitigation layer for FIRESS, not for PRIMAger [C-004].
- E-03: "less than 1 ms" is typical, not a bound [C-001, C-003].
- E-04 (supported): "multiple cosmic rays" per 2.5 to 10 ms sample holds over many detectors; for one detector the projection in ref. [17] gives about 0.02 to 0.29 hits [C-004].
- E-06, E-07: no resource figures, expected rate, efficiency or false-trigger rate are given.
- E-08: two pulses in one channel are not shown to be cosmic rays; ref. [17] found many low-multiplicity glitches that were not [C-004].
- E-09: one sample of the second pulse passed, as the paper says.
- E-10 (supported): "above 5-sigma" is true, but under the described logic the plot implies a de-trigger level of about 0.8 to 0.97 rad, roughly 20 to 30 times the baseline scatter. State the value.
- D-01 (supported): state which RF chain, temperature and tone power gave Figs. 3 and 4.
- Wording: "diamagentization", "principle component", "each channels".

## 6. References

[12] supports its use and also holds the noise requirement the conclusion relies on. [13] supports the -40 dB figure only in part. [17] and [16] support the mitigation technique, [17] for a FIRESS prototype only. Planck and JWST NIRSpec papers support the L2 environment statement. Records for the other references with identifiers matched. The mapping-speed statement (A-02) was not found in those words in the preprints of [2] and [3]; the published versions were not opened.

## 7. Methods

- **Loopback noise and tone count:** sound for comparing modes; compliance needs the scaling or a measurement.
- **Spectral estimation:** record length, window and common-mode procedure are not stated.
- **Cross-talk:** a good test with all victims monitored; one aggressor, noise-limited bound.
- **Sweep:** adequate; conditions unstated.
- **Glitch removal:** a clean twin-output demonstration; not yet a performance characterisation.
- **Availability:** no data or code statement.

## 8. What would settle the open questions

1. **Smallest set for the Major point:** state the noise and 1/f requirements, and measure both modes at 1008 tones plus blind tones with the RF boards in the path.
2. Longer records to resolve below 0.1 Hz, with the estimator stated.
3. Injected or source-driven pulses over amplitude and rate: efficiency, false triggers, dead fraction; thresholds in radians; coincidence across channels.
4. Cross-talk repeated for several aggressor frequencies, reporting the worst victim.
5. An ADC input level sweep to identify the limiting converter.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: prototype uses functionally equivalent parts | established |
| B-08: similar noise level in both modes | established |
| B-09: meets the median noise requirement | established in part |
| B-10: meets the 1/f requirement | established |
| C-03: at least 60 dB cross-talk isolation | established |
| D-02: preliminary array sweeps | established |
| E-12: real-time pulse detection and removal demonstrated | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | mission description | 1 | Supported | none | Medium |
| A-02 | mapping-speed forecast | 2 | Supported | none | Medium |
| A-03 | flight FPGA board | 1 | Supported | none | High |
| A-04 | equivalent parts | 1 | Supported | none | Medium |
| A-05 | KIDs as leading technology | 1 | Supported | none | Low |
| A-06 | calibration sweep software | 1 | Supported | none | Medium |
| A-07 | new material | 1 | Supported | none | High |
| B-01 | RF mode choice | 1 | Supported | none | High |
| B-02 | which converter limits | 2 | Unsupported | Minor | Medium |
| B-03 | DAC response numbers | 1 | Supported | none | High |
| B-04 | noise agreement between modes | 2 | Partially Supported | Minor | High |
| B-05 | comparable flight performance | 2 | Partially Supported | Minor | Medium |
| B-06 | knee below 0.1 Hz | 2 | Unsupported | Minor | High |
| B-07 | white noise level | 2 | Supported | none | High |
| B-08 | similar noise level | 2 | Supported | none | High |
| B-09 | meets the noise requirement | 2 | Partially Supported | Major | Medium |
| B-10 | meets the 1/f requirement | 2 | Supported | none | Medium |
| C-01 | the -40 dB reference level | 1 | Partially Supported | Minor | High |
| C-02 | orthogonal tone placement | 1 | Supported | none | High |
| C-03 | 60 dB isolation | 2 | Supported | none | Medium |
| D-01 | cryogenic set-up | 1 | Supported | none | Medium |
| D-02 | array sweeps | 1 | Supported | none | High |
| D-03 | sweep on the soft core | 1 | Supported | none | Medium |
| E-01 | L2 environment | 1 | Supported | none | Medium |
| E-02 | array-level mitigation | 1 | Partially Supported | Minor | Medium |
| E-03 | glitch decay time | 1 | Partially Supported | Minor | Medium |
| E-04 | hits per science sample | 2 | Supported | none | Medium |
| E-05 | module implemented | 2 | Supported | none | High |
| E-06 | resource use | 1 | Unsupported | Minor | High |
| E-07 | performance at expected rates | 2 | Unsupported | Minor | High |
| E-08 | origin of the pulses | 1 | Unsupported | Minor | Medium |
| E-09 | removal of the two pulses | 1 | Partially Supported | Minor | High |
| E-10 | de-trigger threshold | 1 | Supported | none | Medium |
| E-11 | adjustable threshold | 1 | Supported | none | Medium |
| E-12 | real-time demonstration | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Essinger-Hileman et al., arXiv:2512.04816 | full_text | confirmed |
| C-002 | Bisigello et al., arXiv:1609.00163 | full_text | confirmed |
| C-003 | Karatsu et al. 2019 | full_text | confirmed |
| C-004 | Kane et al. 2024 | full_text | confirmed |
| C-005 | Bradford et al. 2025 (FIRESS) | full_text | confirmed |
| C-006 | Ciesla et al. 2025 (PRIMAger) | full_text | confirmed |
| C-007 | Planck Collaboration 2014 | full_text | confirmed |
| C-008 | Rauscher and Fixsen 2025 | full_text | confirmed |

## Appendix C: Limits of this review

- The published proceedings version of the paper was not opened.
- All sources C-001 to C-008 were read as arXiv versions; published versions were not opened. The repository copy of the PRIMA mission-concept paper [1] could not be fetched (network refusal) and nothing rests on it.
- References [1], [4] to [11] were checked as records or by search summary only; no verdict rests on their content.
- Values from figures were read by eye from the embedded images; no underlying data are available.
- The ad hoc checklist item P-15 has no verified benchmark.
