# Review of "Enhancing the Sensitivity of Amorphous MoSi SNSPDs by Helium Ion Irradiation"

| | |
|---|---|
| Paper | arXiv:2611.41014v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper irradiates amorphous MoSi nanowire single-photon detectors and films with 30 kV He ions and reports higher photon sensitivity, lower switching current, lower Tc and slightly higher sheet resistance, explained with SRIM simulations. The measured trends in switching current, Tc and sheet resistance stand, and the detectors at 500 and 1000 ions/nm2 saturate at a lower fraction of their switching current than the reference. No further sensitivity gain is seen between 500 and 1000 ions/nm2, and the explanations are weaker than worded: the thermal-coupling data do not support the dismissal of a thermal contribution (Fig. 3a varies by far more than its error bars), and composition and thickness changes are simulated, not measured: thinning cannot account for the Tc fall, and a rough estimate of this review suggests that the composition change does not either. Verdicts: 20 Supported, 11 Partially Supported, 3 Unsupported, 2 Contradicted, 0 Cannot Evaluate. No finding is Critical.

**In plain language.** Hitting these light detectors with helium ions makes them respond fully at a lower share of the current at which they stop superconducting, and this is measured. Why it happens is less settled than the paper suggests. The changes in film make-up it describes come from a computer simulation. One of its own graphs shows larger changes in the heat flow to the substrate than the text allows for, so the part that heat flow plays is left open.

## 2. What the paper establishes

- Switching current falls almost linearly with fluence, 15.8 to 8.4 uA (B-02), with repeated sweeps on each device.
- Normalized detection and saturation currents are lower after irradiation at 780 nm, so MoSi sensitivity can be raised (F-01); a longer cut-off is a reasonable, untested expectation (F-02).
- Tc falls in both films, by 29 % and 38 % at 2000 ions/nm2, while Rs rises only about 5 % (D-01 to D-04, D-09).
- The retrapping current halves (C-01).
- SRIM predicts intermixing at both interfaces and sputtering confined to the cap (E-01, E-02, E-06).
- The paper's own analysis shows that thinning cannot explain the Tc fall (E-05).
- The effect on film composition is examined, by SRIM simulation only, as the paper says (E-09).
- Partial irradiation of the straight segments follows published practice (A-01).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The thermal-coupling data do not support dismissing a thermal contribution (C-04, C-05)

The text says the variation of beta_eff is comparable to the experimental uncertainty. Fig. 3a gives 55.5 +/- 3.6 (unirradiated), 71.8 +/- 6.2, 29.9 +/- 2.0 and 48.8 +/- 8.3 W m^-2 K^-4: the 500 ions/nm2 value is about six combined bars below the reference. The minimum coincides with the lowest normalized detector currents, and between 500 and 1000 Tc falls further with no further gain in either current. So "the gap reduction dominates, thermal coupling plays a minor role" is not established; a Tc contribution is plausible. The data do not show a thermal effect either: at 100 ions/nm2 beta_eff is higher than the reference. Reduced thermal conductance was reported to contribute substantially in He-irradiated NbTiN [C-003].

beta_eff is also a derived value: the review reproduces all four points with Iret^2 Rs/[w^2(Tc^4 - 1 K^4)], w = 100 nm, using Tc and Rs of fully irradiated cloverleafs (C-02). Ref. 22's version of this relation has an extra factor of 4 [C-003], so the absolute values should not be compared across the two works. Its real uncertainty may be larger than plotted, in which case the data cannot decide the question either way.

![Fig. 3 of the paper](figures/fig3.png)

*Upper panel: compare the spread of the four beta_eff points with their error bars. From Fig. 3 of Wietschorke et al., arXiv:2611.41014v1; cropped.*

#### I-2: The sensitivity gain is not monotonic (B-01)

Fig. 2a gives the lowest normalized currents at 500 ions/nm2; at 1000 Idet,norm is flat and Isat,norm higher. "Increases with increasing He-ion fluence" holds up to 500 only, for one wavelength and an unstated number of devices. The text reports the slight rise at 1000, but the abstract and conclusion do not carry that limit.

