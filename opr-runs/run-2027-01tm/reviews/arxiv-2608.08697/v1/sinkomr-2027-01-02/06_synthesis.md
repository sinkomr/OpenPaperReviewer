# Review of "Thermodynamic evidence for interaction-driven first-order topological quantum phase transitions"

| | |
|---|---|
| Paper | arXiv:2608.08697v1 (Dutta et al.) |
| Notices on the paper | none found (arXiv listing opened in this run) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper images the orbital magnetism of the C = ±5 quantum anomalous Hall (QAH) state in one WS2-proximitized rhombohedral pentalayer graphene device and argues that the transitions LAF (layer antiferromagnet) to QAH to LPI (layer-polarized insulator), driven by the displacement field D, are first order. The imaging of the QAH state, its Streda tracking, narrow differential-Hall lines at the two edges of the QAH range, the growth of that range with field, and time-dependent magnetic domains in the M2 region are shown. The order of the transitions is not shown as stated. The main reason: the measured steps separate the QAH state from the metallic regions M1 and M2, not from the LAF and LPI insulators (Fig. 1b against Fig. 4c), and the evidence that these steps are discontinuities is limited: one modulation amplitude, small hysteresis at one boundary only, and one non-interacting comparison model.

**In plain language.** The authors watched a special magnetic state of a five-layer graphene sheet switch on and off as an electric field is changed. The switching is sharp, and nearby they see magnetic patches flickering. Whether it is a true jump, and which states it jumps between, is less certain than the title and abstract say.

## 2. What the paper establishes

- A QAH state with |C| = 5 with quantized Hall resistance and hysteresis (A-01), flanked by two metallic regions (A-02).
- Apparently the first local magnetic images of this state (B-01), with the gap-related sign of the signal (B-03), Streda tracking (B-04) and evidence that doping disorder sets the spatial pattern (B-07). Separate n and D modulation is a well-designed way to tell which variable a feature depends on.
- Narrow Ryx_ac lines at both edges of the QAH range that persist into the doped metal (D-07); the magnetic signal is clear at the lower edge, Dc2.
- Linear growth of the QAH range with magnetic field (D-08).
- Mean-field calculations with level crossings (D-12) and a doped QAH quarter metal (D-15), and a non-interacting comparison model whose smooth magnetization does not match the narrow peaks (D-14).
- Magnetic domains that appear and vanish in time in M2 (E-01).
- A correct report of the earlier transport reading (F-01).

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: The measured boundaries adjoin metals, not the LAF and LPI insulators (D-03)

Fig. 1b and Extended Data Fig. 6a put metallic regions M1 and M2 next to the QAH state; LAF ends near D = -0.12 V/nm and LPI starts near -0.22 V/nm, while the steps are at -0.154 and -0.178 V/nm. Fig. 4c labels the regions just outside the steps "LAF" and "LPI", and Extended Data Fig. 6 calls the lower one "QAH-M2". The paper's ref. 11 reports semimetal-like behaviour in these ranges [C-001]. The mean-field calculation has direct insulator-to-insulator crossings and no metal at n = 0. Supported: sharp boundaries of the QAH state. Resolution: follow magnetization and compressibility through LAF, M1, QAH, M2, LPI and test each boundary.

![Transport map with M1 and M2 beside the differential Hall map labelled LAF and LPI](figures/fig1b_vs_fig4c.png)

*Compare the region at D ≈ -0.14 and -0.19 V/nm: metallic M1 and M2 on the left; the right panel, which spans -0.145 to -0.186 V/nm, labels those sides LAF and LPI. From Figs. 1b and 4c of Dutta et al., arXiv:2608.08697v1; cropped, rescaled and placed side by side.*

#### I-2: A discontinuity is not resolved (D-02, D-04)

A peak in dM/dD shows that M changes within the peak's width, here about 0.0014 V/nm (6% of the QAH range). The paper says the width is set by the modulation amplitude and that a simulation agrees (p. 24), but shows one amplitude and gives no D_ac. Calculation: a sharp step measured with a lock-in gives a peak whose area is D_ac(rms) times the step and, if the modulation sets the width, whose height is √2/π times the step whatever D_ac is. The Hall step is about 5 kΩ, so the height should be about 2.3 kΩ; it is 0.6-0.7 kΩ. The area (0.0011 kΩ V/nm, Extended Data Fig. 4c) gives D_ac ≈ 0.0002 V/nm, while the paper's gate voltages and quoted n_ac give about 0.0013 V/nm (0.0004 if n_ac is a peak-to-peak value). A loss or different normalization of the detected Hall signal could account for much of this; the paper does not say. The magnetic peak at Dc1 is weak and noisy (about 20 nT with ±7 nT scatter), as the paper partly notes. A steep continuous crossover is therefore not excluded. Resolution: D_ac at the sample and a width-and-height series against amplitude.

#### I-3: The field dependence and hysteresis do not close the case (D-09, D-10)

