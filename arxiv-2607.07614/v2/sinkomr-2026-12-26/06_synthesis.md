# Review of "Multi-stage Quantum Amplifier Readout Chain"

| | |
|---|---|
| Paper | arXiv:2607.07614v2 |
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

The paper puts two kinetic-inductance traveling-wave amplifiers in series and removes the 4 K HEMT, keeping room-temperature amplifiers. The demonstration stands in qualitative form: excess noise near one quantum is plotted over about 6.3-7.5 GHz, and the chain compresses at -93 dBm. Three headline statements need narrowing. The stated attenuators give about 1 mW of pump heat per amplifier, not 10 µW, and the bias resistors add more, so the built chain saves a factor of a few at 4 K, not a thousand. The noise matches the HEMT chain only in a band about 1.2 GHz wide. The printed noise-fit model, which reproduces the plotted nanowire fit, has no amplifier-noise term and no idler input, so the conversion to excess noise is not established.

**In plain language.** Signals from quantum devices are very weak and need amplifiers that add little noise and little heat in the refrigerator. The authors show that two special superconducting amplifiers can replace a transistor amplifier over part of the frequency range. The heat saving of the setup as built is much smaller than stated.

## 2. What the paper establishes

- A two-KTWPA chain reaches about 40 dB and can drive room-temperature amplifiers without a HEMT, with a few quanta or less of noise in its central band (E-02, C-10).
- Input compression of -93 dBm at 6.5 GHz, above typical Josephson TWPA values (A-06, A-07).
- On-chip dissipation estimates of about 200 nW per KTWPA (A-03).
- Excess noise below 5 quanta over about 4.9 GHz (semi-QARC) and more than 2 GHz (QARC), as plotted (C-03, C-04).
- A block-bootstrap check of the statistical errors (B-04).
- No earlier comparable chain was found in a limited search (C-06).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Heat and efficiency advantage (A-01, A-02, A-04, E-01)

With -40 dBm at the KTWPA, a -20 dB coupler and 20 dB at 4.45 K (Fig. 5), the source delivers 0 dBm into the 4.45 K attenuator, which absorbs 0.99 mW. The paper says 10 µW, the power that leaves it. Each KTWPA bias line also has two 1 kOhm resistors at 4.45 K: 0.50 mW at 0.5 mA. Total about 3.0 mW for two amplifiers against 10-15 mW for a HEMT. The efficiency ratio of 0.3 uses an output compression from another tuning; this chain's own -54 dBm gives about 0.01 at the amplifiers' stage. Superconducting bias lines and less 4 K attenuation could recover much of the advantage, but were not built. A measured per-stage heat load would settle it.

#### I-2: Conversion of the fit intercept to excess noise (B-02, C-01, D-02)

Eq. (B1) has no amplifier-noise term, and Fig. 4(a,b) is what that printed model gives (T0 = 4.25 K, eta = 0.7), so its intercept of 1.00 reflects only how the data depart from a curve with no noise term; Eq. (B3) omits the SNTJ noise entering the idler port, which Eq. (12) keeps and which the cited method papers treat explicitly and which can matter by about a factor of two [C-002, C-004]; and an intercept from a fit against input-plane noise with slope different from 1 (Fig. 4(b): 1.34) is not yet referred to that plane. The last two act in opposite directions. The abstract's "less than 2 quanta" holds as plotted (about 1.45) but would be about 1.9-2.2 with both factors applied. The code may differ from the appendix, and the SNTJ sweeps are not shown; printing the fitted model and refitting one sweep would settle it.

#### I-3: Parity with the HEMT chain is limited in band (C-02, C-09)

The QARC is as good as the semi-QARC only from about 6.3 to 7.5 GHz. At 5.1 GHz it is 7.5 against 1.85 quanta, at 8.5 GHz 5.9 against 0.75. The two used different tunings. Secs. III.C and V say the QARC band is narrower; the abstract's sentence on removing the HEMT does not.

#### I-4: The 2-quanta bandwidth in the conclusion (C-05)

The semi-QARC trace is above 2 quanta from about 6.2 to 7.4 GHz. "Nearly 5 GHz" holds for below 5 quanta, as Sec. III.C says, not below 2.

#### I-5: The nanowire noise source is not yet validated (D-01, D-03)

The plotted fit of Fig. 4(a) is reproduced only with a source temperature of about 4.25 K, though the source sits at 0.05 K. There the fit range is not in the high-bias limit, so the calibration depends on T0. The MR and SNTJ results differ by about one quantum near 7 GHz, at different tunings. This rests on digitized points and on the voltage axis being the nanowire voltage; reporting T0 and repeating at one tuning would settle it.

## 4. Minor and cosmetic points

- eta is given as 0.8, 0.7 and -0.7 dB (B-01); the uncertainty on eta does not cover this (B-03).
- The central-band noise is 0.8 ± 0.7 in Sec. III.C and about 1.3 in Sec. V (C-07).
- The QARC and semi-QARC "same ultimate level" compares different frequencies (C-08).
- "Minimum IP1" rests on one frequency (A-08).
- The semi-QARC ripple cause is not identified; KTWPA1 gain is only 7-9 dB where noise peaks (C-11).
- The diffusive shot-noise regime lies above the mean free path, not below it, on recall (D-04).
- 0.5 quanta at 5 GHz is 0.12 K, not 0.24 K (A-05).
- Attenuator stage temperatures written "0.01–0.02 mK" and "0.05–0.1 mK" should be kelvin. Fig. 4(a) is 6 GHz in the text and 7 GHz in the caption; (the N_in values of Fig. 4(b) match 7 GHz); the text calls Fig. 4(d,e) QARC, the caption semi-QARC; the gain is Fig. 3(c), not 3(b).

