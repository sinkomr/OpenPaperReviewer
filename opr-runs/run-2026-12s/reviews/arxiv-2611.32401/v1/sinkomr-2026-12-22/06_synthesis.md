# Review of "Contribution to the GdTe3 magnetic phase diagram from electronic transport measurements"

| | |
|---|---|
| Paper | arXiv:2611.32401v1 |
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

The paper reports resistance of two GdTe3 bridges (current along a and c) from 4.2 to 20 K in fields to 8 T along all three axes, and draws B-T diagrams, a spin-flop line and an easy-axis direction. The raw data show clear, reproducible anomalies, including an in-plane boundary with a maximum near 10.3 K and a hysteretic field-induced transition. The main problem is that the "spin-flop fields" and the lower R(T) boundary are, within reading error, the same line; so the reported crossing and triple point are not supported (C-09, C-10). The spin-flop identification is not shown, the 62 degree easy axis conflicts with the small angular range of a first-order spin flop, and only two of the three announced transitions are mapped.

**In plain language.** The authors measured how the electrical resistance of a magnetic crystal changes with temperature and magnetic field, to find where its magnetic state changes. The changes they see are real. Two lines on their map that they treat as separate, and as meeting at a special point, appear to be one line. Some explanations and several cited facts do not hold up.

## 2. What the paper establishes

- Orientation of the two bridges by CDW sliding (A-01), and the zero-field temperature dependence (A-02).
- Under field along b, two transport anomalies in both current directions, both moving down with field (B-01, B-02), thermal hysteresis at the lower one (B-03), and large magnetoresistance with quantum oscillations (B-04).
- For in-plane field, a non-monotonic, re-entrant boundary (C-01, C-11), a hysteretic field-induced anomaly in R(B) (C-04), much stronger for current along a (C-06), with fields for B along c about 1.9 times those for B along a (C-07).

The complete set of field and current directions on two bridges cut from one untwinned crystal is a good basis for the work.

## 3. Main problems

### 3.1 Critical

#### I-1: The spin-flop line and the R(T) boundary are one line, so there is no crossing or triple point (C-09, C-10, C-12)

Fig. 4c (inset) and Fig. 4b agree point by point for B along a: (8.6 K, 1.09 T) against (8.7 K, 1.0 T); (10.0 K, 2.32 T) against (10.0 K, 2.25 T). For B along c the B0 values fall on the arrows of Fig. 2c (2.05 T at 8.2 K against 8.05 K at 2.0 T; 2.4 T at 9.1 K against 9.05 K at 2.5 T). No third phase line is shown. The paper calls the triple point a presumption and its measurements too macroscopic to be more precise, and cites specific heat [22] (not accessible here) for lines merging at 2-3 T; its own data show no such lines. The lower branch also levels off near 0.9 T (B along a) at low temperature with nothing showing it turn toward T1 = 7 K at zero field, so calling it the T1 transition is not supported. Resolution: plot all points for each field direction on one diagram with errors, and map the region with magnetization or specific heat.

### 3.2 Major

#### I-2: Spin-flop identity and easy axis (C-05, C-08)

A hysteretic field-induced transition is shown, but no moment direction is measured. The paper's own easy axis puts the two fields 28 and 62 degrees from it, whereas a first-order spin flop exists only within a small critical angle [C-003, C-004]; a mean-field estimate gives under 1 degree for the low observed field. The projection rule behind 62 degrees therefore lacks a basis. Resolution: angle-resolved magnetization or torque.

#### I-3: Fewer transitions than announced (D-01)

The abstract speaks of diagrams of three transitions; Fig. 4 has two boundaries and Sec. IV says TN2 is not seen. A cited study resolves it in resistivity at 5 T [C-002], and the Fig. 2f inset has unexplained maxima near 10.3 K. Resolution: state two boundaries, or show the third.

#### I-4: The concluding interaction of orders is not shown (E-07)

