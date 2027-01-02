# Review of "Photoresponse properties of single-crystalline thick film based on high-entropy topological insulator (Bi3/4Sb1/4)2(Te2/5Se2/5S1/5)3"

| | |
|---|---|
| Paper | arXiv:2609.18771v1 (journal version: Materials Letters 402, 139293; not opened) |
| Notices on the paper | none found (arXiv listing; Crossref and OpenAlex records of the journal DOI) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a melt-grown, cleaved flake of a five-element tetradymite and its current response to chopped white light at zero bias. The flake and its response are shown: a c-axis-oriented crystal, a light-correlated current that is nearly linear in intensity, and a responsivity of about 8.5 mA/W (quoted as ~8.7). The interpretation and the headline figure of merit are not shown. Nothing identifies the response as photovoltaic, and a thermal (photothermoelectric) origin is not tested. The detectivity of about 10^9 Jones counts only dark-current shot noise. No measurement on this composition shows it is a topological insulator. The most important single reason is that the data in the paper are consistent with a small thermoelectric voltage in a low-resistance crystal.

**In plain language.** Shining light on this crystal does change the current through it. The paper does not show why. It may simply be that the light warms one end slightly. The quoted sensitivity to very weak light leaves out the main noise source such a device is expected to have, so it may be far too optimistic.

## 2. What the paper establishes

- **A sample (A-03, A-04).** The synthesis route is described in usable detail. The main powder XRD peaks index to R-3m with about the quoted lattice parameters, and the cleaved face shows only (00l) reflections (A-04, Supported).
- **A light response (D-01, C-03, E-06).** Twelve on/off cycles at six intensities follow the light, and repeats agree to about 1-2 µA.
- **Near-linear scaling (C-04, E-02).** A fit to digitised points gives θ = 0.98 ± 0.01, and responsivity varies by only about 4 %.
- **Responsivity (E-01).** The net currents of Fig. 2(b) divided by intensity and the 4 × 2 mm² face reproduce Fig. 3: 8.3-8.7 mA/W, mean 8.5.
- **Room-temperature transport (B-04).** n-type, 4.84×10^18 cm⁻³, 542 cm²/Vs, 23.8 µΩ·m, mutually consistent.
- **Prior work (B-02).** The cited study of a neighbouring composition reports weak antilocalisation (abstract read).

Showing the raw current-time trace, not only derived numbers, lets a reader check much of the analysis.

## 3. Main problems

Labels: **fact** (from the paper or an opened source), **calculation**, **hypothesis**.

### 3.1 Critical

#### I-1: The photovoltaic, photocarrier mechanism is not shown (D-02, D-03, E-07; C-05, Major)

**Fact:** the device is one uniform flake with two glued contacts described as ohmic, at zero bias (p. 3). No junction or asymmetry is described. A photovoltaic signal needs a built-in field; a temperature difference between two contacts also drives a zero-bias current [C-001]. **Fact:** the paper's own ref. [8] describes a self-biased Bi2SeTe2 detector "driven by the photothermoelectric effect" [C-005, abstract only].

**Calculation:** R_flake = ρL/(wt) = 0.48 Ω, so the 7-41 µA net signal corresponds to 3-20 µV if the flake dominates the device resistance, which is not reported. For an assumed Seebeck coefficient of 100 µV/K this is a 0.03-0.2 K difference between contacts. The estimate scales as R_dev/|S|: a 100 Ω device would need 7-41 K with the same S, which would disfavour a purely thermal origin.

**Hypothesis:** the signal is mainly photothermoelectric. Assumptions: low contact resistance, unequal heating or unequal contacts. It would be falsified if the sign and size did not change as a focused spot moves from one contact to the other, and if the response time stayed the same when the thermal anchoring changed.

Linearity in intensity (θ≈0.98) does not discriminate, since absorbed heat is also linear. The 100 s and 75 s response times fit heating at least as well as traps (C-07). With the mechanism open, and no open-circuit voltage, efficiency or noise data, "promising material for photovoltaic applications" is not supported.

#### I-2: The detectivity is not a measured or complete noise figure (E-04)

**Fact:** D = R√(S/2eI_dark) includes only shot noise of the dark current, and no noise spectrum is reported. **Calculation** (300 K, 13 µA): Johnson noise exceeds this shot noise for any device resistance below 4 kΩ.

| Device resistance | D* (Jones) |
|---|---|
| 0.48 Ω | 1.3×10⁷ |
| 5 Ω | 4.3×10⁷ |
| 50 Ω | 1.3×10⁸ |
| 500 Ω | 4.0×10⁸ |
| 5 kΩ | 9.0×10⁸ |
| 50 kΩ | 1.16×10⁹ |

D* = R√S / √(4kT/R_dev + 2eI_dark), with R = 8.66 mA/W and S = 0.08 cm². These are upper values: 1/f and readout noise would lower them. The trace in Fig. 2(a) shows noise of order 1 µA (read from the plot), far above shot noise for any plausible bandwidth; part of it may come from the electronics. Reporting R_dev and the noise current density would settle the value.

