# Review of "Cryogenic Amplification, Sensing, and Frequency Mixing Using a Shunted Superconducting Heater Nanocryotron"

| | |
|---|---|
| Paper | arXiv:2612.24161v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper presents a superconducting wire switched by a nearby resistive heater, with a resistor in parallel, and uses it to make pulses, a tunable pulse rate, a weak-tone detector and a gating mixer. The junction-free device, its pulse response, the tunable rate, detection of a 1.8 µV tone and time-domain gating are shown. The main problem is that several headline and supporting numbers do not stand or cannot be checked: the two noise densities disagree with each other by a factor of ten, given the stated resistance, and are far below what the plotted spectra show; the mixing spectrum has frequencies twice those allowed by the plotted time traces; and the gain, VCO gain and non-linearity rest on supplementary material that was not supplied.

**In plain language.** The device works as a tiny heat-operated superconducting switch that can produce and modulate electrical pulses. How quiet it is as a sensor is not correctly stated. Some figures disagree with each other, and part of the evidence is missing.

## 2. What the paper establishes

- A junction-free heater-switched nanowire with an external shunt was fabricated and run at about 3 K (A-01, A-03, A-04).
- A heater pulse produces an output pulse several times larger in current, and a long pulse produces two (B-01, B-02, B-06).
- The mean pulse rate tunes with heater current up to about 68 MHz (C-01, C-05), and a simple model reproduces the trend qualitatively (C-06, B-08).
- A nominal 1.8 µV tone is visible after 250 s, with a DC reference shown (D-01).
- A square wave on the heater gates a sinusoid on the wire (E-02).
- Smaller statements that hold: A-05, B-04, C-08, E-05, F-02.

## 3. Main problems

### 3.1 Critical

#### I-1: The quoted noise densities cannot both be right and do not match the spectra (D-02)

The paper gives 92 nV/√Hz and 0.63 pA/√Hz with R = 14.6 kΩ (abstract, Fig. 3c). 92 nV/√Hz over that resistance is 6.3 pA/√Hz. From Fig. 3c itself, a 1.8 µV line about 7 times above the noise after 250 s implies roughly 4 µV/√Hz, about 40 times the stated voltage figure; conventions for window and amplitude could change this by about a factor of 2. A calibrated noise spectrum with its bandwidth and input reference would settle it.

### 3.2 Major

#### I-2: The mixing spectrum does not follow from the time traces (E-04, E-01)

In Fig. 4b the sine repeats every 200 ns, the square wave every 100 ns and the output every 200 ns, so lines can fall only on multiples of 5 MHz. Fig. 4c has lines at 10, 30, 50, 70 and 90 MHz, labelled as sum and difference products. Gating is visible in panel b, but the spectrum cannot be used to establish the products, and its main lines are all odd multiples of the lowest, which distortion of one input could also give. Heater-off and incommensurate-frequency spectra would settle it.

![Fig. 4b time traces and Fig. 4c spectrum](figures/fig4bc.png)

*What to look at: the 200 ns sine period in (b) against the 10 MHz first line in (c). From Fig. 4 of van der Kolk et al., arXiv:2612.24161v1; CC BY 4.0; cropped to panels b and c and enlarged.*

#### I-3: Gain, VCO gain and linearity rest on missing material (B-05, C-03, C-04)

18.4× (supplementary section 2), 19.93 MHz/µA and 0.45 % (section 5) are headline numbers with no definition, fit range or uncertainty in the text. The traces shown give a current ratio near 8. Fig. 3a has local slopes of roughly 15-21 MHz/µA, which matches the order of the VCO gain; 0.45 % cannot be read from it. These are not shown to be wrong.

#### I-4: Periodic, stable oscillation is not measured (C-02)

Only mean count rates are shown; periodicity appears in the simulation. Irregular thermally activated switching would also give a rate that rises with heater current, at least in the low-rate tail. Voltage traces or spectra, as in earlier shunted-nanowire work [C-001], would settle it.