#### I-3: The attribution to thickness and composition is not shown (D-08, E-04, E-08)

The Tc fall is attributed in the abstract to thickness and stoichiometry changes. The paper shows thickness is insufficient. An order-of-magnitude estimate from Fig. 8 and the film series of ref. 17 [C-004] gives about 0.3 K from the average Si increase at 500 ions/nm2, against 1.1 K measured (good to perhaps a factor of two). The body of the paper says the contributions cannot be separated; the abstract does not. The resistance rise is assigned to thickness only by a fit whose thickness rate has a 48 % uncertainty. The oxidation model's agreement with Rs depends on the free threshold cthr = 1; with 2.0 to 2.6 O per host atom, as for stoichiometric oxides, it would predict about 1.6 to 2.1 % instead of about 4.2 %.

## 4. Minor and cosmetic points

- B-06: the markers of Fig. 1 (1000 ions/nm2) give Idet/Isw = 3.39/8.36 = 0.41 and Isat/Isw = 0.62, whereas Fig. 2a plots 0.38 and 0.54. A different device or fit might explain this; the paper states neither. Both pairs lie below the unirradiated values.
- B-03: text gives 0.52, 0.66, 0.36, 0.37; Fig. 2a shows about 0.535, 0.68, 0.378, 0.381.
- B-05: plateau width from Fig. 2a is about 32 % to 46 % with a maximum near 51 % at 500, not simply 35 % to 45 %.
- B-04: Fig. 1's fitted plateau is about 243 kcps, not above 250 kHz.
- C-02: state the beta_eff equation, prefactor and inputs.
- D-05: the excluded Film B point is attributed to a defect without evidence.
- D-06: Film A diffusivity has two points and rises.
- D-07: Film B fit has four parameters for four points; eta v^(2/3) = 1 for Film A is undetermined; both curves use d0 = 5.0 nm although the films are 4.9 and 5.1 nm; Table I units of eta v^(2/3) and rr are interchanged.
- A-03: ref. 24 is on a germanide, not a silicide; ref. 25 carries the statement.
- F-03: normal-state transport changes little.

## 6. References

Refs. 17, 22, 25, 28, 34 and 43 support their use; ref. 18's model was developed for NbTiN and supports its use in part; ref. 24 does not support the silicide statement. All were read as arXiv versions. Records of the 43 references with DOIs were found, with no retraction or correction notice reported.

## 7. Methods

Sound: an unirradiated control with a fluence series, repeated switching-current sweeps, two films for transport, measured diffusivity, partial irradiation to avoid current crowding, and stated caveats on SRIM and cthr. Gaps: one count-rate curve shown, device numbers missing, error bars defined only for Fig. 2, one wavelength, beta_eff equation missing, an under-constrained resistance fit, no measured composition, data on request only.

## 8. What would settle the open questions

