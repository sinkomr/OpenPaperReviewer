# Review of "Probing PbTe-Pb nanowire devices with radio-frequency reflectometry"

| | |
|---|---|
| Paper | arXiv:2606.04544, v3 |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports rf reflectometry on one PbTe-Pb nanowire device and two PbTe devices. The core demonstration holds: a resonator bonded to the devices follows their conductance, a 2D bias map agrees with dc transport, and the resonance survives the magnetic fields of interest. The quantitative and capacitive parts do not hold as written. The circuit model used to assign loss to the CdTe substrate predicts a resonance about ten times wider than the measured one, and nothing separates CdTe loss from other losses. The capacitive shift continues at nearly the same rate when the channel is off, and the estimate that ties it to the nanowire uses the permittivity of PbTe for the gate oxide. The rf-to-conductance conversion needs recalibration at each field, a minor point. The factor of ten in speed compares maps with unequal noise. These checks used the authors' public raw data.

**In plain language.** The authors show that a fast radio-frequency method can read how well these tiny wires conduct. That part is convincing. Their explanation of where energy is lost, and their claim to sense stored charge in the wire, are not supported. The speed gain also comes with noisier data.

## 2. What the paper establishes

- rf reflectometry works on a PbTe-Pb nanowire device on CdTe (G-01), and a resistive response is shown on that device and one PbTe device (G-02, B-02, C-01, E-03).
- The zero-field sixth-order conversion from rf voltage to conductance reproduces the calibration curve (B-04) and, applied to the bias map, agrees with dc peak heights to about 10% (C-01).
- The resonator and its gate response survive 0.2 T out of plane and remain usable to about 0.5 T with recalibration; in plane the resonance survives 1 T (D-01, D-03, D-05).
- The simulated impedances and the deeper resonance of the second device follow from the stated circuit choices (A-06, E-01), with the caveat in E-02.
- A gate-voltage-dependent frequency shift of 1.25 MHz is measured on the top-gate-coupled device (F-01).
- The raw data and plotting notebooks are public [C-001], which is what made the sharper checks below possible.

## 3. Main problems

### 3.1 Critical

#### I-1: The loss model does not describe the measured resonator (G-03, A-05, A-07, B-03)

**Calculation from the paper's values and the authors' files.** With the Fig. 1b element values and R_dissipation = 4 kΩ the NS resonance is 33 MHz wide at half depth; the authors' own simulation file says the same. Complex fits to the raw zero-field trace give 3–4 MHz [C-001]. The 50 Ω port alone would give about Z0/(2πL) = 13 MHz at L = 605 nH [C-009], so no value of R_dissipation closes the gap. The change between pinched-off and open traces, which cancels the fixed background, is 3–6 MHz wide at half power in the data, with a weaker tail above resonance, and about 35 MHz in the model. The model also moves the resonance down with conductance, while the data move it up by about 4 MHz at 2e²/h.

![Measured and simulated line shape](figures/linewidth.png)

*Left: raw |S21| at V_SG = −4 V, from the data of Tang et al., Zenodo 10.5281/zenodo.20592971 (CC-BY-4.0), replotted. Right: the review's calculation of the Fig. 1b circuit. Compare the width of the narrow dip with the simulated curve; the vertical scales differ.*

**What follows.** The one number offered for CdTe loss (G-03) comes from matching only the change in dip depth (A-05), and the paper itself lists the Si3N4 mask and Ag paste as other sources. No CdTe-free or bare-resonator control is shown. The attribution of the small dip to C_parasitic and R_dissipation (A-07) and of the whole rf evolution to R_device (B-03) rest on the same model.

**Reply available to the authors.** The dip depth varies as simulated, and the line may be distorted by coupler leakage and background. The broad bowl of the raw trace might also be read as the modelled resonance, but then the narrow dip the paper calls the resonance is something else. A background could change apparent depth and shape; no calibration is shown.

**Would resolve it.** A calibrated complex fit with internal and external quality factors, and the same resonator measured with and without a CdTe chip.

### 3.2 Major

#### I-2: The capacitive signal is not shown to come from the nanowire (F-08, F-02, F-05, F-06)

- The channel does not conduct below V_G ≈ 0.65 V. The resonance moves at −0.60 ± 0.03 MHz/V below that and −0.69 ± 0.01 MHz/V above [C-001], with no step where carriers enter. The conductance comes from a separate scan, so the turn-on voltage is approximate.
- The 4.8 fF plate estimate needs ε_r = 1350, PbTe's value. The dielectric between gate and nanowire is Al2O3 with capping; with ε_r ≈ 9–10 the same geometry gives about 0.03 fF, roughly 100 times below the inferred 3.9 fF.
- The "∼1 fF, sufficient for parity readout" statement has no noise or time figure. The cited parity experiment reads about 1 fF with SNR 1 in 3.7 µs [C-005].