#### I-5: Tolerance and compactness are asserted (A-02)

One process flow and no spread over devices or dimensions. One of the references given for relaxed constraints is a Josephson-junction fabrication paper [C-005].

#### I-6: Suitability for qubit readout is not shown (D-05)

The sensitivity data use 250 s integration. The cited readout work resolves states in microseconds with 15-30 fA/√Hz input noise [C-004]; no speed or dissipated power is measured here.

## 4. Minor and cosmetic points

- 1.1 µV is not distinguishable from noise (D-03).
- 2Δ at Tc = 10 K is about 3 meV, not 1.5 meV; the energy "headroom" is overstated (F-01).
- Odd-harmonics formula assumes 50 % duty; Fig. 4b shows about 75 % (E-03).
- Reflection spacing is not compared with any stated delay (B-03).
- Single-photon detection, the 0.16 µV noise estimate and the 0.52 GHz projection cannot be checked (B-07, D-04, C-07).
- The Fig. 3b inset time axis (µs) cannot be reconciled with about 31 000 counts per bin.
- The pulse rate is plotted against heater current but called voltage controlled.
- "Berggren et. Al. (2020) [10]" does not match reference [10]'s first author; [17] does not support the sentence it is cited for.
- Prior work on relaxation oscillation and mixing in shunted nanowires is not cited [C-001].
- The conflicts-of-interest paragraph states a possible financial interest and then that there are no conflicts to disclose; the wording should be reconciled.

## 6. References

[44] supports the 274 aJ figure. [49] supports only that spin-qubit signals are weak. [27] and [17] do not support their uses. [10] and [33] could be read only as abstracts.

## 7. Methods

The DC reference spectrum, the wide heater-bias sweep and the declared model fit are sound practice. Gaps: no amplitude or delay calibration, undefined FFT normalisation, no device count or dimensions, no uncertainties on headline numbers, no direct view of oscillations, no mixer control, and data only on request.

## 8. What would settle the open questions