1. All count-rate curves with fits and Isw, and several devices per fluence (B-01, B-06). This and item 2 address the detector findings.
2. The beta_eff equation and inputs, Tc measured on the wires, and device-to-device spread (C-02, C-04, C-05).
3. Depth-resolved composition and thickness of irradiated films (E-08, E-09).
4. A value of cthr fixed independently of Rs (E-04).
5. Measurements at 1550 nm or longer (F-02).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Sensitivity increases with fluence | established in part |
| B-02: Switching current falls | established |
| C-05: Gap reduction dominates the enhancement | established in part |
| D-03: Size of the Tc reduction | established |
| D-04: Sheet resistance rises about 5 % | established |
| E-01: Intermixing in the SRIM simulation | established |
| E-08: Attribution of the Tc and Rs changes | established in part |
| E-09: Impact on material composition | established (by simulation only) |
| F-01: Sensitivity can be enhanced | established |
| F-02: Potential for longer wavelengths | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Partial irradiation and current crowding | 1 | Supported |  | High |
| A-02 | Gap in prior work | 1 | Supported |  | Medium |
| A-03 | Silicide detectors to 29 um | 1 | Partially Supported | Cosmetic | High |
| B-01 | Sensitivity increases with fluence | 2 | Partially Supported | Major | High |
| B-02 | Switching current falls | 1 | Supported |  | High |
| B-03 | Quoted normalized currents | 1 | Contradicted | Minor | High |
| B-04 | Dark counts and count rate at 1000 | 1 | Partially Supported | Cosmetic | High |
| B-05 | Plateau width 35 % to 45 % | 2 | Partially Supported | Minor | Medium |
| B-06 | Fig. 1 against Fig. 2a at 1000 ions/nm2 | 2 | Partially Supported | Minor | Medium |
| C-01 | Retrapping current halves | 1 | Supported |  | High |
| C-02 | How beta_eff was obtained | 2 | Partially Supported | Minor | High |
| C-03 | beta_eff has no systematic trend | 1 | Supported |  | Medium |
| C-04 | Variation within uncertainty | 2 | Contradicted | Major | High |
| C-05 | Gap reduction dominates the enhancement | 2 | Partially Supported | Major | High |
| D-01 | Tc of Film A | 1 | Supported |  | High |
| D-02 | Tc of Film B | 1 | Supported |  | High |
| D-03 | Size of the Tc reduction | 1 | Supported |  | High |
| D-04 | Sheet resistance rises about 5 % | 1 | Supported |  | Medium |
| D-05 | Excluded Film B point | 1 | Unsupported | Minor | High |
| D-06 | Diffusivity barely changes | 1 | Partially Supported | Cosmetic | High |
| D-07 | Parameters of the resistance fit | 1 | Unsupported | Minor | High |
| D-08 | Resistance rise is a thickness effect | 2 | Partially Supported | Major | Medium |
| D-09 | Tc is affected much more than Rs | 1 | Supported |  | High |
| D-10 | Agreement with Kohopaa et al. | 1 | Supported |  | High |
| E-01 | Intermixing in the SRIM simulation | 1 | Supported |  | Medium |
| E-02 | Sputtering does not reach the MoSi | 1 | Supported |  | High |
| E-03 | Effective thickness from the oxidation model | 1 | Supported |  | Medium |
| E-04 | Rs agreement supports the oxidation model | 2 | Unsupported | Major | Medium |
| E-05 | Tc fall is not a thickness effect | 1 | Supported |  | Medium |
| E-06 | Interface Si content in the simulation | 1 | Supported |  | High |
| E-07 | Si incorporation can contribute | 2 | Supported |  | Medium |
| E-08 | Attribution of the Tc and Rs changes | 2 | Partially Supported | Major | Medium |
| E-09 | Impact on material composition | 2 | Supported |  | Medium |
| F-01 | Sensitivity can be enhanced | 2 | Supported |  | Medium |
| F-02 | Potential for longer wavelengths | 2 | Supported |  | Medium |
| F-03 | Properties strongly modified | 1 | Partially Supported | Cosmetic | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-002 | Strohauer et al., doi:10.1002/qute.202300139 | full_text | confirmed |
| C-003 | Strohauer et al., doi:10.1063/5.0259935 | full_text | corrected |
| C-004 | Grotowski et al., doi:10.1088/2633-4356/ae9684 | full_text | confirmed |
| C-005 | Hampel et al., doi:10.1063/5.0331641 | full_text | confirmed |
| C-006 | Taylor et al., doi:10.1364/OPTICA.509337 | full_text | confirmed |
| C-007 | Kohopää et al., doi:10.1063/5.0202851 | full_text | confirmed |
| C-008 | Zhang et al., doi:10.1088/1361-6668/ac1524 | full_text | confirmed |
| C-010 | Strohauer et al., doi:10.1126/sciadv.adt0502 | full_text | confirmed |

## Appendix C: Limits of this review

- No raw data; values were read from the PDF figures with the stated reading uncertainties.
- Outside sources were read as arXiv versions, and only the passages that bear on their use; published versions were not opened.
- Refs. 26, 32, 33, 35, 36, 42 and other background references were not opened; no finding rests on them.
- The literature search for earlier He-ion work on silicides was two web searches, not a systematic review.
- The Tc estimate in I-3 is a rough estimate of this review, not a calculation the paper makes.
