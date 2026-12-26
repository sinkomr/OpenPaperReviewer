# Review of "Probing Phase Fluctuations in Cuprates by Multidimensional Josephson Spectroscopy"

| | |
|---|---|
| Paper | arXiv:2611.21708v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports angle-resolved two-dimensional THz spectra of the c-axis Josephson plasma resonance in La1.83Sr0.17CuO4 from 15 K to above Tc, and reads them as a crossover from mean-field to fluctuation-mediated nonlinearity. The measurements show a real change: at 34 K the two-quantum and rephasing emission moves to about 1.3 THz while the non-rephasing emission stays nearer 2 THz, and a weak response near 2 THz remains at Tc. The attribution to fluctuations is not yet isolated. The main reason is that the drive is centred on the low-temperature plasma frequency, so three explanations coincide at 2 THz, and the frequency-tuning test proposed in the cited theory was not reported. In addition, the quoted departure from mean field rests on a model curve whose 34 K plasma frequency (about 1.0 THz) differs from the 1.35 THz peak the paper labels mean-field, with no linear measurement to decide.

**In plain language.** The authors hit a superconductor with two terahertz light pulses and watch what it sends back as it warms up. Near the temperature where superconductivity disappears, part of the signal does not move the way the simple theory expects. That is interesting, but other causes could give the same picture, and the signal above the transition is barely above the noise.

## 2. What the paper establishes

- At 15 K all three coherent channels give resonant peaks at 2 THz, in the expected positions (B-04, C-01 for positions).
- At 34 K the two-quantum and rephasing peaks move to lower emission frequency while the non-rephasing peak stays nearer 2 THz (C-02).
- A sharp c-axis reflectivity edge near 2 THz at 14 K is gone at 40 K (B-01).
- At 34 K the integrated data, without any fit, show two-quantum and rephasing weight moving to about 1.3 THz and non-rephasing weight staying near 1.85 THz (C-06).
- The non-rephasing peak area falls steeply towards Tc and reaches the noise floor by 1.2 Tc (E-06).
- The argument that third-harmonic generation lacks the critical enhancement of the mixing signals is consistent with related theory and with a c-axis experiment (D-03, D-04).
- The high-temperature points at the floor argue against a temperature-independent setup nonlinearity.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The 2 THz weight is not uniquely tied to fluctuations (C-07, C-08, F-01, C-05)

The drive was chosen to sit at the low-temperature plasma frequency (p. 4), so emission at 2 THz near Tc may be a drive-locked fluctuation signal, weight from an unsoftened plasmon (for example regions with higher local coupling), or a pulse-shaped non-resonant response [C-006]. The cited theory states that tuning the drive frequency separates the first from the mean-field response [C-001]; only one drive is shown. The two-peak reading of Fig. 4 has no stated fit procedure or residuals, and no raw curve shows two separated maxima. Nothing measures the range of the fluctuations, so "short-range" is untested. Resolution: maps at 34-40 K at two or more drive frequencies.

#### I-2: The departure from mean field depends on the model's plasma frequency (E-05)

At 0.82 Tc the data point is close to the curve (0.28 against about 0.24, no larger than the mismatch at 0.69 Tc); the first clear excess is at 0.93 Tc. Calculation: with the stated law, wp(0.93 Tc) = 2.03 THz x sqrt(1 - 0.93^4) = 1.02 THz. Fig. 4 puts the mean-field emission peak there at 1.35 THz. The plotted curve reaches the temperature where its own wp is 1.35 THz at about 0.86 Tc, where it reads about 0.14 (0.11-0.16 for 1.30-1.40 THz), compared with a measured 0.11. So the excess at 0.93 Tc is not robust. The authors could reply that a pulse-weighted emission peak can lie above the true wp; if wp is near 1.0 THz the excess stands. No clear excess is shown at 0.8 Tc either way. The law was reported for x = 0.15 [C-004]. Resolution: linear reflectivity on this crystal at the Fig. 5c temperatures.

#### I-3: The normal-state evidence is marginal (E-01, E-02, E-04)

At Tc the area is 1.7 times the floor and a central feature is visible; at 1.1 Tc it is 1.3 times the floor, the map has other patches away from the centre, and there are no error bars or definition of the floor. Softening of the plasma frequency explains the loss of the mean-field signal, not of a drive-locked one. Resolution: repeated scans with uncertainties and all three channels at 36.5 and 40 K.

#### I-4: "Especially sensitive" is a larger prefactor in the theory (D-05)

