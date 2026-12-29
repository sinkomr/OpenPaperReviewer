# Review of "Efficient antennas for graphene-based sub-terahertz detectors: slots versus bow-ties"

| | |
|---|---|
| Paper | arXiv:2612.17950v1 |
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

The paper compares two graphene rectifiers on an H-shaped slot antenna with one on a bow-tie, under the same optics, and reports up to 50 times more photovoltage from the slot devices. The measured ratio stands as a statement about these three devices. The explanation is weaker than written. The rectifiers differ besides their antennas, and the electromagnetic model does not reproduce the measured ratio at equal frequency: at 160 GHz it gives 2.1 and 1.2 where the data give about 40 and 10, and below about 145–157 GHz it predicts that the bow-tie should win. The attribution of the advantage to directivity, and the statement that the slot design is experimentally validated, therefore hold only in narrower form.

**In plain language.** The authors built tiny radiation detectors with two kinds of antenna and saw that one kind gave a much bigger signal. The bigger signal is real in their data. It is not yet clear how much of it comes from the antenna, because the detectors also differ in other ways and the computer model does not match the measurements well.

## 2. What the paper establishes

- Three lens-coupled graphene devices give a zero-bias voltage under sub-THz illumination, with one sign over a beam scan (A-02, B-01, B-02, B-05, B-06).
- With the same source, lens and housing, slot device #1 gave about 26–40 times (band median, 140–200 GHz; spikes higher) and slot device #2 up to about 10 times the photovoltage of the bow-tie device (B-03, B-10, B-11). Taking ratios at equal illumination is a sound way to remove the source spectrum, and the plotted ratios agree with the plotted traces.
- The simulated impedances show that mismatch alone cannot account for the measured ratios (D-01, C-01, C-02, C-04).
- The sample resistances and geometry are as described (A-03, A-05, A-07, A-08, A-09); the simulated maxima and directivities are as quoted within rounding (C-06, C-08); the background statement on bandwidth and matching holds (E-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The model does not reproduce the measurement (C-09)

The text compares a simulated maximum of 38 and 22 at 190 GHz with measured values of 50 and 10 at 160 GHz and calls the agreement satisfactory. Compared at the same frequency (values digitized from the vector figures, about ±5%):

| Frequency (GHz) | #1/#3 measured | #1/#3 simulated | #2/#3 measured | #2/#3 simulated |
|---|---|---|---|---|
| 120 | 5.4 | 0.19 | 1.6 | 0.078 |
| 140 | 26 | 0.65 | 8.3 | 0.30 |
| 160 | 40 | 2.1 | 10 | 1.2 |
| 170 | 37 | 5.8 | 8.8 | 3.7 |
| 180 | 30 | 12.5 | 6.8 | 7.8 |
| 190 | 33 | 38 | 6.3 | 22 |

From 145 to 200 GHz the measured #1 ratio stays at about 30–40 and the #2 ratio falls from about 11 to 5, while the simulated #1 ratio climbs about fortyfold up to 190 GHz. The paper states two simplifications of the model, but still concludes that the design is validated.

![Measured and simulated slot to bow-tie ratios on common axes](figures/model_vs_measured.png)

*What to look at: solid (measured) against dashed (simulated) curves of one colour. Redrawn from the vector paths of Fig. 2C and Fig. 3C of Gershtein et al., arXiv:2612.17950v1; the two panels are overlaid on common axes over 100–200 GHz.*

A simulation with the lens, finite substrate, doped silicon, readout line and contact capacitance, compared frequency by frequency, would resolve it.

#### I-2: The antennas are not the only difference, so the cause of the advantage is not isolated (A-04, D-02)

Devices #2 and #3 share the single-wedge design, so for that pair the antennas are the only evident design difference, though resistance and channel still differ. Across all three devices, more differs. Sample #1 has multiple wedges and the others one (Fig. 1 caption), channel shapes differ, #1 has a broken gate oxide, and resistances and gate settings differ. The two slot devices, on the same antenna, differ by about 3–6 times; the model gives 1.5–1.8 from 160 to 200 GHz (at most 2.4 over 100–200 GHz). No pair has the same resistance ratio (4.8 and 6.3 for the one compared, though their mismatch factors are close). In the model at 170 GHz, directivity (3.1 times) and mismatch (1.2 times) give 3.8, against 8.8 measured. What stands: the simulation favours the slot through directivity near 170 GHz. What is not shown: that this causes the measured advantage.

#### I-3: The slot design is not yet validated (D-03)

No antenna impedance or pattern is measured, no responsivity is given, and there is one bow-tie device. The paper says its slot chip carries the readout sections used in an earlier study, whose layout looks the same. That study shows the responsivity largest near 130–150 GHz and a calculated resonance near 130 GHz [C-001]; this paper simulates it at 170 GHz and does not discuss the difference. The two measured spectra are not like for like (this paper's are not divided by source power), and whether the device or dimensions are identical is not stated. What stands: two rectifiers in this slot layout gave much larger signals than one bow-tie device.

## 4. Minor and cosmetic points

- C-03: at 170 GHz the plotted slot reactance is about +260 Ω, not zero; it crosses zero near 182 GHz.
- C-05: Eq. (1) gives the bow-tie about 17% below detector #2, not 25%.
- B-04: the smoothed enhancement does peak broadly near 160 GHz, but that is not the resonance: the paper gives 160, 170 and 175 GHz, and the simulated reactance crosses zero near 182 GHz.
- A-04 (part of I-2) holds at most for the #2 and #3 pair, by design.
- A-01: freedom from parasitic capacitance is asserted; a roughly 1 mm² pad over 300 nm oxide would be of order 0.1 nF to the back gate (estimate).
- A-06: the cited preprint states no 50 Ω line design in its main text.
- B-07, B-08: no repeat sweep is shown; the ripple is largely common to the devices and has a 5 GHz component that lens standing waves could also produce.
- B-09: responsivity spectra are deferred to a supplement that is not available.
- C-07: radiation patterns are not shown; directivity along the normal favours the slot above about 137 GHz and below about 121 GHz, but not in between (nor in a narrow dip near 104 GHz).
- D-04: the photothermoelectric mechanism is assumed, not tested. D-05: other materials are an outlook.
- E-02: the cited work attributes the bandwidth trade-off to the antenna cavity, not to capacitive elements [C-002].
- E-03: no bow-tie comparison, as stated, but one cited nanogap study does compare a narrow with a wide capacitively coupled dipole [C-003].
- E-04: the cited work supports the role of impurity density, not of mobility [C-005]; the second source was read as an abstract only.
- E-05 (cosmetic): the cited device has two contact metals, not a Schottky junction.
- Scan maps have larger amplitudes than the spectra and one is negative. Their colour ranges put #1 and #2 at only about 11 and 4 times the bow-tie device (against about 40 and 10 in the spectra near 160 GHz); frequency, gate voltage and sign convention should be stated.

## 6. References

Supports the use: 12; 16 for the modulation bandwidth and the existence of a trade-off. Supports in part: 13, 15, 26 (preprint), 29. Contradicts the use: 16 for the capacitive cause. Could not access: 28 (abstract only). References not on the reading list were checked for their records only, or not at all (Phase 1).

## 7. Methods

Sound: common optics, lens and housing; ratio measurement; factorizing coupling into mismatch and directivity. Gaps: one bow-tie device with a different rectifier; no uncertainty, repeat or responsivity; an antenna model without the lens or a finite substrate and not matching the data; an untested rectification mechanism; no supplement, simulation details or deposited data.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Nominally identical rectifiers on slot and bow-tie antennas, several of each, at matched resistance, with calibrated responsivity and repeat sweeps (I-2, I-3).
2. A full-structure simulation including lens, substrate and readout, compared with the data at each frequency (I-1).
3. Gate and power dependence of the photovoltage, especially for the device with broken oxide.
4. The supplementary section with P(f) and the responsivity spectra.
5. A statement of how the slot device relates to that of reference 15.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: H-shaped slot antenna with a central rectifier | established |
| B-03: up to 50 times the bow-tie photovoltage | established |
| D-01: radiation resistance explains only part | established |
| D-02: slot wins at equal resistance ratio because of directivity | established in part |
| D-03: slot design experimentally validated | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No parasitic capacitance | 2 | Unsupported | Minor | Medium |
| A-02 | H-shaped slot design | 1 | Supported |  | High |
| A-03 | Sample stack | 1 | Supported |  | Medium |
| A-04 | Antennas as the only difference | 2 | Partially Supported | Major | Medium |
| A-05 | Bow-tie dimensions | 1 | Supported |  | Medium |
| A-06 | 50 Ω readout line | 1 | Partially Supported | Minor | Medium |
| A-07 | Sample #1 resistance | 1 | Supported |  | Medium |
| A-08 | Sample #2 resistance | 1 | Supported |  | High |
| A-09 | Sample #3 resistance | 1 | Supported |  | High |
| B-01 | Sign retention | 1 | Supported |  | Medium |
| B-02 | Internal asymmetry | 1 | Supported |  | Medium |
| B-03 | Up to 50 times the bow-tie photovoltage | 2 | Supported |  | High |
| B-04 | Largest enhancement near 160 GHz | 2 | Partially Supported | Minor | High |
| B-05 | Bow-tie spectrum flatness | 1 | Supported |  | High |
| B-06 | Peaks at 175 and 250 GHz | 1 | Supported |  | High |
| B-07 | Reproducibility of the ripple | 1 | Unsupported | Minor | High |
| B-08 | Origin of ripple in BWO power | 1 | Partially Supported | Minor | Medium |
| B-09 | Responsivity spectra | 1 | Cannot Evaluate | Minor | High |
| B-10 | Slot above bow-tie over most of the band | 2 | Supported |  | High |
| B-11 | Detector #2 about ten times #3 | 2 | Supported |  | High |
| C-01 | Matching condition | 1 | Supported |  | High |
| C-02 | Bow-tie impedance | 1 | Supported |  | High |
| C-03 | Slot resonance at 170 GHz | 1 | Contradicted | Minor | High |
| C-04 | Resistance ratios | 1 | Supported |  | High |
| C-05 | Expected 25% difference from matching | 1 | Partially Supported | Minor | High |
| C-06 | Directivities at 170 GHz | 1 | Supported |  | Medium |
| C-07 | Anisotropy toward the substrate | 2 | Partially Supported | Minor | Medium |
| C-08 | Simulated maxima | 2 | Supported |  | High |
| C-09 | Model–experiment agreement | 2 | Contradicted | Major | High |
| D-01 | Radiation resistance explains only part | 2 | Supported |  | Medium |
| D-02 | Directivity as the cause at equal resistance ratio | 2 | Partially Supported | Major | Medium |
| D-03 | Experimental validation of the slot design | 2 | Partially Supported | Major | Medium |
| D-04 | Photothermoelectric mechanism | 2 | Unsupported | Minor | Medium |
| D-05 | Applicability to other materials | 1 | Unsupported | Minor | Medium |
| E-01 | Bandwidth and matching problem | 1 | Supported |  | Medium |
| E-02 | Capacitive trade-off | 1 | Contradicted | Minor | High |
| E-03 | No comparison in nanogap studies | 1 | Partially Supported | Minor | Medium |
| E-04 | Earlier antenna comparisons | 1 | Partially Supported | Minor | Medium |
| E-05 | Origin of graphene photovoltage | 1 | Partially Supported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | E. I. Titova et al., Graphene Zero-Bias Sub-Terahertz Turnkey Detector with Above 43 GHz Bandwidth, arXiv (2026) | full_text | confirmed |
| C-002 | K. P. Soundarapandian et al., High-speed graphene-based sub-terahertz receivers enabling wireless communications for 6G and beyond, Nature Communications 17, 2627 (2026) | full_text | confirmed |
| C-003 | F. Joint et al., Terahertz Antenna Impedance Matched to a Graphene Photodetector, ACS Applied Electronic Materials 6, 4819 (2024) | full_text | confirmed |
| C-004 | D. Vizbaras et al., Optimization of terahertz detectors based on graphene field effect transistors by high impedance antennae, Lithuanian Journal of Physics 62, 254 (2022) | abstract | confirmed |
| C-005 | M. Asgari et al., Chip-Scalable, Room-Temperature, Zero-Bias, Graphene-Based Terahertz Detectors with Nanosecond Response Time, ACS Nano 15, 17966 (2021) | full_text | confirmed |
| C-006 | S. Castilla et al., Fast and sensitive terahertz detection using an antenna-integrated graphene pn junction, Nano Letters 19, 2765 (2019) | full_text | confirmed |
| C-007 | X. Cai et al., Sensitive room-temperature terahertz detection via the photothermoelectric effect in graphene, Nature Nanotechnology 9, 814 (2014) | full_text | confirmed |
| C-008 | E. Javadi et al., Sensitivity of Field-Effect Transistor-Based Terahertz Detectors, Sensors 21, 2909 (2021) | full_text | confirmed |
| C-009 | D. F. Filipovic, S. S. Gearhart, G. M. Rebeiz, Double-slot antennas on extended hemispherical and elliptical silicon dielectric lenses, IEEE Transactions on Microwave Theory and Techniques 41, 1738 (1993) | abstract | confirmed |
| C-010 | Publisher Correction notice to Lara-Avila et al., Nature Astronomy (2019) | metadata | unverified |

## Appendix C: Limits of this review

- Supplementary Information: not supplied and not found; B-09 cannot be judged.
- Values were digitized from the figures; no raw data were available. No simulation was rerun.
- Reference 28 was read as an abstract only (publisher host refused by the session's network settings); the Filipovic benchmark as an abstract only.
- References 12, 13 and 26 were read as preprints.
- The correction notice on reference 21 was not opened (publisher page unavailable when tried); no claim rests on it.
- Reference 27, one of the three studies behind E-03, was not opened.
- Several references without identifiers were not checked.