1. (Critical) Calibrated noise spectrum with window, bandwidth and input reference.
2. Raw record and drive settings for Fig. 4; heater-off and incommensurate-frequency spectra.
3. The supplementary material: gain trace, VCO fits, model code.
4. Time traces or spectra of the free-running oscillation.
5. A table of devices, dimensions, Tc, Ic and resistances.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: junction-free shunted-nanowire architecture | established |
| A-02: relaxed, tolerant, compact platform | established in part |
| A-03: operation at 3 K | established |
| B-05: current gain up to 18.4× | not established |
| B-06: usable for amplification | established |
| C-02: stable voltage-controlled oscillations | established in part |
| C-03: VCO gain 19.93 MHz/µA | not established |
| C-04: INL 0.45 % | not established |
| D-01: detection down to 1.8 µV | established |
| D-02: 92 nV/√Hz and 0.63 pA/√Hz | contradicted |
| E-01: signal mixer and frequency multiplication | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Junction-free shunted-nanowire architecture | 2 | Supported | none | High |
| A-02 | Relaxed constraints and tolerance | 2 | Partially Supported | Major | Medium |
| A-03 | Operation at about 3 K | 1 | Supported | none | Medium |
| A-04 | Fabrication | 1 | Supported | none | Medium |
| A-05 | Junction process sensitivity | 1 | Supported | none | Medium |
| B-01 | Heater pulse produces an output pulse | 1 | Supported | none | High |
| B-02 | Two pulses for a long input | 1 | Supported | none | High |
| B-03 | Reflections explained by cable delay | 1 | Unsupported | Minor | Medium |
| B-04 | Bias stability | 1 | Supported | none | Low |
| B-05 | Current gain of 18.4× | 2 | Cannot Evaluate | Major | High |
| B-06 | Usable for pulsed amplification | 2 | Supported | none | Medium |
| B-07 | Single-photon detection | 2 | Cannot Evaluate | Minor | High |
| B-08 | Simulated two-event response | 1 | Supported | none | Medium |
| C-01 | Tuneable pulse rate | 2 | Supported | none | High |
| C-02 | Stable voltage-controlled oscillations | 2 | Partially Supported | Major | Medium |
| C-03 | VCO gain 19.93 MHz/µA | 2 | Cannot Evaluate | Major | Medium |
| C-04 | INL of 0.45 % | 2 | Cannot Evaluate | Major | High |
| C-05 | Highest measured rate | 1 | Supported | none | High |
| C-06 | Qualitative model agreement | 2 | Supported | none | Medium |
| C-07 | 0.52 GHz projection | 2 | Cannot Evaluate | Minor | High |
| C-08 | Recovery-limited rate | 1 | Supported | none | Medium |
| D-01 | Detection of a 1.8 µV tone | 2 | Supported | none | Medium |
| D-02 | Noise densities | 2 | Contradicted | Critical | High |
| D-03 | 1.1 µV signal | 2 | Unsupported | Minor | High |
| D-04 | Amplifier noise floor | 1 | Cannot Evaluate | Minor | High |
| D-05 | Suitability for spin-qubit readout | 2 | Unsupported | Major | Medium |
| E-01 | Signal mixing | 2 | Partially Supported | Major | Medium |
| E-02 | Gated output | 1 | Supported | none | High |
| E-03 | Product-frequency formula | 1 | Partially Supported | Minor | High |
| E-04 | Spectrum of the mixed signal | 2 | Contradicted | Major | High |
| E-05 | Delta-sigma analogy | 2 | Supported | none | Medium |
| F-01 | Minimum switching energy | 2 | Contradicted | Minor | High |
| F-02 | Ballistic time | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Toomey et al., Phys. Rev. Applied 9, 064021 (2018), doi:10.1103/PhysRevApplied.9.064021, read at https://arxiv.org/abs/1709.06598 | full_text | confirmed |
| C-002 | Wang et al., Nano Lett. 25, 4401 (2025), doi:10.1021/acs.nanolett.4c06545, read at https://arxiv.org/abs/2407.07552 | full_text | confirmed |
| C-003 | Baghdadi et al., Phys. Rev. Appl. 14, 054011 (2020), doi:10.1103/PhysRevApplied.14.054011 | abstract | confirmed |
| C-004 | Curry et al., Sci. Rep. 9, 16976 (2019), doi:10.1038/s41598-019-52868-1 | full_text | confirmed |
| C-005 | F. Wang et al., Phys. Rev. Applied 23, 044064 (2025), doi:10.1103/PhysRevApplied.23.044064 | abstract | confirmed |
| C-006 | Giazotto et al., Appl. Phys. Lett. 92, 162507 (2008), doi:10.1063/1.2908922 | abstract | confirmed |
| C-007 | Esmaeil Zadeh et al., Appl. Phys. Lett. 118, 190502 (2021), doi:10.1063/5.0045990 | abstract | confirmed |
| C-008 | Kreikebaum et al., Supercond. Sci. Technol. 33, 06LT02 (2020), doi:10.1088/1361-6668/ab8617 | abstract | confirmed |
| C-009 | Pishchimova et al., Sci. Rep. 13, 6772 (2023), doi:10.1038/s41598-023-34051-9 | abstract | confirmed |

The benchmark sources on the core checklist cards were not opened in this run.

## Appendix C: Limits of this review

- Supplementary sections 2-5 and the supplementary code were not supplied and were not found on arXiv.
- Values were read from raster figures; no raw data were available.
- Reference [10] was read as an abstract only; its publisher and repository pages were not opened (one repository host was blocked by the session's network settings).
- References [22], [24] and [46] were not checked against a record; [41]'s record was checked from its arXiv page only.
- Device identity across figures could not be established.
