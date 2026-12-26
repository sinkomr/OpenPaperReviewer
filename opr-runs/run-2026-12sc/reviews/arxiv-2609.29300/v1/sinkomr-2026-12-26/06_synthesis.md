# Review of "A low-temperature entropy source for on-chip true random number generation: universal robustness beyond device quality"

| | |
|---|---|
| Paper | arXiv:2609.29300v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that one badly off-design aluminium junction, biased with current pulses, produces random bits whose SHA-256 hash passes NIST SP 800-22 tests, and concludes that junction quality does not matter. Stochastic switching and near-even single-bit probabilities at most settings are shown. The general conclusion is not: data exist for one device only. The identification of the switching as Josephson phase escape conflicts with the paper's own numbers, and the quoted entropies leave out a bit-to-bit correlation that the paper reports.

**In plain language.** A circuit element flips unpredictably when pushed with current, and the authors turn those flips into random numbers. They tested a single faulty element, so they cannot say that any faulty element works as well as a good one. The flips also depend partly on the previous flip, so each carries less randomness than stated. Scrambling the output makes it look random whether or not the source is.

## 2. What the paper establishes

- One strongly off-design junction can give switching bits with appreciable raw entropy, so precise device parameters are not always needed (E-01, in part).
- A device with a hysteretic I-V curve (A-02), made by a standard double-angle process (A-03), switches stochastically under 0.5 ms current pulses, and the bias needed for even odds falls steadily from 100 to 700 mK (B-05). The S-curves were recorded at seven temperatures and two repetition rates.
- Raw statistics are reported for all 14 conditions, which lets a reader test the claims. At 100 mK, lowering the rate from 1 to 0.5 kHz lowers the lag-1 correlation about fourfold (C-04).
- After hashing, bias and lag-1 correlation are at the level of counting noise (D-02), and hashed 1 kHz output is reported to pass the applicable NIST tests (D-04, in part).
- Within escape theory, a change in Ic moves the operating current without removing switching (E-06).

## 3. Main problems

### 3.1 Critical

#### I-1: One device cannot show independence from device quality (E-03, E-04, E-05)

All data come from one junction (R = 91.5 Ω, Ic = 0.672 mA). The introduction states that junctions with different Ic, capacitance and resistance perform comparably (E-03), but no number for a second junction appears anywhere, and no capacitance is given at all. The Discussion's statements that screening, trimming and tight process control are unnecessary (E-05) have no comparison behind them. The argument that quality is "saturated" (E-04) rests on a marginal entropy of 0.9981 at one setting, while the same data show a lag-1 correlation of 0.32 there and an entropy of 0.86 at 500 mK, 1 kHz. The paper's reply, that a good junction with the same capacitance and resistance would show the same correlation, is not tested. What would resolve it: the same protocol on a set of junctions that includes nominal ones and several kinds of defective ones, with yield statistics.

#### I-2: The switching is not shown to be Josephson phase escape, and the current scale is inconsistent (B-01, B-02, B-06, B-09)

Review calculation from the paper's Eq. (2) with Ic = 0.672 mA (EJ/kB ≈ 16,000 K; capacitance assumed 0.1 to 10 pF, which hardly matters):

| Quantity | Escape theory | Paper |
|---|---|---|
| Current for P = 0.5, 0.5 ms pulse, 100 mK | 0.671 mA | 0.351 mA (Table I) |
| Shift of that current, 100 to 700 mK (Ic held constant) | 0.003 mA | 0.075 mA |
| 10–90% width of the pulsed transition | 0.1–0.4 µA | about 8 µA at 100 mK (Fig. 3(a)); similar or broader in Fig. 4 |
| Sweep distribution, standard deviation | 0.06–0.2 µA | full width at half maximum about 35 µA (Fig. 1(b)) |

So the claimed quantitative agreement with Kramers theory (B-06) and the match to an ideal junction (B-02) do not hold, and the mechanism (B-01) is not established. Separately, a current of 0.35 mA through 91.5 Ω gives 32 mV, below the 50 mV threshold (B-09), while Fig. 3(b) shows current pulses of about 0.68 mA "at optimal pulse amplitude".

![Fig. 3(b): current pulses near 0.68 mA and voltage pulses near 57 mV](figures/fig3b.png)

*Green trace: the current amplitude is about twice the 0.3512 mA of Table I. From Fig. 3 of Chai et al., arXiv:2609.29300v1; cropped to panel (b).*

