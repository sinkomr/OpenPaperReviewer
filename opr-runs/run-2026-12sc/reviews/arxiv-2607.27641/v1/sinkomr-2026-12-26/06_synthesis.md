# Review of "Third-order nonlinear transport in a percolative two-dimensional superconductor"

| | |
|---|---|
| Paper | arXiv:2607.27641, v1 (journal reference on arXiv: Phys. Rev. Lett. 137, 056201; published version not read) |
| Notices on the paper | none found (arXiv listing; Crossref record of 10.1103/jcrm-953w) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a large third-harmonic voltage V3ω in one trilayer MoTe2 device in its broad superconducting transition, states that it is cubic in current below a threshold, and attributes it to fluctuating Cooper pairs described by time-dependent Ginzburg–Landau (TDGL) theory. The signal is real and tied to superconductivity. The cubic law and the mechanism are not established. The most important reason: the paper's own first-harmonic curve (Fig. 1c) predicts the third-harmonic curves of Figs. 1d and 3c within about 15% from 1.5 to 10 µA with no free parameter, so V3ω is the Fourier content of a current-dependent resistance, whatever causes it; and that resistance does not give a cubic law over any clear range. The low-current data of Fig. 2a also disagree with Figs. 1d and 3: by a factor of about 3 at 2 µA and about 6 at 1.5 µA.

**In plain language.** When an alternating current is pushed through this thin superconductor, the voltage also oscillates at three times the current's frequency. That happens because the resistance changes as the current grows, which the ordinary voltage measurement already shows. The paper says the triple-frequency voltage grows as the cube of the current and comes from short-lived electron pairs; the data shown do not demonstrate either.

## 2. What the paper establishes

- A large third-harmonic voltage appears in the resistive transition of the device (B-01), about 180 µV at its peak.
- It collapses as temperature or perpendicular field removes superconductivity (F-01, C-02).
- A broad transition with a midpoint near 1.4 K and finite resistance at 0.25 K (A-03).
- The fit-range current I* falls with temperature (C-06).
- The ε⁻⁴ form of the nonlinear fluctuation conductivity is consistent with 2D Aslamazov–Larkin scaling (F-04). Its comparison with data was not available.

Sound practice: longitudinal and transverse voltages recorded together; field and gate dependences measured in the same device; R(T) under field taken at 50 nA; I* explicitly presented as a fit descriptor, not a critical current. Figs. 2a, 2b and 2c are numerically consistent with each other.

## 3. Main problems

### 3.1 Critical

#### I-1: No cubic law, so the third-order coefficient is not defined (C-01, C-03, C-04, D-07, E-04)

Read from the vector paths of the PDF, the local exponent d ln V3ω/d ln I of Fig. 2a at 0.25 K is 4.5, 3.1, 2.8, 2.4 and 1.7 in successive steps from 1.5 to 4 µA. V3ω/I³ is close to constant only around its maximum (2–3 µA). Fig. 2b covers I = 1.6–3.0 µA and uses linear axes, and Fig. 2c starts near 2 µA. In Figs. 1d and 3c, V3ω/I³ falls steadily: about 12–14, 8.3, 3.6 and 1.4 ×10¹⁸ µV/A³ at 1, 2, 3.5 and 5 µA. At 2 µA, Fig. 2a gives 24 µV where Figs. 1d and 3c give 67–68 µV; above 5 µA they agree. The coefficient α* is 3.0 (Fig. 2d), 3.75 (Fig. 3e) and 2.81 (Fig. 4d) at nominally the same condition. Conditions for Figs. 1c,d are not stated, so a difference in settings cannot be excluded. Derived trends in α* with temperature and field keep their direction but not their meaning as a third-order coefficient.

