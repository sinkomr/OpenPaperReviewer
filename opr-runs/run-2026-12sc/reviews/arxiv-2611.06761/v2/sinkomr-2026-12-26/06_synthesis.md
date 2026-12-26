# Review of "Near-Quantum-Limited Readout for the Princeton Axion Search using a sub-GHz Kinetic Inductance Traveling Wave Parametric Amplifier"

| | |
|---|---|
| Paper | arXiv:2611.06761, v2 |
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

The paper reports gain, noise and axion-search tests of a TiN kinetic-inductance traveling-wave amplifier below 1 GHz. The measurements support a tunable amplifier with gain above 30 dB over much of 380–760 MHz and a chain noise of about 3 added quanta over most of 300–700 MHz, little changed up to 50 mK. The summary statements are wider than the plotted data: gain is about 22–28 dB at 300–380 MHz, noise exceeds 3.5 quanta near 300, 580 and 700 MHz, and with the input circulator the noise is under the adopted axion-search target only from about 367 to 457 MHz. That last point matters most, because the conclusion says the set-up meets the Princeton Axion Search requirement.

**In plain language.** The team built and tested a very sensitive radio amplifier for frequencies where good ones are scarce, and it works well. Some summary numbers hold over a narrower range of frequencies than the text suggests. In the configuration closest to the planned dark-matter experiment, it meets the noise goal over only part of the planned frequency range.

## 2. What the paper establishes

- A tunable gain band reaching above 30 dB, with about 0.3–0.5 µW of pump power (B-03), ripple of about 2 MHz period (B-06, B-07) and output compression near −50 dBm (B-09, data not shown).
- Added noise of about 2.5–3.5 quanta over most of the band, with three pump settings covering 390–480 MHz at or below about 3.1 quanta (C-03), falling to a floor near 2.5 with pump power (C-04).
- Noise unchanged to 50 mK and about 0.6 quanta higher at 100 mK, as expected from idler photons (E-01, E-02).
- No measurable change with a µ-metal shield against Earth's field (E-04).
- An input circulator roughly doubles the noise (E-07).

Methods done well: true gain against a through line rather than on/off gain; a many-point temperature-swept source; a shield comparison with a recooling through the transition; an explicit statement that losses before the device count against it.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The axion-search requirement is shown only over part of the band, and its target lacks support (E-08, E-09)

Fig. 6 shows the circulator composite at or below 7.5 quanta over 367–457 MHz at 50 mK (about 366–457 at 10 mK), about 8–9 quanta at 460 MHz and above 15 by 475 MHz. The paper gives the axion search as 200–500 MHz and its first cavity as 390–480 MHz. Only the 1.3 and 1.325 GHz pumps were measured with the circulator. Footnote 87 supports the target with a 150 mK "amplifier noise target" from Chakrabarty et al.; in the arXiv version of that work 150 mK is the temperature of the ADMX cavity, and the total noise temperature is about 300 mK. The study assumes a detector noise no larger than the cavity temperature, which is not a reported amplifier target. No derivation of 7.5 quanta is given. What would resolve it: circulator data with more pump settings over at least 390–480 MHz, a requirement derived from the scan plan, and a conclusion stating the interval where it is met.

#### I-2: The abstract's gain and noise ranges are wider than Figs. 1 and 3 show (B-01, C-01)

Over 300–380 MHz the composite gain is about 22–28 dB, against "300-700 MHz, with gain exceeding 30 dB" (the sentence can be read as peak gain; the conclusion words it that way). The composite noise over 300–700 MHz has a median of 3.0 and lies within 2.5–3.5 quanta for 89 % of points, but reaches 4.9 near 300 MHz, 3.9 near 580 MHz and 3.7 near 700 MHz (4.4 by 710 MHz, just past the band). Sec. IV D 1 notes a coverage gap near 580 MHz, but the abstract and conclusion do not carry that exception. Values were read from the vector data of the figures. What would resolve it: state the intervals, or the median and maximum.

## 4. Minor and cosmetic points

