# Review of "High Characteristic Voltage YBCO Josephson Junctions Written With a Focused Helium Ion Beam"

| | |
|---|---|
| Paper | arXiv:2611.19718v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a He-ion-written YBCO junction with IC R = 929 µV at 1.6 K. The junction is clearly Josephson: the critical current interferes in a magnetic field and microwaves produce Shapiro steps at hf/2e. A large characteristic voltage at low temperature is shown, but its value rests on a resistance R that the stated procedure (linear fit, 1–2 mV) does not reproduce from the plotted curves: that fit gives about 5.9 Ω, not 4.97 Ω, at 1.6 K, and a zero-voltage intercept near 68 µA, not 5 µA. This does not prove a large excess current, because the curvature of an ordinary shunted junction also produces such an intercept; it means the paper has not shown how R and the excess current were obtained (an ideal shunted-junction curve with the plotted R and no excess current does follow the data from 20 to 50 K). The attribution of the temperature dependence to hopping at the metal-insulator transition is not established, and the resistance-temperature curve shown has no low-temperature upturn; a modest rise appears only in the resistance taken from the IV curves.

**In plain language.** The team made a tiny superconducting switch and it behaves like one. The headline figure of merit is large at very low temperature, but the way one of its two ingredients was calculated does not match the plotted data. The explanation offered for how the device works has not been tested. Only one device is shown.

## 2. What the paper establishes

- A single-line He-ion write produces a working junction (A-01).
- Coherent supercurrent with field interference for both current directions (E-01), with a common field offset (E-02).
- The ac Josephson effect: steps at hf/2e (E-06).
- IC falls steeply and saturates at low temperature (D-01), with a near-linear region extrapolating to about 53 K (D-02), where R also reaches zero (B-04).
- IC R of roughly 0.9–1 mV at 1.6 K, within published He-FIB values (F-03) and above the 200–400 µV the authors report for their earlier junctions, whose data are not shown (F-01).
- Thermal rounding estimate checks out (C-06).
- The paper states that the process changes cannot be separated (A-04).
The IC(B) data with both polarities and the burned-spot and edge-scan focus checks are sound practice.

## 3. Main problems

### 3.1 Critical

#### I-1: The hopping / metal-insulator-transition explanation is not tested (D-04, D-05, D-06, B-02)

Fig. 3b shows R falling on cooling with no upturn; the upturn can only be read in the IV-derived R of Fig. 4b, a bounded 16% rise that does not show an insulating barrier (B-02). The barrier is within an order of magnitude of 10 kΩ/sq, which is compatible with the picture but does not establish it. The sheet-resistance argument assumes a barrier length of 1 nm; the same 5 Ω is 20 kΩ/sq at 1 nm, 6.7 kΩ/sq at 3 nm and 1.3 kΩ/sq at 15 nm (D-05). The 4.3 → 5 Ω rise is in a model-dependent R and no hopping law is fitted (D-06). A diffusive SNS model describes similar He-FIB junctions, including saturation [C-006], and was not considered (D-04). To resolve: barrier R(T) with IC suppressed on a dose series, and fits of hopping and SNS forms.

### 3.2 Major

#### I-2: R and the excess current do not follow from the stated IV analysis (C-01, C-03, C-04, C-05)

Digitized Fig. 4a (±3 µA), linear fit 1–2 mV: R = 5.9, 5.7, 5.4, 4.34 Ω and intercept 68, 68, 68, about 5 µA at 1.6, 10, 20, 50 K. The paper gives 4.97, 4.96, 4.78, 4.29 Ω and 5 µA at all temperatures; only 50 K agrees. The plotted R is close to V/I at the top of the plotted range. Depending on definition, IC R at 1.6 K ranges from about 0.70 mV ((IC − intercept)×slope) through 0.93 mV (plotted) to 1.10 mV (IC×slope). The large intercepts do not show a large excess current: they fall as the fit window moves up, and an ideal shunted-junction curve with the plotted R and no excess term follows the 20–50 K data from 1.5 mV up. But the paper states no such model, and its own 5 µA is more than 5% of IC above about 30 K (5/64 = 8% at 35 K). To resolve: state the model actually fitted, show it on the curves, release the data.

#### I-3: Figs. 4a and 6 disagree for the same junction at 20 K (E-09)

At 0.9 mV the currents are about 236 and 172 µA, while IC agrees to about 4%. The text does not mention it. The Shapiro spacing supports the voltage axis of Fig. 6. The cause cannot be determined from the paper. It bears directly on how reproducible R and IC R are.

#### I-4: The gain over earlier junctions does not hold over the whole temperature range (F-02)

