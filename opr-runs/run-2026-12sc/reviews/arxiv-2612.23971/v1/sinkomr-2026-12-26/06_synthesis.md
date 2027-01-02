# Review of "Alternating-Bias Assisted Annealing of Micron-scale Josephson Junctions"

| | |
|---|---|
| Paper | arXiv:2612.23971v1 (the listing also gives Appl. Phys. Lett. 129, 094001 (2026), doi:10.1063/5.0347836; the arXiv v1 is what was reviewed) |
| Notices on the paper | none found on the arXiv listing or in the Crossref record; publisher page not reachable |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper applies alternating-bias annealing to Al/AlOx/Al junctions about 0.5–5 µm across and reports how the relative resistance increase depends on prior heating, temperature, voltage, oxidation, size and shape. The measured trends largely stand: tuning weakens with prior heating and levels off, rises with temperature and voltage, falls as square junctions grow, and depends on which side of a rectangular junction is long. The explanations and the step to "precise" or "predictive" control are much weaker. Barrier thickness and sidewall structure are not measured, breakdown counts are not given, and nominally matching conditions give results that differ by up to about 5 points.

**In plain language.** Josephson junctions are tiny sandwiches of metal and oxide used in quantum circuits, and their electrical resistance can be nudged upward after fabrication with alternating voltage pulses. This study shows how strong that nudge is for larger junctions under various conditions. It does not yet show why some of these differences occur, or that a chosen resistance can be hit accurately.

## 2. What the paper establishes

- Prior heating at 80 °C in air lowers the later tuning from about 35 % to about 18 %, levelling off after about 15 h (A-03).
- Tuning rises strongly with temperature, 0.35 % at 20 °C to about 20 % at 80 °C at 1.05 V, and with pulse voltage for five oxidation recipes (B-01, B-03).
- For square junctions it falls smoothly from about 21 % at 0.9 µm to 11 % at 2.5 µm (C-01).
- At fixed nominal area of about 2.3 µm² it is flat for y/x ≤ 1 and rises to 18.5 % at y/x = 11, while the starting resistance rises and then levels off (C-04, C-05).
- Large tuning of micron-scale junctions is shown, and no earlier study of these dependences at this size was found in a limited search (D-02, D-03).

The design of the two geometry sweeps, one at fixed shape and one at fixed area, is a sound way to separate size from shape, and the pre-heating series is densely sampled.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Breakdown trend without counts, and an apparent conflict (B-05)

Fig. 3b supports a tendency for more oxidized junctions to fail at higher voltage, but gives no number tested. Fig. 3b shows about 57 % failure for 200 Torr 6 h at 1.10 V, whereas Fig. 2a reports tuning values for about 26 junctions of that recipe at 1.1 V with no failures mentioned. Different heat history, chips or replacement of failed junctions could explain this; the paper does not say. Failed and tested counts per point would resolve it.

#### I-2: Barrier thickening is not shown (B-06)

No thickness or resistance-area data per recipe appear in the main text. The starting resistance at 200 Torr 6 h (about 8.1 kΩ, Fig. 2a) is lower than at 100 Torr 6 h (about 9.9 kΩ, Fig. 4c) for the same nominal size, which is the opposite of what simple thickening would give, though heat history or chip may differ. Microscopy work elsewhere supports thicker barriers with more exposure [C-005], so the explanation is plausible. The paper says its supplement gives critical current density against exposure, which may bear on this; it was not obtained. Resistance-area values for the Fig. 3 junctions would test it.

#### I-3: The contrast with sub-micron junctions mixes size with process (C-03)

The area dependence here is strong (C-01), and [36] reports a weak one for sub-micron junctions [C-001]. Those were made and annealed differently, so the difference is not shown to come from being micron-scale. Extending the same sweep below 0.5 µm on the same process would decide it.

#### I-4: The sidewall explanation is a hypothesis (C-07, C-08)

The orientation dependence is real in the data, but the two sidewalls were not imaged or analysed; Fig. 4b is a drawing. Direction-dependent line-width error, electrode series resistance or current crowding are not excluded. The text itself notes unexplained discrepancies, yet the conclusion states that the role of the sidewalls has been unveiled. Cross-sectional microscopy of both edges, measured dimensions, and junctions varying one edge length at a time would test it.

#### I-5: Precise or predictive control is not demonstrated (D-04)

There is no model that predicts the tuning, no attempt to reach a target resistance and no measurement of drift afterwards. Tuning studies that claim precision do both [C-004], and resistance can keep rising after pulsing [C-006]. The supportable statement is that the paper gives qualitative trends to guide the choice of conditions.

## 4. Minor and cosmetic points

- A-01: the cited creep study used a different waveform and junctions.
- A-05: trends within a series are smooth, but nominally matching conditions (100 Torr 6 h, about 1.5 × 1.5 µm², 1.05 V) give 19.8 % (Fig. 2b), 16.5 % (Fig. 3a), 16.6 % (Fig. 4a) and 14.6 % (Fig. 4c), so absolute values should not be carried between series. A repeated reference condition would settle why.
- A-02: RN "constant" holds only to about ±4 % across different junctions.
- A-04: structural relaxation is not separated from effects of heating in air.
- B-02: the two dependences do not "confirm" the barrier-lowering picture.
- B-04: only one recipe reaches 1.1 V, and one series is flat between 0.85 and 0.90 V.
- C-02: the 31 ± 8 Ω/µm² figure could not be checked; the area and current ranges attached to it describe the qubit chips of [36]; [37] does not appear to report area dependence.
- C-06: the RN·S statement depends on the missing supplement and does not follow from Fig. 4c at nominal area.
- C-09: the assignment of modulation and resistance to the two edges is not quantified.
- D-01: a different Mott potential is asserted, not measured.
- Fig. 4c gives no unit for RN; "resitance" and "In contarst" are typos on p. 4.