![Resonance frequency and channel conductance against gate voltage](figures/capacitive.png)

*Fitted resonance (top) and deposited channel conductance (bottom) for the capacitive device, from the data of Tang et al., Zenodo (CC-BY-4.0); the dashed line marks turn-on. The frequency does not respond to it. The two scans carry different dates in their file headers.*

**Would resolve it.** The same gate and bond geometry without a nanowire, the dielectric stack, and capacitance noise against integration time.

#### I-3: Speed is compared at unequal noise, and control is not demonstrated (C-02, G-04)

The rf map took 39 min against about 400 min for dc. Converted rf noise is about four to six times the dc noise (second-difference estimate) [C-001], and the dc time constant was not optimized for equal noise. If the noise were white, equal noise would cost roughly 16 to 36 times more rf time; that assumption is untested, so the advantage at equal noise is unknown, not disproved. No control pulse or fast state change appears anywhere, so "fast control" should read as faster readout of a bias map.

**Would resolve it.** SNR against integration time for both methods on one line cut.

## 4. Minor and cosmetic points

- Rf-to-conductance conversion in field (D-04): Fig. 4c offsets the curves to meet at 2.5 × 2e²/h (notebook offsets −10.3 µV at 0.3 T, −21.6 µV at 0.4 T, −47 µV at 0.6 T, on a range of about 115 µV). Without them the zero-field conversion reads a true 0.50 × 2e²/h as 0.65 at 0.3 T and about 0.9 at 0.4 T [C-001]. The offsets are stated but not their sizes; "barely changes" holds for the shape, so a calibration is needed at each field.

![Unoffset calibration curves in field](figures/field_mapping.png)

*The Fig. 4c data of Tang et al. (Zenodo, CC-BY-4.0) replotted without the vertical offsets.*

- The attribution of the whole rf evolution to R_device misses a 4–8 MHz shift (B-03); the measured rf–conductance correspondence does not depend on it.
- Eq. 2 omits the 2.8 pF series capacitor and so resonates near 210 MHz, not 241 MHz (A-02).
- A bond wire cannot supply 216 nH; at about 1 nH/mm [C-003] it gives a few nH. 605 nH is an effective value (A-03).
- The C_parasitic characterization is not shown (A-04).
- The zero-field data put the resonance at 241.7 MHz, not 241.1 MHz (B-01).
- The NS resonance does move with conductance, by up to 8 MHz (B-05).
- The kinetic-inductance explanation is plausible but untested (D-02).
- In plane at 1 T the conversion also shifts; the text cites Fig. 8(d) where 8(f) is meant (D-06).
- The 27.9 − 2.7i Ω value and Fig. 5d are reproduced only with the 5 kΩ branch removed, unlike the NS simulation (E-02).
- No measurement supports the substrate-charge explanation (F-03). The conduction-band offset is about 1.1 eV in XPS on PbTe/CdTe(111), not 0.3 eV (abstract only) [C-002] (F-04).
- The resonance and conductance compared for fluctuations are coarse and, by file headers, taken days apart (F-07).
- The superiority over InAs and InSb is supported for a narrower property (G-05).
- Fig. 3 carries an unmentioned +0.24 mV bias offset; rf power is not stated (C-01).
- Ref. 18 lacks a volume or article number.

## 6. References

Ref. 29 supports the quoted ~20 dB. Ref. 33 supports the size of the capacitance signal needed but not sufficiency without a time figure. Refs. 22 and 23 support the field scale. Ref. 21 supports low disorder in a narrower sense. No reference is given for the 0.3 eV offset.

## 7. Methods

Sound: data deposit; zero-field conversion; agreement with dc maps; one-device feasibility stated as such. Gaps: no complex fit or controls for loss; no noise or SNR measurement; no rf power; offset sizes not stated; no capacitive control.

## 8. What would settle the open questions

1. Complex fit of the measured resonator, and the same resonator on and off CdTe. (Resolves I-1.)
2. A gate-only control device for the capacitive signal.
3. SNR against integration time, rf and dc.
4. Per-field calibration curves without offsets, with their errors.
5. The C_parasitic measurement and the ADS files.

