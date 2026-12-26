# Review of "Characterization and Active Control of Position-Dependent Timing Dynamics in Superconducting Strip Single-Photon Detectors"

| | |
|---|---|
| Paper | arXiv:2609.28897, v2 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper studies one 20 µm-wide, 300 µm-long WSi strip detector. It reports that pulses from absorption near the edges rise faster than pulses from the centre, that this produces a double-peaked latency histogram at high trigger thresholds, and that current in adjacent superconducting rails removes the double peak and widens the usable bias range at 1.625 K. Those observations are visible in the figures. The main reservation concerns how the rail works on timing. The abstract says it "minimizes the latency mismatch", but the paper's own trace analysis (Fig. 3c,d) shows the delay between the fast-slew and slow-slew clusters changing sign at a similar size, about 15 ps before and 12–17 ps after. Also, the headline 13.2 and 20.4 ps jitter values rest on a slew-rate correction that is never described, and the simulation does not include a rail.

**In plain language.** A very wide light detector responds a little differently depending on where a photon lands, and the paper shows this. Passing current through wires beside the detector changes that behaviour and helps it work when warmer. The data suggest the timing difference between edge and middle is flipped around more than it is removed, and some of the explanation is not yet tested.

## 2. What the paper establishes

- Saturated count-rate plateaus from 532 to 1550 nm (A-01), with pulses large enough for room-temperature amplification (A-05).
- Pulse slew rate depends on where the focused spot sits across the strip (B-01); at high thresholds the two slew populations give two latency peaks, assigned consistently to edge and centre (B-04, B-06, B-08). A straight-ramp estimate from the two slew values (100 mV × (1/0.935 − 1/0.715) ns/V = −33 ps) matches the 33–35 ps separation in Fig. 2.
- Triggering near the pulse onset reduces the effect (B-07, F-06).
- At 14.4 mA rail current the −100 mV histograms are single-peaked and narrower at all three positions (C-01, C-03).
- At 1.625 K the rails raise the dark-count onset and widen the plateau from about 9 to 25 µA (D-02, D-03, D-04).
- A narrower-strip simulation gives earlier, faster rises for edge events (E-01, E-02).

The event-level slew-delay plots and the two-temperature count-rate comparison are informative presentations of data.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: What the rail does to the edge-centre mismatch (C-02)

Colour-weighted mean delays read from Fig. 3c,d (about ±2 to 3 ps):

| Rail current | Fast-slew cluster | Slow-slew cluster | Fast minus slow |
|---|---|---|---|
| 0 mA | −10 ps | +5 ps | −15 ps |
| 14.4 mA | +8 ps | −7 ps | +16 ps |

The edge events move from earlier than the centre events to later, by a similar amount (+12 ps for the densest core, +17 ps with the long-delay tail). The slew values stay near 930 and 715 mV/ns, so the rail offsets the delay, not the slew difference itself. The paper says on p. 10 that the difference is only "partially mitigated"; the abstract says "minimizes". The histograms of Fig. 3a,b do lose their double peak, which supports a narrower statement: at this rail current and threshold the split is no longer resolved. No minimum is located, since only 0 and 14.4 mA are shown. The two analyses also do not quite match: Fig. 3a peaks are about 24 ps apart against 15 ps in Fig. 3c. Resolution: cluster-resolved delays against rail current from the same data as the histograms.

![Fig. 3c,d: slew rate against delay at 0 and 14.4 mA](figures/fig3cd.png)

*Compare the upper (fast, edge) cloud with the lower (slow, centre) cloud: the upper one is to the left at 0 mA and to the right at 14.4 mA. From Fig. 3c,d of Patel et al., arXiv:2609.28897v2; CC BY 4.0; cropped and resized.*

#### I-2: Headline jitter rests on an undescribed correction (A-03)

"Slew-rate-corrected" appears in the abstract, text and caption, but no procedure is given, nor an instrument response, event number, uncertainty, or (for Fig. 1b) threshold and spot position. Uncorrected widths elsewhere in the paper are about 35 ps at −20 mV, and at −100 mV about 59 ps (Fig. 2b) and 28–49 ps (Fig. 3). The arXiv listing abstract says 20.5 ps at 1550 nm; the PDF says 20.4 ps. Resolution: the algorithm, raw histograms and IRF.

#### I-3: The slew-position mapping and its generality are stated too strongly (B-02, B-10)

The spot size is not given. With the spot nominally central, Figs. 2 and 3 still show a large fast-slew population that Fig. 1d at 0 µm hardly shows, and the slew values differ between these figures (about 580 and 720 against 715 and 935 mV/ns). Distributions overlap and both edges look alike. All data are from one strip, so "micrometer-scale geometries" is not covered. Resolution: spot profile, stated conditions per panel, further widths.