- B-02: "exceeding 30 dB at frequencies above 380 MHz" has dips to 27–29 dB and fails above about 760 MHz.
- A-02: the preprint of Oakes et al. gives a 19.2 MHz JPA bandwidth, not 8 MHz; the published version was not read.
- B-08: Table V of Howe et al. is not in the preprint; the published article carries a correction not read here.
- B-12: cross-cryostat reproducibility is one unshown comparison on another device.
- B-13: the 1 dB gain uncertainty does not sample the through-line substitution.
- C-05: device and input-path insertion loss should be listed among causes of excess noise. Cold passive loss alone would need 4.8 dB to give 2.5 quanta (N = 1/η − 1/2), so it is probably part, not all.
- D-01: thermometry error is common to all points; the resistance-to-temperature conversion is not stated.
- D-02: network-analyzer drift does not constrain spectrum-analyzer linearity.
- E-10: the 365 MHz feature is attributed to interference without a test.
- F-03: the cable improvement is not isolated or quantified.
- Not tied to a claim: signal gain during the noise runs is not given; the measured circulator noise (5.6 quanta) exceeds what 1.3–2 dB of insertion loss predicts (4.0–4.7); the paper does not compare its noise with the predecessor's lower figure (about 2 quanta, 500–800 MHz); the combiner part number is printed two ways; no data or code statement.

## 6. References

Faramarzi et al. supports the device description and compression comparison. Eom et al., Janssen et al., Boutan et al. and Malnou et al. support their uses. Howe et al. supports the shielding remark; its Table V could not be checked. Oakes et al. supports the compression point but not, in the preprint, the bandwidth. Chakrabarty et al., as read in preprint, does not support the 150 mK amplifier target.

## 7. Methods

Calibration by swept source and a through-line gain reference are sound. The gaps are an unmeasured input path, no signal gain at noise operating points, a per-point treatment of common calibration errors, an analyzer term borrowed from another instrument, band summaries tighter than the composites, and no data statement.

## 8. What would settle the open questions