Item 1 is the smallest set that addresses the Critical finding.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| G-01: rf reflectometry implemented on PbTe-Pb nanowires | established |
| G-02: resistive sensing compatible | established |
| F-08: capacitive sensing compatible | established in part |
| G-03: CdTe dielectric loss quantified | not established |
| D-05: feasible at zero-mode fields | established |
| C-02: rf map an order of magnitude faster | established in part |
| G-04: fast control established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 54 dB input attenuation | 1 | Supported |  | High |
| A-02 | Bias tee negligible in Eq. 2 | 1 | Partially Supported | Minor | High |
| A-03 | Bond wire explains 216 nH | 2 | Contradicted | Minor | High |
| A-04 | C_parasitic 0.75 pF independently measured | 1 | Cannot Evaluate | Minor | High |
| A-05 | R_diss = 4 kΩ agrees with data | 2 | Partially Supported | Major | High |
| A-06 | Z = 125.2 − 5.9i Ω | 1 | Supported |  | High |
| A-07 | Small dip due to C_par and R_diss | 2 | Unsupported | Major | Medium |
| B-01 | Resonance at 241.1 MHz | 1 | Partially Supported | Minor | High |
| B-02 | Dip shrinks with gate | 1 | Supported |  | High |
| B-03 | Evolution arises from R_device | 2 | Partially Supported | Minor | Medium |
| B-04 | Polynomial V_rf–G fit | 1 | Supported |  | High |
| B-05 | Frequency barely changes (resistive) | 1 | Partially Supported | Minor | High |
| C-01 | rf agrees with dc | 2 | Supported |  | High |
| C-02 | rf map ten times faster | 1 | Partially Supported | Major | Medium |
| D-01 | Resonance falls with B_y | 1 | Supported |  | High |
| D-02 | Shift due to kinetic inductance | 2 | Partially Supported | Minor | Medium |
| D-03 | Suppressed at 0.7 T, stable to 0.3 T | 1 | Supported |  | High |
| D-04 | Mapping stable below 0.4 T | 2 | Partially Supported | Minor | High |
| D-05 | Feasible at zero-mode fields | 2 | Supported |  | High |
| D-06 | In-plane stable to 1 T | 1 | Partially Supported | Minor | High |
| E-01 | Deeper dip from better matching | 2 | Supported |  | Medium |
| E-02 | Z = 27.9 − 2.7i Ω | 1 | Partially Supported | Minor | High |
| E-03 | Simulation captures data | 1 | Supported |  | Medium |
| F-01 | 1.2 MHz gate shift | 1 | Supported |  | High |
| F-02 | Accumulation layer raises C | 2 | Unsupported | Major | Medium |
| F-03 | Substrate charges explain shift | 2 | Unsupported | Minor | Medium |
| F-04 | CdTe band only 0.3 eV above PbTe | 1 | Contradicted | Minor | Medium |
| F-05 | 4.8 fF plate estimate | 2 | Contradicted | Major | High |
| F-06 | ~1 fF, enough for parity readout | 2 | Unsupported | Major | High |
| F-07 | Fluctuations uncorrelated with resonance | 1 | Partially Supported | Minor | Medium |
| F-08 | Capacitive sensing demonstrated | 2 | Partially Supported | Major | Medium |
| G-01 | rf reflectometry implemented | 2 | Supported |  | High |
| G-02 | Resistive sensing demonstrated | 2 | Supported |  | High |
| G-03 | CdTe loss quantified | 2 | Unsupported | Critical | High |
| G-04 | Fast control established | 2 | Partially Supported | Major | High |
| G-05 | PbTe superior to InAs/InSb | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tang et al., data deposit, Zenodo 10.5281/zenodo.20592971 | full_text | confirmed |
| C-002 | Si et al., Appl. Phys. Lett. 93, 202101 (2008) | abstract | confirmed |
| C-003 | Parry et al., arXiv:2607.00172 | full_text | confirmed |
| C-004 | Razmadze et al., Phys. Rev. Applied 11, 064011 (2019) | full_text | confirmed |
| C-005 | Microsoft Azure Quantum, Nature 638, 651 (2025) | full_text | confirmed |
| C-006 | Gao et al., Phys. Rev. Applied 23, L061004 (2025) | full_text | confirmed |
| C-007 | Li et al., Phys. Rev. B 114, L231407 (2026) | full_text | confirmed |
| C-008 | Zhang et al., Nano Letters 26, 4739 (2026) | full_text | confirmed |
| C-009 | Vigneau et al., Appl. Phys. Rev. 10, 021305 (2023) | full_text | confirmed |

## Appendix C: Limits of this review

- C-002 was read as an abstract only; the other published papers were read as arXiv versions.
- The Al2O3 permittivity used against the 4.8 fF estimate is a textbook value, not a checked source; a factor of a few in it does not change the finding.
- The checklist cards' own benchmark sources were not opened and no finding rests on them; paper references outside the reading list were checked at record level at most, and some not at all. "Citation verification: all" refers to the nine citations in citations.json, not to the paper's reference list.
- The deposited code was read, not run; the ADS simulation files were not found. Circuit results are the review's own recalculation.
- Noise estimates use second differences of single maps; resonance fits use a single-Lorentzian plus polynomial background.
- The abstract on the arXiv listing was compared only in paraphrase.
- No person has checked this review.
