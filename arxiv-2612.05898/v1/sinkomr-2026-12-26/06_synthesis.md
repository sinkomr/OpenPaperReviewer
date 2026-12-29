# Review of "Character of the metamagnetic phase transition of UTe2 near the critical pressure"

| | |
|---|---|
| Paper | arXiv:2612.05898v1 |
| Notices on the paper | none found on the arXiv abstract page (opened 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.4 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports rotation measurements of resistance up to 15 T in one superconducting and one non-superconducting UTe2 crystal at two pressures near the critical pressure. It claims that the metamagnetic field Hm sharply cuts off superconductivity, follows 1/cos θ, and that superconductivity spills over Hm, showing phase coexistence. The new data are of interest, and in the non-superconducting crystal the onset field follows 1/cos θ well up to about 60 degrees. The cutoff and coexistence claims are not established. The main reason is that in the superconducting crystal Hm is read from where resistance vanishes, and the only other onset fields, from a second crystal or from 2.7 K, are much lower; hysteresis, invoked for coexistence, is not measured, and a peak that widens on warming does not by itself show two phases. The angle axis also differs by about 9 degrees between two appendix figures that plot the same trace.

**In plain language.** The study measures how a magnetic field destroys superconductivity in a uranium compound under pressure. The measurements themselves show useful trends. The stronger conclusions, that two states of matter live side by side and that a magnetic jump sets the limit of superconductivity, are not demonstrated by these data.

## 2. What the paper establishes

- The resistance onset in the non-superconducting crystal follows Hb/cos θ within about 10 percent up to 50 to 60 degrees at both pressures, with Hb near 7.5 T and 4.6 T (B-01; my recomputation from Fig. 2 gives Hm cos θ = 7.5 ± 0.25 and 4.5 ± 0.26 T).
- Onset and zero-resistance boundaries rise on rotating from b toward c and fall between the two pressures (C-02, C-13).
- In the superconducting crystal the zero-resistance edge departs from 1/cos θ, most clearly at 1.45 GPa (C-08).
- A resistance maximum above the onset field appears in both crystals and moves with field (B-03, B-04, B-06, D-01); the normal-state resistance of the superconducting crystal near b rises about 9.5-fold on warming to 4 K (D-09).
- Methods done well: a non-superconducting companion crystal measured in the same cell, and an appendix that shows each step of the angle reduction and the Hm construction. That display is what allows the problems below to be seen.

## 3. Main problems

### 3.1 Critical

#### I-1: The cutoff by Hm is built into its definition and is not tested independently (C-04, C-05, C-11, C-09, D-10)

In the superconducting crystal Hm is defined as the field or angle where resistance vanishes (App. B), so superconductivity ends at Hm by construction. The other onset fields in the paper are lower: in the second crystal 7.52 against 10.5 T (1.35 GPa, b axis) and 4.60 against 6.5 T (1.45 GPa), and in the superconducting crystal at 2.7 K 8.4 against 15 T at 54 degrees (grey line of Fig. 3, compared with 0.4 K). Neither is Hm of the superconducting crystal at 0.4 K, so the data neither confirm nor refute the cutoff. The paper elsewhere says superconductivity reaches "twice the value of Hm". No boundary is observed beyond 39 or 54 degrees, so "across the entire bc-plane" is extrapolation. The statement that both crystals share one angular dependence, used to reject a reduced-scattering explanation, conflicts with the departures the paper reports. Resolution: determine Hm in the superconducting crystal with a probe that does not depend on zero resistance.

#### I-2: Phase coexistence is inferred without a measurement that can show it (D-05, D-07, D-03, D-06, D-08, D-04)

Resistance reports conducting paths, not phase fractions. Zero resistance above an onset field taken from 2.7 K and from another crystal is equally explained by a higher Hm at 0.4 K in this crystal, pressure gradients or filaments (D-04, D-05). The conclusion cites "transport hysteresis", but no hysteresis loop is in the paper. The literature reports hysteresis at some pressures (Ran et al. [24]; Knebel et al. 2024 [40] at 0.35 GPa), while near the critical pressure the same group finds no clear jump at Hm in c-axis transport at 1.32 GPa, and Vasina et al. ([22]) see no hysteresis at 0.79 GPa and suggest a second-order transition or crossover there. The 15 T peak of Fig. 5b does widen in angle on warming (about 8 to 25 degrees at half height, my measurement), but it also grows and stays well defined, and widening alone does not show two phases. Resolution: up and down sweeps, quantified widths, and a phase-sensitive probe.

### 3.2 Major

#### I-3: The field-angle axis is not the same in all figures (A-04)

Fig. 9a and Fig. 12f show the same trace, including isolated noise spikes, about 8.9 degrees apart. Fig. 9b is likewise offset by about 10 degrees from the 15 T curve of Fig. 4a. Figs. 3, 4, 6, 8 and 12 agree with one another, so Fig. 9a,b may be the outliers, but the paper does not say so or show which zero is right. A 9 degree change alters 1/cos θ by about 17 to 25 percent near 50 degrees. Resolution: release the raw angle data and replot with one zero.

![Digitised traces of Fig. 9a and Fig. 12f, as printed and with Fig. 9a shifted](figures/fig9a_vs_fig12f.png)

*Top: the two traces as labelled; bottom: they coincide after a shift. Digitised and redrawn from Figs. 9a and 12f of Saucedo Salas et al., arXiv:2612.05898v1; each trace is normalised to its maximum. Fig. 9a is shifted by 8.9 degrees in the lower panel. Isolated spikes, which also match in the original panels, are largely removed by the digitisation.*

#### I-4: Abstract statements on the range and angular law of Hm are too broad (C-03, C-07)

Hm is below 15 T only up to roughly 40 to 70 degrees from b, depending on crystal and pressure. The 1/cos θ law is supported for the non-superconducting crystal; the superconducting edge at 1.45 GPa behaves as about (1/cos θ)^1.7. Resolution: state the range and the crystal.

#### I-5: The composite phase diagram rests on literature points that do not check out (E-11)

Fig. 6 anchors the boundary at 32.4 T along c on a point attributed to Aoki et al., in whose paper no metamagnetic field for that direction was found and whose measurements reach 30 T. Lin points appear at both pressures although their main text has one data set near 1.4 GPa. Resolution: redraw, and list the origin of each literature point.

#### I-6: The Fermi-surface conclusion goes beyond resistance data (E-10)

The temperature dependence of resistance shows that the normal state and coherence scale change with pressure. No measurement here probes the Fermi surface. Resolution: restrict the statement or add Hall, thermopower or quantum-oscillation data.

## 4. Minor and cosmetic points

- A-01: pressure values alternate between 1.35/1.45 and 1.36/1.46 GPa; state the manometer and uncertainty.
- C-06: the schematic boundaries of Fig. 1c,d differ from Fig. 6 by 1.3 to 1.7 T along b and about 16 degrees at 15 T.
- D-02: the 15 T peak widens on warming but does not lose definition; quote a width.
- A-02: Sec. II puts b at the resistance minimum; App. D at the maximum.
- A-03, A-05: tangent construction and symmetry-point fit need one rule and uncertainties; the vertex formula lacks a minus sign.
- B-01, B-02, B-05, C-13: narrow the wording to the measured angles; resistance near c rises on warming at 15 T.
- C-01: 6.5 T was measured at 0.4 K, and literature values near this pressure vary.
- C-10, C-12: the WHH estimate uses one point below Tc; the effective-mass argument should be a fit (the data rise faster than Eq. (1) allows).
- E-02: identify the crystal of Fig. 11, whose resistance is about half that of Fig. 7.
- E-03: b is the easy axis above pc in the cited work; Sec. V calls it hard.
- E-05, E-08: the cited works report a different spillover and a textured state, not domain coexistence.
- E-06, E-07: sources not read far enough to judge. E-09, E-12: too general to test.
- Wording and labels: the captions of Figs. 4 and 7 swap field and angle panels; the text cites Fig. 7(a-c) for angular data; reference [7] is incomplete and [28] has raw markup in its title.

## 6. References

- Support their use: [34] (scaling law at ambient pressure), [42], [48], and [24] for the separation of Hm from SC3.
- Support in part: [22] (broadening, but read by its authors as loss of first order), [24] (no spillover), [25], [33] (no clear cutoff close to pc), [37] (above pc), [38], [40] (hysteresis shown at 0.35 GPa, lost near pc), [44] (a different phase at ambient pressure), [16].
- Does not support: [43] for the 32.4 T c-axis anchor.
- Could not be judged: [7], [39], [45], [46], [47], [49].

## 7. Methods

Sound: two contrasting crystals in one cell; in-situ rotation; the constructions are shown in appendices. Gaps: the angle zero (Topic 1), a superconducting-crystal Hm that is not independent of superconductivity (Topic 2), the pressure value and uncertainty (Topic 3), no hysteresis or phase-sensitive probe (Topic 4), one crystal of each type (Topic 5), no data statement (Topic 6).

## 8. What would settle the open questions

The first three form the smallest set that would resolve the Critical findings.

1. Hm in the superconducting crystal at 0.4 K from magnetostriction, torque or ultrasound, at several angles.
2. Up and down field sweeps at fixed angle and temperature at both pressures.
3. A phase-sensitive probe of coexistence (NMR line shape, ultrasound).
4. Raw angle data with the applied zero; replot all figures.
5. Quantified widths of the resistance peak against temperature.
6. An origin table for the literature points of Fig. 6.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-03: Hm below 15 T in the bc plane | established in part |
| C-04: Hm is a sharp cutoff for superconductivity | not established |
| C-07: b component drives Hm, 1/cos θ | established in part |
| D-04: spillover across Hm | established in part |
| D-05: phase coexistence | not established |
| D-07: pressure-stabilised coexistence with hysteresis | not established |
| E-10: Fermi surface and Kondo lattice reorganised | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Pressure calibration | 1 | Partially Supported | Minor | Medium |
| A-02 | Which resistance extremum marks b | 1 | Contradicted | Minor | High |
| A-03 | Criterion for Hm in the superconducting sample | 1 | Partially Supported | Minor | Medium |
| A-04 | Common field-angle axis | 1 | Contradicted | Major | High |
| A-05 | Symmetry point from a quadratic fit | 1 | Partially Supported | Minor | Medium |
| B-01 | 1/cos scaling in the non-superconducting sample | 2 | Partially Supported | Minor | Medium |
| B-02 | b-axis component drives the transition near pc | 2 | Partially Supported | Minor | Medium |
| B-03 | Magnetoresistance maximum near b | 1 | Supported | none | High |
| B-04 | Temperature dependence of the non-superconducting peak | 1 | Supported | none | High |
| B-05 | Conventional-metal behaviour at 15 T | 1 | Partially Supported | Minor | Medium |
| B-06 | Analogous, broader peak without superconductivity | 1 | Supported | none | Medium |
| C-01 | Upper critical field along b at 1.45 GPa | 1 | Partially Supported | Minor | Medium |
| C-02 | Hm rises on rotating toward c | 1 | Supported | none | High |
| C-03 | Hm below 15 T in the bc plane | 2 | Partially Supported | Major | High |
| C-04 | Hm as a sharp cutoff for superconductivity | 2 | Unsupported | Critical | Medium |
| C-05 | Upper boundary over the entire bc plane | 2 | Unsupported | Major | High |
| C-06 | Schematic field-angle diagrams of Fig. 1c,d | 1 | Contradicted | Minor | High |
| C-07 | 1/cos scaling and the b-axis component | 2 | Partially Supported | Major | Medium |
| C-08 | Departure from 1/cos in the superconducting sample | 1 | Supported | none | High |
| C-09 | Same angular dependence in both samples | 2 | Contradicted | Major | Medium |
| C-10 | Extrapolated orbital Hc2 | 2 | Unsupported | Minor | Medium |
| C-11 | Merging of Hc2 and Hm near pc | 2 | Partially Supported | Major | Medium |
| C-12 | Orbital limiting excluded by the angular law | 2 | Partially Supported | Minor | Medium |
| C-13 | Pressure lowers Hm in all directions | 2 | Partially Supported | Minor | High |
| D-01 | Peak develops and moves with field | 1 | Supported | none | High |
| D-02 | Peak broadening on warming | 2 | Partially Supported | Minor | Medium |
| D-03 | Broadening as domain coexistence | 3 | Unsupported | Major | High |
| D-04 | Spillover of superconductivity across Hm | 3 | Partially Supported | Major | Medium |
| D-05 | Phase coexistence of superconducting and field-polarized states | 3 | Unsupported | Critical | High |
| D-06 | Hysteresis across a wide field range | 2 | Partially Supported | Major | High |
| D-07 | Pressure-stabilised coexistence (conclusion) | 3 | Unsupported | Critical | High |
| D-08 | Pressure broadens the transition and widens coexistence | 2 | Partially Supported | Major | High |
| D-09 | Normal-state resistance rise in the superconducting sample | 1 | Supported | none | High |
| D-10 | Rejecting reduced scattering as the explanation | 2 | Unsupported | Major | High |
| E-01 | Pressure changes the normal-state resistance | 1 | Supported | none | Medium |
| E-02 | Upturn above 1.4 GPa, as in superconducting samples | 1 | Partially Supported | Minor | Medium |
| E-03 | Change of easy axis near pc | 1 | Partially Supported | Minor | High |
| E-04 | Hm separated from SC3 near pc | 1 | Supported | none | High |
| E-05 | Spillover observations and the energy barrier | 2 | Partially Supported | Minor | Medium |
| E-06 | UCoAl comparison | 1 | Cannot Evaluate | Minor | Low |
| E-07 | UNiAl comparison | 1 | Cannot Evaluate | Minor | Medium |
| E-08 | Ca3Ru2O7 as an analogue of phase coexistence | 1 | Partially Supported | Minor | High |
| E-09 | Mechanism of the metamagnetism | 2 | Unsupported | Minor | High |
| E-10 | Reorganisation of Fermi surface and Kondo lattice | 3 | Partially Supported | Major | High |
| E-11 | Phase diagram with literature points | 2 | Partially Supported | Major | Medium |
| E-12 | Closing statement of the abstract | 1 | Partially Supported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Vasina et al., PRL 134, 096501 (2025) [22] | full text | confirmed |
| C-002 | Ran et al., npj Quantum Mater. (2021) [24] | full text | confirmed |
| C-003 | Lin et al., npj Quantum Mater. 5 (2020) [25] | full text | confirmed |
| C-004 | Knebel et al., JPSJ 89, 053707 (2020) [33] | full text | corrected |
| C-005 | Aoki et al., JPSJ 90, 074705 (2021) [43] | full text | confirmed |
| C-006 | Knebel et al., PRB 109, 155103 (2024) [40] | full text | corrected |
| C-007 | Li et al., JPSJ 90, 073703 (2021) [37] | full text | confirmed |
| C-008 | Lewin et al., Science 389, 512 (2025) [34] | full text | confirmed |
| C-009 | Wu et al., arXiv:2601.04594 [44] | full text | confirmed |
| C-010 | Wu et al., PRX 15, 021019 (2025) [45] | abstract | confirmed |
| C-011 | Sokolov et al., Nat. Phys. 15, 671 (2019) [38] | full text | confirmed |
| C-012 | Bay et al., PRB 89, 214512 (2014) [42] | full text | confirmed |
| C-013 | Prokes et al., PRB 59, 8720 (1999) [47] | abstract | confirmed |
| C-014 | Bakker et al., PRB 46, 544 (1992) [48] | abstract | confirmed |
| C-015 | Araki et al., JPS Conf. Proc. 3, 011081 (2014) [49] | abstract | confirmed |
| C-016 | Goto et al., Physica B 281-282, 216 (2000) [46] | metadata | unverified |
| C-017 | Amitsuka et al., JMMM 310, 214 (2007) [39] | metadata | unverified |
| C-018 | Miyake et al., JPSJ 88, 063706 (2019) [16] | abstract | confirmed |
| C-019 | Hayes et al., Science 373, 797 (2021) [7] | abstract | confirmed |

## Appendix C: Limits of this review

- No raw data exist for the review; values were read or digitised from the PDF. Reading uncertainties are about ±0.2 to 0.3 T and ±1 to 2 degrees.
- The angle offset is established between figures; which zero is correct is not.
- [45], [47], [48], [49], [7], [16] were read as abstracts; [39] and [46] were not read; supplements of cited works were not opened.
- arXiv versions were read in place of published versions for [22], [24], [25], [33], [34], [37], [38], [40], [42], [43].
- Benchmarks for the angle-zero and pressure checklist items are unverified judgement.
