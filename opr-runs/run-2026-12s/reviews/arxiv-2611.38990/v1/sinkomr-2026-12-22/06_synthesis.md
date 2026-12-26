# Review of "Interplay of field-induced magnetic phases and magneto-transport properties in the kagome antiferromagnet TbTi3Bi4"

| | |
|---|---|
| Paper | arXiv:2611.38990, v1 (published as J. Phys.: Condens. Matter 38, 495801 (2026), doi:10.1088/1361-648X/aec82c) |
| Notices on the paper | none found (arXiv page, Crossref record, publisher page) |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetization, ac susceptibility, specific heat and transport on TbTi3Bi4. The basic observations hold: two metamagnetic steps with fractional plateaus for H along [100], large magnetoresistance steps and a Hall spike at the second step, a frequency-dependent ac peak at 2.7 T reproduced on a second crystal, and positive magnetoresistance with Kohler violation for the other field directions. The central contrast is stated more strongly than shown: the first transition also has hysteresis, history dependence and frequency-dependent loss, so what is established is that no shift of its main ac peak is resolved between 13 and 603 Hz. The quantitative analyses are the weakest part. The millisecond "microscopic time" depends on the fit choice (an Arrhenius law gives about 4e-13 s from the same five points), and the printed Hall coefficient (6.8e-10 ohm m/T) does not match the plotted data or model curve (about 6e-10).

**In plain language.** The material changes its magnetic arrangement in two steps as a magnetic field is raised, and its electrical resistance changes sharply at both. The paper says the two steps behave very differently in time; the data show a difference in one kind of test, but not that the first step is free of slow behaviour. Two of the fitted numbers in the paper should not be relied on without correction.

## 2. What the paper establishes

