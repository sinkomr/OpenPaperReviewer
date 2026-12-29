# Review of "Correlated offset charge jumps in Si/SiGe quantum dots"

| | |
|---|---|
| Paper | arXiv:2612.35757v1 |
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

The paper fires 785 nm pulses at the back of an Intel Si/SiGe device and tracks offset-charge steps on pairs of quantum dots. It establishes that illumination produces discrete jumps, mostly of the sign of added negative charge, and that the two sensors jump together more often than chance. The main weakness is that chance coincidences are not subtracted. By the paper's own Figs. 6 and 7 they make up about 40% of the listed coincidences (a third to a half), so the 1.4% fraction and the reading of each pair as one trapped charge are not established. The statement that dark-period jumps show no sign bias conflicts with the paper's own counts.

**In plain language.** Light was used as a stand-in for background radiation. It does make the device's electrical environment jump, sometimes at two places at once. But many of the "at once" events could be coincidence, and the paper does not remove them before counting.

## 2. What the paper establishes

- Backside illumination produces discrete offset-charge jumps at a rate rising with photon number and far above the dark rate (A-04, A-05, A-09).
- The two sensors' jumps are correlated in time beyond chance (B-01), shown by a time-shifted comparison and a window scan.
- The excess of coincidences supports the statement that one trapping event can affect both dots (D-05).
- Single electrons at the oxide interface can account for a significant fraction of the jumps (C-01), though the comparison does not single out that depth.
- About 85% of light-induced jumps have the sign of accumulating negative charge (D-04).
- Jumps of 0.02–0.5 e are large enough to matter for gate operating points (D-02), and the 5.7% estimate is reproducible from the cited calibration curve (D-03).
- Trapping close to the dots, plausibly at the oxide interface, is a reasonable hedged reading (D-06).

Good practice visible in the paper: counts are printed on every histogram, cross-talk is recognised and shown in gray, the window choice and the time-shift test are shown, and the simulation's undercount and overcount are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Chance coincidences are not removed (B-04, B-06, B-09)

In Fig. 7 the zero-shift count (about 39) sits on a local level of about 13–19. In Fig. 6 the non-cross-talk count (about 45 at 20 ms) keeps rising at about 0.9–0.95 per ms after the knee, which extrapolates to about 26 real and 19 chance events at 20 ms. These are readings from plots, good to about ±5 counts. The 1.4% reproduces as 26 same-sign positive pairs over 1807 positive jumps of both sensors, with nothing subtracted. Removing the expected chance share leaves about 0.7–0.9% (counting error about ±0.3%). The share of jumps that have a positive partner is 2.9% before subtraction, so the definition also matters. The reading of each same-sign pair as one trapped charge holds only for the excess, not for every pair; that excess does support the weaker statement that one event can affect both dots (D-05).

Resolution: subtract a time-shifted background per pair and sign quadrant, with Poisson errors, and state the denominator.

#### I-2: The dark-period jumps do show a sign bias (C-04)

Fig. 3 prints 337 positive and 223 negative dark jumps: 0.60 ± 0.02, about 4.8σ from one half. PS gives 0.67, and in Fig. 2b P1 gives 0.69 and PS 0.70. In the authors' favour, the five top-row sites of Fig. 3 pooled give 0.53 ± 0.03, and the bias is much weaker than in the light. The quoted 0.55 is close to an unweighted mean over the six sensors (0.557). So the dark events cannot be declared free of substrate carriers on this ground; the tail in Fig. 4c could itself be carriers from the pulse.

Resolution: sign fraction per sensor against time since switch-off.

## 4. Minor and cosmetic points

- A-06: P1's mean |ΔQ0| rises from about 0.12 to 0.18 e with power; independence is not fully shown.
- A-07: single-event attribution is likely at these rates but untested for large steps.
- A-02: the recombination-depth citation could not be checked beyond its abstract.
- B-02, B-03: cross-talk cut width and coefficient unstated; the window's half- or full-width unstated.
- B-05 (cosmetic): App. C gives elevated-background shift ranges that do not match Fig. 7 (the second is near +10 to +11.5 s).
- B-08: chance predicts about 5 of the 11 mixed-sign pairs; residual cross-talk is not excluded for the rest.
- B-10: unequal heights of pairs that include chance coincidences do not locate the traps.
- C-01, C-02: the single-depth simulation, rescaled to the data, undercounts around 0.05–0.075 e, overcounts around 0.1–0.2 e, ends near 0.25 e and lacks the 0.057 e peak; "94%" is the share of jumps below the model's maximum, not a goodness of fit. It supports consistency, not a choice of depth, so the Sec. V statement that the majority of events are single electrons trapping very close to the dots goes further than shown.
- C-03: say how 0.85 ± 0.045 and 0.55 ± 0.059 are formed.
- C-06: "at least 20%" has no derivation; our estimates give about 7% (steady dark rate) to 25% (rate just after switch-off).
- C-07: Fig. 4c's laser-on bins total about 390, Fig. 3 lists 2136.
- C-08: absence of a mirrored peak does not exclude an algorithm artefact.
- D-01: the simulation is Fig. 4(a), not 3(a); the experiment does not locate sites at 150 nm.
- Fig. 6 caption calls a gray line black; Fig. 2a error bars are undefined.

## 6. References

