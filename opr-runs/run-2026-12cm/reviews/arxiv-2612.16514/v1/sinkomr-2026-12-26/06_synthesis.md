# Review of "Multifunctional Synaptic Learning and Neuromorphic Computing Using Sol-Gel-Derived VO2-Based Memristive Devices"

| | |
|---|---|
| Paper | arXiv:2612.16514v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a sol-gel VO2 film on n++ Si with Ag top electrodes and uses it to demonstrate analog switching, synaptic plasticity, associative learning, a nociceptor, Morse-code handling and a simulated MNIST network. The bipolar analog hysteresis and pulse-dependent current changes are visible in the data. Most of the stronger readings are not established. The most serious problem is the associative-learning claim: the response to the "neutral" pulse is already raised after the strong pulses alone, before any pairing, and there is no unpaired control (D-02). The "forgetting" trace in Fig. 6d also coincides with the N = 25 trace of Fig. 6b (C-08), the conclusion states 96% for a single-memristor network where the results give about 90% (D-08), and retention is shown only under a 2.5 V bias (B-03, B-04).

**In plain language.** The device's electrical resistance does change gradually and depends on what was applied before. The paper does not show that it learns by association, remembers without power, or senses "injury" in a recoverable way. One pair of plots presented as different things appears to show the same data. The image-recognition number comes from an idealised computer simulation.

## 2. What the paper establishes

- B-01, B-07: gradual, polarity-dependent, hysteretic current-voltage behaviour, clearly shown.
- A-08: a crystallite size of about 8 nm from the XRD width (an estimate).
- D-01: the current at −2 V is higher after a pulse sequence that includes −3 V pulses.
- D-10: the simulated classifier's per-digit AUC values are 0.998 to 1.000.
- C-04: the PPF index decays with a time constant of about 0.17 s towards a floor near 102% (Eq. 3 omits the floor; no uncertainty is printed).
- In narrower form: the film contains crystalline VO2 (M1) (A-06); one device keeps two current levels apart over about 200 sweeps and 3000 s under 2.5 V bias (B-02, B-03); current follows piecewise power laws (B-05); a network simulation reaches 96.1% with two weight elements (D-07).

The precursor recipe, the XPS fit constraints for splitting and area ratio, and the construction of the network weights are written out.

## 3. Main problems

### 3.1 Critical

#### I-1: Associative learning is not separated from ordinary potentiation (D-02)

In Fig. 7c the −2 V current is 2.72 mA before anything else, then −3 V pulses are applied alone, then the paired block begins with a −2 V step that already reads about 3.7 mA, before its first −3 V partner. That is about three quarters of the rise to 4.04 mA. Fig. 9b likewise shows the −2 V current going from 3.16 to about 4.7 mA after −3 V pulses with no pairing. Strong pulses raising the conductance explains the observation. Resolution: compare paired, unpaired and strong-pulse-only sequences on reset devices.

### 3.2 Major

#### I-2: A "forgetting" record that coincides with another panel, and the memory sequence built on it (C-08, C-09)

The Fig. 6d trace matches the N = 25 trace of Fig. 6b shifted by 4.48 s (correlation 0.997; rms difference 0.048 µA, below the noise). They are presented as different measurements and the text does not say they share data. The later faster "relearning" is a drift of about 0.1 mA on a flat curve, without a no-history control. Resolution: raw time-stamped records and repeated sequences.

![Fig. 6b N=25 and Fig. 6d overlaid](figures/fig6b_6d_overlay.png)

*Top: the two traces coincide including small features; bottom: difference. From Fig. 6 of Mondal et al., arXiv:2612.16514v1; curves digitised from the figure, shifted in time and redrawn.*

#### I-3: Retention and non-volatility are shown only under bias (B-03, B-04)

The read is a constant 2.5 V, the same amplitude used to depress the device, and the two states coincide at low voltage (Figs. 3a-b). Resolution: zero-bias retention with low-voltage reads.

#### I-4: Cycling scatter on one device (B-02)

Fig. 3d LRS currents range from about 14.5 to 20.5 mA, with one point near 22.5 mA, while Fig. 2a shows only selected, overlapping sweeps; Sec. 3.3 mentions fluctuations, the abstract and conclusion do not; device count is not given. Resolution: all cycles on several devices.

#### I-5: Conduction mechanism rests on slopes alone (B-05)

No temperature, thickness or area dependence; heating, series resistance and shunts are open. Resolution: J(V,T) over geometries.

#### I-6: Plasticity is not shown to be long-term or reversible (C-01, C-02)

States are read during write pulses at opposite polarities; the apparent reversal in Fig. 4d comes from normalising each branch to its own maximum (0.83 at both ends). Resolution: unscaled conductance at one read voltage over repeated cycles with retention.

#### I-7: PPF size (C-03)

The 2 to 4% effect is as large as the current rise inside the first pulse, and Fig. 5a marks I1 at that pulse's first sample; against the end of the pulse the ratio at the plotted spacing is about 1.004. The decay time (C-04) does not depend on this choice. Resolution: defined sampling and repeats.

#### I-8: Short- to long-term memory trend (C-07)