Fig. 4c gives 195, 122 and 76 µV at 40, 45 and 50 K, at or below the stated earlier 200–400 µV range for 1.6–50 K. The gain is shown up to about 25–30 K, against a baseline whose data are not shown.

#### I-5: The outlook for elevated temperature and circuits outruns the data (F-04)

One junction, no spread, no gain above about 35 K and no supercurrent above about 52 K. The outlook holds for operation up to about 30 K.

## 4. Minor and cosmetic points

- The second transition "52(1) K by the same peak and FWHM definition" is the zero-resistance point; the dR/dT peak is near 61 K with FWHM about 9 K (B-03). Later uses of 52 K as zero resistance stand.
- Electrode dR/dT peaks near 89 K, quoted as 87(2) K (A-02).
- Plateau flat only from about 70 to 85 K (B-01).
- "R stays nearly constant" depends on definition (C-02).
- Process changes: longer beam shuttering and a new tungsten source are described but not counted among the "Four steps" (A-03).
- The bound from field modulation divides one polarity's floor (10 µA) by both maxima (180 µA); per polarity that is 11%. The lowest minima (2.5–7.5 µA) still give about 3–6% for a field-independent supercurrent, but not a bound on a finite-voltage excess current (E-05).
- Negative-polarity maximum is about 86 µA, not 90 (E-03).
- The field-offset explanation for 90 vs 64 µA, and "conservative", are untested (E-04).
- Zero-voltage current not "fully" suppressed; about 10 µA remains (E-08).
- Integer-only steps at one power constrain the current-phase relation weakly (E-07).
- Internal hopping shunt is not needed to explain non-hysteresis; capacitance is unknown (D-07).
- SNS resemblance not fitted (D-03).
- Stray quotation mark in the abstract before "higher than".

## 6. References

Müller et al. supports the "comparable" statement [C-003]; Cybart 2015 and Cho 2018 support their general uses [C-002], [C-004]. The group's AC-response paper supports its use only in part [C-005]. For the 10 kΩ/sq criterion ([11], [13]) and Mott's paper ([23]) only abstracts were read, which do not settle the specific points. Misawa et al. (not cited) offers a diffusive-SNS analysis [C-006].

## 7. Methods

Recipe reporting is detailed; R(T), IC(B) and microwave measurements show what they need to for Josephson behaviour. Gaps: the IV analysis cannot be reproduced, no uncertainties on R or IC R, one junction, no device statistics, no data statement.

## 8. What would settle the open questions

