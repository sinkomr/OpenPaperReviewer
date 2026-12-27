# Review of "24-hr Solid-State Power Generation with Self-Adaptive Tunable Radiative Coatings"

| | |
|---|---|
| Paper | arXiv:2609.36983v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | claude-sonnet-5-6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a VO2 coating on heavily doped silicon that is a solar absorber when hot and an emitter when cool, mounted on a stack of 16 thermoelectric modules and tested outdoors by day and night, in vacuum and in ambient air. The switching spectra (8-14 um emissivity 0.85 to 0.23), the daytime vacuum advantage over a black foil (1.64 against about 1.25 W/m2) and 24 h voltage records stand. Several comparative and night-time numbers do not stand as written: the figure cited for 26 and 16 mW/m2 shows 23 and 13.4; the ambient daytime black peak plots at 0.40, not 0.42 W/m2; no ambient night-time black measurement supports the concluding claim of superiority in all four conditions; and the measured temperature differences do not explain the night-time gain. The most important reason is that each coating-black comparison is one pair of runs on different days, with temperatures and voltages that are not mutually consistent.

**In plain language.** The coating does change how it handles heat when it gets hot, and by day in a vacuum it helped make more electricity than a black surface. The night-time improvement is less certain than stated, and some numbers in the text do not match the graphs.

## 2. What the paper establishes

- A VO2/SiO2/Si/doped-Si coating was made in two sizes and switches thermally (B-01, B-04, B-05, B-06, B-08, B-10, F-01), with a 74/66 C transition and broadly modelled spectra (B-09).
- The optical design reasoning (doping, spacer index and thickness, resonance) is supported by calculation and, for the Si-coated wafer, by measurement (A-01 to A-03, A-07).
- In daytime vacuum tests the coating reached 114 C against 98.5 C for black under matched sunlight and gave 1.64 W/m2, about 30% more (C-01, C-03, C-04). This is the best-supported performance result.
- In ambient air the coating gave 0.48 W/m2 at noon (C-05, C-07).
- Voltage was recorded over 24 h in vacuum and ambient, positive by day and negative by night (E-01 to E-03, E-05, E-06).
- Power was computed from measured I-V curves, and the plotted curves agree with their own voltage lines.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Night-time powers, their margin over black, and its cause (D-02, D-03, D-04)

The cited figure (Fig. 4, printed panel D) peaks at 23.0 mW/m2 for the coating and 13.4 mW/m2 for black, not 26 and 16. The coating still comes out ahead on those two nights (about 72%), but the measured temperature differences across the stack are about equal (about 8 K, D-01) or slightly smaller for the coating, while its voltage is higher. One stack cannot do that unless the temperatures or the stack differ between runs. The attribution to spectral selectivity is therefore not shown; the insulating coating also emits substantially outside 8-14 um (Fig. 3C). Needed: corrected values, and same-night side-by-side runs with contact thermometry, plus a radiative balance using the measured spectra.

#### I-2: Superiority over black beyond daytime vacuum (C-08, F-03, F-04)

Ambient day: Fig. 5B shows the black peak at 0.40 W/m2 (text 0.42), and the two days differed by about 8 K in base temperature, so "14% more" is not an established property: the plot gives about 21%. The warmer base on the coating's day works against the coating and the polyethylene film limits wind, so the higher output on these two days is not in doubt; its size as a property of the coating is. The conclusion states that day and night tests in both vacuum and ambient "undoubtedly confirm" superiority, but no night-time ambient test of the black sample is reported (Figs. 4-6). Needed: that test, and replicated simultaneous comparisons.

#### I-3: Solar absorptance is measured over 0.4-1.6 um only (B-02)

The value called total solar absorptivity (0.90) is a 0.4-1.6 um average. The absorptivity is about 0.50 at 1.6 um in the metallic state and the model puts it lower further out. An estimate with stated assumptions gives 0.82-0.85 over the solar band; it is a calculation by this review, not a measurement. Needed: reflectance from 0.3 to 2.5 um weighted by AM1.5G.

