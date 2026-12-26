# Review of "Anomalous Low-Energy Thermal Transport in the 1/9 Magnetization Plateau of a Kagome Antiferromagnet"

| | |
|---|---|
| Paper | arXiv:2612.13609, v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports thermal conductivity and thermal Hall measurements on one YCu3(OH)6.5Br2.5 crystal from 14 to 18 T, the lower part of the 1/9 magnetization plateau. The field suppression of κxx below 14 T (C-04), a rise of a few percent from 14 to 18 T near 0.8 to 1 K (C-05) and a thermal Hall bound far below the conductance quantum (D-01) stand. The interpretation is weaker than written. The paper's own Fig. 1a shows the magnetization still rising by about 15% across the window (B-03), so the contrast between a fixed magnetization and a changing κ is not shown. The paper's panels also disagree by up to several percent, mainly in the ratio to zero field, and the calibration uncertainty is not quantified, while the anomaly is 1 to 4% (C-06). The sign reversal lies below about 0.6 K in the plotted data, not 0.7 K (C-07).

**In plain language.** The authors measured how heat moves through a magnetic crystal in a strong field and saw small changes. The changes are probably related to the magnetism, but the measurements do not yet show that they point to something new. The amounts are a few percent, and different graphs in the paper do not fully agree with each other.

## 2. What the paper establishes