#### I-3: Topological-insulator character is not shown (B-01)

**Fact:** p. 2 says the composition "can be reasonably assumed to be TI" from a different Bi/Sb ratio; title, abstract and conclusion then call it one. Ref. [7] reports weak antilocalisation on that other composition [C-006], which suggests but does not prove topological surface states even there.

**Fact and calculation (B-03, Contradicted, rated Minor because no result or conclusion uses it):** the 0.1 mm flake is about 100,000 quintuple layers thick and is not a 2D system. Table S1 gives a sheet conductance t/ρ = 4.2 S ≈ 1.1×10^5 e²/h; surface channels of even hundreds of e²/h would be of order 0.1 % of it. Surface-sensitive spectroscopy or thickness-dependent transport would settle the question.

### 3.2 Major

#### I-4: "High-entropy" does not meet the paper's own definition (A-01)

**Fact:** p. 1 requires five or more elements "competing for the same position in crystal lattice". Here two share the cation site and three the anion site. **Calculation** (random mixing per sublattice): 0.86 R per atom; 1.53 R only if all five shared one lattice. "Multicomponent tetradymite solid solution" is established.

#### I-5: The headline current needs restating (C-02)

**Fact:** "~20 to ~55 µA" is the total current under light, including a 12-16 µA dark level. The net photocurrent in Fig. 2(b) is 6.9 to 41.0 µA (digitised, ±0.3). **Calculation:** the net signal rises 5.9 times, not 2.75. The text on p. 4 defines the net quantity and uses it for R, but the abstract does not make the distinction.

## 4. Minor and cosmetic points

- The dark current of 12-16 µA at zero bias is not explained (I-1).
- Responsivity (E-01, Supported): the six points of Fig. 3 average 8.52 mA/W and none exceeds the "average" of 8.7 quoted. One device, pulses that end before saturation, and no stated power calibration or uncertainty.
- A 0.1 mm flake is not a 2D system (B-03; I-3).
- D(P) shape: inverting Fig. 3 gives dark currents of 12.8-17.6 µA, so its minimum is dark-baseline drift in the paper's own formula, not evidence of a thermoelectric response (D-04; the observation E-06 stands).
- No I-V curve is shown, so ohmic contact and device resistance cannot be checked (B-06).
- "Rises immediately, drops sharply" omits the slow creep and tail (C-01); rise and decay times have no uncertainty and pulses do not saturate (C-06); the trap explanation is untested (C-07).
- Mobility is said to help the photoresponse without a test (B-05).
- A weak shoulder near 27.6° in the powder pattern is not indexed (A-03).
- Bulk R-3m has no A2g Raman mode; the 161 cm⁻¹ peak is the second A1g [C-002] (A-05). The 132 cm⁻¹ antisite assignment rests on analogy (A-06).
- EDS: S is 9.7 against 12 at.% nominal, and S K overlaps Bi M (line energies from memory) (A-08). Only a composite element map is shown (A-07).
- Air stability is asserted without data (A-09). First preparation cannot be verified (A-02).
- The 10^8-10^13 Jones range is cited to a review that has no detectivity data (E-05). Ref. [9] values quoted for comparison were taken at 0.6 V bias and 532 nm (E-03).
- Cosmetic: resistivity unit should be µΩ·m, not "µOhm/m"; Figs. 1(c) and 1(d) are cross-referenced the wrong way round; the fit label reads "P_hd" for I_ph.

## 5. Concerns raised at intake

None (standard review; the run was automated).

## 6. References

All ten records match. Ref. [1] does not support the detectivity range. Ref. [7] supports features in a neighbouring composition, not TI character here. Ref. [9] supports three of the five comparison values, under different conditions. Ref. [8] was read as an abstract: its Raman content could not be judged, and its stated mechanism is photothermoelectric. Refs. [3], [6] and [10] could not be read.

## 7. Methods

Synthesis and structural work are sound in their main lines. The photoresponse lacks contact geometry, illumination footprint, I-V data, a thermal control and uncertainties. The detectivity lacks a noise measurement. One device was studied, and no data statement is given.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1-3.

