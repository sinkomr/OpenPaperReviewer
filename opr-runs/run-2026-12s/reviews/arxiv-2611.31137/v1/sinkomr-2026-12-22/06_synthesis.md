# Review of "Anomalous Field-induced Coherence beyond Single-ion Kondo Physics"

| | |
|---|---|
| Paper | arXiv:2611.31137 v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports resistivity, specific heat and susceptibility of Ce2Rh3Ga5 and argues that its field dependence needs a scattering mechanism beyond single-ion Kondo physics. The measurements of the main effect hold up: a C/T plateau of 2.2 J/mol_Ce K2, an anomaly near 0.45 K, no coherence downturn at zero field, a 43% fall of the low-temperature resistance by 18 T, and a field-induced T^2 regime. The argument for an extra mechanism is not established. The most important reason is that the specific-heat coefficient is compared with the Fermi-level spectral density of the Kondo model, whereas in that model it follows the field derivative of the magnetization. With the latter, the review's refit gives field scales for the specific heat and the residual resistance that differ by about 1.1 to 1.4, not about 2.

**In plain language.** The material's electrical resistance drops a lot in a strong magnetic field, and the measurements showing this are convincing. The paper says the standard theory of a single magnetic atom in a metal cannot explain it. The comparison used to reach that conclusion has errors, so the question is still open. A corrected analysis could come out either way.

## 2. What the paper establishes

- Local Ce3+ moments at high temperature (A-03).
- A large low-temperature C/T and an anomaly at 0.45-0.5 K (B-01, B-03), with no coherence downturn in R(T) at zero field (B-07).
- A large negative magnetoresistance, still growing at 18 T (C-01, E-01), and low-temperature curves consistent with T^2 in field (C-02).
- A gamma that falls strongly with field, after a nuclear subtraction whose size the review could reproduce by estimate (C-04, C-05, C-06).
- No superconductivity down to 20 mK, which makes the normal state accessible (F-04).

The dilution-temperature calorimetry and transport over a wide field range are clear strengths of the data.

## 3. Main problems

### 3.1 Critical

#### I-1: gamma is compared with the wrong theoretical quantity, and the two-scale argument rests on it (D-02, D-04, E-05)

The paper sets gamma(H) proportional to the spectral density A_up(H) (p5). In the Kondo limit gamma is proportional to dM/dH at field H (Hewson et al., arXiv:cond-mat/0508465), while A_up and the residual resistivity depend on M itself through the phase shift (Costi, cond-mat/0004302). Fitting one function to gamma without a constant (H* = 2.25 T) and to R0 with a constant (H* = 4.3 T) produces the factor of about two. The review computed both exact functions from the Bethe-ansatz magnetization: the field unit is 2.2 T for gamma, 2.3 T for R0 up to 8 T and 3.0 T up to 18 T. The single-ion form for gamma then holds only approximately, with the 7-8 T data about 1.45 times the prediction. This is the review's calculation and should be checked by a specialist. A joint fit with the correct functions and uncertainties would resolve it.

#### I-2: an additional scattering mechanism is not isolated (F-01, E-09, E-11)

The low-temperature deviation from a Schlottmann curve and the failure of T-H scaling are read as a second mechanism. Single-impurity magnetoresistivity itself changes shape with T/T_K (Costi, Fig. 4a), and the Schlottmann work is titled as a ground-state solution, yet it is matched to the 4 K isotherm. The excess suppression at high field also occurs in the dilute alloy that Costi compares with. Intersite correlations are plausible in this lattice, but no measurement separates them. Finite-temperature single-ion curves as a null model, and La-diluted samples, would decide it.

### 3.2 Major

#### I-3: the resistivity field scale is not shown to be much larger (E-10)