![Third harmonic predicted from the first-harmonic curve, compared with the paper's three data sets](figures/harmonic_consistency.png)

*What to look at: the dashed prediction follows Fig. 1(d) and the Fig. 3(c) points; Fig. 2(a) departs at low current; on the right, no curve is flat below 2 µA. Data redrawn from the vector paths of Figs. 1(c), 1(d), 2(a) and 3(c) of Liu et al., arXiv:2607.27641v1; the dashed curve is the reviewer's calculation; its bump near 7 µA comes from a step in Fig. 1(c).*

**Would resolve it:** V1ω and V3ω from the same sweeps, on log–log axes over at least a decade, with conditions stated.

#### I-2: The mechanism is not identified (F-02, D-08, F-05, B-05, F-07, F-08)

Assuming an instantaneous odd v(I), the fundamental fixes v(I) and therefore V3ω (methods topic 1). The third harmonic thus adds no information about why the resistance depends on current. Critical-current breakdown of percolative paths, vortex motion, inhomogeneity [C-004] and self-heating would all give a V3ω that disappears with superconductivity. The signal is largest at 0.25 K, far below Tc, outside the range of the Gaussian fluctuation expression. The non-monotonic current dependence follows from the I–V becoming linear at high current. The claims of an e–e interaction origin, a sensitive new probe and a general property of percolative superconductors are not supported by one device and no discriminating test. Third-harmonic detection of fluctuation conductivity was proposed in 2001 [C-002] and is not cited.

**Would resolve it:** a test whose outcome differs between these mechanisms (pulsed I–V, on-chip thermometry, a parameter-free comparison above Tc), and a case where V3ω shows something dV/dI does not.

### 3.2 Major

#### I-3: Theory agreement and the heating exclusion are only in a supplement that was not available (F-03, F-06)

Both sit in SM Fig. S23 and Section IX; the reference gives "[URL]". The text claims agreement for Tc ≲ T, where Fig. 2d has points only at about Tc and at 2 K. The abstract says semi-quantitative; the conclusion says quantitative. With V3ω/V1ω about 0.2 at base temperature a third-order expansion is not controlled there.

**Would resolve it:** the theory–data plot with inputs, and the heating analysis.

#### I-4: The gate dependence of the transition is reported with the wrong direction (E-01)

The Fig. 4a curves move to higher temperature from −8 to +8 V (midpoint of each curve's own 4 K value: 1.254 to 1.461 K), yet the text reports suppression with electron doping from T* (2.05 to 1.98 K, errors about ±0.05 K). The curves are not normalized to 4 K as captioned, and the labelled T* is their crossing point. A fixed level near 0.93 on the plotted curves would give the paper's direction, but only through the unequal normal-state values.

**Would resolve it:** R(T) in ohms per gate voltage with a stated onset criterion.

#### I-5: The Hall comparison rests on no stated values (B-04)

No number or normalization is given for the comparison with quantum Hall and other materials, and the transverse signal is corrected with a single mixing factor that holds only at high current (B-02).

**Would resolve it:** a geometry-normalized table and a current-dependent mixing subtraction.

## 4. Minor and cosmetic points

- The 6% probe-mixing figure holds only at the highest currents: V⊥/V∥ in Fig. 1c runs from 1.08 (0.5 µA) through 0.31 (2 µA) to 0.057 (10 µA). The V⊥3ω maximum is little affected (B-02).
- "Substantially larger" than CoNb3S6 [C-001] holds per I³, not in raw voltage (0.92 mV there, 0.18 mV here); no metric is given and WTe2 is not compared (B-03).
- In Fig. 3c the 5 µA trace does not vanish but changes sign at ±0.88 T and reaches +9.6 µV at ±2 T; the crossing moves from 1.12 to 0.88 T with current. The normal-state signal and sign convention are not discussed (D-05).
- The explanation of the low-current breakdown (both signals weak) is not a reason for a cubic law to fail: at 1 µA the resistance is already 54 Ω (B-07).
- The gate trend in α* keeps its direction below I*, but its size depends on the current (about 14% at 2.25 µA, 6% at 3.25 µA) and no repeat is shown (E-06).
- The residual 2 Ω is not reconcilable with R/R0 = 0.013–0.034 and a high-current slope near 390 Ω (A-04).
- Fig. 3b's line reaches T = 0 near 0.83 T, not 0.9 T (D-01).
- The clean-limit relation ξ0 = 1.35ξGL is used although l < ξ0; a Bc below the Pauli limit is not evidence for percolation (D-02, D-03).
- "Onset temperature" matching T* ≈ 2.1 K has no stated criterion (C-05).
- The zero-field anomaly and weak localization are untested (D-06).
- The compensation-point optimum of ref. [49] is for bilayer Td-MoTe2 (E-03).
- Fig. 4c shows a local maximum only at +6 V; four curves read 2.663 at 3.5 µA, and raw V3ω(I) would be useful; the label says I* ~3.5 µA, the text 3.2–3.3; the x-axis label "2" sits where the ticks give 2.25 µA (E-05).
- The gate-sensitivity and outlook statements are stronger than shown (E-07, F-09).
- Not assessable without the supplement: A-02, A-05, B-06, C-07, D-04, E-02.

## 6. References

Supports in part: [19] (small longitudinal signal in WTe2), [31] ("substantially larger" only per I³; its non-monotonic current dependence not confirmed from the text), [33] (abstract only: e–e attribution confirmed, size comparison not checkable), [46] (Josephson relation only), [47] and [48] (Pauli comparisons are in-plane), [49] (bilayer Td only). [43] and [44] were not read.

## 7. Methods

The harmonic signal agrees with the first harmonic (sound) for Figs. 1 and 3. Gaps: phase and sign conventions unstated; two inconsistent data families; no log–log exponent test; no control in the main text; R(T) normalization not as captioned; supplement, data and code unavailable (05_methods.md).

## 8. What would settle the open questions

Smallest set for the Critical findings: items 1 and 2.

1. Post raw V1ω and V3ω from the same sweeps with conditions, and replot α(I) on log axes (I-1).
2. Pulsed or duty-cycle I–V with thermometry, and a quantitative comparison that separates fluctuations from critical-current and vortex nonlinearity (I-2).
3. Post the supplement with the theory–data plot (I-3).
4. R(T) in ohms at each gate voltage (I-4).
5. A normalized Hall comparison with current-dependent mixing subtraction (I-5); high-field two-component V3ω.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: substantial third-harmonic transport in the percolative transition | established |
| C-01: clear cubic dependence below a threshold | contradicted |
| F-01: magnitude and coefficient correlated with the superconducting state | established |
| F-02: arises from fluctuating Cooper pairs | not established |
| F-03: semi-quantitatively captured by TDGL | not established |
| F-07: sensitive probe of superconducting transitions | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Background on percolative superconductivity | 1 | Supported | none | Medium |
| A-02 | Phase identification | 2 | Cannot Evaluate | Minor | High |
| A-03 | Superconducting transition and Tc | 1 | Supported | none | High |
| A-04 | Residual resistance | 1 | Partially Supported | Minor | Medium |
| A-05 | Second device | 2 | Cannot Evaluate | Minor | High |
| B-01 | Third-harmonic signal is observed | 2 | Supported | none | High |
| B-02 | Probe misalignment estimate | 2 | Partially Supported | Minor | High |
| B-03 | Comparison of longitudinal response | 2 | Partially Supported | Minor | Medium |
| B-04 | Comparison of Hall response | 2 | Unsupported | Major | Medium |
| B-05 | Interaction-driven enhancement | 3 | Unsupported | Major | High |
| B-06 | Hall signals track superconductivity | 2 | Cannot Evaluate | Minor | High |
| B-07 | Low-current limit | 2 | Unsupported | Minor | High |
| C-01 | Cubic dependence below a threshold | 2 | Contradicted | Critical | High |
| C-02 | Temperature dependence of the signal | 2 | Supported | none | High |
| C-03 | Alpha is roughly constant at low current | 2 | Contradicted | Major | High |
| C-04 | Temperature dependence of alpha star | 2 | Partially Supported | Major | High |
| C-05 | Match to onset temperature | 2 | Partially Supported | Minor | High |
| C-06 | I star decreases with temperature | 1 | Supported | none | Medium |
| C-07 | I star close to the dV/dI peak | 2 | Cannot Evaluate | Minor | High |
| D-01 | Field suppression of Tc and critical field | 1 | Partially Supported | Minor | Medium |
| D-02 | Coherence length and mean free path | 2 | Partially Supported | Minor | Medium |
| D-03 | Critical field below the Pauli limit | 2 | Unsupported | Minor | Medium |
| D-04 | Quantum Griffiths singularity | 3 | Cannot Evaluate | Minor | High |
| D-05 | Field dependence and vanishing of the signal | 2 | Partially Supported | Minor | High |
| D-06 | Zero-field anomaly and weak localization | 2 | Unsupported | Minor | Medium |
| D-07 | Field dependence of alpha star | 2 | Partially Supported | Major | High |
| D-08 | Field result implies fluctuation origin | 3 | Unsupported | Major | High |
| E-01 | Gate shifts T star and suppresses superconductivity | 2 | Contradicted | Major | High |
| E-02 | Compensated regime and density | 1 | Cannot Evaluate | Minor | Medium |
| E-03 | Gate modulates coherence near compensation | 2 | Partially Supported | Minor | High |
| E-04 | Cubic dependence at all gate voltages | 2 | Contradicted | Major | High |
| E-05 | Local maxima of alpha | 1 | Unsupported | Minor | Medium |
| E-06 | Weak systematic gate dependence of alpha star | 2 | Partially Supported | Minor | Medium |
| E-07 | Probe of coherence via gate | 2 | Partially Supported | Minor | Medium |
| F-01 | Magnitude correlates with superconducting state | 2 | Supported | none | High |
| F-02 | Response arises from fluctuating Cooper pairs | 3 | Unsupported | Critical | High |
| F-03 | TDGL semi-quantitative agreement | 3 | Cannot Evaluate | Major | High |
| F-04 | Fluctuation conductivity scaling | 2 | Supported | none | Medium |
| F-05 | Non-monotonic current dependence explained | 2 | Unsupported | Major | High |
| F-06 | Joule heating is not dominant | 2 | Cannot Evaluate | Major | High |
| F-07 | Third order transport as a sensitive probe | 2 | Partially Supported | Major | High |
| F-08 | Generality of the mechanism | 3 | Unsupported | Major | High |
| F-09 | Foundation for higher-order transport | 2 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Mi et al., arXiv:2312.05824 | full_text | confirmed |
| C-002 | Mishonov et al., arXiv:cond-mat/0106168 | full_text | confirmed |
| C-003 | Dorsey, Phys. Rev. B 43, 7575 (1991) | abstract | confirmed |
| C-004 | Venditti et al., Phys. Rev. B 100, 064506 (2019) | full_text | confirmed |
| C-005 | Jindal et al., Nature 613, 48 (2023) | full_text | confirmed |
| C-006 | Gurevich and Mints, Rev. Mod. Phys. 59, 941 (1987) | abstract | confirmed |
| C-007 | Rhodes et al., Nano Lett. 21, 2505 (2021) | full_text | confirmed |
| C-008 | Ye et al., Phys. Rev. B 106, 045414 (2022) | full_text | confirmed |
| C-009 | He et al., Nat. Nanotechnol. 19, 1460 (2024) | abstract | confirmed |
| C-010 | Tang et al., Nano Lett. 23, 7516 (2023) | full_text | confirmed |
| C-011 | Hoshino et al., Phys. Rev. B 98, 054510 (2018) | full_text | confirmed |

## Appendix C: Limits of this review

- The supplement was not available (no arXiv ancillary files; publisher pages returned HTTP 403). The published version was not read.
- [33], C-003 and C-006 were read at abstract level only; [43], [44] and most background references were not read. Preprint copies were read for [19], [46]–[49].
- Curve values come from the vector paths of the arXiv PDF; they are the plotted data, not raw data.
- The harmonic prediction assumes an instantaneous odd v(I), and that Fig. 1c and 1d were taken under the same conditions, which the paper does not state.
- The dirty-limit coherence-length relation in D-02 is from memory and carries no verdict.
