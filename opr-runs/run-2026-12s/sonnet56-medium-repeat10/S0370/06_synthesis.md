# Review of "Disorder-driven competing magnetic interactions and glassy magnetic behavior in quaternary Heusler alloy FeRuMnGe"

| | |
|---|---|
| Paper | arXiv:2609.02506v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.356 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports arc-melted FeRuMnGe with antisite disorder, a ferromagnetic-like onset near 161 K, a frequency-dependent ac feature near 73 K, DFT calculations for ordered and swapped cells, and concludes that disorder produces a cluster glass coexisting with long-range order and drives the FeRuMnZ series from antiferromagnetic to ferromagnetic. Disorder, a ferromagnetic-like response and slow dynamics are supported in outline. The series-wide disorder law has no disorder series behind it. The Vogel-Fulcher values come from plotting against log10(nu0/nu) instead of its inverse, the power-law fit uses a Tg other than the one stated, and the measured moment is far below the calculated one although the text calls them in close agreement.

**In plain language.** The material does seem to have atoms in mixed-up positions and it magnetizes like a weak magnet with some sluggish behaviour. Several of the numbers used to label it a particular kind of magnetic glass do not follow from the plotted data. Several figures also disagree with one another.

## 2. What the paper establishes

- A single cubic phase with lattice parameter about 5.89-5.90 A (A-01, A-02), and DFT preference for one of three ordered arrangements (B-01).
- In the computed cells, an ordered phase with a near-half-metallic DOS and about 3 muB, and metallic DOS with 50% swapping (B-02, B-03, B-04).
- ZFC-FC splitting at 0.1 T that vanishes at 1 T (C-02), an enhanced response below about 161 K (C-04), T_C-like inflection moving with field (C-06), positive Arrott slopes (E-07), curved isotherms above the transition (E-08) and no saturation to 5 T (E-01).
- A weakly frequency-dependent chi'' maximum near 73 K (D-01) with Mydosh parameter 0.0065 (D-03), and failure of an Arrhenius law (D-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The series-wide claim that disorder drives AFM to FM is not tested (F-03)

One composition and one disorder state are studied; no Si calculation is given; Table I lists a positive Weiss temperature (+178 K) for FeRuMnSi. A disorder anneal series with measured occupancies would test it.

### 3.2 Major

#### I-2: Dynamic-scaling and Vogel-Fulcher parameters (D-04, D-05, D-06, D-07)

Fig. 5(d) is labelled 1/log(nu0/nu) but its abscissae (3.93 to 5.78) equal log10(nu0/nu) with nu0 about 5.8e7 Hz at all six frequencies. The line's slope (0.49 K per decade) and intercept (75 K) are what is reported as Ea/kB and T0. T0 then exceeds every Tf, which Eq. (10) does not allow, and T0/Ea about 150 and the Tholence value 0.002 fail with it (the latter is negative from the stated numbers). Refitting Eq. (11) to the same six points gives Ea/kB about 41 K and T0 about 70 K for nu0 = 1e9 Hz (93 K, 68.5 K for 1e12 Hz), so interactions are indicated but not the stated strong-coupling ratio. Separately, Fig. 5(c) corresponds to Tg = 72.40 K, for which z-nu' = 2.17 follows; with the stated 71.7 K the same points give z-nu' about 5.7 and tau0 about 1e-14 s. Needed: refits with stated nu0 and Tg, with sensitivity.

#### I-3: Measured moment does not agree with the calculation (E-04)

The text reports 1.64 muB/f.u. against 2.96 (ordered) and 5.77 (50% disordered) calculated and calls this close agreement. 1.64 is 28% of 5.77.

#### I-4: B2 disorder with Mn-Ge mixing is only partly constrained (A-04)

The absent (111) line shows strong mixing, mainly through Fe-Ru contrast. A reviewer estimate gives I111/I200 about 0.5 if only Fe-Ru mix, which a weak pattern may not exclude. Occupancy refinement or neutron diffraction would settle it.

#### I-5: Exchange-coupling results (B-05, B-07)

In the ordered cell, symmetry-equivalent pairs should share one J, but Fig. 3(b) spreads from -0.7 to +1.35 meV at 4.17 A. Competing signs exist already in the ordered cell, so the computed effect of disorder is mainly stronger Mn-Mn competition.

#### I-6: Long-range order and transition temperature (C-05)

Arrott lines indicate about 180 K, against 161 K in the text (dM/dT gives 162-167 K). No probe of correlation length is used, and the SI says there is no long-range order (C-12) while the main text says there is. Neutron diffraction and critical analysis would settle it.

#### I-7: Glass classification (C-10, D-02, D-09)

chi' has no maximum, no memory or aging test is made, and Cp shows no anomaly at either temperature so its absence at Tf is not diagnostic. Slow dynamics are seen; the cluster-glass assignment rests on the values in I-2. After the refit Ea/(kB T0) is about 0.6, the canonical side of one published criterion [C-003], for nu0 = 1e9 Hz.

#### I-8: Relaxation data against the described protocol (D-10, D-11)

After a 10 Oe step on a zero-field-cooled sample M should rise; Fig. 6 shows it falling, at about 10 emu/g, far above the 5 T value of Fig. 7. The stated 1e6 s duration is not in the figure.

#### I-9: Magnetization units and comparison across the series (E-02, F-01, F-02)

Fig. 7 reads 0.61 emu/g (0.03 muB/f.u.) while 1.64 muB/f.u. is 32 emu/g; chi at 1 T implies 1.79 muB. No disorder fraction is measured for Ge, and the FeRuMnGa study reports mixing on every site [C-001].

#### I-10: One specimen does not give a correlation (F-06)

Disorder is not varied; the data show coexistence.

## 4. Minor and cosmetic points

- A-03 (Minor): Ordered assignment rests on DFT energies; XRD shows mixing and cannot fix it.
- A-05 (Minor): Excludes low disorder; does not pin the fraction at 50%.
- A-06 (Cosmetic): Limitation is real for Mn-Ge; Ru is 4d, so the stated reason does not cover Fe-Ru.
- A-07 (Minor): Table implies about Fe0.88Ru0.98Mn1.18Ge0.96; error basis unclear.
- B-06 (Minor): "Overall" enhancement of exchange is contradicted by Fig. 3(a), (d) apart from one 95 meV point and Mn-Mn; no conclusion uses it.
- B-08 (Minor): No fit of J(r) to an oscillatory form; scatter at fixed distance is large.
- B-09 (Minor): True for the computed cell; depends strongly on swap type, and ordered Fe sign conflicts.
- C-01 (Minor): Curves merge visibly near 60-65 K, not clearly at 75 K.
- C-03 (Minor): ZFC-FC splitting also arises from domain-wall pinning in a ferromagnet; not excluded.
- C-07 (Minor): Narrow step appears identically in ZFC and FC and at both fields; instrumental origin not excluded.
- C-08 (Minor): Reproducible from the plot, but a narrow window close to theta and an unstated offset in the 1 T curve.
- C-09 (Minor): Deviation above T_C is expected in any ferromagnet; does not show competition.
- C-11 (Minor): A 355 K Debye curve cannot reach the plotted 104.5 J/mol-K at 300 K.
- C-12 (Minor): The SI denial of long-range order conflicts with the main text, which already explains the missing anomaly.
- E-03 (Minor): Fig. 7(c) reads about 500 Oe.
- E-05 (Minor): Spin glassiness as the cause of the reduced moment is offered without test.
- E-06 (Minor): The moment (1.64 muB) does not indicate an approach to the 5.77 muB disordered state.
- F-04 (Minor): Coercivity is set by anisotropy and microstructure; loops in Fig. 8 are schematics.
- F-05 (Minor): Ratios recompute, but theta_P/T_C for ferromagnetic-sign theta does not measure frustration or show causation.

## 5. Concerns raised at intake

None (standard review).

## 6. References

[12] (FeRuMnGa, read in full) supports the Ga values used, not the disorder ranking. [9] (FeRuMnSi) was not read; only its record was confirmed. [25] (TB2J) supports the method as described. The records of [55]-[57] match; their content was not read. Other references were not checked.

## 7. Methods

Sound: cross-checking XRD with simulated disorder patterns; three-ordering total energies; multi-frequency ac with an Arrhenius test; dc data at several fields. Gaps: no occupancy refinement or fit statistics; J spread and single disorder configurations; inconsistent magnetization units; wrong Vogel-Fulcher abscissa and undisclosed Tg; unclear relaxation protocol; a Debye fit whose quoted 355 K cannot reproduce the plotted curve (93-96 J/mol-K expected against about 104.5 at 300 K); no data or code statement.

## 8. What would settle the open questions

Smallest set resolving the Critical finding: (1) either withdraw the series-wide causal statement or test it with a disorder series.
Then, for the Major findings: (2) refit both dynamic laws with stated nu0 and Tg and report sensitivity; (3) replot magnetization in muB/f.u. with mass, and compare with calculations for the measured composition; (4) memory, aging and dc-field ac measurements with data across T_C; (5) neutron diffraction; (6) symmetry-checked J tables; (7) state the relaxation protocol; (8) state the Cp fit function.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-04: B2 disorder, Fe-Ru and Mn-Ge | established in part |
| B-03: Disorder makes it metallic | established |
| B-07: Competing couplings from disorder | established in part |
| C-04: Enhanced response below about 161 K | established |
| C-05: Long-range order at T_C | established in part |
| C-10: No Cp anomaly, short-range glass | established in part |
| D-02: Spin-glass hallmark | established in part |
| D-09: Cluster glass | established in part |
| E-02: Maximum 1.64 muB | established in part |
| F-03: AFM to FM with disorder | not established |
| F-06: Disorder to glass link | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Single phase | 1 | Supported | none | Medium |
| A-02 | Site assignment | 1 | Supported | none | Medium |
| A-03 | Fe 4a assignment from XRD | 1 | Partially Supported | Minor | High |
| A-04 | B2 disorder, Fe-Ru and Mn-Ge | 2 | Partially Supported | Major | Medium |
| A-05 | 50% B2 matches | 1 | Partially Supported | Minor | Medium |
| A-06 | Ge scattering factor | 1 | Partially Supported | Cosmetic | High |
| A-07 | EDX stoichiometry | 1 | Partially Supported | Minor | Medium |
| B-01 | YI ground state | 1 | Supported | none | High |
| B-02 | Ordered half-metal, moment | 1 | Supported | none | Medium |
| B-03 | Disorder makes it metallic | 2 | Supported | none | Medium |
| B-04 | Gradual transition with disorder | 1 | Supported | none | Medium |
| B-05 | Ordered exchange pattern | 2 | Unsupported | Major | Medium |
| B-06 | Disorder enhances exchange magnitude | 2 | Contradicted | Minor | Medium |
| B-07 | Competing couplings from disorder | 2 | Partially Supported | Major | Medium |
| B-08 | RKKY-type oscillation | 2 | Unsupported | Minor | Medium |
| B-09 | Disorder raises moment via Fe | 2 | Partially Supported | Minor | Medium |
| C-01 | ZFC-FC splitting below 75 K | 1 | Partially Supported | Minor | Medium |
| C-02 | Bifurcation suppressed at 1 T | 1 | Supported | none | High |
| C-03 | Irreversibility as frustration | 1 | Partially Supported | Minor | Medium |
| C-04 | Enhanced response below 161 K | 1 | Supported | none | Medium |
| C-05 | Long-range order at T_C | 2 | Partially Supported | Major | Medium |
| C-06 | T_C shifts with field | 1 | Supported | none | Medium |
| C-07 | Feature near 75 K | 1 | Partially Supported | Minor | Medium |
| C-08 | Curie-Weiss values | 1 | Partially Supported | Minor | Medium |
| C-09 | Deviation below 225 K | 1 | Partially Supported | Minor | Medium |
| C-10 | No Cp anomaly, short-range glass | 2 | Partially Supported | Major | Medium |
| C-11 | Debye description | 1 | Contradicted | Minor | High |
| C-12 | SI: no long-range order | 2 | Unsupported | Minor | High |
| D-01 | chi'' peak shifts with frequency | 1 | Supported | none | Medium |
| D-02 | Spin-glass hallmark | 2 | Partially Supported | Major | Medium |
| D-03 | Mydosh parameter | 1 | Supported | none | High |
| D-04 | Critical slowing down fit | 2 | Partially Supported | Major | High |
| D-05 | Vogel-Fulcher values | 2 | Contradicted | Major | High |
| D-06 | Strong intercluster coupling | 2 | Partially Supported | Major | Medium |
| D-07 | Tholence criterion | 2 | Contradicted | Major | High |
| D-08 | Arrhenius fails | 1 | Supported | none | High |
| D-09 | Cluster glass | 2 | Partially Supported | Major | Medium |
| D-10 | Stretched exponential parameters | 2 | Partially Supported | Major | Medium |
| D-11 | Relaxation supports glass | 2 | Unsupported | Major | Medium |
| E-01 | No saturation | 1 | Supported | none | High |
| E-02 | Maximum 1.64 muB | 1 | Partially Supported | Major | Medium |
| E-03 | Coercivity 400 Oe | 1 | Partially Supported | Minor | Medium |
| E-04 | Agreement with theory | 2 | Contradicted | Major | High |
| E-05 | Spin glass reduces moment | 2 | Unsupported | Minor | Medium |
| E-06 | Approaches 50% disordered state | 2 | Contradicted | Minor | High |
| E-07 | Second-order transition | 1 | Supported | none | Medium |
| E-08 | Correlations above T_C | 1 | Supported | none | Medium |
| F-01 | Enhanced magnetization vs Ga, Si | 2 | Partially Supported | Major | Medium |
| F-02 | Disorder ranking | 2 | Unsupported | Major | Medium |
| F-03 | AFM to FM with disorder | 3 | Unsupported | Critical | Medium |
| F-04 | Coercivity trend and frustration | 2 | Unsupported | Minor | Medium |
| F-05 | Frustration parameter | 2 | Partially Supported | Minor | Medium |
| F-06 | Disorder to glass link | 3 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Gupta et al., FeRuMnGa (arXiv:2305.03093) | full_text | confirmed |
| C-002 | Panda et al., FeRuMnSi | metadata | unverified |
| C-003 | Roy-Chowdhury et al. (arXiv:2310.13706) | full_text | confirmed |
| C-004 | Vincent and Dupuis (arXiv:1709.10293) | full_text | confirmed |
| C-005 | He et al., TB2J (arXiv:2009.01910) | full_text | confirmed |
| C-006 | Shtrikman and Wohlfarth 1981 | metadata | unverified |
| C-007 | Tholence 1984 | metadata | unverified |
| C-008 | Banerjee 1964 | metadata | unverified |

## Appendix C: Limits of this review

Reference [9] and references [55]-[57] were not read; most background references were not record-checked. Checklist sources on the core cards were not reopened. Values read from plots carry the stated reading uncertainties; the XRD intensity estimate uses approximate form factors. Raw data, DFT inputs and structure files were not available. Some general statements (Slater-Pauling rule, ferromagnetic relaxation and critical curvature) are recalled and not verified, and no Contradicted verdict or Critical severity rests on them.
