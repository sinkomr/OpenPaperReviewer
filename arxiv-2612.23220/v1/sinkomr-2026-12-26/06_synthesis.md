# Review of "Water-Mediated Processing Enables Robust Parahydrophobic Laser-Induced Graphene"

| | |
|---|---|
| Paper | arXiv:2612.23220v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper writes laser-induced graphene (LIG) with a CO2 laser on polyimide under 3 mm of water and reports a low-oxygen, conductive surface that has a high water contact angle and holds drops upside down. The central experimental observations stand: the morphology differs strongly from the air-written reference, oxygen is far lower, and the wetting state persists across the tested settings, tests and storage. Three points need narrowing. The air and water recipes differ in power and defocus as well as in medium. The "tunable resistance, decoupled from wetting" result rests mainly on one line-density series, while nominally identical settings elsewhere differ by a factor of two. And the conclusion that roughness is the primary cause of the wetting state has no experiment that separates it from chemistry. The most important reason for caution is that several quoted numbers (Raman ratios, sheet resistance, C 1s fractions) do not agree with each other or with other data in the paper.

**In plain language.** A laser writing on plastic under water makes a black, conductive surface that grips water drops even when turned over, and the paper shows this well. It is less clear how much is due to the water alone, how freely the electrical resistance can be set, and why the drops stick.

## 2. What the paper establishes