1. Release IV data and fit code; show fits (smallest set for I-2, and I-3 together with item 2).
2. Explain Fig. 4a against Fig. 6 with run and device records.
3. Barrier R(T) with IC suppressed on a dose and length series, with hopping and SNS fits (resolves I-1).
4. IC(B) with a compensated field, shielded and unshielded in one cooldown.
5. IC and R for many junctions, old and new process, one definition.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: IC R = 929 µV at 1.6 K | established in part |
| F-01: above earlier 200–400 µV | established |
| F-02: higher over the same temperature range | established in part |
| F-03: comparable with literature | established |
| E-01: field modulation, coherent supercurrent | established |
| E-06: Shapiro steps | established |
| C-05: excess current below 5% | established in part |
| D-01: steep fall and saturation | established |
| D-04: MIT barrier with hopping | not established |
| A-04: changes not separated | established |
| F-04: encouraging for circuits and elevated temperature | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Line-write recipe | 1 | Supported | none | High |
| A-02 | Film transition and metallicity | 1 | Partially Supported | Cosmetic | High |
| A-03 | Four changes from earlier runs | 1 | Partially Supported | Minor | High |
| A-04 | Changes not separated | 1 | Supported | none | High |
| B-01 | Plateau nearly flat | 1 | Partially Supported | Minor | High |
| B-02 | Upturn and insulating side | 2 | Unsupported | Major | High |
| B-03 | Second transition temperature | 1 | Contradicted | Minor | High |
| B-04 | Supercurrent onset | 1 | Supported | none | High |
| C-01 | Definition of R used | 1 | Contradicted | Major | High |
| C-02 | IC and R trends | 1 | Partially Supported | Minor | High |
| C-03 | Excess current of 5 µA at all temperatures | 2 | Contradicted | Major | High |
| C-04 | 929 µV at 1.6 K | 2 | Partially Supported | Major | Medium |
| C-05 | Excess current below 5 percent | 2 | Partially Supported | Major | Medium |
| C-06 | Thermal rounding parameter | 1 | Supported | none | Medium |
| D-01 | Steep fall and saturation | 1 | Supported | none | High |
| D-02 | Linear extrapolation to 53 K | 1 | Supported | none | High |
| D-03 | Steeper than Ambegaokar–Baratoff, SNS-like | 2 | Partially Supported | Minor | Medium |
| D-04 | Barrier at the MIT with hopping | 2 | Unsupported | Critical | Medium |
| D-05 | Sheet-resistance placement | 2 | Unsupported | Major | Medium |
| D-06 | R rise as hopping signature | 2 | Unsupported | Major | Medium |
| D-07 | Hopping shunt and lack of hysteresis | 2 | Unsupported | Minor | Medium |
| E-01 | Field modulation | 1 | Supported | none | High |
| E-02 | Offset is background field | 1 | Supported | none | Medium |
| E-03 | 90 µA against 65 µA | 1 | Partially Supported | Cosmetic | High |
| E-04 | IC R values are conservative | 2 | Unsupported | Minor | Medium |
| E-05 | Excess current bound from modulation | 2 | Partially Supported | Minor | High |
| E-06 | Shapiro steps | 1 | Supported | none | High |
| E-07 | Only integer steps | 2 | Partially Supported | Minor | Medium |
| E-08 | Zero-voltage current fully suppressed | 1 | Contradicted | Minor | High |
| E-09 | Fig. 6 is this junction at 20 K | 1 | Partially Supported | Major | High |
| F-01 | Higher than earlier lab junctions at 1.6 K | 2 | Supported | none | Medium |
| F-02 | Higher over the whole temperature range | 2 | Partially Supported | Major | High |
| F-03 | Comparable with literature | 1 | Supported | none | Medium |
| F-04 | Outlook for RSFQ, AQFP, SQUIDs | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | A. E. White et al., Ion-beam-induced destruction of superconducting phase coherence in YBa2Cu3O7-d, Phys. Rev. B 37, 3755 (1988) | abstract | confirmed |
| C-002 | S. A. Cybart et al., Nano Josephson superconducting tunnel junctions in YBa2Cu3O7-d directly patterned with a focused helium ion beam, Nature Nanotechnology 10, 598 (2015) | full_text | confirmed |
| C-003 | B. Müller et al., Josephson junctions and SQUIDs created by focused helium-ion-beam irradiation of YBa2Cu3O7, Phys. Rev. Applied 11, 044082 (2019) | full_text | confirmed |
| C-004 | E. Y. Cho et al., Superconducting nano Josephson junctions patterned with a focused helium ion beam, Appl. Phys. Lett. 113, 022604 (2018) | abstract | confirmed |
| C-005 | A. Parachikunnumal et al., AC response across the metal-insulator transition of YBCO Josephson junctions fabricated with a helium-ion beam, Appl. Phys. Lett. 129, 012601 (2026) | full_text | confirmed |
| C-006 | T. Misawa et al., Josephson transport in YBa2Cu3O7 weak links created by focused-helium-ion-beam irradiation: analysis based on diffusive-SNS-junction model, arXiv:2608.20109 (2026) | full_text | confirmed |
| C-007 | N. F. Mott, Conduction in non-crystalline materials III. Localized states in a pseudogap and near extremities of conduction and valence bands, Philos. Mag. 19, 835 (1969) | abstract | confirmed |
| C-008 | S. A. Cybart et al., Comparison of Y-Ba-Cu-O films irradiated with helium and neon ions for the fabrication of Josephson devices, IEEE Trans. Appl. Supercond. 24 (2014) | abstract | confirmed |
| C-009 | V. Ambegaokar and A. Baratoff, Tunneling between superconductors, Phys. Rev. Lett. 10, 486 (1963) | abstract | confirmed |
| C-010 | V. Ambegaokar and B. I. Halperin, Voltage due to thermal noise in the dc Josephson effect, Phys. Rev. Lett. 22, 1364 (1969) | abstract | confirmed |
| C-011 | M. Pröpper et al., Toward a voltage standard using YBa2Cu3O7-x Josephson junction arrays fabricated by He-FIB, IEEE Trans. Appl. Supercond. 36 (2026) | abstract | confirmed |
| C-012 | Z. Chen et al., High-temperature superconducting YBa2Cu3O7-d Josephson junction fabricated with a focused helium ion beam, Chinese Phys. Lett. 39, 077402 (2022) | abstract | confirmed |

## Appendix C: Limits of this review

Raw data were not available; values were digitized from embedded figure images (about ±3 µA in Fig. 4a). References [11], [13], [23], [14], [15], [21], [22], [26] were read as abstracts only. [1]–[10] and [16]–[20] were checked as records at most. Books [9], [10] were not checked. No supplementary material exists. Unpublished earlier junction data could not be examined.
