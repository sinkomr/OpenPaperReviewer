# Review of "Waveguide-integrated NbTiN single-photon detector with a 1.78 ns reset time at 532 nm"

| | |
|---|---|
| Paper | arXiv:2612.08214v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports one NbTiN nanowire detector, 20 µm long, on a SiN waveguide, measured at 532 nm. The measured performance stands: a broad count-rate plateau, at most one recorded dark count per second up to 0.81 of the switching current, a pulse decay of 1.78 ns (1.74–1.90 ns over fit windows), and a system timing jitter of 82.1 ps. Two explanations attached to these numbers are weaker than written. No loss measurement shows that coupling accounts for the low system efficiency of 2.4×10⁻⁴. And the inductance estimate does not show how much of the 1.78 ns the short wire sets. No finding is Critical. The supplement was not available.

**In plain language.** The team built a very small light detector on a chip and measured how fast and how quiet it is. Those measurements look solid. What is less certain is why it behaves this way: where most of the light is lost, and how much of its speed comes from the wire being short.

## 2. What the paper establishes

- A U-shaped nanowire on a waveguide with a grating input, into which the light was launched (A-01, A-02), with the grating period consistent with coupling at 532 nm (A-04).
- Saturated internal detection efficiency at 532 nm over a wide bias range, after dark-count subtraction (C-01, C-02, C-08).
- Dark counts at or below the 1 count/s resolution up to 0.81 of the switching current (C-03).
- A system efficiency of 2.4×10⁻⁴, recomputed from the stated power (C-04).
- A pulse decay constant of 1.78 ns, with the window dependence disclosed and a sound synthetic-pulse test of spread and selection (D-01, D-03).
- A system jitter of 82.1 ps, correctly presented as an upper bound, with the laser pulse as the largest stated term (E-01 to E-04).
- Comparison values for Ref. 7 (9.8 ns) and the 45 µm detector (1.7 ns) agree with what was read of those sources (D-10, D-11), as does the 0.87 ns value for a 20 µm wire in Ref. 32 (D-12).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The loss budget is not measured (C-05)

Only 2.4×10⁻⁴ of the incident light produces counts (−36 dB), and the abstract says this is limited mainly by coupling into the grating. No loss element is measured or estimated. The paper's argument is that the grating is mistuned for 532 nm, with simulated absorption above 99.9% and saturated internal efficiency. That makes coupling a likely large loss, but the simulation is in the missing supplement, and the paper itself says (p. 3) that separating on-chip efficiency from coupling loss needs reference structures the device does not have. A grating–waveguide–grating reference at 532 nm would settle it.

#### I-2: The inductance budget does not show how much of the decay the short wire sets (D-09)

The measured decay gives 89 nH into 50 Ω, while the estimate from the normal resistance gives at most 57 nH for the wire. At least about a third is therefore unidentified; the paper says on p. 4 that it may come from leads and readout, but the abstract and summary attribute the 1.78 ns to the short wire alone. The 57 nH itself assumes that the leads add no resistance (D-08). A decay-time measurement on two or more wire lengths with the same leads and readout would settle it.

## 4. Minor and cosmetic points

- A-02: no spot-position or polarization map shows the counts follow the grating; by the Fig. 1a distances, direct scatter onto the wire is at most a few percent of the signal.
- D-08: 1.8 kΩ per square is an upper value that assumes the leads add no resistance; Fig. 1a shows wide leads near the wire.
- D-02: 1.78 ns is a 1/e decay, not the recovery time. Assuming exponential current recovery, return from 11.0 µA to the plateau onset takes about 3.3 ns.
- E-05: a 72 ps Gaussian pulse should give a histogram about 3.5 ps narrower, and 11 ps earlier, at 73.7% detection probability; the paper reports no narrowing at ±0.6 ps. This bears on the pulse model behind the 40 ps figure.
- E-07: the 40 ps depends on an unmeasured pulse shape; ±5 ps in pulse width gives about 28–47 ps.
- E-06: the single-photon regime follows from the 1.0% detection probability, not from the constant width.
- B-02: the ±3 kΩ on the normal resistance is smaller than the departure of the data from the logistic fit.
- C-06: high on-chip efficiency is an expectation from simulation, not a measurement.
- D-07, D-13: bias independence does not exclude a readout contribution; the two reasons given for the factor of five are not measured.
- Not stated: source mode for Fig. 2, counting threshold, count rate against power, number of devices and cool-downs, power-meter uncertainty.
- Ref. 7 has a Publisher's Note (doi:10.1063/5.0054881) whose content was not read.

## 6. References

Refs. 23, 32, 33, 37, 43 and 44 support the uses checked. Ref. 7 supports the 9.8 ns value (abstract only); the device length and test wavelength were not verifiable. Records of the references that could be looked up match; several were not looked up (see the Phase 1 table).

## 7. Methods

- **Optical path and efficiency:** no calibration port, map or uncertainty.
- **Count rates against bias:** plateau analysis sound; threshold and linearity not stated.
- **Pulse analysis:** selection and fit window disclosed and tested; recovery not measured.
- **Inductance:** resistance assigned to the wire alone for sheet resistance; lead squares not stated.
- **Jitter:** system value sound; deconvolution rests on an unmeasured pulse.
- **Availability:** data on request; supplement not posted with the preprint.

## 8. What would settle the open questions

Items 1 and 2 are the smallest set that resolves the Major findings.