The conclusion states that the 8-10 K, 1.5-3.0 T region has interaction between a CDW and antiferromagnetic structures of TN2 and T1. No measurement identifies the CDW response, TN2 or T1 there. Resolution: diffraction or Raman through this region in field, or present it as a proposal.

#### I-5: Contribution and method (F-07, F-08)

New in-plane transport data are added, but no extraction criterion or validation is given, and transport detection of these transitions in GdTe3 was reported earlier [C-002]. Resolution: state the procedure and compare with thermodynamic data on the same crystals.

## 4. Minor and cosmetic points

- RRR of 104 and 92 does not match Fig. 1a (about 95 and 160); the c-axis bridge resistance differs by about a factor of 2 between Fig. 1a and Figs. 2d, 3d (A-03).
- "No trace at zero field" is contradicted by the zero-field dR/dT curve near 12.7 K (A-04).
- Values that disagree with the figures: the upper boundary for B along a is about 12.9 K in Fig. 4b, not 12.5 K, and cannot be traced to the unlabelled dR/dT inset (C-02); the B along a and B along c boundaries differ by up to about 1.8 K although called independent of field direction (C-03); the upper boundary for B along b is about 1 K above the published diagram [C-001] (D-02).
- "TN2 probably does not affect scattering" does not follow from non-detection [C-002] (D-04). The CDW and ferroaxial coupling offered in the abstract is hedged and untested (E-05).
- Fig. 4c has the two projected data sets labelled the wrong way round in the text (red circles are the B along c data).
- R(B) for B along b cannot resolve the effect seen in R(T) (B-05); TN1 = 12.5 K is an unexplained extrapolation (B-06).
- The fluctuation and hot-spot arguments are qualitative (E-01, E-02); the Fig. 2e jumps (8.7-10.4 K) are at the lower boundary, which is not shown to be T1 (E-03); linear magnetoresistance is not shown for B along b (E-04); no CDW test behind "does not interact" (E-06).
- Superconductivity "below 0.3 K" conflicts with its source (F-01). The DyTe3 neutron data are attributed to a theory paper (F-02). "0.5 minus the CDW component" is wrong for CeTe3 (F-03).
- The STM study's wave vector is assigned to the wrong phase (F-04). One sentence also gives 0.27 = 0.5 - 0.29.
- "2.5 K" for a slope change in magnetization is presumably 2.5 T (F-06). Comparisons with Ref. [22] could not be checked (D-03, D-05).
- The loop is said to move "to higher temperature" where "field" is meant; reference [19] has a truncated title.

## 6. References

[18] is contradicted on the value quoted; [14] does not support the DyTe3 statement; [10] and [23] support their use only in part; [24] supports three phases but not the quoted agreement in full; [15] supports its use and also shows transport results the paper does not mention. [22] could not be accessed, and only the abstract of [20] was read.

## 7. Methods

Sound: bridge preparation and orientation; a full set of field and current geometries. Gaps: no stated thermometry, sweep rates or criterion for transition points; no uncertainties on the diagrams; zero-field resistance differs between runs; spin-flop analysis not justified for large angles; no data statement.

## 8. What would settle the open questions