*Hypothesis (not tested):* the delivered current is about twice the quoted value. This assumes a single constant factor; it would explain the threshold and Fig. 3(b), although pulses of 0.70 mA lie slightly above the quoted Ic. The temperature shift could then follow from the temperature dependence of Ic in aluminium (review estimate with an assumed Tc of 1.2 K), which the paper does not discuss. The widths would still be tens of times too large. A current measured at the sample would confirm or reject the factor.

### 3.2 Major

#### I-3: The universality claim holds only as a one-device example (E-01)

The abstract's "regardless of its parameter quality" is not shown. What the data support is the abstract's weaker sentence, that the assumption "does not always hold": one strongly off-design junction produced usable switching bits.

#### I-4: The entropy figures and the output compression ignore dependence in the raw bits (C-01, D-01, D-07, D-08)

The abstract's 0.9981 bit and 0.9271 bit follow from P(1) = 0.5259 alone. With the reported ρ(1) = 0.3195, the probability of repeating a 1 is 0.677. The entropy of a bit given the previous one is then 0.923, an upper bound on entropy per bit, and a first-order Markov estimate of min-entropy is −log2(0.677) = 0.56 bit. At 500 mK, 1 kHz, the paper's own min-entropy of 0.4834 per bit gives about 248 bits per 512-bit block, fewer than the 256 bits output (D-08). An extractor cannot make up the difference [C-001]. A passing test on hashed output is not evidence about the source (D-01): in this review, SHA-256 applied to a plain counter passed the five SP 800-22-type tests tried on three sequences of 10^6 bits. A cryptographic grade (D-07) therefore needs raw-source entropy estimates, stationarity and health tests that are not given.

#### I-5: The NIST evidence is narrower than described (D-04, D-05, D-06)

Results are tabulated as "All Pass" for 1 kHz only (the text says all sequences passed), without P-values; the Random Excursions tests applied to one sequence. Three sequences with no failures allowed is not more demanding in any useful sense: a source failing on 10% of sequences passes such a screen with probability 0.73, against 0.008 for 100 sequences with at most three failures (review calculation). A test-suite pass on hashed output does not certify the source.

#### I-6: The switching probability was not stable (B-03, B-07)

Table I records P = 0.4980 at 500 mK, 1 kHz; the 2 h record at that condition has P(1) = 0.7153. At 100 mK, 0.5 kHz it is 0.4910 against 0.4053. Such changes are far outside counting noise and conflict with "no drift".

#### I-7: The account of the correlation does not hold (C-05, C-06, C-07)

The junction's RC time with R = 91.5 Ω and a capacitance of order 0.1 pF [C-007] is about 10 ps; a 0.4 ms memory would need about 4 µF. At 500, 600 and 700 mK the slower rate has the larger |ρ(1)|, so the stated trade-off is not general. No second device supports independence from parameters. *Hypothesis:* thermal or quasiparticle recovery, as reported for pulsed switching [C-002]; measuring correlation against off time with a reset pulse would test it.

#### I-8: System, rate and priority claims go beyond what was built (F-01, F-03, F-04, F-05, F-06)

The demonstration uses external pulse, amplification and processing electronics (Figs. 7, 8). Each switch dissipates of order 6 to 20 nJ (review estimate). The measured rate is about 1 kbit/s raw, although the paper itself cites a need for microsecond-level updates and the error-correction cycle is 1.1 µs [C-009], and correlation already limits it at 1 kHz; operation at the plasma frequency is not shown. Pulsed switching of a current-biased superconducting weak link as a random source, with NIST tests, was reported in 2014 [C-002], which the paper does not cite; the statement that prior work falls into two architectures does not hold.

## 4. Minor and cosmetic points

