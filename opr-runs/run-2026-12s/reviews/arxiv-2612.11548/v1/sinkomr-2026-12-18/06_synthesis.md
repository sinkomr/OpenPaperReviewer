# Review of "Heat-Driven Voltage Amplification in a Superconducting Tunnel Junction"

| | |
|---|---|
| Paper | arXiv:2612.11548v1 (cond-mat.supr-con), 7 Dec 2026 |
| Notices on the paper | none found (arXiv abstract page, opened 2026-12-18) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports an Al/AlOx/Cu–Al tunnel junction with gap ratio 0.47 in which on-chip heaters raise the electron temperature of the large-gap electrode at a 25 mK bath. The heated I–V curve then has a bipolar region with current against voltage and negative differential resistance (NDR). With series loads of 11–14 kΩ the junction voltage changes by 7.7–11.4 dB (Fig. 3; up to about 15 dB at other loads in the plotted data) more than the source voltage for a 1 µV peak input; a second device and bath temperatures up to 200 mK show the same trend. These results hold in the form stated: they are quasi-static, the output voltage is inferred from the measured current, the heating attribution is plausible but not fitted, and the abstract's heating power (100 pW) disagrees with the text (68 pW). The most important reason for caution is the final claim: the data establish quasi-static gain of a one-port circuit with a room-temperature load and bias, whereas the abstract says they "establish" the effect as a mechanism for direct voltage-to-voltage amplification; bandwidth and noise are unmeasured, as the paper itself says, and the total power of the bias circuit (about 16 nW by my calculation) is much larger than the quoted 68 pW.

**In plain language.** The authors heat one side of a very small superconducting junction in a cryostat so that it produces a small electrical current against the voltage across it. Putting a resistor in series with the junction then turns small changes of the input voltage into larger changes of the junction voltage. They show this gain, up to about a factor of four in voltage (12 dB), only for slow, step-by-step signals. They do not yet show that it works for fast signals, how much noise it adds, or that the whole circuit could sit inside the cryostat.

## 2. What the paper establishes