#### I-4: The model is not tested against the measurement, and has no rail (E-03)

The simulation is of a 4 µm strip at about 0.5 Tc with no amplifier bandwidth; the paper says it is qualitative. It offers a candidate mechanism rather than an established origin, and the abstract's "elucidates the physical origins" drops the qualification. The separate statement that it helps explain the rail improvement has no rail simulation behind it (E-05, Minor). Resolution: runs with a rail-modified current profile, filtered by the readout response.

## 4. Minor and cosmetic points

- "Every photon absorbed" triggers a pulse: a normalized plateau does not measure that (A-02).
- "rivaling the performance of much narrower devices": no comparison values (A-04).
- The −20 mV histogram is skewed, not nearly Gaussian (B-03); growth toward the edge is shown as monotonic, not proportional (B-05).
- "counteracting the location-dependent slew rate" should read as offsetting its delay effect: the two slew values do not move (C-04).
- The model "helps explain" the rail effect only as an untested hypothesis (E-05).
- Reduced edge current is inferred, not measured (C-05); reversed-rail data are not shown (C-06).
- Ref. 14 already reported rail tuning of jitter in 20 µm WSi wires; the paper does not say so (C-07) [C-001].
- No measurement of rail heating (D-05); ref. 14 saw about 120 mK in one setup with resistive cables [C-001].
- NbTiN at 4 K (D-06) and unchanged timing tuning at high temperature (D-07) have no data.
- Ref. 22 studies a 150 nm bridge, not width scaling (F-03); ref. 26's broadening in wide strips is a calculation (F-04, abstract read only) [C-003].
- 2D mapping: both edges give the same slew, so the sign of the position is ambiguous (F-05).
- Fig. 2a caption (all pulses at centre) disagrees with its "Closer to edge" arrow; the sweep is "approximately 20 µm" in text against a 30 µm axis in Fig. 1.
- Ref. 34: the printed DOI has no record and no work of that title was found [C-015]; please check it.
- Ref. 32's printed DOI has no record; the work of that title is Phys. Rev. Applied 11, 034062 [C-008]. Ref. 41's DOI does not resolve; the registry record is doi:10.1364/OPTICAQ.497675, with a longer title (unverified beyond the record) [C-009].

## 6. References

Refs. 14 and 24 support the rail principle [C-001] [C-002]. Ref. 8 supports latency rising at lower total bias, a narrower statement than the local one it is used for [C-004]. The preprint of ref. 36 does not show the delay statement attributed to it; the published version was not opened [C-005]. Ref. 26 was read as an abstract only [C-003]. Ref. 37 anticipates position-dependent delay in simulation, with near-edge absorption slowest at low current, the opposite order [C-007].

## 7. Methods