- A-01: Ic and IcR both exceed the Ambegaokar-Baratoff value by a factor of 217 (0.672 mA / 3.09 µA), not "three orders of magnitude" and "an order of magnitude".
- B-08: a 50-pulse trace cannot show independence, and the full record at that setting has ρ(1) = 0.32.
- F-02: no source is given for the assumption said to underlie all junction-based generators.
- A-04: the cause of the anomaly ("shadowing-induced parasitic paths") is untested.
- A-05: [20] is a qubit-junction fabrication study and does not discuss SFQ rejection.
- B-04: the 10–90% transition width is about 8 µA; 0.1 µA is the scan step.
- C-02: 13 of 14 records exceed 0.97 bit, not 12.
- C-03: three records, two of them at 500 mK, miss P = 0.5 by more than 0.05.
- D-03: the correlation falls by a factor of a few hundred, not 10^4.
- E-02: only one selected device is shown.
- E-07: the universal escape statement needs "underdamped".
- E-08: Eq. (3) omits the factor of about 7.2 in the tunneling exponent [C-003].
- F-07, F-08: two cited field statements could not be checked.
- IcR is printed as 61.25 mV; 0.672 mA × 91.5 Ω = 61.5 mV. "0.5 kHz" with tp = 0.5 ms is not a 50% duty cycle. All seven 0.5 kHz records hold more bits than 2 h at 500 Hz allows, by up to 6.5%. "Eq. (II A)" is a broken reference and the author list of [5] is garbled.

## 6. References

The reference records that were checked match; those not checked are listed in Appendix C. The record of [1] carries a correction notice (doi:10.1038/s41586-026-10559-8); only its cycle time is used here. [10] and [20] support their use in part. [13] (not about entropy sources) and [25] (a simulation of another junction) do not support the sentences they are attached to. [9], [16], [27] and [28] could be read only as abstracts or front matter.

## 7. Methods

- **Device identification:** gap; one device, no micrograph, capacitance or Ic(T).
- **Current calibration and readout:** gap; four current scales disagree.
- **Escape theory:** S-curves well sampled across temperature and rate; no fit.
- **Bit statistics:** raw data summarized for every condition; dependence and drift not carried into entropy.
- **Conditioning and testing:** extraction clearly described; compression not derived from min-entropy; small test sample.
- **Availability:** no data or code statement.

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 to 3.

