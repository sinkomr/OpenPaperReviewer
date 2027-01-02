# Review of "Performance optimization of cascaded traveling wave Josephson parametric amplifiers"

| | |
|---|---|
| Paper | arXiv:2609.23126v1 |
| Notices on the paper | none found on the arXiv page (https://arxiv.org/abs/2609.23126v1) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a cascade of a short (736-SNAIL) and a long (1632-SNAIL) travelling-wave parametric amplifier with a 5–6 GHz filter between them. The cascade works: the plotted gain averages 27.5 dB over 5.25–5.65 GHz and the two stage gains add almost exactly. Several statements go further than the data. Gain is shown over 0.4 GHz, not 1 GHz. The added noise is about 1.6 times (first stage) to 2.4 times (cascade) the half-quantum limit, not at it, and both are lower limits because the unpumped loss of the first amplifier is not corrected. The filter cannot remove the first stage's idlers, which fall inside its passband. The probe-power curve of system noise (Fig. 2d) does not follow from the signal-to-noise curve it is said to come from (Fig. 2c). The most important reason for caution is that the noise performance, the point of the design, is overstated and not compared with a single amplifier under like conditions.

**In plain language.** The authors chained two very low-noise microwave amplifiers and got a very large amplification. That part is shown. The extra noise is larger than one sentence of the paper says, the range of frequencies shown is less than half of what is claimed, and one statement about filtering out unwanted signals cannot be right for the frequencies given.

## 2. What the paper establishes

- A stable two-stage cascade with about 27.5 dB mean and 30.5 dB peak gain over 5.25–5.65 GHz (B-01).
- The gains of the two stages add, to a few tenths of a dB, up to S-stage gains near 10–15 dB (B-09, with B-04 narrowed).
- A filter placement that keeps the second stage's half-pump outside the passband (A-06), and a sound estimate that an unfiltered series connection would be near saturation (A-04).
- Signal-to-noise improvement that keeps rising slightly past the gain maximum (C-03), and a small gain rise with probe power (C-02).
- A second-stage noise contribution near 115 mK (D-06).

Methods done well: a temperature-variable load on the same cold switch with a matched cable, on/off gains measured for each stage alone and together, and a noise formula (Eq. 2) whose plotted result reproduces from the plotted inputs to about 0.02 K.

## 3. Main problems

### 3.1 Critical

None. The central demonstration stands in a narrower form.

### 3.2 Major

#### I-1: Noise is higher than stated and is a lower limit (D-02, D-03, D-04, D-05)

p. 3 gives an added noise of about ½ħω. Fig. 3c shows 0.21 K for the first stage (mean; ½ħω/k_B ≈ 0.13 K) and 0.44 K system noise for the cascade, about 0.31 K added. The calibration load replaces the whole first stage (Fig. 1a), so the loss of the unpumped S-TWPA is outside the reference plane and Eq. 2 does not correct it. For a transmission η the input-referred system noise is the plotted value divided by η: 0.44 K becomes about 0.50, 0.56 or 0.70 K for 0.5, 1 or 2 dB. The device loss is not reported; an earlier VTT 1632-SNAIL device showed about 0.6 dB [C-001], so a correction of a few tenths of a dB to 1 dB or so is a reasonable guess, not a measurement. Also, the plotted cascade noise is on average 0.025 K below what the paper's own inputs give, with no equation stated. Resolution: measure the unpumped loss, give the formula for the cascade noise, and quote band means with uncertainty.

#### I-2: Fig. 2d does not follow from Fig. 2c (C-06)

With the amplifiers-off noise constant, inferred noise is T_off/ΔSNR. At −100 dBm probe power the SNR improvement is back to its low-power value, yet Fig. 2d is still 20% below its low-power value. The minimum of 0.30 K near −103 dBm, described as approaching the quantum limit, would be about 0.34 K from Fig. 2c. The formula and inputs for Fig. 2d are needed.

![Fig. 2d compared with the curve implied by Fig. 2c](figures/fig2d_redraw.png)

*The dashed curve is what Fig. 2c implies if the pumps-off noise is constant; it leaves the plotted curve above about −110 dBm. Redrawn from the vector data of Fig. 2c and 2d of Lilja et al., arXiv:2609.23126v1; T_off set from the data below −125 dBm.*

#### I-3: First-stage idlers are not filtered out (A-07, E-05)

The first stage mixes three waves with an 11 GHz pump, so a signal at 5.25–5.65 GHz has its idler at 5.35–5.75 GHz, inside the 5–6 GHz interstage filter. The idlers and their amplified noise reach the second stage, which makes new products near 3.65–4.05 GHz. The filter does remove the 11 GHz pump and suppresses input noise at the second stage's idler frequencies. An output spectrum with a probe tone would show the products.

#### I-4: Gain and bandwidth statements exceed the data (B-02, B-03)

All gain and noise data cover 0.4 GHz; the 1 GHz figure matches the filter passband of Fig. 1b, about 8 dB down at its edges, and no tuning is shown. "Over 30 dB" in the conclusion is one ripple crest (30.5 dB); the band mean is 27.5 dB.

#### I-5: No like-for-like comparison with one amplifier, and no optimisation is shown (E-01, E-02, E-03, E-04)

The chain with only the long TWPA pumped reads 1.5 K (Fig. 3a) against 0.44 K for the cascade, but that long TWPA sits behind the interstage filter, diplexer and circulators; neither device is measured alone at its own input. An earlier single VTT 1632-SNAIL device reported 350 mK around 5 GHz [C-001], with the following chain's noise subtracted, so it cannot be ranked against this cascade. No noise is shown against length, bias or pump, although the title and conclusion speak of optimisation. The comparison with the best published devices cites two papers [C-002] [C-003] and relies on the noise value of I-1.

#### I-6: The compression point's power scale is undocumented (C-01)

Fig. 2c gives −100 to −101 dBm. The calibration of probe power at the device is not described. If the second stage behaves like the earlier 1632-SNAIL device (−100 dBm at 20 dB) [C-001], with compression output roughly independent of gain [C-003], about 14 dB of first-stage gain near 5.5 GHz and 2–3 dB interstage loss (assumed), the cascade should compress near −107 to −108 dBm. This estimate moves dB for dB with each assumption; it is a reason to check the calibration, not proof of an error. Fig. 2a and Fig. 2c also differ by about 1.9 dB in cascade gain at 5.503 GHz.

## 4. Minor and cosmetic points

- A-03: 10 pV/√Hz over 4 GHz is 0.63 µV and −111 dBm, not 1 µV and −107 dBm.
- B-04: the plotted mean difference of the gains is 0.17 dB (maximum 0.41 dB), not 0.1 dB.
- B-05, D-01: S-stage gain averages 11.4 dB with excursions to −2.6 dB; L-only chain noise averages 1.5 K, not about 1 K.
- E-06: the second stage averages 16.4 dB; 20 dB is its peak.
- B-06, B-08, A-08: causes of the ripple and of the high-pump departure, and the circulator's effect, are not isolated.
- C-04, C-05: the two explanations of the SNR rise are untested.
- A-01, A-05: the cited sources support a narrower statement. A-02: the supporting reference is "TBD".
- References [26], [28], [45] are placeholders.
- p. 9 and p. 8 use T^S_Sys and G^S where the figures show cascade quantities; "T_Q = ½ħω" lacks /k_B; typo "indicted" (Fig. 1 caption).
- Fig. 3b is captioned as a zoom of Fig. 2a but differs by about 0.3 dB.

## 5. Concerns raised at intake

None (standard review).

## 6. References

All DOI records match apart from a name-splitting flag on [14]; [20] carries a correction and is cited only as background. Read in preprint form: [8] (supports the ripple value in part), [12] and [29] (support the compression range in part), [43] (supports the leading term of Eq. 2), [36] (supports the method), [32] (supports idler filtering in part), [7] (supports loss raising noise, not a length comparison), [40] (supports a gain rise, about 0.6 dB rather than 1 dB). [26] could not be read. Other references were checked for their record only.

## 7. Methods

Sound: switched heated-load calibration with a matched cable; stage-by-stage gain additivity. Gaps: unpumped loss not corrected; input power calibration not described; no single-amplifier noise comparison; no formula for the cascade noise or Fig. 2d; uncertainty bands undefined; one device pair; no data statement.

## 8. What would settle the open questions

No finding is Critical. In order of weight:

1. Unpumped S-TWPA loss against a through line, and loss-corrected noise with an uncertainty budget (I-1).
2. Formula and inputs for the cascade noise and Fig. 2d (I-1, I-2).
3. Noise and compression of the long TWPA alone and of the cascade at one reference plane (I-5, I-6), with the input-line calibration.
4. Gain and noise over 5–6 GHz and at a second tuning (I-4).
5. An output spectrum with a probe tone, both pumps on (I-3).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: nearly 30 dB total gain | established |
| B-02: about 1 GHz tunable bandwidth | established in part (0.4 GHz, no tuning) |
| B-03: gain over 30 dB | established in part (ripple crest only; band mean 27.5 dB) |
| D-04: added noise close to the quantum limit | established in part |
| E-01: cascade combines both advantages | established in part (cascade shown, advantage not) |
| E-02: practical high-gain broadband approach | established in part |
| E-04: first stage optimised for ultra-low noise | established in part (low-noise operating point; no optimisation shown) |

The conclusion's statement that first-stage idler products are eliminated (E-05) is a setup statement on which no headline result rests; it is contradicted (I-3).

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | shorter arrays quieter | 1 | Partially Supported | Minor | Medium |
| A-02 | short array superior | 2 | Cannot Evaluate | Minor | High |
| A-03 | noise power arithmetic | 1 | Contradicted | Minor | High |
| A-04 | naive series saturates | 2 | Supported | none | Medium |
| A-05 | idler filtering | 2 | Partially Supported | Minor | Medium |
| A-06 | half-pump outside filter | 1 | Supported | none | High |
| A-07 | idlers filtered out | 2 | Contradicted | Major | High |
| A-08 | circulator cut ripples | 1 | Unsupported | Minor | High |
| B-01 | nearly 30 dB | 2 | Supported | none | High |
| B-02 | 1 GHz tunable | 2 | Partially Supported | Major | High |
| B-03 | over 30 dB | 2 | Partially Supported | Major | High |
| B-04 | additivity 0.1 dB | 2 | Contradicted | Minor | High |
| B-05 | S gain 12 ± 2 dB | 1 | Partially Supported | Minor | High |
| B-06 | ripple cause | 2 | Unsupported | Minor | Medium |
| B-07 | L gain 17 ± 3 dB | 1 | Supported | none | Medium |
| B-08 | noise-driven compression | 2 | Partially Supported | Minor | Medium |
| B-09 | additivity against pump | 1 | Supported | none | High |
| C-01 | compression −101 dBm | 2 | Partially Supported | Major | Medium |
| C-02 | gain rise < 0.5 dB | 1 | Supported | none | Medium |
| C-03 | SNR still improves | 2 | Supported | none | High |
| C-04 | non-reciprocal transfer | 3 | Unsupported | Minor | High |
| C-05 | TLS saturation | 2 | Unsupported | Minor | Medium |
| C-06 | noise nears limit at −103 dBm | 2 | Unsupported | Major | High |
| D-01 | L chain noise 1 K | 1 | Partially Supported | Minor | High |
| D-02 | plane at S input | 2 | Partially Supported | Major | Medium |
| D-03 | S added noise | 2 | Partially Supported | Major | Medium |
| D-04 | close to quantum limit | 2 | Partially Supported | Major | Medium |
| D-05 | added noise ½ħω | 3 | Contradicted | Major | High |
| D-06 | L contribution 115 mK | 1 | Supported | none | High |
| E-01 | combines advantages | 2 | Partially Supported | Major | Medium |
| E-02 | practical approach | 2 | Partially Supported | Major | Medium |
| E-03 | in line with best | 2 | Partially Supported | Major | Medium |
| E-04 | optimised first stage | 2 | Partially Supported | Major | Medium |
| E-05 | idler products eliminated | 2 | Contradicted | Major | High |
| E-06 | second stage 20 dB | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Perelshtein et al. 2022 [8] | full_text | confirmed |
| C-002 | Ranadive et al. 2025 [12] | full_text | confirmed |
| C-003 | Le Gal et al. 2025 [29] | full_text | confirmed |
| C-004 | Roy et al. 2015 [43] | full_text | confirmed |
| C-005 | Simbierowicz et al. 2021 [36] | full_text | confirmed |
| C-006 | Malnou et al. 2024 [32] | full_text | confirmed |
| C-007 | Planat et al. 2020 [7] | full_text | confirmed |
| C-008 | Delattre et al. 2025 [40] | full_text | corrected |

## Appendix C: Limits of this review

- Outside sources were read as arXiv preprints, not the published versions; several findings (C-01, D-02) use numbers from them. "Citation verification: all" refers to the sources this review relies on (Appendix B), not to the paper's full reference list.
- The checklist cards' own benchmark sources and most background references were not opened.
- No raw data, code or supplementary material exist for this paper. Curve values come from the vector paths of Figs. 2 and 3; Fig. 1b was read by eye.
- Loss, interstage attenuation and second-stage compression used in the estimates are assumptions, labelled as such.