- A stated underwater recipe gives island–trench LIG with a porous network, unlike the air recipe (B-01, B-04, B-06, B-07, B-09, G-05).
- Surface oxygen is much lower than in the air-written sample (C-01; C-03 as a likely cause).
- A contact angle near 136° with drops held at 180°, against complete spreading on A-LIG (D-01, D-02, D-05).
- The wetting state persists over the parameter ranges tested, mechanical, thermal and solvent tests, four months and ten runs (E-01, E-04, E-05, E-06, E-07). The breadth of these tests is a strength.
- Sheet resistance of tens of Ω/sq that rises with line density within one series (E-03, G-01).
- Proof-of-concept separation, confined precipitation and heated-droplet set-ups (F-01, F-02, F-04).
- High-speed imaging of the vapor pocket and bubbles (A-01, A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The effect of water is not isolated from power and defocus (B-02)

UW-LIG is written at 50 % power and 3 mm defocus; A-LIG at 11 % and focus (Sec. 4.1). The paper states this and calls each optimized. Fluence changes LIG morphology and oxygen [C-001], the paper itself lists defocus among the parameters that tune wettability, and no air sample at 3 mm defocus is shown. Inert-atmosphere results support the direction of the oxygen effect [C-001, C-002]. What stands is a comparison of two recipes. An air series at 3 mm defocus would settle it.

#### I-2: Tunability and decoupling rest on one series (E-02)

Sheet resistance at or next to the default setting, read from Fig. 4 (±1 Ω/sq), with the plotted error bar:

| Panel | (a) power | (b) speed | (c) line density | (d) PWM | (e) passes | (f) water, 2.92 mm |
|---|---|---|---|---|---|---|
| Rs (Ω/sq) | 63 ± 13 | 46.5 ± 4 | 38.5 ± 4.5 | 40 ± 6 | 30.5 ± 2 | 47 ± 4.5 |

The whole line-density range is 24 to 46.5 Ω/sq. Power, speed, PWM and water level show no consistent trend beyond the scatter, and passes change Rs non-monotonically (30.5, 48.5, 40 Ω/sq). Line density does give a monotonic change with constant contact angle (Fig. 4c), so a narrower statement holds: within one series Rs changes about twofold while wetting does not. Repeating that series with a common reference sample, and the same series in air, would settle how far this goes.

#### I-3: Roughness as the primary cause is not shown (D-07)

No experiment changes texture at fixed chemistry or the reverse. A-LIG is also porous and rough yet superhydrophilic (Sec. 2.3), so roughness as such is not enough; this suggests chemistry matters, although the two textures also differ. A patterning-plus-nitrogen study of CO2-laser LIG concluded that chemistry is the main factor and roughness minor, with coverage more important than roughness [C-001]; its surfaces differ, so it does not decide this case. Adsorbed airborne contaminants are a further ordinary contributor [C-004]. Changing chemistry at fixed texture, and texture at fixed chemistry, would settle it.

## 4. Minor and cosmetic points

- Raman ratios: the text's D/G of 0.84 is not reproduced by Fig. 2i (about 0.59 by height, 0.60–0.69 by area) or by Fig. S7f at 500 lpi (1.00). The text's 2D/G of 0.82 is not the height ratio of Fig. 2i (0.55), though an area ratio could give it, and Fig. S7f gives 0.97 (B-08).
- Table S2 puts 7.9 % of carbon on O or N, but Table 1 allows at most 4.8 % (C-02).
- The 12 nm BJH mean pore size is not reconciled with Table S1 or Fig. S2; a coarsening is not shown (B-05).
- A diffusion estimate has a pinned 50 µL drop in still air at 50 % RH evaporating in about 4 h (perhaps ±30 %), so a 300 min hold needs its conditions and final state shown (D-04).
- CAH 128° is given without advancing, receding or tilt angles, although drops are said not to slide (D-03).
- Sa = 41 µm on a layer about 56 µm thick probably includes substrate form (B-10).
- "Markedly greater" thickness variation is 8.6 against 5 µm with no sample number (B-03).
- Microjet imprinting, bubble lensing, quench cracking, pinning on oxygen sites and reduced solid–liquid contact are hypotheses (A-03, A-04, A-05, D-06, D-08).
- "Intrinsic" origin of the stability is not shown (E-08); the solvent-sensitivity contrast rests on one study of one surface [C-003] (E-09).
- The tenfold faster clock reaction: the 60 s frame shows no visible blue, and there are no room-temperature images or repeats (F-03).
- The comparison in Table S4 could not be checked (G-04).
- The four-point correction factor of 1 probably overstates Rs by about 8 % (G-01, claim unaffected).
- Cosmetic: in Fig. S5b the A-LIG component drawn near 531 eV is labelled 533.3 eV. Error bars are not defined.

## 6. References

[33] Dallinger supports the use made of it and also reports that chemistry outweighs roughness [C-001]. [12] supports in part from its abstract (morphology as well as composition) [C-002]. [53] supports in part: one surface [C-003]. [27], [45] could not be judged from abstracts, and [32] could not be opened.

## 7. Methods

Static contact-angle and inversion tests are repeated widely and are sound. Gaps: a confounded air/water comparison; CAH and long-hold reporting; four-point correction and series-to-series agreement; C 1s fit and Raman ratio definitions; pore-size averaging and form removal for Sa; mechanism statements without discriminating tests; undefined error bars and no data statement.

## 8. What would settle the open questions

No finding is Critical. In order:

1. Air-written LIG at 3 mm defocus over a power range (I-1).
2. Line-density series repeated with a common reference sample, plus the air series (I-2).
3. Texture and chemistry changed independently (I-3).
4. Raman ratio definition and data; constrained C 1s refit; pore-volume curves.
5. Time-stamped 300 min images with humidity; CAH angles; colour data for the clock reaction.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-02: water processing gives morphology, roughness, low oxygen | established in part |
| C-01: oxygen 17.1 to 1.6 at.% | established |
| D-01: contact angle 136 ± 4° | established |
| D-02: adhesion at 180° | established |
| E-01: persists across processing window | established |
| E-02: tunable resistance, partial decoupling | established in part |
| E-04: survives stress tests | established |
| F-04: separation and heated microreactor demonstrations | established |
| G-01: conductive, oxygen-deficient graphenic surface | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | High-speed imaging of bubbles | 1 | Supported | none | High |
| A-02 | Vapor channel couples the beam | 1 | Supported | none | Medium |
| A-03 | Microjets imprint undulations | 2 | Unsupported | Minor | Medium |
| A-04 | Bubble lensing breaks track continuity | 2 | Unsupported | Minor | Medium |
| A-05 | Quenching cracks form islands | 2 | Unsupported | Minor | Medium |
| B-01 | Island–trench versus aligned texture | 1 | Supported | none | High |
| B-02 | Water processing produces morphology, roughness and low oxygen | 2 | Partially Supported | Major | Medium |
| B-03 | Thickness and its variation | 2 | Partially Supported | Minor | Medium |
| B-04 | Surface area preserved | 2 | Supported | none | Medium |
| B-05 | Coarser mesopores | 2 | Unsupported | Minor | Medium |
| B-06 | Trenches are denser inside | 1 | Supported | none | Medium |
| B-07 | Expanded interlayer spacing | 1 | Supported | none | Medium |
| B-08 | Raman intensity ratios | 1 | Contradicted | Minor | Medium |
| B-09 | Graphenic carbon | 1 | Supported | none | High |
| B-10 | Areal roughness | 2 | Partially Supported | Minor | Medium |
| C-01 | Oxygen content 17.1 to 1.6 at.% | 2 | Supported | none | Medium |
| C-02 | C 1s bonding fractions | 2 | Partially Supported | Minor | High |
| C-03 | Water shields from oxygen | 2 | Supported | none | Medium |
| D-01 | Static contact angle | 2 | Supported | none | High |
| D-02 | Adhesion under inversion | 1 | Supported | none | High |
| D-03 | Contact angle hysteresis | 2 | Partially Supported | Minor | Medium |
| D-04 | Retention for 300 min | 2 | Partially Supported | Minor | Medium |
| D-05 | A-LIG is superhydrophilic | 1 | Supported | none | High |
| D-06 | Multiscale pinning mechanism | 2 | Unsupported | Minor | Medium |
| D-07 | Roughness as the primary cause | 2 | Unsupported | Major | Medium |
| D-08 | Oxygen sites as pinning points | 2 | Unsupported | Minor | Medium |
| E-01 | Persistence over the processing window | 2 | Supported | none | Medium |
| E-02 | Tunable resistance and decoupling | 2 | Partially Supported | Major | Medium |
| E-03 | Line density effect | 1 | Supported | none | Medium |
| E-04 | Retention after stress tests | 2 | Supported | none | Medium |
| E-05 | Four months of storage | 1 | Supported | none | High |
| E-06 | Ten fabrication runs | 1 | Supported | none | High |
| E-07 | Chemistry after methanol | 1 | Supported | none | Medium |
| E-08 | Intrinsic property | 2 | Partially Supported | Minor | Medium |
| E-09 | Contrast with solvent-sensitive surfaces | 2 | Partially Supported | Minor | Medium |
| F-01 | DCM passes, water is held | 1 | Supported | none | Medium |
| F-02 | Confined precipitation reaction | 1 | Supported | none | Medium |
| F-03 | Tenfold faster clock reaction | 1 | Unsupported | Minor | Medium |
| F-04 | Demonstrations exist | 1 | Supported | none | Medium |
| G-01 | Conductive graphenic surface | 1 | Supported | none | High |
| G-02 | Liquid-phase LIG underexplored | 1 | Supported | none | Low |
| G-03 | Coupled properties in air-written LIG | 1 | Supported | none | Medium |
| G-04 | Performance comparison | 2 | Cannot Evaluate | Minor | Medium |
| G-05 | Structurally and chemically distinct | 2 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Dallinger et al. 2023 | full_text | corrected |
| C-002 | Li et al. 2017 | abstract | confirmed |
| C-003 | Han et al. 2022 | abstract | confirmed |
| C-004 | Aria et al. 2016 | full_text | confirmed |
| C-005 | Smits 1958 | abstract | confirmed |
| C-006 | Major et al. 2020 | abstract | corrected |
| C-007 | Thommes et al. 2015 | abstract | confirmed |
| C-008 | Tittle et al. 2018 | abstract | confirmed |
| C-009 | Mamleyev et al. 2019 | abstract | unverified |
| C-010 | Nasser et al. 2020 | metadata | unverified |
| C-011 | Huhtamäki et al. 2018 | metadata | unverified |

## Appendix C: Limits of this review

- Videos S1–S6 were not available.
- [32] not opened (publisher copy refused); [45] and [27] read as abstracts only; [12] and [53] as abstracts.
- Other references of the paper were checked as records only, or not at all ([2], [22], [36], [58]).
- Values read from figures carry the stated reading uncertainties; no raw data are available.
- The evaporation and correction-factor estimates are the reviewer's approximations.