1. A waveguide reference structure at 532 nm, with count rate against spot position and polarization.
2. Decay time for several wire lengths, or film sheet resistance with the lead layout.
3. Inter-arrival histogram showing recovery of efficiency.
4. A measured laser pulse shape, and histogram centroids across the probability series.
5. The supplement, the counting threshold, a power series and longer dark integrations.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-02: light launched into the waveguide through the grating | established |
| C-02: saturated internal detection efficiency | established |
| C-03: dark count rate up to 0.81 Ic | established |
| C-04: system efficiency 2.4×10⁻⁴ | established |
| C-05: efficiency limited mainly by coupling | established in part |
| D-01: decay time 1.78 ns | established |
| D-09: short wire gives the 1.78 ns | established in part |
| D-10: one-fifth of Ref. 7 | established |
| E-01: system jitter 82.1 ps | established |
| E-02: upper bound on detector jitter | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Device geometry | 1 | Supported | none | High |
| A-02 | Counted photons arrive through the waveguide | 2 | Supported | none | Medium |
| A-03 | Simulated 34 dB attenuation | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Grating phase matching at 13.5° | 1 | Supported | none | Medium |
| A-05 | Emitter band | 1 | Supported | none | Medium |
| B-01 | Switching and retrapping currents | 1 | Supported | none | High |
| B-02 | Normal-state resistance and midpoint temperature | 1 | Partially Supported | Minor | High |
| B-03 | Midpoint as a lower bound | 1 | Supported | none | Medium |
| B-04 | Fit of switching current against temperature | 1 | Supported | none | High |
| C-01 | Plateau onset bias | 1 | Supported | none | High |
| C-02 | Saturated internal detection efficiency | 2 | Supported | none | High |
| C-03 | Dark count rate up to 0.81 Ic | 2 | Supported | none | Medium |
| C-04 | System detection efficiency | 2 | Supported | none | Medium |
| C-05 | Cause of the low system efficiency | 2 | Partially Supported | Major | Medium |
| C-06 | High on-chip detection efficiency | 2 | Unsupported | Minor | High |
| C-07 | Behaviour at 4.5 K | 1 | Cannot Evaluate | Minor | Medium |
| C-08 | Dark-corrected plateau | 1 | Supported | none | High |
| D-01 | Pulse decay time of 1.78 ns | 2 | Supported | none | High |
| D-02 | Reset time as recovery of the detector | 2 | Partially Supported | Minor | High |
| D-03 | Pulse-to-pulse spread and selection bias | 1 | Supported | none | Medium |
| D-04 | Decay time against bias | 1 | Cannot Evaluate | Minor | Medium |
| D-05 | Total series inductance | 1 | Supported | none | High |
| D-06 | Estimated kinetic inductance | 1 | Supported | none | Medium |
| D-07 | Bias independence supports kinetic-inductance limit | 2 | Partially Supported | Minor | Medium |
| D-08 | Sheet resistance of 1.8 kΩ per square | 2 | Partially Supported | Minor | Medium |
| D-09 | Short nanowire gives the 1.78 ns reset | 2 | Partially Supported | Major | Medium |
| D-10 | One-fifth of the Ref. 7 decay time | 1 | Supported | none | Medium |
| D-11 | Comparison with a 45 µm detector | 1 | Supported | none | High |
| D-12 | Comparison with the Ta2O5 device | 1 | Supported | none | High |
| D-13 | Why the decay time is one-fifth for a wire 15 times shorter | 2 | Unsupported | Minor | Medium |
| E-01 | System jitter | 2 | Supported | none | High |
| E-02 | Upper bound on detector jitter | 1 | Supported | none | High |
| E-03 | Laser pulse as largest contribution | 1 | Supported | none | Medium |
| E-04 | Jitter against bias | 1 | Supported | none | High |
| E-05 | No first-photon narrowing at 73.7% detection probability | 2 | Unsupported | Minor | Medium |
| E-06 | Single-photon regime shown by constant width | 1 | Partially Supported | Minor | High |
| E-07 | About 40 ps after removing the pulse | 2 | Partially Supported | Minor | Medium |
| F-01 | Relevance for on-chip time-resolved detection | 1 | Supported | none | Medium |
| F-02 | Similar timing expected at 585 nm | 1 | Supported | none | Medium |
| F-03 | Prior NbTiN performance | 1 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Wolff et al., Appl. Phys. Lett. 118, 154004 (2021) | abstract | corrected |
| C-002 | Publisher's Note to C-001 | metadata | unverified |
| C-003 | Wolff et al., Sci. Rep. 10, 17170 (2020) | full_text | confirmed |
| C-004 | Martinelli et al., arXiv:2506.07029 | full_text | confirmed |
| C-005 | Li et al., arXiv:2511.22765 | full_text | confirmed |
| C-006 | Kerman et al., arXiv:physics/0510238 | full_text | confirmed |
| C-007 | Annunziata et al., arXiv:1007.4187 | full_text | confirmed |
| C-008 | Schuck et al., arXiv:1302.0786 | full_text | confirmed |
| C-009 | Kozorezov et al., arXiv:1702.02813 | abstract | confirmed |
| C-010 | Korzh et al., arXiv:1804.06839 | abstract | confirmed |
| C-011 | Mendelson et al., ACS Nano 13, 3132 (2019) | abstract | confirmed |
| C-012 | Zichi et al., Opt. Express 27, 26579 (2019) | abstract | confirmed |
| C-013 | Esmaeil Zadeh et al., ACS Photonics 7, 1780 (2020) | abstract | confirmed |
| C-014 | Nb(x)Ti(1-x)N film study, arXiv:2210.15215 | full_text | corrected |

## Appendix C: Limits of this review

- The supplementary material (Secs. I–III, VII; Figs. S1–S10; Table S1) was not available, so A-03, C-07 and D-04 could not be judged, and E-05 rests on numbers quoted in the text.
- The full text of Ref. 7 and the Publisher's Note to Ref. 7 were not reached.
- Sources marked abstract in Appendix B were not read in full.
- Raw data were not available. The first-photon and stray-light estimates are this review's calculations under the stated assumptions.