- Order near 20 K seen by three probes (A-02, D-01), and a hedged low-temperature upturn (A-03).
- Two metamagnetic steps, plateaus, easy axis [100], first-order character (B-01, B-02, B-03, B-05), with phase diagrams from several protocols (B-07, B-08).
- ac features consistent with dc data (C-01, C-02, C-03); no peak shift at 1.5 T (C-04); a clear shift at 2.7 T, repeated on a crystal from a second batch (C-06, C-11).
- Specific-heat peaks tracking the magnetic features (D-02, D-06).
- Large, hysteretic magnetoresistance steps and a Hall spike (E-01, E-03, E-04, G-03), absent for the other field directions (E-09), a useful null comparison.
- Positive non-saturating magnetoresistance and Kohler violation (F-01, F-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The dynamical contrast between the two transitions is stated too strongly (C-05, C-07, C-12, E-12, G-02)

What is shown: the peak near 6-7 K at 2.7 T moves with frequency; the peak near 10 K at 1.5 T does not. What is not shown: that slow or non-equilibrium dynamics are absent at the first step. At 1.5 T there is field hysteresis about 0.6 T wide, a large ZFC-FCW difference below 5 K, a chi'' peak near 3 K whose height changes with frequency and a shoulder near 5 K (Figs 2a, 2d, 4a). The two peaks are also compared at different temperatures: with the activation energy that fits the 2.7 T data (Ea/kB about 149 K), an activated process at 10 K would be far faster than 603 Hz and would show no shift (calculation; assumes the same barrier and attempt time, which is not established). The Hall spike is a dc feature that the paper reproduces from quasi-static resistivity and magnetization, so it does not confirm a dynamical difference. Resolution: relaxation measurements M(t) at both steps at the same temperature, and sweep-rate dependence of the spike.

#### I-2: The Hall analysis is inconsistent as printed and misses part of the data (E-06, E-07; also E-05, E-08)

The data in Fig. 6b have a high-field slope of about 5.8e-10 ohm m/T and the model curve 6.0e-10, not the printed 6.8e-10. With about 6.0e-10 the printed alpha and beta reproduce the curve, including the spike (calculation), so the number itself is a correction (E-05, Minor). Two points remain. Between 1 and 2.8 T the model misses one sweep branch by up to about 0.07 micro-ohm cm, comparable to the spike, and no fit procedure or uncertainty for alpha and beta is given (E-06). The model also contains no domain-wall or texture term, so its agreement cannot indicate one; that possibility rests on related work [C-004, C-005] (E-07). The supplementary value of about 2300 /(ohm cm) follows from the printed 6.8e-10 and is affected (E-08, Minor). Resolution: fit window, coefficients and uncertainties, with M and rho measured on one crystal.

## 4. Minor and cosmetic points

- C-09, C-10: the millisecond "microscopic time" is not determined. The power law tau = tau0 (Tf/Tg - 1)^(-z nu) uses Tg = 3.2 K, about half of Tf, unexplained. Refitting points read from Fig. 4e, Tg from 2.0 to 4.0 K moves tau0 from about 1e3 s to 6e-5 s (rms residuals in ln tau 0.015-0.029), and an Arrhenius law gives about 4e-13 s (rms 0.017); the cited method paper warns of this dependence [C-001]. The slow relaxation itself is shown by the frequency shift and stands.
- E-05: the printed R0 should read about 6e-10 ohm m/T (I-2).
- A-05: the anisotropy persists well above TN, so it is not evidence for a moment-orientation effect.
- A-06, A-07: resistivity exponents do not identify magnon or phonon scattering.
- B-06: saturation 8.1 muB/f.u. against 9-9.2 in earlier work [C-002, C-003].
- C-08: the 2.7 T and 2.8 T dM/dT traces coincide point for point although the parent curves differ.
- C-06 (note): chi' in Fig. 4c is about 30 times smaller than in Fig. 3c at comparable conditions.
- D-03, D-05: background not validated; D-04: entropy above TN is about R ln 5.5, not R ln 3.
- E-02: spin disorder is not the only explanation for the plateau resistance.
- E-08: supplementary anomalous Hall conductivity; earlier work reports about 5e4 to 1.5e5 [C-004].
- E-10: no Hall data above TN are shown. E-11 (cosmetic): no current along [001].
- F-03, F-04: extended Kohler collapse is approximate and eta_T unverified. F-05: imperfect compensation does not give linear MR.
- G-04, G-05: frustration not quantified; "only combined probes" not shown.
- B-04 (note): 14 T data with no instrument for that field named. S6 text refers to "Fig. S5" for Fig. S6.

## 6. References

Guo [C-003] and Ortiz [C-002] support the sequence of transitions; their saturation moment is higher and Ortiz's magnetoresistance larger. Cheng et al. [C-004] support the large Hall response but at values the paper does not reconcile with its own. The GdTi3Bi4 study [C-005] supports a domain-wall spike mechanism only in part (related compound, thin flake). The fit-method paper [C-001] and the extended Kohler paper [C-006] support the methods with conditions the paper does not check. Other references were not opened.

## 7. Methods

Sound: several magnetization protocols and phase diagrams; ac repeat on an independent crystal; both sweep directions in transport; a null comparison along [010] and [001]. Gaps: unmatched ac protocols and unexplained chi' scale; an unvalidated heat-capacity background; no stated Hall antisymmetrization or fit uncertainties; no crystal masses or numerical data.

## 8. What would settle the open questions

1. (Smallest set for I-1) M(t) relaxation at both steps at matched temperature.
2. (I-2) Recomputed R0, alpha, beta from co-measured M(H) and rho(H), with data files.
3. (C-09) ac data over more decades, with Arrhenius, Vogel-Fulcher and power-law fits compared.
4. Replot Fig. 4d (2.8 T) and check the units of Fig. 4b,c.
5. Hall spike against thickness or sweep rate, with field-resolved imaging.
6. LaTi3Bi4 heat-capacity reference and crystal masses.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: two metamagnetic steps with plateaus | established |
| C-05: only the second is frequency dependent | established in part |
| C-07: no slow dynamics at the first | established in part |
| C-12: distinct mechanisms | established in part |
| E-01: MR jumps at the transitions | established |
| E-03: Hall spike at the second | established |
| E-07: domain-wall or texture origin | established in part |
| E-12: transport confirms the distinction | established in part |
| F-01: positive non-saturating MR | established |
| G-02: distinct character detectable by coupling | established in part |
| G-03: strong magnetic-transport coupling | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | single crystals | 1 | Supported | none | High |
| A-02 | TN near 20.4 K | 1 | Supported | none | High |
| A-03 | low-temperature upturn | 1 | Supported | none | Medium |
| A-04 | resistivity anisotropy value | 1 | Supported | none | Medium |
| A-05 | origin of anisotropy | 2 | Unsupported | Minor | High |
| A-06 | magnon scattering | 2 | Unsupported | Minor | Medium |
| A-07 | behaviour above TN | 1 | Partially Supported | Minor | High |
| B-01 | two transitions and plateaus | 1 | Supported | none | High |
| B-02 | first-order character | 1 | Supported | none | High |
| B-03 | 2/3 anomaly | 1 | Supported | none | High |
| B-04 | hard axes | 1 | Supported | none | High |
| B-05 | easy axis | 1 | Supported | none | High |
| B-06 | agreement with earlier work | 1 | Partially Supported | Minor | High |
| B-07 | M(T) phase assignments | 2 | Supported | none | Medium |
| B-08 | ZFC-FCW bifurcation | 1 | Supported | none | High |
| C-01 | chi(T) consistent with M(T) | 1 | Supported | none | Medium |
| C-02 | chi(H) peaks | 1 | Supported | none | High |
| C-03 | dissipative processes | 2 | Supported | none | Medium |
| C-04 | no peak shift at 1.5 T | 2 | Supported | none | Medium |
| C-05 | only the second is frequency dependent | 2 | Partially Supported | Major | High |
| C-06 | substantial shift at 2.7 T | 2 | Supported | none | High |
| C-07 | no slow dynamics at the first transition | 2 | Partially Supported | Major | High |
| C-08 | dM/dT shows the same transitions | 1 | Partially Supported | Minor | High |
| C-09 | tau0 from critical slowing down | 2 | Unsupported | Minor | High |
| C-10 | large tau0 means slow relaxation | 2 | Unsupported | Minor | High |
| C-11 | possible origin of slow relaxation | 2 | Supported | none | Medium |
| C-12 | two transitions fundamentally distinct | 2 | Partially Supported | Major | Medium |
| D-01 | lambda peak | 1 | Supported | none | High |
| D-02 | Dulong-Petit | 1 | Supported | none | High |
| D-03 | Sommerfeld coefficient | 2 | Partially Supported | Minor | Medium |
| D-04 | entropy at TN and above | 2 | Contradicted | Minor | High |
| D-05 | total entropy recovered | 2 | Partially Supported | Minor | Medium |
| D-06 | Cp peaks follow magnetization | 1 | Supported | none | High |
| E-01 | MR jumps at the transitions | 1 | Supported | none | High |
| E-02 | spin-disorder reading | 2 | Partially Supported | Minor | Medium |
| E-03 | Hall peak | 1 | Supported | none | Medium |
| E-04 | electron-like slope | 1 | Supported | none | High |
| E-05 | ordinary Hall coefficient | 2 | Contradicted | Minor | High |
| E-06 | model reproduces the data | 2 | Partially Supported | Major | High |
| E-07 | domain-wall or texture origin | 2 | Partially Supported | Major | Medium |
| E-08 | anomalous Hall conductivity | 2 | Contradicted | Minor | High |
| E-09 | no spikes for other axes | 1 | Supported | none | High |
| E-10 | nonlinear above TN | 1 | Partially Supported | Minor | High |
| E-11 | all three directions | 1 | Partially Supported | Cosmetic | High |
| E-12 | transport confirms the distinction | 2 | Partially Supported | Major | Medium |
| F-01 | positive non-saturating MR | 1 | Supported | none | High |
| F-02 | Kohler violation | 1 | Supported | none | High |
| F-03 | single universal curve | 2 | Partially Supported | Minor | High |
| F-04 | eta_T is carrier density | 2 | Unsupported | Minor | Medium |
| F-05 | m near 1 and compensation | 2 | Unsupported | Minor | High |
| G-01 | dynamics unexplored | 1 | Supported | none | Medium |
| G-02 | distinct character through coupling | 2 | Partially Supported | Major | Medium |
| G-03 | strong coupling demonstrated | 1 | Supported | none | High |
| G-04 | intertwined frustrated magnetism | 2 | Partially Supported | Minor | Medium |
| G-05 | only combined probes | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Roy-Chowdhury et al., AC susceptibility analysis (preprint) | full_text | confirmed |
| C-002 | Ortiz et al. (preprint) | full_text | confirmed |
| C-003 | Guo et al. (preprint) | full_text | confirmed |
| C-004 | Cheng et al., TbTi3Bi4 (preprint) | full_text | confirmed |
| C-005 | Cheng et al., GdTi3Bi4 | full_text | confirmed |
| C-006 | Xu et al., extended Kohler (preprint) | full_text | confirmed |
| C-007 | Nagaosa et al., anomalous Hall effect review (preprint) | full_text | confirmed |
| C-008 | Souza et al., ErCoSn | metadata | unverified |
| C-009 | Zhang et al. (preprint) | full_text | confirmed |

## Appendix C: Limits of this review

- Values from figures were digitized or read from the arXiv PDF; raw data are not available. The Hall slope and Arrhenius fit depend on that reading.
- Preprint versions of C-001 to C-004 and C-006 were read, not the journal versions.
- Most references (including 1-10, 16-47, 49-57, 59-61, 63, 64) were not opened; reference 55 only by record (C-008).
- The search for earlier dynamics studies was not exhaustive.
- No person has checked this review.