1. Calibrate the pulse current at the sample and reconcile Table I, Fig. 3(b), the threshold and Fig. 1(b).
2. Fit switching distributions against temperature and ramp rate with independently measured Ic and C; image the device and measure Ic(T).
3. Run the identical protocol on several junctions, including near-nominal ones.
4. Release the raw bit records; report min-entropy with estimators for dependent data and P(1) against time.
5. Set the compression from the lowest min-entropy; test at least 100 sequences and report P-values.
6. Measure correlation against off time, with and without a reset pulse.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Phase escape as the switching mechanism | not established |
| B-07: Tuning to P near one half | established in part |
| C-01: Raw entropy and min-entropy | established in part |
| D-04: Hashed output passes all 15 tests | established in part |
| D-05: Certification over the whole temperature range | established in part |
| D-06: m = 3 is stricter than standard | established in part |
| D-07: Cryptographic-grade generator | established in part |
| E-01: Any junction, whatever its quality | established in part |
| E-03: Comparable performance across junctions | not established |
| E-04: Quality is saturated | not established |
| E-05: Screening and process control unnecessary | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Size of the parameter deviation | 2 | Partially Supported | Minor | High |
| A-02 | Hysteretic I-V curve | 1 | Supported | none | High |
| A-03 | Fabrication of the junctions | 1 | Supported | none | Medium |
| A-04 | Origin of the deviations | 2 | Unsupported | Minor | Medium |
| A-05 | Unusable for SFQ, discarded elsewhere | 1 | Partially Supported | Minor | Medium |
| B-01 | Phase escape as the switching mechanism | 2 | Unsupported | Critical | High |
| B-02 | Distribution matches an ideal junction | 2 | Contradicted | Major | High |
| B-03 | No drift, fatigue or hysteresis | 1 | Contradicted | Major | High |
| B-04 | Transition width of 0.1 µA | 1 | Contradicted | Minor | High |
| B-05 | Optimal bias falls with temperature | 1 | Supported | none | High |
| B-06 | Quantitative agreement with Kramers theory | 2 | Contradicted | Major | High |
| B-07 | Tuning to P near one half | 1 | Partially Supported | Major | High |
| B-08 | Time trace shows independence | 2 | Contradicted | Minor | High |
| B-09 | Threshold below the voltage state | 1 | Contradicted | Major | High |
| C-01 | Raw entropy and min-entropy | 2 | Partially Supported | Major | High |
| C-02 | Entropy across the 14 conditions | 1 | Partially Supported | Minor | High |
| C-03 | Two outliers at the boundaries | 1 | Contradicted | Minor | High |
| C-04 | Lower frequency reduces correlation at 100 mK | 1 | Supported | none | High |
| C-05 | Frequency controls correlation | 2 | Contradicted | Major | High |
| C-06 | Correlation time and RC recovery | 2 | Contradicted | Major | High |
| C-07 | Correlation is independent of device parameters | 3 | Unsupported | Major | High |
| D-01 | Extraction proves raw entropy | 2 | Contradicted | Major | High |
| D-02 | Post-extraction statistics | 1 | Supported | none | High |
| D-03 | Four-order reduction of correlation | 1 | Contradicted | Minor | High |
| D-04 | Hashed output passes all 15 tests | 2 | Partially Supported | Major | Medium |
| D-05 | Certification over the whole temperature range | 2 | Partially Supported | Major | High |
| D-06 | m = 3 is stricter than standard | 2 | Partially Supported | Major | High |
| D-07 | Cryptographic-grade generator | 3 | Partially Supported | Major | Medium |
| D-08 | Extremes remain usable for post-processing | 2 | Contradicted | Major | High |
| E-01 | Any junction, whatever its quality | 3 | Partially Supported | Major | High |
| E-02 | Selection of the most deviated devices | 1 | Partially Supported | Minor | Medium |
| E-03 | Comparable performance across junctions | 3 | Unsupported | Critical | High |
| E-04 | Quality is saturated | 3 | Unsupported | Critical | High |
| E-05 | Screening and process control unnecessary | 3 | Unsupported | Critical | High |
| E-06 | Ic shifts the operating current | 1 | Supported | none | Medium |
| E-07 | All junctions share the dynamics | 2 | Partially Supported | Minor | Medium |
| E-08 | Quantum escape rate formula | 1 | Contradicted | Minor | High |
| F-01 | Two existing architectures | 2 | Contradicted | Major | High |
| F-02 | Untested assumption | 2 | Unsupported | Minor | Medium |
| F-03 | Unprecedented among cryogenic TRNGs | 3 | Unsupported | Major | Medium |
| F-04 | Integrated single-junction footprint | 3 | Partially Supported | Major | High |
| F-05 | Rate limited only by the plasma frequency | 3 | Contradicted | Major | High |
| F-06 | Meets real-time QEC demands | 3 | Contradicted | Major | Medium |
| F-07 | CMOS sources fail below 4 K | 2 | Cannot Evaluate | Minor | Low |
| F-08 | Degradation of memristive and magnetic TRNGs | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Herrero-Collantes and Garcia-Escartin, Quantum random number generators | full_text | confirmed |
| C-002 | Foltyn and Zgirski, Gambling with superconducting fluctuations | full_text | confirmed |
| C-003 | Blackburn et al., classical and quantum interpretations of Josephson experiments | full_text | confirmed |
| C-004 | Oelsner et al. 2013 | abstract | confirmed |
| C-005 | Osman et al. 2021 | full_text | confirmed |
| C-006 | Jordan et al. 2026 | full_text | confirmed |
| C-007 | Ouyang et al. 2024 | full_text | confirmed |
| C-008 | Chai et al. 2025 | full_text | confirmed |
| C-009 | Google Quantum AI 2025 | full_text | confirmed |
| C-010 | Fu et al. 2021 | abstract | confirmed |
| C-011 | Gong et al. 2019 | abstract | confirmed |
| C-012 | Krinner et al. 2019 | full_text | confirmed |
| C-013 | NIST SP 800-22 Rev. 1a | abstract | confirmed |
| C-014 | NIST SP 800-90B | metadata | unverified |

## Appendix C: Limits of this review

- NIST SP 800-22 and SP 800-90B could not be downloaded (network refusal); SP 800-22 was seen only as front matter and SP 800-90B not at all. Sample-size guidance attributed to SP 800-22 is recollection.
- [9], [16] and [27] were read as abstracts only. Sources read on arXiv may differ from the published versions.
- Records of [2], [11], [15], [24] and [29]–[32] were not checked.
- No raw data or code is available. Values read from figures carry the stated reading uncertainties.
- The escape-theory numbers assume a single junction with the stated Ic, a capacitance in 0.1–10 pF and thermal escape at the bath temperature. An excess noise temperature of about 500–800 K would produce escape at the quoted currents, but with widths near 35–45 µA, several times those of Figs. 3 and 4 (review estimate).
- The NIST-type tests run in this review are the reviewer's own implementation of five tests, not the official suite.