The predicted non-rephasing, rephasing and two-quantum signals keep the ratio 4:2:1 at all distances from Tc (Fig. 5a), so they depend on temperature identically. The abstract says "among all third-order nonlinear responses", while pump-probe is left out. The supported statement is that the non-rephasing channel is the largest of the coherent mixing signals in the model and keeps the most drive-frequency weight at 34 K.

#### I-5: The predicted response cannot be checked (D-01)

The derivation, parameters and pulse convolution are in a Supplemental Information that was not available.

## 4. Minor and cosmetic points

- A-02: linear THz conductivity has already probed fluctuation correlations [C-007].
- B-02: the 14 K reflectivity reaches 1.10, which a passive equilibrium sample cannot.
- B-03: 40 kV/cm assumes a layer spacing d of about 1 nm; with the LSCO value of 0.66 nm [C-007] hbar wp/2ed is 63 kV/cm, still comparable to the two fields together.
- C-01: no loss function is plotted for the linewidth comparison.
- C-09: the 34 K linear spectrum the peak shift is said to match is not shown.
- E-03: no data are shown for the vanishing of the two-quantum and rephasing signals above Tc; the paper's theory predicts a rephasing signal half the non-rephasing one.
- E-08: nothing links the quoted 3D-2D crossover (Tc + 0.54 to 1.44 K) to the signal reaching the floor between Tc + 3.5 K and Tc + 8.4 K; the paper offers it only as an intuition.
- C-03: the non-rephasing broadening is skewed to low frequency, not symmetric.
- C-04: resemblance to the excitation spectrum is rough and would not single out fluctuations.
- D-02: no amplitudes are given that could show a 4:2:1 ratio in the data.
- E-07: the crossover temperature estimate has no inputs in the main text.
- Figs. 1b and 3a label the crystal La1.84Sr0.17CuO4; the text says La1.83Sr0.17CuO4.

## 6. References

The sources opened support their use. [17] supports the mechanism for T ≲ Tc, names the missing test, and expects excitation-axis positions to follow the pulse spectrum. [31] supports the temperature law only approximately and at a different doping. [39] gives the threshold formula with d of about 1 nm. [13] was read as an abstract only. The other references were checked as records at most.

## 7. Methods

The non-collinear geometry and differential chopping are sound and reuse an established setup. Gaps: no acquisition or Fourier parameters; no drive-frequency or field dependence; undocumented lineshape decomposition; no uncertainties or floor definition; a mean-field baseline not tied to measured linear data; no supplement, data or code.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Maps at 34-40 K with the drive moved away from 2 THz (I-1).
2. Linear reflectivity wp(T) on this crystal and the recomputed mean-field curve with its formula (I-2).
3. Repeated scans with error bars at 0.93-1.4 Tc, all three channels (I-3).
4. Field-strength dependence near Tc.
5. The supplement with derivation, parameters and crossover inputs (I-5).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-02: two-quantum and rephasing peaks shift, non-rephasing stays | established |
| C-05: bimodal lineshapes at 34 K | established in part |
| C-06: channel-dependent weight shift | established |
| C-07: non-rephasing weight is fluctuation-mediated | established in part |
| C-08: measured crossover to fluctuation-mediated response | established in part |
| D-01: predicted response above Tc | not established |
| D-05: non-rephasing especially sensitive | established in part |
| E-01: signal persists above Tc | established in part |
| E-02: single peak at drive frequency at Tc and 1.1 Tc | established in part |
| E-04: tail above Tc | established in part |
| E-05: departure from mean field at 0.8 Tc | established in part |
| F-01: demonstrated probe of fluctuations | established in part |

