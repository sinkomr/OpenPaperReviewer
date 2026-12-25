# Review of "Fabrication and performance limits of dc nanoSQUID-on-tip sensors"

| | |
|---|---|
| Paper | arXiv:2612.00399v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper describes how indium nanoSQUID-on-tip sensors are made, reports noise for up to 47 of them, and studies why they show negative differential conductance. The fabrication description, the white-noise spectra of five sensors and the time-domain evidence that the negative slope develops through self-heating stand. Several headline statements are stronger than the data: the best sensitivity of 25 nΦ0/√Hz comes from a calibration whose frequency is not stated, the 1 Hz figure quotes the best working points of two sensors, "size-independent" rests on a trend not being visible through a 13-fold scatter, and the attribution of the few-kHz bandwidth to heating is not tested. The most important reason is that the headline numbers are given without uncertainties, selection rules or the controls that would separate them from other explanations.

**In plain language.** These are very small magnetic-field sensors built on the tip of a glass needle. The paper shows they work well and that they warm themselves up while operating. Some of its "best ever" and "several times better" statements need to be narrowed, and it is not yet shown that the warming is what makes them slow.

## 2. What the paper establishes

- The cooled evaporation gives a polycrystalline In film with grains of about 50 nm and sub-nanometre roughness (A-01), and SQUID interference confirms working two-junction loops (A-05).
- Five sensors have flat noise floors of about 1.3–8 nT/√Hz and 30–180 nΦ0/√Hz (B-03). The best 150 nm tips plotted reach a few nT/√Hz (B-02), and the best value is modestly better than the cited 42 nΦ0/√Hz (B-05).
- The transport data show negative differential conductance (D-01). Step-response measurements, compared with transients at higher cryostat temperatures, show that for the sensor and flux measured the negative slope develops on a slow thermal time scale (D-03). This is a well-designed measurement.
- The response of that sensor's working points rolls off at a few kHz, seen in both signal and noise (D-06), while flux-referred noise does not depend on working point (D-08).
- A simple current-biased RCSJ model does not give the negative slope (D-02), and the heating result motivates lower-dissipation readout (D-09).

## 3. Main problems

### 3.1 Critical

None found.

### 3.2 Major

#### I-1: The best white-noise value depends on an unstated calibration (B-01)

Fig. 2f values are extracted at about 1.5 kHz (caption), below the stated 2 kHz knee. Noise is divided by a transfer function taken from static sweeps (Fig. 2c); the paper does not say whether an ac calibration was used. Fig. 4f shows the response of another sensor already down by about 1.1–1.4 times at 1.5 kHz (up to about 2 at a few kHz), and p. 5 advises calibrating at the measurement frequency. If the best point was statically calibrated in such a regime, its noise is understated. The plotted value (about 26 nΦ0/√Hz) is read correctly; its spectrum and bias point are not shown. Resolution: that spectrum with an ac-measured transfer function and an uncertainty.

#### I-2: "Size-independent" is not quantified (B-04)

The 47 points of Fig. 2f span about 26–340 nΦ0/√Hz, with mixed temperatures and no fit. The data show no obvious diameter trend; they do not bound how weak a dependence must be. Resolution: a fitted exponent with its confidence interval at fixed temperature.

#### I-3: The 1 Hz figure and the comparison with planar SQUIDs use the favourable end (C-01, C-02)

The abstract gives 500–600 nΦ0/√Hz. The text gives 600–1000 for the 340 nm sensor, and Fig. 3b shows about 0.55, 0.8 and 1.0 µΦ0 at three fields. Against the plotted literature values (about 0.9, 1.7, 2.1, 3.5 µΦ0) the advantage is 1.5–7 times at 0.5–0.6, and about none against the lowest at 1.0. One comparison point is from a flux qubit (C-03). Koch et al. also report that others found about 0.5 and 0.2 µΦ0 at 1 Hz and 4.2 K in dc SQUIDs of the 1980s (originals not opened) [C-008], at or below the nSOT values. What survives is the wording of p. 3, lower than "typical literature reports of planar SQUIDs". Only two sensors were measured, and an earlier nSOT study reports 0.5 µΦ0 for one Pb tip and about 60 µΦ0 for another [C-001], so two tips do not show what is typical. Resolution: all working points and more sensors, with uncertainties, against planar dc SQUIDs at matched temperature.