Sound: event-level trace analysis; count-rate comparison at two temperatures and several rail currents; model parameters listed. Gaps: correction and instrument response not reported; spot size unknown; conditions missing per panel; rail timing at only one non-zero current; no heating measurement; one device; simulation code unavailable.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Cluster-resolved delay and jitter against rail current, both polarities, same conditions for histograms and traces (I-1).
2. The slew correction, raw histograms and IRF (I-2).
3. Spot-size measurement and per-panel conditions (I-3).
4. TDGL with the rail current profile and readout filtering (I-4).
5. A second width or device, and rail heating.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: saturated IDE to 1550 nm | established |
| A-03: 13.2 and 20.4 ps corrected jitter | established in part |
| B-02: position dictates slew rate | established in part |
| B-06: jitter strongly influenced by slew difference | established |
| B-10: primary mechanism of bimodal jitter in micrometre geometries | established in part |
| C-01: rail suppresses the bimodal structure | established |
| C-02: rail minimizes the latency mismatch | established in part |
| D-03: rail restores a plateau at 1.625 K | established |
| D-04: extends operating temperature | established |
| E-03: model elucidates the physical origin | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | saturated IDE | 1 | Supported | none | High |
| A-02 | every absorbed photon clicks | 2 | Partially Supported | Minor | Medium |
| A-03 | 13.2 and 20.4 ps jitter | 2 | Partially Supported | Major | High |
| A-04 | comparable to narrower detectors | 2 | Partially Supported | Minor | Medium |
| A-05 | high SNR from wide strips | 1 | Supported | none | High |
| B-01 | three groupings across the sweep | 2 | Supported | none | Medium |
| B-02 | coordinate encoded in slew rate | 2 | Partially Supported | Major | Medium |
| B-03 | bimodality with threshold | 2 | Partially Supported | Minor | High |
| B-04 | peaks assigned to edge and centre | 2 | Supported | none | Medium |
| B-05 | proportional growth toward edge | 1 | Partially Supported | Minor | High |
| B-06 | jitter strongly set by slew rate | 2 | Supported | none | Medium |
| B-07 | near-onset threshold mitigates | 1 | Supported | none | High |
| B-08 | additional jitter contribution | 2 | Supported | none | Medium |
| B-09 | PNR masking | 2 | Supported | none | Medium |
| B-10 | primary mechanism of bimodality | 2 | Partially Supported | Major | Medium |
| C-01 | rail suppresses bimodality | 2 | Supported | none | High |
| C-02 | latency mismatch minimized | 2 | Partially Supported | Major | Medium |
| C-03 | FWHM 48.8 to 28.4 ps | 2 | Supported | none | Medium |
| C-04 | slew rate counteracted | 2 | Partially Supported | Minor | High |
| C-05 | delays correlate with lower edge current | 2 | Partially Supported | Minor | Medium |
| C-06 | reversed rail amplifies separation | 2 | Unsupported | Minor | High |
| C-07 | rail tunes timing: the new capability | 2 | Partially Supported | Minor | High |
| C-08 | rail produces a more uniform profile | 1 | Supported | none | High |
| D-01 | plateau at 1.0 K | 1 | Supported | none | Medium |
| D-02 | plateau collapses at 1.625 K | 1 | Supported | none | High |
| D-03 | rail restores a plateau | 2 | Supported | none | High |
| D-04 | extends operating temperature | 2 | Supported | none | Medium |
| D-05 | rail heating within budget | 2 | Unsupported | Minor | High |
| D-06 | pathway to higher-Tc materials | 2 | Unsupported | Minor | Medium |
| D-07 | no loss of timing tuning at high temperature | 2 | Unsupported | Minor | High |
| E-01 | simulated edge events earlier and faster | 2 | Supported | none | High |
| E-02 | mechanism in the simulation | 2 | Supported | none | Medium |
| E-03 | model explains the experiment | 2 | Partially Supported | Major | Medium |
| E-04 | same behaviour expected at 20 µm | 2 | Supported | none | Low |
| E-05 | model explains rail improvement | 2 | Unsupported | Minor | High |
| F-01 | physics largely unexplored | 1 | Supported | none | Medium |
| F-02 | current crowding lowers vortex barrier | 1 | Supported | none | High |
| F-03 | non-uniformity grows with width | 1 | Partially Supported | Cosmetic | High |
| F-04 | latency mismatch broadens jitter | 2 | Partially Supported | Minor | Medium |
| F-05 | single-strip 2D mapping | 2 | Unsupported | Minor | High |
| F-06 | two-threshold readout | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Parzuchowski et al. 2026 | full_text (preprint) | confirmed |
| C-002 | Gurevich, arXiv:2602.02984 | full_text | confirmed |
| C-003 | Vodolazov et al. 2020 | abstract | confirmed |
| C-004 | Korzh et al. 2020 | full_text (preprint) | confirmed |
| C-005 | Sidorova et al. 2017 | full_text (preprint) | confirmed |
| C-006 | Renema et al. 2015 | full_text (preprint) | confirmed |
| C-007 | Vodolazov 2019 | full_text (preprint) | confirmed |
| C-008 | Allmaras et al. 2019 | full_text (preprint) | confirmed |
| C-009 | Yabuno et al. 2023 | metadata | unverified |
| C-010 | Clem and Berggren 2011 | metadata | unverified |
| C-011 | Skocpol 1976 | metadata | unverified |
| C-012 | Zhao et al. 2017 | metadata | unverified |
| C-013 | Calandri et al. 2016 | metadata | unverified |
| C-014 | Cahall et al. 2017 | metadata | unverified |
| C-015 | ref. 34 as printed | none | unverified |

## Appendix C: Limits of this review

- Ref. 26 read as abstract only; refs. 8, 14, 22, 36, 37 as preprints. Ref. 14's published version may differ. Background references were checked as records only, and correction notices on refs. 16, 27 and 37 were not read.
- Delays and widths were read from raster figures, not from data; the cluster means are colour-density weighted, so treat them as about ±2 to 3 ps (more for the tailed fast cluster at 14.4 mA). Sign reversal is also visible by eye.
- Refs. 23, 25, 27, 31, 33 and 41 were confirmed as records only, and no record was found for ref. 34 [C-009] to [C-015]; these sources are unverified, and no Major finding rests on them.
- No raw data or simulation code was available. The paper refers to no supplementary material.