The 6.9 T (Schlottmann), 4.3 T (Costi) and 2.25 T scales rest on different observables or definitions, and the 0.544 mu_B moment inferred from one of them conflicts with M(H) and T_max. The paper also states that Costi's T_K equals Rajan's, whereas Costi defines it as the half width of the resonance: from gamma(0) = 2.2 the review obtains 3.96 K (the paper's formula), 6.2 K (susceptibility definition) and about 12.8 K (half width) (D-05, Minor). The conclusion that the field scale is smaller than a single ion would give survives, by more than stated (D-06, Minor). One definition applied to all three fits would resolve it.

#### I-4: the faster high-field fall of R0 is weaker evidence than presented (E-04)

The mismatch with theory is real but rests on two measured fields above 8 T and shrinks under a global refit (largest residual 0.032 against 0.09). The dilute alloy compared with in Costi also falls faster than theory at large fields.

#### I-5: A is not proportional to gamma squared (C-07)

A/gamma^2 rises from 387 to 684 (muOhm mol2 K2/J2) between 2 and 8 T; the points follow about gamma^1.6. The Fermi-liquid reading survives on the T^2 and flat Cel/T data, but this leg does not.

#### I-6: static disorder is not ruled out (B-08)

The paper's own fits assign 57-61% of the zero-field residual resistance to a field-independent static part. Only the field-sensitive part is shown not to be static. No absolute resistivity is given.

#### I-7: antiferromagnetic nature is only suggested (B-04)

One ac frequency and no microscopic probe leave spin freezing or short-range order open.

#### I-8: resemblance to UBe13 is qualitative (F-03)

Both show a large, field-suppressed low-temperature resistance. UBe13 has T^1.5 behaviour at 4-10 T (Gegenwart et al.), Fermi-liquid recovery above 8 T (Shimizu et al.) and a different magnetoresistance scaling (Andraka and Stewart); no quantitative comparison is made.

## 4. Minor and cosmetic points

- D-03: the dashed curve of Fig. 3a starts at 0.181, while the cited source gives 1/(2 pi) = 0.159 and lies 11-14% below the plotted curve at low field. Refitting the two free scales with the source's curve restores similar agreement (alpha about 15, H* about 2.4 T). State the curve's origin and replot.
- E-02: Fig. 3b does not show R0 from Fig. 2b: its values match the 0.82 K isotherm (at 2 T, 0.902 against 0.877 at 0.02 K), and it has points at 12 and 14 T where no data are shown. The comparisons keep their direction after a replot.
- E-07: the logarithmic R0-gamma relation is offered cautiously as a sign of a second mechanism; a nonlinear relation is expected within one Kondo ion.
- A-05: the entropy inset shows no saturation near R ln2; it keeps rising to about 7.1 J/mol K at 55 K.
- A-04, A-06: the CEF splitting and 5 K scale are rough; the cited CeMIn5 first splitting is about 80 K.
- A-01, A-02: refinement statistics are missing; "newly discovered" sits beside a mention of an earlier report, whose abstract covers a different stoichiometry.
- B-02, B-05, B-06: the quantum-critical reading of T^-0.9, the exclusion of disorder and the 0.5 T critical field are not shown.
- C-03, C-08: T^2 cannot be shown above the 5 K measured; "conclusive above 1 T" is too strong.
- C-09: a positive T_max intercept is expected from the Kondo effect alone.
- D-01: field-dependent Kondo specific heat had been calculated, including in the paper's Ref. [32].
- E-03, E-06, E-08: the Kondo-lattice argument is untested; the ln(gamma) line holds for 1-8 T and misses 0 T by 0.37 mOhm; T_K = 2.5 K depends on the matching point.
- F-02: weak localization is named without an estimate.
- T0 appears as 0.45, 0.5 and 0.4 K; the temperature range "3 K < T < 0.5 K" (p3) is reversed; "Ki = a + b x Ki" (p7) should read a + bT; Refs. [8]/[17] and [11]/[18] are duplicates.
- The field and current directions are not stated for transport or specific heat.

## 6. References

Costi (2000) does not support using A_up for gamma or the stated T_K definition; its resistivity values in Fig. 3b match. Andraka and Stewart supports its use; Aronson et al., Gegenwart et al. and Christianson et al. support theirs in part. Rajan et al. was read only as an abstract; the earlier report of the compound (supplement [1]) likewise. Schlottmann (1983) was not read. A source not cited by the paper, Hewson et al. (2005), carries the point on gamma.

## 7. Methods

Calorimetry to dilution temperatures with a nuclear term of the expected size, and resistance to 18 T on smooth R(T) sweeps, are sound. Gaps: specimen identification, orientation, absolute resistivity, uncertainties, alpha values, data availability, and above all the single-impurity analysis (conventions, model quantity, curve provenance).

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) Joint fit of gamma(H) and lowest-temperature R0(H) with exact single-ion functions (dM/dH and phase shift), one scale, uncertainties.
2. (Also for the Critical findings) NRG single-ion R(H,T) at the relevant T/T_K as the null model for the isotherms.
3. La-diluted (Ce,La)2Rh3Ga5 to separate single-ion from intersite effects.
4. Replot Fig. 3b from 0.02 K data, showing only measured fields; document the Fig. 3a curve.
5. Absolute resistivity with stated geometry and field direction on two or more crystals.
6. Frequency-dependent chi' and a microscopic probe of the 0.45 K state.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: C/T = 2.2 J/mol_Ce K2 | established |
| B-03: transition at 0.45 K | established |
| B-07: no coherence at zero field | established |
| C-01: large negative magnetoresistance | established |
| C-02: field restores T^2 | established |
| D-04: gamma(H) within single-ion Kondo | established in part |
| E-01: R0 falls about 40% | established |
| E-04: faster fall than theory above 8 T | established in part |
| E-05: unequal scales show two mechanisms | not established |
| F-01: additional scattering beyond single-ion | not established |
| F-03: resemblance to UBe13 | established in part |
| F-04: platform without superconductivity | established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | phase purity | 1 | Partially Supported | Minor | Medium |
| A-02 | novelty of the compound | 1 | Partially Supported | Minor | Medium |
| A-03 | local moments | 1 | Supported | none | High |
| A-04 | CEF splitting from the 100 K maximum | 1 | Partially Supported | Minor | Medium |
| A-05 | entropy saturation | 1 | Contradicted | Minor | High |
| A-06 | TK of about 5 K | 2 | Partially Supported | Minor | Medium |
| B-01 | C/T of 2.2 | 2 | Supported | none | High |
| B-02 | power law and quantum criticality | 2 | Unsupported | Minor | Medium |
| B-03 | transition at 0.45 K | 2 | Supported | none | Medium |
| B-04 | antiferromagnetic type | 2 | Partially Supported | Major | Medium |
| B-05 | disorder excluded | 2 | Unsupported | Minor | Medium |
| B-06 | order suppressed by 0.5 T | 2 | Partially Supported | Minor | Medium |
| B-07 | no coherence at zero field | 1 | Supported | none | High |
| B-08 | residual resistivity not static disorder | 2 | Contradicted | Major | High |
| C-01 | negative magnetoresistance | 2 | Supported | none | High |
| C-02 | T^2 resistivity in field | 2 | Supported | none | Medium |
| C-03 | T^2 range above 5 K at 18 T | 2 | Partially Supported | Minor | High |
| C-04 | nuclear origin of the upturn | 1 | Supported | none | High |
| C-05 | T-independent Cel/T | 2 | Supported | none | Medium |
| C-06 | gamma falls with field | 1 | Supported | none | High |
| C-07 | A scales with gamma squared | 2 | Contradicted | Major | High |
| C-08 | conclusive field-induced Fermi liquid | 2 | Partially Supported | Minor | Medium |
| C-09 | ferromagnetic net exchange | 2 | Unsupported | Minor | Medium |
| D-01 | no published gamma(H) | 1 | Contradicted | Minor | High |
| D-02 | gamma proportional to spectral density | 2 | Contradicted | Major | High |
| D-03 | agreement of Fig. 3a | 2 | Contradicted | Minor | High |
| D-04 | gamma(H) within single-ion Kondo | 2 | Partially Supported | Major | Medium |
| D-05 | TK definitions and 3.96 K | 2 | Contradicted | Minor | High |
| D-06 | field scale smaller than expected | 2 | Partially Supported | Minor | Medium |
| E-01 | 40% fall of R0 | 2 | Supported | none | High |
| E-02 | what Fig. 3b plots | 1 | Contradicted | Minor | High |
| E-03 | decrease impossible in a Kondo lattice | 2 | Partially Supported | Minor | Low |
| E-04 | faster fall above 8 T | 3 | Partially Supported | Major | Medium |
| E-05 | two field scales, two mechanisms | 3 | Unsupported | Critical | Medium |
| E-06 | log relation between R0 and gamma | 2 | Partially Supported | Minor | High |
| E-07 | log relation as a second mechanism | 3 | Unsupported | Minor | Medium |
| E-08 | TK = 2.5 K from scaling | 2 | Partially Supported | Minor | Medium |
| E-09 | high-T Kondo, low-T second mechanism | 3 | Unsupported | Major | Medium |
| E-10 | resistivity field scale much larger | 2 | Unsupported | Major | Medium |
| E-11 | two distinct mechanisms from failed scaling | 3 | Unsupported | Major | Medium |
| F-01 | additional scattering beyond single-ion Kondo | 3 | Unsupported | Critical | Medium |
| F-02 | weak localization | 3 | Unsupported | Minor | Medium |
| F-03 | resemblance to UBe13 | 2 | Partially Supported | Major | Medium |
| F-04 | platform without superconductivity | 1 | Supported | none | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Costi, PRL 85, 1504 (2000) | full_text | confirmed |
| C-002 | Hewson, Bauer, Koller, arXiv:cond-mat/0508465 | full_text | confirmed |
| C-003 | Rajan, Lowenstein, Andrei, PRL 49, 497 (1982) | abstract | confirmed |
| C-004 | Christianson et al., PRB 70, 134505 (2004) | full_text | confirmed |
| C-005 | Andraka and Stewart, PRB 49, 12359 (1994) | abstract | confirmed |
| C-006 | Aronson et al., PRL 63, 2311 (1989) | abstract | confirmed |
| C-007 | Gegenwart et al., arXiv:cond-mat/0307420 | full_text | confirmed |
| C-008 | Seidel and Pottgen, Z. Kristallogr. 235, 53 (2020) | abstract | confirmed |
| C-009 | Shimizu et al., arXiv:2512.19100 | abstract | confirmed |
| C-011 | Schlottmann, Z. Phys. B 51, 223 (1983) | none | unverified |
| C-012 | Tripathi et al., PRB 98, 165136 (2018) | abstract | confirmed |

## Appendix C: Limits of this review

- Citation verification is partial: Schlottmann (1983) was not reached; several background references were not looked up or failed on rate limits.
- The Kondo refits use the review's own evaluation of the Bethe-ansatz magnetization, checked for continuity and against Costi's low-temperature plateaus, but not by a specialist. They use values read from figures, without uncertainties.
- No raw data are available. Orientation and specimen identity are unknown.
- Claim confidence is Medium where it depends on that theory or on readings from plots.