## 5. Concerns raised at intake

None: standard review.

## 6. References

[36] supports the temperature trend and weak size dependence; the quoted number is not in its main text [C-001]. [37] supports the creep description only in general [C-002]. [33] reports a related sidewall effect under thermal annealing [C-003]. [12] supports the protocol but, being room-temperature work, not the temperature trend [C-004]. All bibliography identifiers checked in Phase 1 matched their records except two lookups that timed out.

## 7. Methods

Readout is in situ with a small read voltage, but lacks unbiased controls and does not state reading temperatures. Reference conditions are not repeated across series. Breakdown is reported without counts. Geometry sweeps are well designed, but dimensions are nominal in the main text and the sidewall structure is only drawn. Data are available on request; the supplement was not obtained.

## 8. What would settle the open questions

1. Per-point n, chip identity and failed/tested counts, with a repeated reference condition (I-1, A-05).
2. Resistance-area product for each oxidation recipe (I-2).
3. Measured dimensions and TEM of both sidewalls (I-4).
4. The area sweep extended to sub-micron sizes on one process (I-3).
5. A target-and-hold test with drift measurement (I-5).
6. Unbiased heated controls.

No finding is Critical.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: efficiency falls and saturates with pre-heating | established |
| B-01: rises with temperature | established |
| B-03: rises with temperature and voltage | established |
| B-05: breakdown falls with exposure | established in part |
| B-06: due to barrier thickening | established in part |
| C-01: falls with area | established |
| C-03: unlike sub-micron junctions | established in part |
| C-04: sensitive to aspect ratio | established |
| C-07: asymmetric sidewalls are the cause | established in part |
| D-02: unexplored at micron scale | established |
| D-03: effective tuning | established |
| D-04: framework for precise control | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 1 s pulses give stable creep | 1 | Partially Supported | Minor | Medium |
| A-02 | RN unchanged by pre-heating | 1 | Partially Supported | Minor | High |
| A-03 | Tuning falls and saturates | 2 | Supported | none | High |
| A-04 | Structural relaxation | 2 | Unsupported | Minor | Medium |
| A-05 | 24 h standard controls variation | 2 | Partially Supported | Minor | Medium |
| B-01 | Rises with temperature | 1 | Supported | none | High |
| B-02 | Synergistic mechanism | 2 | Partially Supported | Minor | Medium |
| B-03 | Rises with temperature and bias | 1 | Supported | none | High |
| B-04 | Monotonic over 0.8–1.1 V | 1 | Partially Supported | Minor | High |
| B-05 | Breakdown falls with exposure | 2 | Partially Supported | Major | Medium |
| B-06 | Barrier thickening is the cause | 2 | Partially Supported | Major | Medium |
| C-01 | Falls with area | 2 | Supported | none | High |
| C-02 | Sub-micron 31 ± 8 Ω/µm² | 1 | Cannot Evaluate | Minor | Medium |
| C-03 | Unlike sub-micron junctions | 2 | Partially Supported | Major | Medium |
| C-04 | Sensitive to aspect ratio | 2 | Supported | none | Medium |
| C-05 | RN rises and saturates | 1 | Supported | none | High |
| C-06 | RN·S rises monotonically | 1 | Cannot Evaluate | Minor | Medium |
| C-07 | Asymmetric sidewalls | 2 | Partially Supported | Major | Medium |
| C-08 | Sidewall interface quality | 2 | Unsupported | Major | Medium |
| C-09 | Which edge sets what | 2 | Unsupported | Minor | Medium |
| D-01 | Different Mott potential | 2 | Unsupported | Minor | High |
| D-02 | Unexplored at micron scale | 2 | Supported | none | Low |
| D-03 | Effective tuning | 1 | Supported | none | High |
| D-04 | Framework for precise control | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Pappas et al., Commun. Mater. 5, 150 (2024), doi:10.1038/s43246-024-00596-z (read as arXiv:2401.07415) | full_text (supplement not opened) | corrected |
| C-002 | Kennedy et al., Phys. Rev. Lett. 135, 196202 (2025), doi:10.1103/xkqs-grnd (read as arXiv:2502.18304) | full_text | corrected |
| C-003 | Korshakov et al., Sci. Rep. 14, 26066 (2024), doi:10.1038/s41598-024-74071-7 (read as arXiv:2403.02179) | full_text | confirmed |
| C-004 | Wang et al., arXiv:2407.06425 (IEEE QCE 2024) | full_text | confirmed |
| C-005 | Zeng et al., J. Phys. D 48, 395308 (2015), doi:10.1088/0022-3727/48/39/395308 (read as arXiv:1407.0173) | full_text | corrected |
| C-006 | Križan et al., arXiv:2602.20002 | abstract | confirmed |

## Appendix C: Limits of this review

- The supplementary material was not obtained (not in the arXiv source; publisher page not reachable). C-06 and parts of C-04, C-07, C-08 and B-06 depend on it.
- The supplement of [36] was not opened.
- Journal versions of [12], [33], [37] and of Zeng et al. were not opened; arXiv versions were read.
- [38] and [46] were not opened. arXiv:2402.17395 was not record-checked.
- Raw data are available only on request. Values were read from figures with the uncertainties given in the extraction.
- The group sizes inferred in B-05 are the reviewer's inference, not stated in the paper.
- The novelty search was limited.