Single traces with irregular µA steps, no baseline, and levels comparable with the ordinary low-voltage current. Resolution: baselines, randomised N, repeats.

#### I-9: Nociceptor behaviour (D-03, D-04)

There is no threshold feature in a smooth curve, and the "sensitised" state conducts about 40 times more, above any current in the ±5 V sweeps, with no recovery. The cited benchmark reports recovery and treats full electroforming as damage [C-001]. Resolution: low-voltage reads after the pulse over time.

#### I-10: Morse code (D-06)

The two current classes follow the two applied voltages; a resistor would do the same. Resolution: equal-amplitude dots and dashes and a passive control.

#### I-11: MNIST result and its statement (D-07, D-08)

The 96% is an idealised simulation, and the conclusion attributes it to a single-memristor configuration, which Sec. 4.4 puts at about 90%. Resolution: correct the conclusion; add noise, LTD and code.

#### I-12: Phase purity and platform claim (A-06, D-11)

XPS gives 46% V4+, no metal-insulator transition is measured, and no control shows VO2 is the active element. Resolution: R(T), Raman, a bare Ag/Si device.

## 4. Minor and cosmetic points

- A-01: Eq. 2 does not balance in carbon.
- A-02, A-03: V 2p fit is weakly constrained; V4+ is a plurality, not a majority.
- A-04, A-05: O 1s position differs between text and figure; 291 eV is an unlikely C–OH position.
- A-07: in Fig. 1c "(220)" is stronger than (011), opposite to the text.
- A-09: d is 3.19 Å for 2θ = 27.93°, not 3.26 Å.
- A-10: dark network in SEM; film continuity not shown.
- B-06: Schottky and Poole-Frenkel plots not shown. B-08: ref. [41] is titled as a TiO2−x study. B-09: filament model untested.
- C-05: Eq. 3 is not the function plotted (C-04: no uncertainty on τ). C-06: single V5+ trap account is untested.
- D-05: duration dependence from single records. D-09: single-memristor curve not shown.
- "Si(113)" at 51.9° is doubtful for Cu Kα; "Figure ??" and "[?]" are unresolved; text and figure give Ith as 0.12 and 0.14 mA.

## 6. References

[52] supports the concept of a memristive nociceptor, but its criteria include relaxation that this paper does not show. [41] could be read only as a title, which names TiO2−x. The remaining references were not opened.

## 7. Methods

Preparation is described usably and the DC hysteresis is clear. Across the pulsed experiments there are single records, no common read voltage, no baseline or unpaired controls, and no device count. XPS lacks widths and uncertainties; thickness, electrode area and XRD wavelength are missing; no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1). Then in order:

1. Paired, unpaired and strong-pulse-only Pavlov sequences on reset devices.
2. Raw time-stamped data for Figs. 6b-g.
3. Zero-bias retention with low-voltage reads; all pulse experiments read at one voltage.
4. Bare Ag/Si control, R(T), cross-section with thickness.
5. Device statistics; J(V,T) over geometries.
6. Network code with device noise and LTD.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: Two reflections match VO2(M1), but the XPS gives only 46% V4+ and no metal-insulator transition is measured, so "predominantly" VO2 is not shown | established in part |
| B-01: Hysteretic, polarity-dependent, gradual current change is plainly visible in both figures | established |
| B-02: The plotted sweeps overlap, but read currents in Fig. 3d jump between about 14.5 and 22.5 mA, and only one unnamed device is shown | established in part |
| B-03: Both levels hold for 3000 s only under a continuous 2.5 V read bias; retention without bias, or at a low read voltage, is not shown | established in part |
| B-05: Log-log slopes (1.15, 1.75, 3.56; 2.10, 1.22) are shown, but slopes from one temperature and unknown geometry do not identify space-charge-limited transport | established in part |
| C-01: Current rises or falls under repeated pulses, but it is read during the pulses at opposite polarities, with no retention measurement, so long-term change is not shown | established in part |
| C-04: The plotted points follow one exponential towards a floor near 102%, and τ reproduces (about 174 ± 11 ms); Eq. 3 omits the floor | established |
| C-09: Later trains reach 13.23 mA sooner, but the effect is a ~0.1 mA upward drift in one sequence, all start near 12.8 mA, and one forgetting stage duplicates another panel | established in part |
| D-02: The −2 V current is already about 3.7 mA, up from 2.72, after the −3 V pulses alone and before any pairing; no unpaired control exists | not established |
| D-06: Dot and dash currents differ because their applied voltages differ (−2 V, −3 V); the record mirrors the input and no discrimination or decoding by the device is shown | established in part |
| D-07: The simulation reaches 96.1%, but it uses a smooth fit of one LTP curve with no noise, variation or drift, so it does not show hardware performance | established in part |
| D-11: The device shows history-dependent analog conduction; associative learning, non-volatility and VO2 as the active element are not established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 2VOC2 O4 → 2VO2 + 3CO2 ↑ | 1 | Contradicted | Minor | High |
| A-02 | Deconvolution of V 2p3/2 region reveals the coexistence of | 2 | Partially Supported | Minor | Low |
| A-03 | the sol–gel grown VO2 film is predominantly characterized by | 2 | Partially Supported | Minor | High |
| A-04 | another one located ∼ 530.9 eV is considered as | 1 | Partially Supported | Minor | Medium |
| A-05 | components at 285.9 and 291.1 eV are assigned to | 1 | Unsupported | Minor | Medium |
| A-06 | Structural and chemical characterizations confirm the formation of predominantly | 2 | Partially Supported | Major | Medium |
| A-07 | The strong intensity of the (011) reflection compared with | 1 | Contradicted | Minor | High |
| A-08 | The full width at half maximum (FWHM) of the | 1 | Supported | none | High |
| A-09 | The estimated interplanar spacing of ∼ 3.26 Å is | 1 | Contradicted | Minor | High |
| A-10 | The SEM micrograph reveals a dense granular morphology comprising | 1 | Partially Supported | Minor | Medium |
| B-01 | The device exhibits bipolar analog resistive switching under consecutive | 1 | Supported | none | High |
| B-02 | The switching characteristics remain reproducible over 200 cycles | 1 | Partially Supported | Major | Medium |
| B-03 | retention measurements demonstrate stable high- and low-resistance states for | 1 | Partially Supported | Major | Medium |
| B-04 | underscoring the suitability of the Ag/VO2 /Si device for | 2 | Unsupported | Major | High |
| B-05 | Analysis of the conduction mechanism indicates a transition from | 2 | Partially Supported | Major | Medium |
| B-06 | the experimental data does not show satisfactory linear behaviour | 1 | Cannot Evaluate | Minor | High |
| B-07 | The gradual nature of both the SET and RESET | 1 | Supported | none | High |
| B-08 | A similar oxygen vacancy mediated filamentary switching model has | 1 | Cannot Evaluate | Minor | Medium |
| B-09 | The bipolar RS behaviour of the Ag/VO2 /n++ -Si | 2 | Unsupported | Minor | High |
| C-01 | the device emulates most of the important synaptic functionalities | 2 | Partially Supported | Major | High |
| C-02 | Normalized current response showing reversible potentiation and depression behaviour. | 2 | Unsupported | Major | High |
| C-03 | The PPF index decreases from about 104.3% to 102.1% | 2 | Partially Supported | Major | Medium |
| C-04 | The PPF response exhibits a gradual decrease with increasing | 2 | Supported | none | Medium |
| C-05 | the data fitted by a single exponential relaxation function | 1 | Contradicted | Minor | High |
| C-06 | therefore, producing a clear singly-exponential decay in conductance. Further, | 2 | Unsupported | Minor | High |
| C-07 | The systematic increase in residual current with increasing pulse | 2 | Unsupported | Major | High |
| C-08 | the applied stimulation was withdrawn and the device current | 2 | Unsupported | Major | High |
| C-09 | The progressive reduction in the time required to recover | 2 | Partially Supported | Major | Medium |
| D-01 | the same stimulus now generated a current of approximately | 1 | Supported | none | High |
| D-02 | The device is also able to demonstrates Pavlovian associative | 2 | Unsupported | Critical | High |
| D-03 | The device exhibits a characteristic activation threshold with a | 2 | Unsupported | Major | High |
| D-04 | the device exhibits an enhanced electrical response following stronger | 2 | Unsupported | Major | High |
| D-05 | the overall trend suggests that the electrical response is | 2 | Unsupported | Minor | High |
| D-06 | The ability of the device to discriminate electrical pulse | 2 | Partially Supported | Major | High |
| D-07 | The differential encoding significantly improves the recognition accuracy to | 2 | Partially Supported | Major | Medium |
| D-08 | the experimentally obtained conductance characteristics are employed in an | 2 | Contradicted | Major | High |
| D-09 | enable a recognition accuracy of approximately 90% for the | 2 | Cannot Evaluate | Minor | High |
| D-10 | The area under the curve (AUC) for every digit | 1 | Supported | none | High |
| D-11 | These results highlight the potential of the sol-gel-grown VO2 | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yoon et al., Nat. Commun. 9, 417 (2018) | full_text | confirmed |
| C-002 | Manna et al., Appl. Surf. Sci. 703, 163343 (2025) | metadata | unverified |
| C-003 | Silversmit et al., J. Electron Spectrosc. 135, 167 (2004) | metadata | unverified |
| C-004 | Biesinger et al., Appl. Surf. Sci. 257, 887 (2010) | metadata | unverified |
| C-005 | Mondal et al., J. Alloys Compd. 1060, 187276 (2026) | metadata | unverified |

## Appendix C: Limits of this review

- No raw data; values are read from figures with the stated reading uncertainties.
- Silversmit and Biesinger could not be opened, so V 2p reference energies were not checked (no verdict rests on them). [13] and [41] were read as titles only. Most of the paper's references were not opened or record-checked.
- The C 1s assignment (A-05) and several standard-practice statements are judgement from general knowledge.
- The XRD wavelength is assumed to be Cu Kα.
- The duplicate-trace comparison was made on a rasterised figure; the raw files would settle it.