1. Dark and illuminated I-V through zero, giving device resistance, offset and open-circuit voltage.
2. Focused-spot scan between contacts, or shading of each contact, plus a heater-only control and a wavelength series at equal absorbed power.
3. Noise current spectral density in the dark at the operating conditions; ARPES or thickness-dependent magnetotransport on this composition if the TI label is kept.
4. Response time against thermal anchoring and modulation frequency, with pulses run to saturation.
5. A second flake, calibrated power, stated area, and uncertainties.
6. Rietveld fit, individual element maps and a second composition method.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: new high-entropy compound | established in part |
| A-02: prepared for the first time | not established |
| A-04: single-crystalline flake | established |
| B-01: topological insulator | not established |
| C-02: current from ~20 to ~55 µA | established in part |
| D-02: photovoltaic response | not established |
| D-03: increase from photogenerated carriers | not established |
| E-01: responsivity ~8.7 mA/W | established (plotted mean 8.5; no uncertainty) |
| E-04: detectivity ~10^9 Jones | not established |
| E-07: promising for photovoltaics | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | "High-entropy" label | 2 | Partially Supported | Major | High |
| A-02 | First synthesis | 2 | Cannot Evaluate | Minor | Low |
| A-03 | Single R-3m phase by powder XRD | 1 | Partially Supported | Minor | Medium |
| A-04 | Single-crystalline flake | 1 | Supported | — | Medium |
| A-05 | Raman mode assignment | 1 | Contradicted | Cosmetic | High |
| A-06 | 132 cm⁻¹ defect mode | 2 | Unsupported | Minor | Low |
| A-07 | Homogeneous elements | 1 | Partially Supported | Minor | Medium |
| A-08 | EDS composition | 1 | Partially Supported | Minor | Medium |
| A-09 | Air stability | 1 | Unsupported | Minor | High |
| B-01 | Compound is a topological insulator | 2 | Unsupported | Critical | High |
| B-02 | Neighbouring composition shows TI features | 2 | Supported | — | Medium |
| B-03 | Flake is a 2D system with enhanced surface contribution | 2 | Contradicted | Minor | High |
| B-04 | Room-temperature transport values | 1 | Supported | — | Medium |
| B-05 | Mobility helps the photoresponse | 2 | Unsupported | Minor | Medium |
| B-06 | Linear I-V and ohmic contact | 1 | Cannot Evaluate | Minor | High |
| C-01 | Immediate rise and sharp fall | 1 | Partially Supported | Minor | High |
| C-02 | Current from about 20 to 55 µA | 1 | Partially Supported | Major | Medium |
| C-03 | Reproducibility at each intensity | 1 | Supported | — | High |
| C-04 | Power-law exponent | 1 | Supported | — | High |
| C-05 | Close to an ideal photodetector | 2 | Unsupported | Major | High |
| C-06 | Rise and decay times | 1 | Partially Supported | Minor | Medium |
| C-07 | Long times mean traps | 2 | Unsupported | Minor | Medium |
| D-01 | A reversible response to white light | 1 | Supported | — | High |
| D-02 | The response is photovoltaic | 2 | Unsupported | Critical | High |
| D-03 | Increase is due to photogenerated carriers | 2 | Unsupported | Critical | High |
| D-04 | Minimum in D(P) from thermoelectric heating | 2 | Unsupported | Minor | High |
| E-01 | Responsivity of about 8.7 mA/W | 1 | Supported | — | Medium |
| E-02 | Responsivity nearly independent of intensity | 1 | Supported | — | High |
| E-03 | R agrees with other TI detectors | 2 | Partially Supported | Minor | Medium |
| E-04 | Detectivity of about 10^9 Jones | 2 | Unsupported | Critical | High |
| E-05 | Range from ref. [1] | 1 | Unsupported | Minor | High |
| E-06 | D falls, then rises | 1 | Supported | — | High |
| E-07 | Promising for photovoltaics | 2 | Unsupported | Critical | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Buscema et al., photocurrent generation review, arXiv:1506.00679 | full_text | corrected |
| C-002 | Shahil et al., Raman of tetradymite flakes, arXiv:1201.5678 | full_text | corrected |
| C-003 | Ando, ref. [1], read as arXiv:1304.5693 | full_text | confirmed |
| C-004 | Huang et al., ref. [9] | full_text | corrected |
| C-005 | Sahu et al., ref. [8] | abstract | confirmed |
| C-006 | Ivanov et al., ref. [7] | abstract | confirmed |
| C-007 | George et al., ref. [6] | metadata | unverified |
| C-008 | Yang et al., ref. [3] | metadata | unverified |
| C-009 | Yaprintseva et al., ref. [10] | metadata | unverified |
| C-010 | Luo et al., ref. [2] (record check only) | metadata | unverified |
| C-011 | Osmic et al., ref. [4] (record check only) | metadata | unverified |
| C-012 | Raphel et al., ref. [5] (record check only) | metadata | unverified |
| C-013 | GUM uncertainty guide, named once in the methods notes | none | removed |

## Appendix C: Limits of this review

- The journal version (Materials Letters) was not opened; it may differ from arXiv v1.
- Refs. [3], [6], [10] were not read; refs. [7] and [8] only as abstracts. Refs. [2], [4], [5] were checked as records only for this review's conclusions.
- Plot values were digitised from embedded rasters; time resolution from Fig. 2(a) is about 17 s.
- No raw data, I-V curves or noise data exist to check. Device resistance is unknown, so the thermoelectric and noise estimates are conditional on it.
- The Seebeck coefficient used in I-1 is an assumed value, not a measurement on this material.