#### I-4: "Highest emissivity change reported so far" rests on a table not provided (F-02)

The comparison is in Table S1, which was not available. The values the introduction quotes (0.36 to 0.58) and the cited values that could be opened are below 0.62, and this review found no opened source that exceeds it, but the search was brief.

## 4. Minor and cosmetic points

- **A-04** (Partially Supported, Minor): Agreement is close for the coated dip; the bare-wafer minimum sits about 1.3 um from the modelled one.
- **A-05** (Partially Supported, Minor): The phase result holds for the 300 nm VO2 of Fig. 2C; the text says 400 nm.
- **A-06** (Partially Supported, Minor): The Si/HDSi curve shown as calculated in Fig. 2D is the measured curve of Fig. 2B.
- **B-11** (Contradicted, Minor): Ref. [9] is a different group's W-carbon-nanotube photonic crystal.
- **B-12** (Contradicted, Cosmetic): A 2-inch disc over a 15 mm square gives 9.0, not 8.4.
- **C-02** (Partially Supported, Minor): 75 C is mid-transition on heating; full metallization needs about 85 C.
- **C-06** (Partially Supported, Minor): The differences match; the stated 5 C offset and causal wording do not.
- **C-09** (Partially Supported, Minor): Plausible, but the compared runs also differ in sample size and season.
- **C-10** (Cannot Evaluate, Minor): The data are in Fig. S4, which was not available.
- **D-05** (Cannot Evaluate, Minor): The data are in Fig. S5, which was not available.
- **D-07** (Contradicted, Minor): The figure shows about 12 mW/m2 in ambient, not 14, and 20 in vacuum, a gain near 70%.
- **D-08** (Unsupported, Minor): Extra heating is not separated from the change of sample size and season; only the per-area figure of the larger sample is lower.
- **E-04** (Partially Supported, Minor): -51 mV is the early-night extreme; later values are about -30 to -45 mV.
- **F-05** (Cannot Evaluate, Minor): Rests on the reference runs in Figs. S4 and S5.
- **G-01** (Contradicted, Minor): The abstract of [24] gives 25 mW/m2, ten times the value stated.
- **G-02** (Contradicted, Minor): The abstract of [20] gives 211 kW/m2, not 38.
- **G-06** (Cannot Evaluate, Minor): Source text could not be opened.
- Presentation: Fig. 4 panel letters (A, B, C, C, D) do not match its caption (A-E); "1am - 5pm" should read 5 am (pp. 7, 8); the arXiv listing abstract says 32% where the PDF says 28%; the black daytime vacuum peak plots at 1.25, not 1.28 W/m2 (a gain of about 31%).

## 6. References

[43], [48], [26], [25], [18], [45] and [46] support their use. [9] does not support the sentence citing it as the authors' earlier recipe (B-11). The value quoted from [24] (2.5 mW/m2) conflicts with its own abstract, which gives 25 mW/m2, as does a later full text [C-001] (G-01). The abstract of [20] gives 211 kW/m2, not 38 kW/m2, for the quoted 7.4% (G-02). [44] could be checked only in part; [47] could not be read.

## 7. Methods

- Optical design and fabrication: sound for the purpose; model inputs and film characterisation are not reported.
- Outdoor comparisons: single runs on different days on one stack.
- Thermometry: Voc/Delta T spans about 4 to 12 mV/K across runs, so the plotted temperatures cannot all be the junction temperatures of an unchanged stack.
- Power extraction: I-V based and internally consistent; no uncertainties.
- Availability: data on request; supplement not posted.

## 8. What would settle the open questions