#### I-4: Heating as the cause of the bandwidth limit is untested (D-07)

Roll-off is measured only at negative-slope working points in vacuum. Calculation from Fig. 4c (in exchange gas): a relaxation time of about 2–6 µs corresponds to a corner of 27–80 kHz, against about 1–5 kHz observed. Vacuum may slow cooling enough to explain this, but that is an assumption. The step is also at a different flux and bias from the roll-off points, where electrothermal feedback could lengthen the time constant; neither is shown. Resolution: step response and ac response at the same pressure, and a working point without negative slope.

## 4. Minor and cosmetic points

- A-02: unsuitability of an Au shunt is asserted without data; ref. 6 used Cr/Au shunts with In tips [C-002].
- A-03: no yield data for the plasma step.
- A-04: a Pb transition bounds the apex below 7.2 K; it does not show 5–6 K.
- A-06: 114 K comes from roughness 1 mm from the apex, without uncertainty.
- B-06: "below 5 nT … has not been previously reported" conflicts with two works the paper cites, at 4 nT [C-003] and 1–3 nT [C-004].
- C-03: ref. 30 is a flux qubit, not a planar dc SQUID [C-005].
- C-04: the "universal bound of 1–4 µΦ0" is narrower than the literature range, which runs from about 0.2 to above 4 [C-007, C-008], lies above a point in Fig. 3c, and has units Hz^1/2 for Hz^-1/2.
- C-05: the current-state comparison does not separate flux from critical-current noise.
- C-06: ref. 34 proposes interface spins, not spins spread uniformly inside the loop [C-007].
- C-07, C-08, C-09: the statements on where the noise comes from, and that the deposition produces it, have no discriminating measurement.
- D-04: 250 mK is for one condition and may be an underestimate.
- D-05: hysteresis from "slow" thermal relaxation is not shown: quasi-static sweeps are far slower than microsecond relaxation. The paper's own statements that the slope approaches −1/Rs, beyond which the working point is unstable (p. 4), and that heating only "may be responsible" (p. 5) cover this; thermal models give hysteresis as a static effect [C-010]. The summary's "induces hysteresis" stands on that route. A sweep-rate test would settle it.
- D-06 (note on a Supported claim): the "3 dB" arrows in Fig. 4f appear to sit 1.5–2.6 times above the amplitude 3 dB points.
- No data or code availability statement.

## 6. References

Refs. 4, 6, 23, 25 and 29 support what the review checked them for, though refs. 23 and 25 undercut the priority statement B-06. Ref. 30 supports the comparison only in part. Koch et al. [C-008], not cited by the paper, record lower dc SQUID values than any plotted in Fig. 3c. Ref. 34 does not support the picture attributed to it. Refs. 31 and 39 could not be read, and ref. 32 was judged from a search summary of its abstract, too little to check the plotted value. The identifiers checked match their records; ref. 21 has a published correction [C-013], whose content was not read; no claim rests on ref. 21. The review suggests citing a thermal model of weak-link hysteresis, for example Hazra et al. (2010) [C-010].

## 7. Methods

Sound practice: a flux-locked SSAA readout, a current-state noise check, ac measurement of the response with a nearby wire, and transients at several cryostat temperatures. Gaps: the calibration frequency for Fig. 2 is not stated; flux and critical-current noise are not separated at low frequency; thermal and electrical time scales are compared across different gas pressures; no uncertainties, yield or selection rule are given.

## 8. What would settle the open questions