1. Circulator noise over 390–480 MHz (ideally 200–500) with a derived target. This and item 2 resolve both Major issues; there are no Critical ones.
2. Restate gain and noise ranges with intervals and extrema.
3. Measure cold insertion loss from source to amplifier input and across the amplifier.
4. Report signal gain at each noise operating point.
5. Refit with a coherent temperature-calibration offset; step-attenuator linearity test.
6. Noise in an applied millitesla field; show the shield-residual and drift traces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: 300–700 MHz with gain above 30 dB | established in part |
| B-03: pump power of a few hundred nanowatts | established |
| C-01: 2.5–3.5 quanta system noise | established in part |
| C-08: near-quantum-limited readout | established |
| E-01: modest noise rise to 100 mK | established |
| E-04: unaffected by Earth's field | established |
| E-08: meets PXS DFSZ requirement with circulator | established in part |
| F-01: versatile sub-GHz tool | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sub-GHz amplifiers are less developed | 1 | Supported | none | Medium |
| A-02 | JPA bandwidth and compression point from Oakes et al. | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | What the predecessor reported | 1 | Supported | none | High |
| A-04 | Idler occupation at 100 mK | 1 | Supported | none | High |
| A-05 | Gain needed to overcome HEMT noise | 1 | Supported | none | Medium |
| A-06 | Lower pump power than early KI-TWPAs | 1 | Supported | none | High |
| B-01 | Operating band and gain in the abstract | 2 | Partially Supported | Major | High |
| B-02 | Gain above 30 dB at all frequencies above 380 MHz | 2 | Partially Supported | Minor | High |
| B-03 | Pump power of 300–500 nW | 1 | Supported | none | Medium |
| B-04 | Pump heating of the mixing chamber | 1 | Supported | none | Medium |
| B-05 | 3 dB bandwidth above 10 % | 1 | Supported | none | Medium |
| B-06 | Ripple spacing and phase velocity | 1 | Supported | none | High |
| B-07 | Composite ripple of ±1.5 dB | 1 | Supported | none | Medium |
| B-08 | Comparison with prior TWPAs through Table V of Howe et al. | 1 | Cannot Evaluate | Minor | Low |
| B-09 | Compression point | 2 | Supported | none | Medium |
| B-10 | Short-term gain drift | 1 | Supported | none | Medium |
| B-11 | Larger shifts between cooldowns | 1 | Supported | none | Medium |
| B-12 | Gain reproducible across cryogenic systems | 2 | Partially Supported | Minor | Medium |
| B-13 | 1 dB uncertainty on true gain | 2 | Partially Supported | Minor | Medium |
| C-01 | System noise of 2.5–3.5 quanta | 2 | Partially Supported | Major | High |
| C-02 | Noise reproducible at 5 % | 2 | Supported | none | Medium |
| C-03 | Three tuning steps cover 390–480 MHz | 2 | Supported | none | High |
| C-04 | Noise floor with rising pump power | 1 | Supported | none | High |
| C-05 | Where the noise above the quantum limit comes from | 2 | Partially Supported | Minor | Medium |
| C-06 | Reference plane at the VTS output | 1 | Supported | none | High |
| C-07 | No heating–cooling hysteresis | 1 | Supported | none | Medium |
| C-08 | "Near-quantum-limited" readout | 2 | Supported | none | Medium |
| D-01 | Noise uncertainty of 0.25–0.33 quanta | 2 | Partially Supported | Minor | Medium |
| D-02 | Analyzer amplitude uncertainty taken from gain drift | 1 | Unsupported | Minor | High |
| D-03 | Residual photons from warmer stages | 1 | Supported | none | Medium |
| D-04 | Quality of the linear fits | 1 | Supported | none | Medium |
| E-01 | Noise rises only modestly up to 100 mK | 2 | Supported | none | High |
| E-02 | The rise matches idler thermal noise | 2 | Supported | none | Medium |
| E-03 | Shielded minus unshielded residual | 1 | Supported | none | Medium |
| E-04 | Noise unaffected by Earth's field | 2 | Supported | none | Medium |
| E-05 | Gain at 1.5 mT on a similar device | 2 | Supported | none | Medium |
| E-06 | Kinetic-inductance amplifiers tolerate field | 1 | Supported | none | High |
| E-07 | A circulator about doubles the noise | 2 | Supported | none | High |
| E-08 | The set-up meets the PXS requirement for DFSZ sensitivity | 2 | Partially Supported | Major | High |
| E-09 | Source of the 150 mK target | 2 | Unsupported | Major | Medium |
| E-10 | The 365 MHz feature is interference | 1 | Unsupported | Minor | Medium |
| F-01 | A versatile tool for sub-GHz measurements | 2 | Supported | none | Medium |
| F-02 | Extending the range down to 300 MHz | 2 | Supported | none | High |
| F-03 | In-house cables improved performance | 1 | Partially Supported | Minor | Medium |
## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Faramarzi et al., arXiv:2406.00530 | full_text | confirmed |
| C-002 | Chakrabarty et al., arXiv:2303.07116 | full_text | confirmed |
| C-003 | Howe et al., arXiv:2507.07706 | full_text | confirmed |
| C-004 | Janssen et al., arXiv:2509.15043 | full_text | confirmed |
| C-005 | Boutan et al., arXiv:2608.25328 | full_text | confirmed |
| C-006 | Oakes et al., arXiv:2203.06608 | full_text | confirmed |
| C-007 | Malnou et al., arXiv:2312.14900 | full_text | confirmed |
| C-008 | Eom et al., arXiv:1201.2392 | full_text | confirmed |

## Appendix C: Limits of this review

- Published versions of the sources were not opened; all were read as arXiv versions, several only in the relevant sections. E-09 and A-02 rest on preprints.
- The correction to Howe et al. (2026-06-01) was not read; Table V was not seen.
- References [47], [48], [51], [52] (datasheets), [65], [66], [82], [83], [86] were not opened.
- No underlying data are available; curve values come from the vertices of the PDF's vector figures. The Fig. 7 refit uses points read by eye.
- The paper's benchmark for near-quantum-limited devices was not surveyed beyond the sources above.