1. Raw I-V sweeps and temperature logs for the night runs, with corrected values (I-1). This and item 2 are the smallest set for the Major night findings.
2. Simultaneous coating and black runs on two matched stacks, swapped and repeated, including ambient night (I-1, I-2).
3. A bench calibration of the stack's Voc against Delta T with contact sensors (I-1, I-2).
4. Full-band metallic-state reflectance, 0.3-2.5 um (I-3).
5. The supplementary figures and Table S1 (I-4).
6. Corrections to Fig. 2D, refs. [9], [20], [24], and the 2-inch area ratio.

## 9. Assessment of the headline claims

Verdict counts over all 55 claims: 30 Supported, 12 Partially Supported, 3 Unsupported, 5 Contradicted, 5 Cannot Evaluate.

| Headline claim | Assessment |
|---|---|
| B-02: Solar absorptance 0.90 | established in part |
| B-05: Window emissivity in both states | established |
| B-06: Contrast of 0.62 | established |
| C-03: Peak power 1.64 W/m2 | established |
| C-04: Gain over black in vacuum, day | established |
| C-07: Ambient peak power 0.48 W/m2 | established |
| C-08: Gain over black in ambient, day | established in part |
| D-02: Night peak power 26 mW/m2 | established in part |
| D-03: Gain over black in vacuum, night | established in part |
| E-05: 24 h generation demonstrated | established |
| E-06: Voltage ranges | established |
| F-01: Self-adaptive switching | established |
| F-02: Highest contrast reported | not established |
| F-03: Better than black in all tests | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Doping and VO2 thickness | 1 | Supported | none | Medium |
| A-02 | Choice of 400 nm Si spacer | 1 | Supported | none | Medium |
| A-03 | Dip moves with spacer thickness | 1 | Supported | none | High |
| A-04 | Measurement against model | 2 | Partially Supported | Minor | Medium |
| A-05 | Phase-matching wavelength | 1 | Partially Supported | Minor | High |
| A-06 | Reflectance with and without VO2 | 1 | Partially Supported | Minor | High |
| A-07 | Field distribution | 1 | Supported | none | Medium |
| B-01 | Samples made in two sizes | 1 | Supported | none | High |
| B-02 | Solar absorptance 0.90 | 2 | Partially Supported | Major | Medium |
| B-03 | Absorptance stable across transition | 1 | Supported | none | Medium |
| B-04 | Broadband emission when insulating | 1 | Supported | none | High |
| B-05 | Window emissivity in both states | 2 | Supported | none | Medium |
| B-06 | Contrast of 0.62 | 2 | Supported | none | Medium |
| B-07 | Contrast above cited coatings | 2 | Supported | none | Medium |
| B-08 | Transition temperatures | 1 | Supported | none | High |
| B-09 | Spectra match model | 1 | Supported | none | Medium |
| B-10 | Infrared images | 1 | Supported | none | High |
| B-11 | Source of the solar absorber | 1 | Contradicted | Minor | High |
| B-12 | Area ratio for 2-inch samples | 1 | Contradicted | Cosmetic | Medium |
| C-01 | Daytime vacuum temperatures | 1 | Supported | none | High |
| C-02 | Metallic phase during the day | 1 | Partially Supported | Minor | High |
| C-03 | Peak power 1.64 W/m2 | 2 | Supported | none | High |
| C-04 | Gain over black in vacuum, day | 2 | Supported | none | Medium |
| C-05 | Ambient daytime temperatures | 1 | Supported | none | High |
| C-06 | Ambient temperature differences | 1 | Partially Supported | Minor | Medium |
| C-07 | Ambient peak power 0.48 W/m2 | 2 | Supported | none | High |
| C-08 | Gain over black in ambient, day | 2 | Partially Supported | Major | Medium |
| C-09 | Why ambient output is lower | 1 | Partially Supported | Minor | Medium |
| C-10 | Selective absorber reference | 1 | Cannot Evaluate | Minor | Low |
| D-01 | Night temperature differences | 1 | Supported | none | High |
| D-02 | Night peak power 26 mW/m2 | 2 | Partially Supported | Major | High |
| D-03 | Gain over black in vacuum, night | 2 | Partially Supported | Major | Medium |
| D-04 | Selectivity as the cause at night | 2 | Unsupported | Major | Medium |
| D-05 | LiF reference at night | 1 | Cannot Evaluate | Minor | Low |
| D-06 | Same cooling in vacuum and ambient | 1 | Supported | none | Medium |
| D-07 | Vacuum gain at night | 1 | Contradicted | Minor | High |
| D-08 | Why the larger sample gives less | 1 | Unsupported | Minor | Medium |
| E-01 | 24 h vacuum, day | 1 | Supported | none | High |
| E-02 | 24 h vacuum, night | 1 | Supported | none | High |
| E-03 | 24 h ambient, day | 1 | Supported | none | High |
| E-04 | 24 h ambient, night | 1 | Partially Supported | Minor | Medium |
| E-05 | 24 h generation demonstrated | 2 | Supported | none | Medium |
| E-06 | Voltage ranges | 2 | Supported | none | High |
| F-01 | Self-adaptive switching | 2 | Supported | none | High |
| F-02 | Highest contrast reported | 2 | Cannot Evaluate | Major | Low |
| F-03 | Better than black in all tests | 2 | Partially Supported | Major | Medium |
| F-04 | Ambient night comparison | 2 | Unsupported | Major | High |
| F-05 | Room for improvement | 1 | Cannot Evaluate | Minor | Low |
| G-01 | Earlier night power, Raman | 1 | Contradicted | Minor | Medium |
| G-02 | Earlier STEG record, Kraemer | 1 | Contradicted | Minor | Medium |
| G-03 | Authors' earlier coating | 1 | Supported | none | High |
| G-04 | Ao et al. result | 1 | Supported | none | High |
| G-05 | Liu et al. TEG output | 1 | Supported | none | Medium |
| G-06 | Wu et al. TEG output | 1 | Cannot Evaluate | Minor | Low |
| G-07 | Night power at 350 mW/m2 | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Omair et al.: doi:10.1016/j.isci.2022.104858 | full_text | confirmed |
| C-002 | Kraemer et al.: doi:10.1038/nenergy.2016.153 | abstract | confirmed |
| C-003 | Raman et al.: doi:10.1016/j.joule.2019.08.009 | abstract | confirmed |
| C-004 | Araki et al.: arXiv:2509.02921 | full_text | confirmed |
| C-005 | Ao et al.: doi:10.1073/pnas.2120557119 | full_text | confirmed |
| C-006 | Liu et al.: doi:10.1002/smll.202403020 | abstract | confirmed |
| C-007 | Assawaworrarit et al.: arXiv:2407.17751 | full_text | confirmed |
| C-008 | Cui et al.: doi:10.1002/aenm.201801471 | abstract | confirmed |
| C-009 | Wang et al.: doi:10.1016/j.solmat.2017.09.025 | metadata | unverified |
| C-010 | Liu et al.: doi:10.1021/acsnano.3c01755 | abstract | confirmed |
| C-011 | Tan et al.: doi:10.1364/oe.523853 | abstract | confirmed |
| C-012 | Wu et al.: doi:10.1016/j.nanoen.2024.110443 | metadata | unverified |
| C-013 | Yang et al.: arXiv:1908.01574 | full_text | confirmed |

## Appendix C: Limits of this review

- Figs. S1-S5 and Table S1 were not available.
- [24] and [20] were read only as abstracts; publisher and repository pages were blocked by the network settings (also in Phase 7, for an open copy of [20]). [47] and [9]'s full text, and [8], were not read.
- Plot values are digitised from the PDF by this review; raw data were not available.
- The AM1.5 band weights in I-3 are recalled, not taken from an opened table.
- Background references were checked for record only; three lookups were rate-limited.