The argument that a continuous boundary cannot move with field is not correct: a continuous boundary generally does move (Ehrenfest relation; Hc2 in superconductors), and orbital moments shift band edges, as the paper's Methods note. Hysteresis is at most about 0.001 V/nm, seen only at Dc2 around 1.5 K and absent at 20 mK. That temperature dependence argues against a simple instrumental lag, but there is no sweep-rate test of slow thermally activated processes. The one continuous model compared is non-interacting (D-14). Resolution: rate-dependent minor loops; the continuous model at finite field and with interactions.

#### I-4: The gap value (C-02)

The conversion of a lock-in signal into δM, and hence Δ ≈ 1.2 meV, is not described (the harmonic factor alone is about 2), and there is no uncertainty. Resolution: stated conversion with an error budget.

#### I-5: Which phases fluctuate (E-03, E-05, F-03)

Time-dependent magnetic patches in M2 are clear. The identification as QAH regions rests on QAH being the only nearby state with large orbital magnetization, while the paper's own text gives doped LPI quarter metals orbital magnetization. The domains appear 0.009-0.016 V/nm beyond the sharp step at Dc2, not at it, and only on the M2 side. Near-degeneracy comes from calculation. The general "framework" rests on one device. Resolution: identify the non-magnetic component and the domains' absolute magnetization; a second device.

#### I-6: The priority statement and what it rests on (F-02)

The claim of first direct thermodynamic evidence for first-order transitions depends on D-02 and D-03, which hold only in narrower form. Earlier work, not cited, also bears on it: Li et al. [C-006] and Chang et al. [C-007] (on the same devices) used compressibility to infer likely weakly first-order, field-driven topological transitions in MoTe2/WSe2. Those are inferences from the absence of gap closing, not measured jumps. What appears new here is local magnetization at a QAH state's boundaries. Resolution: cite these and restate the claim.

## 4. Minor and cosmetic points

- C-01: agreement of the forward-calculated field with the input does not show the accuracy of the inversion; a synthetic-data test would. Bulk averages are better constrained than fine detail.
- C-03: Figs. 3b,c saturate; about 40% of the central part of Fig. 3c sits at the 1 meV limit, so uniformity cannot be read. An unclipped scale or histogram is needed.
- D-01: the magnetic peak at Dc1 is much weaker and noisier than at Dc2.
- B-02: C = 5 ties, and does not exceed, earlier zero-field reports [C-001, C-005].
- B-05: density disorder does not address the D dependence of earlier activation gaps.
- B-06: δn is about 3 to 10 times below the MATBG values of ref. 43, depending on the device, after converting to the same width measure [C-004].
- C-04: 14 K and 8.5 K agree only in order of magnitude.
- D-05: calculated peak ratio about 0.9, measured about 0.6; Fig. 4g does not state its density.
- D-06: a comparison of rescaled curves does not test the order of the transition.
- D-11, D-13: no width or hysteresis test at D > 0; the U to D conversion is not stated.
- E-02: earlier SQUID-on-tip imaging of switching domains in rhombohedral graphene is not cited [C-008].
- E-04, E-06, F-04: comparisons or suggestions without numbers or measurement.
- Cosmetic: Extended Data Fig. 6 caption assigns Rxx to both rows; Fig. 5's time axis ends at 815 min although six 163-min scans span 978 min; the 100 nm resolution is not derived for a 200 nm tip at 200 nm height.

## 5. Concerns raised at intake

None (standard review; the intake question could not be asked).

## 6. References

Ref. 11 supports the statement it is cited for, and also reports the semimetal regions that bear on I-1. Ref. 12 supports it in part. Ref. 4 supports the expectation that interactions can make a topological transition first order, and shows that continuity also remains possible. Ref. 43 supports the disorder comparison for one of its two devices. Ref. 52 supports its citation. Three uncited works bear on priority [C-006, C-007, C-008]. Ref. 18 (method source) was not checked.

## 7. Methods

Separating n and D modulation, and tying the signal to Streda lines, are sound. Gaps: modulation amplitude in D not given or varied; reconstruction checked only by forward fit; no uncertainties; one device; mean-field parameters chosen to match experiment without a sensitivity study; data and code on request only (05_methods.md).

## 8. What would settle the open questions

1. D_ac at the sample and peak width and height against amplitude (smallest set for I-2, with item 2).
2. Hysteresis against sweep rate at several temperatures, at both edges.
3. Magnetization and compressibility continuously from LAF to LPI, identifying M1 and M2.
4. Stated lock-in conversion, synthetic-data reconstruction test, unclipped gap histogram.
5. Absolute magnetization of M2 domains against field sign; a second device.
6. A continuous model with interactions, at finite field.