## 6. References

[7] supports the compression figures in part; the -0.7 dB mismatch was not found in its preprint. [5], [3], [24], [18] and [36] support their uses as read. [52] and the HEMT datasheet [26] could not be opened.

## 7. Methods

Sound: separate cooldowns with the same source, in-situ source impedance, cryogenic loss measurement, bootstrap error check. Gaps: heat budget, printed fit model, one loss value, like-for-like tuning, MR temperature, no data or code statement.

## 8. What would settle the open questions

Smallest set for the Major findings:
1. Print the fitted noise model with signal and idler terms and one eta; refit one raw sweep.
2. A per-stage heat budget or measured 4 K heat load.
3. QARC and semi-QARC, SNTJ and MR, at one tuning.
4. Report T0 for the MR and take higher bias.

Then: IP1 against frequency.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: 1000 times less power | established in part |
| A-04: higher efficiency ratio | established in part |
| A-06: -93 dBm compression | established |
| A-07: above many Josephson amplifiers | established |
| C-01: below 2 quanta over 1 GHz | established in part |
| C-02: no noise degradation without HEMT | established in part |
| E-01: cooling burden down by orders of magnitude | established in part |
| E-02: nQL without semiconductor follow-on | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | three orders of magnitude less power | 2 | Partially Supported | Major | High |
| A-02 | pump heat at the 3 K stage | 1 | Contradicted | Major | High |
| A-03 | on-chip dissipation | 1 | Supported | none | Medium |
| A-04 | efficiency ratio | 2 | Partially Supported | Major | Medium |
| A-05 | gain budget arithmetic | 1 | Partially Supported | Cosmetic | High |
| A-06 | input compression point | 1 | Supported | none | High |
| A-07 | comparison with Josephson amplifiers | 1 | Supported | none | Medium |
| A-08 | minimum compression point | 1 | Unsupported | Minor | Medium |
| B-01 | transmission efficiency | 1 | Contradicted | Minor | High |
| B-02 | the intercept as excess noise | 2 | Unsupported | Major | Medium |
| B-03 | what dominates the uncertainty | 1 | Partially Supported | Minor | Medium |
| B-04 | HAC estimator | 1 | Supported | none | Medium |
| C-01 | added noise below 2 quanta over 1 GHz | 2 | Partially Supported | Major | Medium |
| C-02 | HEMT removed without degrading noise | 2 | Partially Supported | Major | High |
| C-03 | QARC bandwidth below 5 quanta | 2 | Supported | none | Medium |
| C-04 | semi-QARC bandwidth below 5 quanta | 2 | Supported | none | High |
| C-05 | semi-QARC below 2 quanta over nearly 5 GHz | 2 | Contradicted | Major | High |
| C-06 | first time | 2 | Supported | none | Low |
| C-07 | intrinsic limit value | 2 | Partially Supported | Minor | Medium |
| C-08 | same ultimate level as semi-QARC | 1 | Partially Supported | Minor | High |
| C-09 | competitive over the 3 dB band | 2 | Partially Supported | Major | Medium |
| C-10 | WAMP barely overcome | 1 | Supported | none | Medium |
| C-11 | cause of the semi-QARC ripple | 2 | Unsupported | Minor | Medium |
| D-01 | self-calibration in the high-bias limit | 2 | Unsupported | Major | Medium |
| D-02 | 1.0 quanta from the MR at 7 GHz | 2 | Unsupported | Major | Medium |
| D-03 | agreement of the two sources | 2 | Partially Supported | Major | High |
| D-04 | shot-noise regime | 1 | Unsupported | Minor | Low |
| E-01 | cooling burden and scalability | 2 | Partially Supported | Major | High |
| E-02 | nQL without semiconductor amplifier | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Howe et al. 2025 | full_text | confirmed |
| C-002 | Malnou et al. 2021 | full_text | confirmed |
| C-003 | Malnou et al. 2022 | full_text | confirmed |
| C-004 | Malnou et al. 2024 | full_text | confirmed |
| C-005 | Lilja et al. 2026 | full_text | confirmed |
| C-006 | Gaydamachenko et al. 2025 | full_text | confirmed |
| C-007 | Bergeal et al. 2012 | metadata | unverified |
| C-008 | Low Noise Factory datasheet | none | unverified |

## Appendix C: Limits of this review

- Noise values were read from trace pixels (about ±0.2 quanta); the T0 refit uses digitized points from Fig. 4(a).
- No raw data or code; the analysis code may differ from Appendix B. No SNTJ bias sweep is shown.
- [52] and [26] not opened; [3], [5], [24] read as preprints.
- References [1], [2], [4], [6], [8]-[17], [19]-[23], [25], [27]-[35], [37]-[51], [53], [54] were not read.
- D-04 rests on recall.