1. (Resolves the Critical issue.) One diagram per field direction with every R(T) and R(B) point, criterion and error bar.
2. (Resolves the Critical issue.) Magnetization or specific heat on the same crystal through 0-4 T, 6-11 K.
3. Angle-resolved magnetization or torque in the ac plane.
4. Zero-field and in-field dR/dT over 4-16 K with a legend and noise level; thermometer calibration.
5. CDW-sensitive probe in field.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: diagrams of three transitions from transport | established in part |
| C-11: re-entrance for in-plane field | established |
| C-05: a spin flop is observed | established in part |
| C-10: convergence to a triple point | not established |
| F-07: advance of a transport method | established in part |
| F-08: helps complete the phase diagram | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sliding threshold on one bridge only identifies the c direction. | 1 | Supported | none | High |
| A-02 | Fig. 1a slopes are about 1 and 2 on log-log axes over most of the stated ranges. | 1 | Supported | none | Medium |
| A-03 | Fig. 1a gives ratios of about 95 and 160, not 104 and 92. | 1 | Contradicted | Minor | High |
| A-04 | The zero-field dR/dT curve in the Fig. 2f inset peaks near 12.7 K. | 2 | Contradicted | Minor | High |
| B-01 | Both features are visible in both current directions, with different size and sign. | 2 | Supported | none | High |
| B-02 | Fig. 4a boundaries fall with field within reading error. | 1 | Supported | none | High |
| B-03 | Thermal hysteresis that grows with field is consistent with a first-order step. | 2 | Supported | none | Medium |
| B-04 | Recomputes from Fig. 3a,b. | 1 | Supported | none | High |
| B-05 | The R(B) scale cannot resolve the few-percent effect that Fig. 2a shows. | 1 | Partially Supported | Minor | Medium |
| B-06 | T1 agrees; TN1 is an unexplained extrapolation above published zero-field values. | 2 | Partially Supported | Minor | Medium |
| C-01 | The arrows in Fig. 2c,d trace a dome with a maximum at 3-4 T. | 2 | Supported | none | High |
| C-02 | The falling boundary stands; Fig. 4b gives 12.9 K, and the unlabelled dR/dT inset does not reproduce its values. | 2 | Partially Supported | Minor | Medium |
| C-03 | B||a and B||c boundaries differ by up to about 1.8 K at 2 T. | 2 | Contradicted | Minor | High |
| C-04 | Plainly visible, and weaker for I||c. | 2 | Supported | none | High |
| C-05 | A hysteretic field-induced transition is shown; its identity as a spin flop is not. | 2 | Partially Supported | Major | Medium |
| C-06 | The feature is much stronger for I||a than I||c in both field directions. | 2 | Supported | none | Medium |
| C-07 | The ratio of the plotted B0 values is 1.9 to 2.0. | 1 | Supported | none | High |
| C-08 | Rests on a projection rule that does not describe a spin flop at large angle. | 3 | Unsupported | Major | Medium |
| C-09 | The B0(T) points lie on the R(T) boundary; the two lines do not cross. | 2 | Contradicted | Major | High |
| C-10 | No third phase line or junction appears in the data; the two "lines" are one. | 3 | Unsupported | Critical | Medium |
| C-11 | The in-plane lower boundary is non-monotonic, so it is crossed twice in field near 9.5 K. | 2 | Supported | none | Medium |
| C-12 | The dome is real, but no data connect it to the 7 K transition at zero field. | 2 | Partially Supported | Major | Medium |
| D-01 | Two boundaries are mapped, not three; the paper says TN2 is not detected. | 2 | Partially Supported | Major | High |
| D-02 | Lower boundary agrees; upper sits about 1 K high and the middle one is missing. | 2 | Partially Supported | Minor | High |
| D-03 | The cited article could not be opened. | 1 | Cannot Evaluate | Minor | Low |
| D-04 | Non-detection here does not show it; a cited study sees this transition in resistivity at 5 T. | 2 | Unsupported | Minor | Medium |
| D-05 | Rests wholly on an article that could not be opened. | 2 | Cannot Evaluate | Minor | Low |
| E-01 | Offered without any estimate or independent probe of the fluctuations. | 2 | Unsupported | Minor | Medium |
| E-02 | The anisotropy is observed; the hot-spot cause is a qualitative proposal. | 2 | Partially Supported | Minor | Medium |
| E-03 | Jumps are seen at the lower boundary (8.7-10.4 K); that it is the T1 transition is not shown. | 2 | Partially Supported | Minor | Medium |
| E-04 | In-plane curves are near linear; B||b curves are strongly curved and no linear part is extracted. | 1 | Partially Supported | Minor | Medium |
| E-05 | No measurement probes the CDW or ferroaxial order, and TN2 is reported as undetected. | 3 | Unsupported | Minor | High |
| E-06 | A monotonic boundary does not test coupling to the CDW. | 2 | Unsupported | Minor | Medium |
| E-07 | The region has a steep boundary; no interaction of these orders is shown. | 3 | Unsupported | Major | High |
| F-01 | The cited study reports GdTe3 Tc of about 0.5 K to above 3 K. | 1 | Contradicted | Minor | High |
| F-02 | [14] is a CDW Ginzburg-Landau theory paper with no neutron data. | 1 | Partially Supported | Minor | High |
| F-03 | 0.5 minus 0.28 is 0.22, not 0.31; the source says no such thing. | 1 | Contradicted | Minor | High |
| F-04 | In [23] the (±π/a, 0) vector belongs to the low-temperature phase, not the intermediate one. | 2 | Contradicted | Minor | High |
| F-05 | Among the upper orders, [23] treats only the one setting in near 12 K. | 1 | Supported | none | Medium |
| F-06 | Full text not accessible; "2.5 K" is evidently a unit slip for a field. | 1 | Cannot Evaluate | Cosmetic | Low |
| F-07 | Transport does locate anomalies here; no methodological advance or criterion is set out. | 2 | Partially Supported | Major | Medium |
| F-08 | New in-plane transport boundaries are added; their identification and some values are uncertain. | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Lei, Saltzman, Schoop, Complex magnetic phases enriched by charge density waves in topological semimetals GdSbxTe2-x-d, Phys. Rev. B 103, 134418 (2021) | full_text | confirmed |
| C-002 | Lei et al., High mobility in a van der Waals layered antiferromagnetic metal, Sci. Adv. 6, eaay6407 (2020) | full_text | confirmed |
| C-003 | Blazey et al., Magnetocaloric effects and the angular variation of the magnetic phase diagram of antiferromagnetic GdAlO3, Phys. Rev. B 4, 2287 (1971) | abstract | confirmed |
| C-004 | Bogdanov, Zhuravlev, Rossler, Spin-flop transition in uniaxial antiferromagnets: magnetic phases, reorientation effects, multidomain states, arXiv:cond-mat/0609648 (2006) | full_text | confirmed |
| C-005 | Raghavan et al., Atomic-scale visualization of a cascade of magnetic orders in the layered antiferromagnet GdTe3, npj Quantum Materials 9, 47 (2024) | full_text | confirmed |
| C-006 | Alekseev et al., Charge density waves with nontrivial orbital textures in rare earth tritellurides, Phys. Rev. B 110, 205103 (2024) | full_text | confirmed |
| C-007 | Zocco et al., Pressure dependence of the charge-density-wave and superconducting states in GdTe3, TbTe3, and DyTe3, Phys. Rev. B 91, 205114 (2015) | full_text | confirmed |
| C-008 | Okuma et al., Highly fluctuating double-q magnetic order in the van der Waals metal CeTe3, arXiv:2604.25436 (2026) | full_text | confirmed |
| C-009 | Guo et al., Novel magnetic behavior of antiferromagnetic GdTe3 induced by magnetic field, Physica B 617, 413153 (2021) | metadata | unverified |
| C-010 | Iyeiri et al., Magnetic properties of rare-earth metal tritellurides RTe3 (R=Ce,Pr,Nd,Gd,Dy), Phys. Rev. B 67, 144417 (2003) | abstract | confirmed |
| C-011 | Chillal et al., Strongly coupled charge, orbital, and spin order in TbTe3, Phys. Rev. B 102, 241110 (2020) | abstract | confirmed |

## Appendix C: Limits of this review

Ref. [22] was not accessible, so D-03 and D-05 are Cannot Evaluate and its reported merging lines (C-10) are unverified; Refs. [3], [19] and most background references were checked at record level only or not opened. arXiv versions were read for several journal articles. Values from figures were read from 400-700 dpi renderings of the PDF, not from raw data. The critical-angle estimate is mean-field and order-of-magnitude. No raw data are available. Effort and model are as reported by the session tool.