There are no Critical findings.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: first real-space visualization of the C = ±5 QAH state | established |
| C-02: local thermodynamic gap reconstructed, 1.2 meV | established in part |
| D-02: discontinuous change of M | established in part |
| D-03: sequential LAF-QAH-LPI transitions are first order | established in part |
| D-14: the continuous model's smooth M(D) is inconsistent with the data | established (for that model only; see D-02) |
| E-05: direct evidence of phase coexistence | established in part |
| F-02: first direct thermodynamic evidence | established in part |
| F-03: microscopic framework | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | QAH state with \|C\| = 5 | 2 | Supported |  | High |
| A-02 | M1 and M2 flank the QAH state | 1 | Supported |  | High |
| B-01 | First real-space visualization of the C = ±5 QAH state | 2 | Supported |  | Medium |
| B-02 | 'Record' Chern number | 2 | Partially Supported | Minor | High |
| B-03 | Central negative signal is the Chern-gap slope | 2 | Supported |  | High |
| B-04 | Map centres follow C = ±5 Streda lines | 2 | Supported |  | High |
| B-05 | Disorder explains continuous-looking Arrhenius gaps | 2 | Unsupported | Minor | Medium |
| B-06 | δn ten times below MATBG | 1 | Partially Supported | Minor | High |
| B-07 | Disorder is from doping, not D | 2 | Supported |  | Medium |
| C-01 | Forward reproduction validates the inversion | 2 | Unsupported | Minor | High |
| C-02 | QAH gap Δ ≈ 1.2 meV | 2 | Partially Supported | Major | Medium |
| C-03 | Gap is rather uniform | 2 | Unsupported | Minor | High |
| C-04 | Gap compares well with Tc | 1 | Partially Supported | Minor | Medium |
| D-01 | Two sharp peaks under D modulation | 2 | Partially Supported | Minor | High |
| D-02 | Discontinuous M as thermodynamic evidence | 3 | Partially Supported | Major | Medium |
| D-03 | Sequential LAF-QAH-LPI transitions are first order | 3 | Partially Supported | Major | High |
| D-04 | Peak widths set by modulation amplitude | 3 | Unsupported | Major | Medium |
| D-05 | Peak asymmetry reproduced by scHF | 2 | Partially Supported | Minor | High |
| D-06 | Integrated and D-modulated M(n) agree, supporting FO | 3 | Unsupported | Minor | High |
| D-07 | Step signals persist into the metal | 2 | Supported |  | High |
| D-08 | QAH range grows linearly with field | 2 | Supported |  | High |
| D-09 | A continuous boundary would not move with field | 3 | Unsupported | Major | High |
| D-10 | Hysteresis supports first order | 2 | Partially Supported | Major | Medium |
| D-11 | Field-induced CI transition at D > 0 is first order | 2 | Partially Supported | Minor | Medium |
| D-12 | scHF gives first-order level crossings | 2 | Supported |  | Medium |
| D-13 | scHF reproduces the field dependence | 2 | Partially Supported | Minor | Medium |
| D-14 | The continuous model's M(D) is inconsistent with the data | 3 | Supported |  | Medium |
| D-15 | Doped QAH quarter metal | 2 | Supported |  | Medium |
| E-01 | Domains appear and vanish in time | 2 | Supported |  | High |
| E-02 | First imaging of fluctuating phases | 2 | Partially Supported | Minor | Medium |
| E-03 | Domains must be QAH fluctuations | 2 | Partially Supported | Major | High |
| E-04 | Domain magnetization matches QAH | 2 | Partially Supported | Minor | Medium |
| E-05 | Direct evidence of phase coexistence | 2 | Partially Supported | Major | Medium |
| E-06 | Fewer states make M1 fluctuate less | 2 | Unsupported | Minor | Medium |
| F-01 | Earlier transport read as continuous | 1 | Supported |  | Medium |
| F-02 | First direct thermodynamic evidence for FO topological transitions | 3 | Partially Supported | Major | Medium |
| F-03 | Microscopic framework: competition and coexistence | 3 | Partially Supported | Major | Medium |
| F-04 | Origin of ferroelectric orbital magnetism near D = 0 | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Han et al., Science 2024 | full_text | confirmed |
| C-002 | Sha et al., Science 2024 | full_text | confirmed |
| C-003 | Amaricci et al., PRL 2015 | full_text | confirmed |
| C-004 | Uri et al., Nature 2020 | full_text | confirmed |
| C-005 | Zhao et al., Nature 2020 | full_text | confirmed |
| C-006 | Li et al., Nature 2021 | full_text | confirmed |
| C-007 | Chang et al., arXiv 2026 | full_text | confirmed |
| C-008 | Sheekey et al., arXiv 2026 | full_text | confirmed |
| C-009 | Dubois et al., PR Applied 2022 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary Videos 1-3 were not supplied; no claim depends on them alone. No raw data were available.
- Published versions of the sources were not opened; arXiv versions were read, mostly in the relevant sections.
- The uncited-work search was a handful of web searches; priority statements cannot be proved either way.
- Values read from figures, including the peak areas and colour-scale clipping, carry reading uncertainty and should be checked against the data.
- The Ehrenfest argument and lock-in relations are the reviewer's derivations, not checked against an outside source.
- Refs. 1-3, 5-10, 13-42, 44-51, 53-62, 64 and 65 were not opened; no finding rests on them.