1. State how Fig. 2 noise was calibrated, and show the best sensor's spectrum with an ac calibration.
2. Give 1 Hz values for all working points and more sensors, with uncertainties.
3. Measure step and frequency response at one gas pressure, with a working point lacking negative slope.
4. Fit noise against diameter at fixed temperature.
5. Measure hysteresis against sweep rate.
6. Use bias reversal to separate critical-current noise.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: polycrystalline nanoscale film | established |
| B-01: 25 nΦ0/√Hz above the knee | established in part |
| B-02: a few nT/√Hz for 150 nm tips | established |
| B-04: size-independent white floor | established in part |
| C-01: 500–600 nΦ0/√Hz at 1 Hz | established in part |
| C-02: several times better than planar SQUIDs | established in part |
| D-03: negative slope from self-heating | established |
| D-06: roll-off with a few-kHz 3 dB point | established |
| D-07: self-heating reduces bandwidth | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | polycrystalline film | 1 | Supported |  | High |
| A-02 | Au shunt unsuitable | 2 | Unsupported | Minor | Medium |
| A-03 | plasma ashing raises yield | 1 | Unsupported | Minor | High |
| A-04 | apex temperature 5–6 K | 1 | Partially Supported | Minor | High |
| A-05 | two Dayem junctions | 1 | Supported |  | Medium |
| A-06 | tip temperature 114 K | 2 | Partially Supported | Minor | Medium |
| B-01 | 25 nΦ0 flux sensitivity | 2 | Partially Supported | Major | Medium |
| B-02 | a few nT for 150 nm tips | 2 | Supported |  | Medium |
| B-03 | white floor range | 2 | Supported |  | Medium |
| B-04 | size-independent floor | 2 | Partially Supported | Major | High |
| B-05 | marginal gain over prior art | 1 | Supported |  | Medium |
| B-06 | below 5 nT not reported before | 2 | Contradicted | Minor | High |
| C-01 | 500–600 nΦ0 at 1 Hz | 2 | Partially Supported | Major | High |
| C-02 | several times better than planar | 3 | Partially Supported | Major | Medium |
| C-03 | comparison set called planar dc SQUIDs | 1 | Contradicted | Minor | High |
| C-04 | universal bound 1–4 µΦ0 | 1 | Contradicted | Minor | High |
| C-05 | noise is mostly flux noise | 2 | Partially Supported | Minor | Medium |
| C-06 | picture attributed to ref. 34 | 2 | Contradicted | Minor | High |
| C-07 | no spin-hosting surface in the loop | 2 | Unsupported | Minor | Low |
| C-08 | origin of low noise is geometry | 2 | Unsupported | Minor | Medium |
| C-09 | deposition gives the low noise | 2 | Unsupported | Minor | Medium |
| D-01 | negative differential conductance | 1 | Supported |  | High |
| D-02 | RCSJ current bias gives no NDR | 2 | Supported |  | Medium |
| D-03 | NDR from self-heating | 2 | Supported |  | Medium |
| D-04 | 250 mK heating | 2 | Partially Supported | Minor | Medium |
| D-05 | slow relaxation causes hysteresis | 2 | Unsupported | Minor | Medium |
| D-06 | kHz roll-off | 2 | Supported |  | Medium |
| D-07 | self-heating limits bandwidth | 2 | Partially Supported | Major | Medium |
| D-08 | flux noise independent of working point | 1 | Supported |  | Medium |
| D-09 | motivation for low dissipation | 1 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vasyukov et al. 2013 | full_text | confirmed |
| C-002 | Anahory et al. 2020 | full_text | confirmed |
| C-003 | Patterson et al. 2025 | full_text | confirmed |
| C-004 | Zhang et al. 2026 | full_text | confirmed |
| C-005 | Bylander et al. 2011 | full_text | confirmed |
| C-006 | Zakosarenko et al. 2024 | abstract | unverified |
| C-007 | Faoro and Ioffe 2008 | full_text | confirmed |
| C-008 | Koch, DiVincenzo and Clarke 2007 | full_text | confirmed |
| C-009 | Steinbach et al. 2001 | metadata | unverified |
| C-010 | Hazra et al. 2010 | full_text | confirmed |
| C-011 | Sendelbach et al. 2008 | full_text | corrected |
| C-012 | Anton et al. 2013 | metadata | unverified |
| C-013 | Author correction to ref. 21 (2024) | metadata | unverified |

Checklist benchmark sources are listed in the citations table.

## Appendix C: Limits of this review

No raw data or code were available. Refs. 31, 32 and 39 were not read in full, so two of the four comparison points in Fig. 3c are unchecked. Full texts read were preprint versions. The literature search for planar dc SQUIDs with lower 1 Hz noise was brief. The lower values reported through Koch et al. rest on that secondary account. Plot readings carry about ±15 % on noise values.