[40], [22], [25], [39], [7], [41] support their use (read in full as preprints where published versions exist), [38] from its abstract. [36] and [37] could not be judged from their abstracts. [41] reports 92% coincidence between sensors 420 nm apart under gamma irradiation, with many distant traps per jump; the paper calls it complementary and does not discuss the difference in fraction or mechanism, though source, window and thresholds differ.

## 7. Methods

Sound: charge-sensing feedback tracking, dark-interval and power-series controls, printed counts. Gaps: no accidental subtraction; detection efficiency and cross-talk parameters not given; simulation under-specified; live time, pulse number and the laser power of Figs. 3 and 4 unstated; no data or code statement.

## 8. What would settle the open questions

1. Background-subtracted coincidences per pair and sign quadrant, with live time and rates. (No Critical findings; this is the most decisive.)
2. Sign fraction and rate against time after the pulse.
3. Simulations at several depths compared quantitatively, to select a trapping depth.
4. Deposit of the jump list (time, height, sensor, power).
5. A control for light reaching the front face, and injected-step tests of the detector.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: illumination produces discrete jumps | established |
| B-01: a fraction of events give correlated jumps | established |
| C-01: simulations consistent with interface electrons | established |
| D-02: jumps large enough to shift operating points | established |
| D-04: electrons predominantly trapped | established |
| D-05: one trapping event can affect both dots | established |
| D-06: trapping within hundreds of nm, likely at interface | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | backside illumination | 1 | Supported |  | High |
| A-02 | recombination depth | 1 | Cannot Evaluate | Minor | Low |
| A-03 | conversion to charge | 1 | Supported |  | High |
| A-04 | illumination produces jumps | 1 | Supported |  | High |
| A-05 | linear rate | 1 | Supported |  | Medium |
| A-06 | jump size independent of power | 1 | Partially Supported | Minor | Medium |
| A-07 | single-charge events | 2 | Partially Supported | Minor | Medium |
| A-08 | P1 rate above PS | 1 | Supported |  | Medium |
| A-09 | dark jumps | 1 | Supported |  | High |
| B-01 | correlated jumps exist | 2 | Supported |  | Medium |
| B-02 | cross-talk removal | 1 | Partially Supported | Minor | Medium |
| B-03 | 20 ms window | 1 | Partially Supported | Minor | Medium |
| B-04 | test against chance | 2 | Partially Supported | Major | High |
| B-05 | elevated background regions | 1 | Contradicted | Cosmetic | High |
| B-06 | 1.4% correlated fraction | 2 | Partially Supported | Major | Medium |
| B-07 | dark coincidences | 1 | Supported |  | Medium |
| B-08 | anti-correlated as rearrangement | 2 | Unsupported | Minor | Medium |
| B-09 | each correlated pair is one charge | 2 | Partially Supported | Major | Medium |
| B-10 | unequal heights imply a near interface | 2 | Unsupported | Minor | Medium |
| C-01 | simulation consistent with interface electrons | 2 | Supported |  | Medium |
| C-02 | 94% within distribution | 2 | Partially Supported | Minor | Medium |
| C-03 | sign fractions | 1 | Partially Supported | Minor | Medium |
| C-04 | no sign bias in the dark | 2 | Contradicted | Major | High |
| C-05 | 0.9 s time constant | 1 | Supported |  | Medium |
| C-06 | at least 20% from rearrangement | 2 | Unsupported | Minor | Medium |
| C-07 | vast majority during illumination | 1 | Partially Supported | Minor | Medium |
| C-08 | peak not an algorithm artefact | 2 | Unsupported | Minor | Medium |
| D-01 | influence out to 150 nm | 2 | Partially Supported | Minor | Medium |
| D-02 | jumps large enough to matter | 2 | Supported |  | Medium |
| D-03 | 2 mV gives 5.7% | 1 | Supported |  | Medium |
| D-04 | electrons predominantly trapped | 2 | Supported |  | Medium |
| D-05 | one event affects both dots | 2 | Supported |  | Medium |
| D-06 | trapping within hundreds of nm, likely at interface | 2 | Supported |  | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Andrews 2019 [40] | full_text | confirmed |
| C-002 | Wilen 2021 [7] | full_text | confirmed |
| C-003 | Walelign 2026 [39] | full_text | confirmed |
| C-004 | Ahn 1999 [38] | abstract | confirmed |
| C-005 | Bowden 2007 [36] | abstract | unverified |
| C-006 | Schäffler 1997 [37] | abstract | unverified |
| C-007 | Wolfe 2024 [22] | full_text | confirmed |
| C-008 | Benson 2026 [25] | full_text | confirmed |
| C-009 | Lou 2026 [41] | full_text | confirmed |

The checklist cards' own benchmark sources are part of the method; no finding here rests on them and they were not re-opened.

## Appendix C: Limits of this review

- No raw data; counts and curves were read from figures (Figs. 6 and 7 to about ±5 and ±1 counts). The chance estimate is the most sensitive to this and to the assumption that accidentals are linear in window width.
- [36] and [37] read as abstracts only; open copies searched by index and arXiv title, none found. [40], [7], [22] read as preprints.
- [1–5], [10–20], [23], [26–29], [31–33], [35], [42], [43] were not checked.
- The recall that no other directly relevant uncited work needs naming was not tested by a literature search.