- Heating the larger-gap Al electrode produces a current against the junction voltage on both polarities, absent without heating (A-06, A-09, B-01). A simple BCS tunnelling calculation of mine (Eq. B1 with the paper's gaps and resistance) gives the observed current scale for a hot-electrode temperature of about 0.4 K.
- The load dependence of the gain follows the textbook negative-resistance divider formula (Eq. 1; B-02, C-01, C-02, C-03), with measured values 7.7, 9.8, 11.4 dB at 11, 12.5, 14 kΩ (compression-limited below the differential prediction) and gains above 10 dB at 1 µV peak (C-04), at 4.3–8.6 dB up to 200 mK (C-05). The 10 dB threshold survives a calibration error of up to about 20 % in the gain-determining term (my sensitivity estimate, B-03).
- Device parameters and their consistency: gaps 87 and 185 µeV, ratio 0.47, inside the ranges used in [24] and [17] (A-02, A-03), the heating-power arithmetic (A-04), junction numbers (A-01) and a critical current consistent with a standard estimate (A-08). The heater-off control and the heater-power series are shown (Fig. 6). The paper states its limitations openly on p. 5, including that bandwidth, noise and total power are not covered.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: "Establish ... a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures" is broader than the evidence (D-03)

What is shown is a stepped, quasi-static response (Figs. 3–5, 7–8; App. A4) of a one-port circuit: the input is a source voltage behind 10–17 kΩ and the output is the voltage across the same junction terminals, so the gain depends on the source resistance relative to |rd| ≈ 19 kΩ (Eq. 1). The load and the heater-bias resistor are at room temperature (p. 5), the output voltage is reconstructed from the current (B-03), the junction-voltage line is filtered at 3 Hz (App. A2), no modulation frequency is given, and "the electrical bandwidth and input-referred noise remain to be measured" (p. 5). [24] lists gain, compression, distortion, noise, bandwidth and thermal load as the figures of merit of this kind of amplifier (C-001); gain and distortion are measured here, the others are not. The 100 MHz cutoff the paper quotes is [24]'s value for a 1 µm² junction; for these 50 µm² devices the same formula gives about 1–2 MHz (D-05, assumption: 50 fF/µm² from [24]). The paper states these limits on p. 5 and its abstract says "quasi-static" earlier, but the abstract's last sentence repeats "establish" without the qualifier and Sec. I (p. 2) writes "establishing its viability for direct voltage-to-voltage amplification at mixing-chamber temperatures", so the headline wording goes beyond the limits the paper itself states. What stands: quasi-static gain up to about 11–15 dB at 25 mK, 4.3 dB at 200 mK, with heater-on and heater-off control, on two devices (D-01, C-04, C-05). What would resolve it: gain versus frequency to the MHz range, the input-referred noise, and a measurement with the load and bias circuit at the mixing chamber.

## 4. Minor and cosmetic points

- A-05 (Minor, Contradicted): the abstract gives "an estimated heating power of 100 pW"; the text, Fig. 1(c), Fig. 6 and the Fig. 4 discussion give 68 pW (≈ 70 pW).
- A-07 (Minor): the thermal origin is plausible and the size is right for a hot-electrode temperature of ≈ 0.4 K (my calculation), but no electrode temperature is measured, Eq. B1 is not fitted, and no control heats the cold electrode. The Fig. 6 curves for 22 and 73 pW coincide, which a hot-Fermi-distribution picture with temperature rising with power would not predict without saturation (speculation; assumptions in A-07).
- A-10 (Minor, Unsupported): the "thermal anchoring of the cold electrode" explanation is untested and does not address why the hot-electrode current is flat.
- B-03 (Minor): output voltage inferred from the current; no calibration of the current channel, divider or Rseries; the quoted ± are statistical. Estimated systematic effect ±0.3 dB for 5 %.
- C-06 (Minor): the gain–linearity attribution to the NDR branch is untested, and Fig. 5(b) is selected on harmonics above the noise.
- C-08 (Minor): Device B's DC characteristic, heating power and rd are not shown, so its x axis cannot be checked.
- D-04 (Minor): "low local heating power" counts 68 pW; the 1 MΩ bias resistor at 125 nA dissipates 15.6 nW (calculation), 230 times more; the paper states the limitation in the same paragraph.
- D-05 (Minor): see I-1; the cutoff is for a different junction area.
- D-02 (Minor, Cannot Evaluate): the first-demonstration claim is hedged; my check was limited.
- Not given: the magnetic field value (Q-5), the modulation frequency and number of phase points (Q-6), the Ic measurement (Q-9), the number of measured operating points left out (Q-10), data and code availability.
- Fig. 3 and Fig. 5(a) use different statistics (s.d. versus s.e. over ten cycles); each is stated in its caption.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

[24] (theory proposal), [14] (condition that the hot electrode has the larger gap), [17] (gap-ratio range), [25] (S/I/NS configuration), [19] (Cu trap), [1] (cooling-power limit at the mixing chamber) and [10] (a thermally modulated SINIS amplifier, simulation) were opened, in their arXiv versions, and support what the paper cites them for; for [24] the 100 MHz cutoff is correct for its 1 µm² junction but does not carry over (C-001 to C-007). Of the 24 references with an identifier, 23 were re-checked against their records in Phase 7 and match (no notices found). [20] and [26] were not opened and the review makes no use of them.

## 7. Methods

Sound: heater-off control and heater-power series; reference-point subtraction against drift; correct circuit law; gap extraction by a standard method; recomputable arithmetic. Gaps: no electrode temperature or Eq. B1 fit, no calibration or direct output check, no stated field, no Device B characterization, no data availability statement (Topics 1–7 in `05_methods.md`).

## 8. What would settle the open questions

1. Gain versus frequency to a few MHz, and input-referred noise, with the load and bias at the mixing chamber (resolves I-1; smallest set for the one Major finding).
2. A direct measurement of VT against the reconstructed output at one operating point, with calibrations (B-03).
3. A fit of Eq. B1 to the heated characteristics with the hot-electrode temperature free, and its dependence on heater power (A-07, A-10).
4. Device B's DC characteristic, heating power and rd (C-08).
5. The total dissipation of the bias circuit and the load (D-04); correction of the abstract's 100 pW (A-05).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-06: heating the larger-gap electrode drives a current against the junction voltage | established |
| B-01: measured DC characteristic exhibits NDR enabling amplification with a series load | established |
| C-04: gains exceeding 10 dB for 1 µV maximum amplitude | established |
| C-05: amplification observed up to 200 mK | established |
| D-01: quasi-static thermoelectric voltage amplification at 25 mK | established |
| D-03: establishes bipolar thermoelectricity as a mechanism for direct voltage-to-voltage amplification at mixing-chamber temperatures | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | The junction has an overlap area of approximately 50 µm2 and an est… | 1 | Supported | none | High |
| A-02 | fits to their temperature dependence in Fig. 2(b) give zero-tempera… | 1 | Supported | none | Medium |
| A-03 | is close to the value of 0.5 assumed in the theoretical proposal [2… | 1 | Supported | none | High |
| A-04 | the estimated power delivered to the Al electrode is approximately… | 1 | Supported | none | Medium |
| A-05 | At an estimated heating power of 100 pW applied to this electrode, | 1 | Contradicted | Minor | High |
| A-06 | Heating the electrode with the larger superconducting gap drives a… | 2 | Supported | none | High |
| A-07 | The junction therefore delivers DC electrical power, converting par… | 2 | Partially Supported | Minor | Medium |
| A-08 | the residual current near zero voltage remains well below 1 nA, com… | 1 | Supported | none | Medium |
| A-09 | show that the thermoelectric branch remains relatively stable over… | 1 | Supported | none | High |
| A-10 | This behavior is consistent with effective thermal anchoring of the… | 1 | Unsupported | Minor | Medium |
| A-11 | The bipolar response requires a temperature bias in which the elect… | 1 | Supported | none | High |
| B-01 | the measured DC current–voltage characteristic exhibits a region of… | 2 | Supported | none | High |
| B-02 | In the quasistatic resistive-circuit model, local stability require… | 1 | Supported | none | High |
| B-03 | For finite-amplitude measurements, the voltage gain is obtained by… | 1 | Partially Supported | Minor | Medium |
| C-01 | increasing RL from 11 to 12.5 and 14 kΩ increases the finite-amplit… | 1 | Supported | none | Medium |
| C-02 | this construction gives 7.8 dB, consistent with the measured 7.7 dB. | 1 | Supported | none | High |
| C-03 | in general agreement with the differential prediction of Eq. 1. | 1 | Supported | none | Medium |
| C-04 | we obtain voltage gains that exceed 10 dB for an input with a maxim… | 2 | Supported | none | Medium |
| C-05 | Amplification is also observed at bath temperatures up to 200 mK. | 1 | Supported | none | Medium |
| C-06 | The gain–linearity relationship therefore identifies the extent and… | 1 | Partially Supported | Minor | Medium |
| C-07 | At the selected operating point, the junction simultaneously delive… | 1 | Supported | none | Medium |
| C-08 | also exhibits increasing gain with normalized loading at 25 mK. | 1 | Partially Supported | Minor | Medium |
| C-09 | provides further evidence for the proposed circuit mechanism. | 1 | Supported | none | Medium |
| D-01 | We demonstrate quasi-static thermoelectric voltage amplification us… | 2 | Supported | none | Medium |
| D-02 | To our knowledge, this is the first experimental demonstration of v… | 2 | Cannot Evaluate | Minor | Low |
| D-03 | These results establish bipolar superconducting thermoelectricity a… | 2 | Partially Supported | Major | Medium |
| D-04 | make this approach particularly attractive for integrating voltage… | 2 | Partially Supported | Minor | Medium |
| D-05 | it predicts an RC-limited cutoff of order 100 MHz for representativ… | 1 | Partially Supported | Minor | Medium |
| D-06 | Amplifying weak electrical signals near millikelvin devices is limi… | 1 | Supported | none | Medium |
| D-07 | remains largely unexplored in superconducting electronics. | 1 | Supported | none | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | [24] Trupiano et al., arXiv:2603.23400 | full_text | confirmed |
| C-002 | [14] Marchegiani et al., Phys. Rev. Lett. 124, 106801 (2020) (arXiv:1909.04590) | full_text | confirmed |
| C-003 | [17] Germanese et al., Nat. Nanotechnol. 17, 1084 (2022) (arXiv:2202.02121) | full_text | confirmed |
| C-004 | [25] Hijano et al., Appl. Phys. Lett. 122, 242603 (2023) (arXiv:2303.18212) | full_text | confirmed |
| C-005 | [19] Antola et al., arXiv:2611.33041 | full_text | confirmed |
| C-006 | [1] Curry et al., Sci. Rep. 9, 16976 (2019) (arXiv:1901.04570) | full_text | confirmed |
| C-007 | [10] Trupiano et al., Phys. Rev. Applied 25, 034087 (2026) (arXiv:2505.21341) | full_text | confirmed |

## Appendix C: Limits of this review

- References [20], [26] and the other background references of the paper were not opened and the review does not rely on them; their records were checked by Crossref or arXiv where an identifier exists. C-006 and C-007 were read as arXiv preprints; the journal versions were not opened.
- No supplementary material exists beyond the appendices; the junction-voltage line, the critical-current ramp and the device B characterization are not in the paper and could not be assessed.
- Values read from plots (Figs. 1c, 5, 6, 7) carry the reading uncertainties given in `00_extraction.md`.
- My BCS tunnelling estimate (A-06, A-07), the Ic estimate (A-08) and the RC estimate (D-05) are my own calculations under the assumptions stated there; the Ic formula was recalled and not opened.
- The novelty claim (D-02) rests on a limited search.
- A Phase 7 check was run on the review by a separate agent (see `07_verification.md`).