- κxx falls with field below 14 T (C-04), consistent with earlier work and with a phonon-scattering reading (E-01).
- κxx(18 T) exceeds κxx(14 T) near 0.8 to 1 K, seen in field sweeps and temperature sweeps (C-05); the 10 and 12 T curves give a useful comparison (C-09).
- The thermal Hall conductance per layer is within a few hundredths of the conductance quantum at 14 and 18 T (D-01), which bounds predictions of order K0 (D-03). The wording is appropriately limited.
- The low-temperature reversal cannot come from a simple gap-induced reduction of scattering (E-02).
- The paper states that κxx cannot tell heat carriers from scatterers (E-07) and that only one crystal was measured (A-01).
- Magnetization is temperature independent between 0.6 and 1.6 K in the replotted data (B-02). The lead heat-leak estimate is consistent (A-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The window is not a fixed-magnetization plateau (B-01, B-03)

From the vector data of Fig. 1a, Mc is 0.102 µB/Cu at 14 T and 0.117 at 18 T, and dMc/dH at 14 T is three times its minimum. Ref. [40], cited by the paper for specific heat, reads the plateau as 15 to 28 T with a crossover near 16 T. The measured window therefore covers the approach to the plateau. A statement limited to "M varies more slowly near 18 T" would stand. Magnetization of the measured crystal and κ data deeper in the plateau would resolve it.

#### I-2: Accuracy of the few-percent effects is not shown (C-06)

At 0.81 K, κ(14 T)/κ(0) is 0.90 from the field sweep of Fig. 2 and about 0.95 from the temperature sweeps of Fig. 1b. Ref. [36] agrees with Fig. 2. Fig. 2 and Fig. 3 differ by 1 to 1.5% in κ(18)/κ(14) at 1.7, 0.81 and 0.58 K. The quoted 1% reproducibility is not illustrated, and the Appendix says the calibration contribution to ΔT was not quantified. With ΔT/T of 2 to 4% and residuals of 0.2 to 0.3% per thermometer, an uncancelled calibration error could be several percent (an upper-end estimate, assuming independent residuals and no heater-off zero). κ(18)/κ(14) from Fig. 1b matches Fig. 3b, so the zero-field mismatch does not by itself undo the anomaly. The near-1 K rise appears in all data sets; its size and temperature dependence are uncertain. Related points on reproducibility (A-02) and the 14 T suppression (C-03) are minor.

#### I-3: The reversal temperature is overstated (C-07)

At 0.64 K, κ(18)/κ(14) = 1.009 and κ(16)/κ(14) = 1.001 in Fig. 3a: κ still rises with field. The crossing is between 0.55 and 0.64 K. Below that the evidence is the lowest two or three temperatures.

#### I-4: The case for new low-energy degrees of freedom is incomplete (E-05, E-06, F-05, F-06)

The paper's reversal argument does rule out a simple reduction of scattering (E-02). Its further step, that a 1 K peak lies far below gaps in kelvin, adds nothing: activated and resonant processes act well below their gap energy, so it does not exclude gap-related phonon scattering (E-05). Ref. [40] shows the specific-heat crossover moving with temperature through the window, an alternative not examined (a hypothesis here, not a demonstrated explanation). Coupling of magnetic excitations to phonons was already reported (ref. [36]), and gapless excitations in the plateau were reported from specific heat (ref. [40]). The "establish" and "must satisfy" wording goes beyond one crystal.

## 4. Minor and cosmetic points

- A-02: no repeat data are shown for the 1% reproducibility; Fig. 3b supports about 1% in κ(18)/κ(14).
- C-03: the 10% suppression holds in the field sweeps and agrees with ref. [36], but Fig. 1b gives about 5% at 0.81 K; unexplained.
- A-03: cooling-protocol test not shown. A-05: Fig. 3 field and temperature sweeps agree, Fig. 2 less well.
- C-02: "pronounced" dependence is a few percent, and Fig. 1b stops at 2 K.
- C-08: the 0.58 K curve is not monotonic point by point, and Fig. 3 shows no 14–18 T fall there.
- C-06 context: above about 1.9 K, κ(18)/κ(14) is below 1 (to 0.977), not discussed beyond "weak temperature dependence".
- D-02: at 18 T below 4 K, 33 of 38 Hall points are positive (mean +0.017 K0), inside the ±0.03 uncertainty but one-signed.
- F-01: J is 60 to 80 K in the literature, and ref. [11] gives 60 K; OH/Br bond randomness stressed there is not mentioned.
- F-03: ref. [40]'s gapless-excitation result should be stated.

## 6. References

Ref. [36] supports the quoted suppression and gap; its flat 0.605 K curve does not support a reversal as high as 0.7 K. Ref. [40] supports the specific-heat statement. Ref. [22] (arXiv version) supports temperature independence and a plateau near 20 T, not constancy from 14 T. Ref. [29] supports the vanishing Chern number (the spin Chern number is non-zero). Refs. [11] and [37] give 60 and 80 K for J. Ref. [41] was not read.

## 7. Methods

Calibration is described but not propagated. Data sets should be reconciled. One crystal. The Hall antisymmetrisation is standard and adequate for the stated bound. The field window should be matched to thermodynamic data. No data statement.

## 8. What would settle the open questions

1. Overlay field sweeps and temperature sweeps at 0, 14 and 18 T with run labels and error bars, including calibration propagation (smallest set for I-2 and I-3).
2. Field sweeps at 0.45, 0.55, 0.65 and 0.75 K.
3. Magnetization on the measured crystal and κ to at least 25 T (I-1).
4. A second crystal.
5. A resonant-scattering calculation using the specific heat or gap across the window (I-4).
6. A zero-signal thermal Hall reference.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: κ falls below onset | established |
| C-05: κ rises 14–18 T at intermediate T | established |
| C-06: appears below 2 K, peaks near 1 K | established in part |
| C-07: sign reversal below 0.7 K | established in part |
| B-03: magnetization nearly fixed | established in part |
| E-06: low-energy degrees of freedom | established in part |
| D-01: no discernible Hall signal | established |
| D-03: constraint on chiral proposals | established |
| F-05: anomalous transport in the plateau | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single crystal, two runs | 1 | Supported | none | High |
| A-02 | Reproducibility across field histories | 2 | Cannot Evaluate | Minor | Medium |
| A-03 | No cooling-protocol dependence | 1 | Cannot Evaluate | Minor | Medium |
| A-04 | Calibration fit residuals | 1 | Supported | none | Medium |
| A-05 | Field-sweep and temperature-sweep ratios agree | 2 | Partially Supported | Minor | High |
| A-06 | Lead heat leak small | 1 | Supported | none | Medium |
| B-01 | Plateau range 14–25 T | 2 | Partially Supported | Major | High |
| B-02 | Magnetization temperature independent | 1 | Supported | none | High |
| B-03 | Magnetization fixed while κ evolves | 2 | Partially Supported | Major | High |
| C-01 | Zero-field phonon maximum | 1 | Supported | none | Medium |
| C-02 | Field dependence below 2 K | 1 | Partially Supported | Minor | High |
| C-03 | 10% suppression at 14 T | 2 | Partially Supported | Minor | High |
| C-04 | Decrease below onset | 1 | Supported | none | High |
| C-05 | Increase 14–18 T | 2 | Supported | none | Medium |
| C-06 | Onset, maximum and suppression with T | 2 | Partially Supported | Major | Medium |
| C-07 | Sign reversal below 0.7 K | 2 | Partially Supported | Major | Medium |
| C-08 | Monotonic decrease at 0.58 K | 1 | Partially Supported | Minor | High |
| C-09 | Control below onset versus plateau | 2 | Supported | none | Medium |
| D-01 | No discernible thermal Hall signal | 2 | Supported | none | Medium |
| D-02 | No systematic Hall signal | 1 | Partially Supported | Minor | Medium |
| D-03 | Constraint on chiral proposals | 2 | Supported | none | Medium |
| E-01 | Spin-phonon scattering below onset | 1 | Supported | none | Medium |
| E-02 | Gap scattering cannot explain low-T behaviour | 2 | Supported | none | Medium |
| E-03 | Gap estimate | 2 | Supported | none | Medium |
| E-04 | Specific heat contrast | 2 | Supported | none | Medium |
| E-05 | Characteristic scale excludes thermal activation | 3 | Partially Supported | Major | Medium |
| E-06 | Low-energy degrees of freedom | 3 | Partially Supported | Major | Medium |
| E-07 | Carrier or scatterer undetermined | 1 | Supported | none | High |
| F-01 | J of about 80 K | 1 | Partially Supported | Minor | High |
| F-02 | Earlier energy scale | 1 | Supported | none | High |
| F-03 | Nature of the state largely unexplored | 1 | Partially Supported | Minor | Medium |
| F-04 | Extends earlier thermal conductivity | 2 | Supported | none | Medium |
| F-05 | Results establish anomalous transport | 2 | Partially Supported | Major | Medium |
| F-06 | Constraints any theory must satisfy | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Hong et al. 2022 (arXiv:2205.13667) | full_text | confirmed |
| C-002 | Zheng et al. 2025 (arXiv:2409.05600) | full_text | confirmed |
| C-003 | Suetsugu et al. 2024 (arXiv:2310.10069) | full_text | confirmed |
| C-004 | Liu et al. 2022 (arXiv:2107.12712) | full_text | confirmed |
| C-005 | Suetsugu et al. 2024 (arXiv:2407.16208) | full_text | confirmed |
| C-006 | He et al. 2024 (arXiv:2407.20629) | full_text | confirmed |
| C-007 | Jeon et al. 2024 (arXiv:2311.11619) | abstract | confirmed |

## Appendix C: Limits of this review

- Journal versions were not read; arXiv versions were used.
- Refs. [13], [18], [30] and several background records were not checked; ref. [41] was not read.
- The raw data, sample dimensions and analysis were not available. Plot values come from the PDF's vector coordinates and inherit whatever processing produced the plots.
- The resonant-scattering argument in E-02 and E-05 is standard physics recalled, not checked against a source in this run, and no model was computed.
- The literature search for later high-field transport data was brief.