"Not established" for D-01 means it could not be evaluated without the supplement.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | earlier evidence for pre-formed pairs | 1 | Supported | none | Medium |
| A-02 | no direct spectroscopic probe so far | 2 | Partially Supported | Minor | Medium |
| A-03 | JPR frequency and superfluid density | 1 | Supported | none | Medium |
| A-04 | in-plane THG persists above Tc | 1 | Supported | none | High |
| A-05 | in-plane response is hard to interpret | 1 | Supported | none | Medium |
| B-01 | linear plasma edge | 1 | Supported | none | High |
| B-02 | the plotted reflectivity | 1 | Partially Supported | Minor | High |
| B-03 | drive field against the nonlinear threshold | 1 | Partially Supported | Minor | Medium |
| B-04 | separating the nonlinear signals by wavevector | 1 | Supported | none | Medium |
| B-05 | sample and Tc | 1 | Supported | none | Medium |
| C-01 | 15 K maps | 1 | Partially Supported | Minor | High |
| C-02 | 2Q and rephasing shift, non-rephasing stays | 2 | Supported | none | Medium |
| C-03 | non-rephasing peak stationary and symmetric | 2 | Partially Supported | Minor | High |
| C-04 | lineshape follows the excitation spectrum | 2 | Partially Supported | Minor | Medium |
| C-05 | bimodal lineshapes | 2 | Partially Supported | Major | Medium |
| C-06 | where the weight goes at 34 K | 2 | Supported | none | Medium |
| C-07 | NR weight attributed to fluctuations | 3 | Partially Supported | Major | Medium |
| C-08 | measured crossover to fluctuation-mediated response | 3 | Partially Supported | Major | Medium |
| C-09 | shift matches linear spectroscopy | 2 | Cannot Evaluate | Minor | Medium |
| D-01 | predicted response above Tc | 2 | Cannot Evaluate | Major | Medium |
| D-02 | ratio resembles the data | 2 | Unsupported | Minor | Medium |
| D-03 | THG is insensitive | 2 | Supported | none | Medium |
| D-04 | agreement with c-axis THG experiments | 1 | Supported | none | High |
| D-05 | NR especially sensitive | 2 | Partially Supported | Major | Medium |
| E-01 | NR persists above Tc | 3 | Partially Supported | Major | Medium |
| E-02 | single peak at the drive frequency | 3 | Partially Supported | Major | Medium |
| E-03 | 2Q and rephasing vanish | 2 | Unsupported | Minor | Medium |
| E-04 | tail above Tc | 3 | Partially Supported | Major | Medium |
| E-05 | departure from mean field at 0.8 Tc | 3 | Partially Supported | Major | Medium |
| E-06 | noise floor by 1.2 Tc | 1 | Supported | none | High |
| E-07 | estimated 3D-2D crossover temperature | 2 | Cannot Evaluate | Minor | Medium |
| E-08 | crossover explains the disappearance | 2 | Unsupported | Minor | Medium |
| F-01 | demonstrated probe of fluctuations | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gómez Salvador et al., Principles of two-dimensional terahertz spectroscopy of collective excitations: The case of Josephson plasmons in layered superconductors, Phys. Rev. B 110, 094514 (2024) | full_text | corrected |
| C-002 | Kaj et al., Terahertz third harmonic generation in c-axis La1.85Sr0.15CuO4, Phys. Rev. B 107, L140504 (2023) | full_text | confirmed |
| C-003 | Liu et al., Probing inhomogeneous cuprate superconductivity by terahertz Josephson echo spectroscopy, Nature Physics 20, 1751 (2024) | full_text | confirmed |
| C-004 | Kim et al., Strong damping of the c-axis plasmon in high-Tc cuprate superconductors, Physica C 247, 297 (1995) | full_text | confirmed |
| C-005 | Rajasekaran et al., Parametric amplification of a superconducting plasma wave, Nature Physics 12, 1012 (2016) | full_text | confirmed |
| C-006 | Liu and Disa, Excitation-dependent features and artifacts in 2-D terahertz spectroscopy, Opt. Express 32, 28160 (2024) | full_text | confirmed |
| C-007 | Bilbro et al., Temporal correlations of superconductivity above the transition temperature in La2-xSrxCuO4 probed by terahertz spectroscopy, Nature Physics 7, 298 (2011) | full_text | confirmed |
| C-008 | Yuan et al., Dynamical interplay between superconductivity and pseudogap in cuprates as revealed by terahertz third-harmonic generation spectroscopy, Sci. Adv. 10 (2024) | full_text | confirmed |
| C-009 | Chaudhuri et al., Decoupling momentum and energy relaxation rates in cuprate strange metals via giant THz nonlinearities, arXiv (2025) | full_text | confirmed |
| C-010 | Tamasaku et al., Charge dynamics across the CuO2 planes in La2-xSrxCuO4, Phys. Rev. Lett. 69, 1455 (1992) | abstract | confirmed |

## Appendix C: Limits of this review

- The Supplemental Information was not available (not in the PDF, no arXiv ancillary files, no published version listed).
- No raw data. Plot readings are by eye from 600 dpi crops, with about ±10 % on Fig. 5c values and ±0.2 THz on map positions.
- References were read as preprints; [13] as an abstract. Records for [34], [35], [38] were not checked.
