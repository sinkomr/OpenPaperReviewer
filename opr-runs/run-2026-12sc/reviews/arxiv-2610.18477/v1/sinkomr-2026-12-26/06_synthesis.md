# Review of "Experimental Realization of a C-Shunt Flux-Qubit Coupler for Controlled-Z Gates between Transmons"

| | |
|---|---|
| Paper | arXiv:2610.18477v1 |
| Notices on the paper | none found (arXiv listing, 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports two transmons coupled through a three-junction C-shunt flux-qubit coupler, with single-qubit X-gate estimates above 99.7% and a 45 ns CZ gate with an interleaved-benchmarking estimate of 99.23(15)%. The device and these gate numbers stand. The account of why and how the coupler helps does not. The paper's own circuit model gives a negative coupler anharmonicity at the idle and gate biases; the large positive value it quotes belongs to half flux. Its own Fig. 2 shows about 9 MHz of exchange at the quoted idle bias, with the exchange zero at a different bias. The scalability estimate that positive anharmonicity keeps a frequency collision 431.5 MHz or more below the gate band does not survive the flux dependence: the clearance becomes under 0.1 GHz or negative. Several numbers disagree with the figures or inputs: the -5.2 MHz tuning limit, the plotted second-order ZZ term and a Table II capacitance.

**In plain language.** The team built two superconducting qubits joined by a new kind of adjustable link, and they can do fast two-qubit operations with it at good accuracy. The paper says the link has a special property that lets the qubits be switched almost completely off from each other. The paper's own figures and circuit model indicate that this property is absent where the device is actually operated, and that the switching-off is only partial.

## 2. What the paper establishes

- A device with a C-shunt flux coupler between two transmons, with spectroscopy that follows a three-mode model (A-01, A-04).
- The residual ZZ interaction can be tuned through zero with the coupler flux, and Ramsey data locate the zero near the quoted idle bias (B-01, B-03).
- Single-qubit X-gate estimates of 99.71-99.83% under simultaneous drive, not resolvably worse than individual drive (C-01, C-02), and a T1 share of those errors of 13-15% (C-03).
- A 45 ns CZ gate with an interleaved-benchmarking estimate of 99.23(15)% (D-01, D-02). The simultaneous-versus-individual comparison and the fitted decays with data spread are shown clearly.
- A relaxation-only model in which coupler T1 accounts for about one sixth to one fifth of the measured CZ error, with more coherent couplers predicted to help (D-03, D-04).
- Correct half-flux expansion of the coupler potential (A-07), correctly quoted comparison anharmonicities (E-02), the cited theory proposal (F-02), and fast decay of gate-induced ZZ changes in a nearest-neighbour model (E-04).
- The general point that a coupler with positive anharmonicity at the collision frequency would ease that constraint (E-03).

## 3. Main problems

### 3.1 Critical

#### I-1: Exchange is not suppressed at the bias where ZZ is near zero (B-02, F-03)

Fig. 2(i) and the swap data of Fig. 2(h) put the exchange zero near Φ/Φ0 = 0.43. ZZ crosses zero near 0.464 (Fig. 2f inset), the point Sec. III B uses for idling. |g_eff|/2π reads about 9.5 ± 1.5 MHz at 0.460 and 16 MHz at 0.4626, the last data point, against 3.8 MHz at zero flux. At 0.43 ZZ is about +1.3 MHz. The abstract and Sec. IV B say one idle region has both near-zero ZZ and suppressed exchange. The 96 MHz qubit detuning limits the effect of this exchange, and the gate results stand, but the coupler has not suppressed it. A flux offset of 0.03 Φ0 between the swap and Ramsey axes would overturn this; both panels put the coupler-qubit resonance near 0.47, so it is unlikely. Settle it by measuring both at the gate-data idle flux.

![Fig. 2(f) and 2(i) side by side](figures/fig2_f_i.png)

*Compare the ZZ zero (left inset, about 0.464) with the exchange zero (right, about 0.43) and the exchange value near 0.46. From Fig. 2 of Yuan et al., arXiv:2610.18477v1; cropped to panels (f) and (i) and placed side by side.*

### 3.2 Major

#### I-2: The collision clearance uses the half-flux anharmonicity (E-01)

Fig. 4(b) treats α_c = +703 MHz as constant. With the paper's Eq. (D1) and Table II, α_c at the collision is about -0.2 GHz, and the |020⟩-|101⟩ degeneracy falls at a coupler frequency of 5.46-5.51 GHz for the mean qubit frequency: 45-90 MHz below the 5.55 GHz band edge, and 10-60 MHz inside the band at the top of the frequency allocation, instead of at least 431.5 MHz below. The general statement that a coupler with positive anharmonicity at the collision frequency would help (E-03) holds. A full-circuit or measured two-excitation spectrum would settle it.

#### I-3: Coupler anharmonicity is not positive where the device operates (A-02, A-03, B-07)

The abstract says the coupler gives a positively anharmonic spectrum for tailoring the interactions, and Sec. II says the anharmonicity is large and positive near idle. In this review's diagonalisation of Eq. (D1), α_c/2π is about -0.23 GHz at 0.46 (-0.1 to -0.4 over the parameter variants tried), changes sign near a coupler frequency of 5.0 GHz, and is large and positive only near half flux. This matches the cited literature: positive values go with low coupler frequencies, so a published proposal idles the coupler below the qubits [C-005], whereas here it idles above. The stated role of the positive anharmonicity in reconciling the idle conditions (B-07) is therefore not shown. A measurement of the coupler's 1-2 transition against flux would settle it.

#### I-4: The quoted tuning range is not in the figure (B-04)

The text and conclusion give ζ/2π from -5.2 to 10.5 MHz. The most negative value plotted in Fig. 2(f) is about -1 MHz.

#### I-5: The ZZ decomposition does not follow from the stated parameters (B-06)

Fig. 2(f) plots a second-order term of about 13 MHz; Eq. (C18) with Table I gives 1.03 MHz. A three-mode diagonalisation with Table I values gives 0.1-0.7 MHz of ZZ at zero flux, against about 6.5 MHz measured. The qubits may have been at other frequencies during this scan; the paper does not say. Until the parameters are given, the curves do not show that direct and coupler-mediated terms cancel at the idle point.

## 4. Minor and cosmetic points

- A-05: 703 MHz is a half-flux model value with no stated bias or uncertainty; it matches αJ = 0.450, not the 0.443 of Table II.
- B-01 (no change of verdict): the residual ZZ reached at the operating bias is not reported; the data just below the zero sit near -0.8 MHz.
- A-06: Table II's measured C1 = 8.335 fF cannot be the total capacitance of a transmon with 256 MHz anharmonicity (about 76 fF).
- B-05: τ_eff in Eq. (6) is not given; the axis "φ/2π" in Fig. 2(e) shows fringes of period 2, so it reads as φ/π.
- B-08: the design maps in Fig. 1(d,f) cover g12 = 10-20 MHz and leave out the measured 7.5 MHz.
- F-01: large positive anharmonicity of C-shunt qubits is a degeneracy-point property.
- D-01 (no change of verdict): no sequence or shot numbers, no interleaved-benchmarking systematic bound [C-001], no measured leakage [C-002]; the two-qubit decays level off below 1/4.
- No data or code availability statement; no T2 for any mode.
- The PDF's text layer carries labels of undisplayed panels next to Fig. 3; they were not used here, and the source file is worth checking before resubmission.

## 6. References

[41], [22], [26], [50] and [55] support what they are cited for. [39] and [19] support their uses in part: the large positive anharmonicity of [39] is at the degeneracy point, and the ZZ expansion of [19] is valid in the dispersive regime, not near the avoided crossing. [19] has a published correction that was not opened. All were read as arXiv versions. [40] was not opened.

## 7. Methods

Spectroscopy and the model overlay are sound as curves. Gaps: no fit uncertainties, coupler capacitance not given (Topic 1); anharmonicity used at the wrong bias (Topic 2); qubit frequencies, τ_eff and operating-bias values missing for ZZ and exchange (Topic 3); no leakage, bounds or sequence counts in benchmarking (Topic 4); no dephasing data or pulse in the error budget (Topic 5); no data statement (Topic 6).

## 8. What would settle the open questions

1. **Smallest set for the Critical finding:** ζ and g_eff at the exact idle flux of the gate data (I-1).
2. α_c(Φ) from two-tone spectroscopy of the coupler, or a corrected calculation, with Fig. 4(b) redone using it (I-2, I-3).
3. The qubit frequencies and parameters behind Fig. 2(f), and the data containing -5.2 MHz (I-4, I-5).
4. τ_eff, the gate-bias values, the population-return and phase scans.
5. Leakage benchmarking, sequence and shot numbers, coupler T1 and T2 against flux.
6. A corrected Table II capacitance.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: TCT device realised | established |
| A-02: flux-tunable, positively anharmonic coupler | established in part |
| B-01: near-zero ZZ idle region | established |
| B-02: suppressed exchange at that bias | contradicted |
| C-01: X fidelities above 99.7% | established |
| C-02: consistent with individual operation | established |
| D-01: CZ estimate 99.23(15)% | established |
| D-04: coupler T1 an important limitation | established |
| F-03: feasibility of low-interaction idling with fast gates | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | device realised | 2 | Supported | none | High |
| A-02 | positive anharmonic spectrum | 2 | Partially Supported | Major | High |
| A-03 | large positive near idle | 2 | Contradicted | Major | High |
| A-04 | fitted couplings | 1 | Supported | none | Medium |
| A-05 | α_c = 703 MHz | 1 | Partially Supported | Minor | High |
| A-06 | C1 from fit | 1 | Contradicted | Minor | Medium |
| A-07 | positive coefficients at half flux | 1 | Supported | none | High |
| B-01 | near-zero ZZ | 2 | Supported | none | Medium |
| B-02 | suppressed exchange | 2 | Contradicted | Critical | Medium |
| B-03 | ZZ changes sign | 2 | Supported | none | High |
| B-04 | -5.2 to 10.5 MHz | 2 | Contradicted | Major | High |
| B-05 | Ramsey phase extraction | 1 | Partially Supported | Minor | High |
| B-06 | direct and coupler terms cancel | 2 | Unsupported | Major | High |
| B-07 | anharmonicity reconciles conditions | 2 | Unsupported | Major | High |
| B-08 | design map minimum | 1 | Partially Supported | Minor | Medium |
| C-01 | X above 99.7% | 2 | Supported | none | High |
| C-02 | consistent with individual | 2 | Supported | none | High |
| C-03 | T1 share 13% and 15% | 1 | Supported | none | High |
| D-01 | CZ 99.23(15)% | 2 | Supported | none | Medium |
| D-02 | calibration scans | 1 | Supported | none | Medium |
| D-03 | simulated fidelity vs T1c | 1 | Supported | none | Medium |
| D-04 | coupler T1 important | 2 | Supported | none | Medium |
| E-01 | collision below gate band | 2 | Contradicted | Major | High |
| E-02 | comparison anharmonicities | 1 | Supported | none | High |
| E-03 | positive anharmonicity helps | 2 | Supported | none | Medium |
| E-04 | localised ZZ changes | 1 | Supported | none | Medium |
| F-01 | C-shunt large positive anharmonicity | 1 | Partially Supported | Minor | High |
| F-02 | theory proposal | 1 | Supported | none | High |
| F-03 | feasibility | 2 | Partially Supported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Magesan et al. 2012 | full_text | confirmed |
| C-002 | Wood and Gambetta 2018 | full_text | confirmed |
| C-003 | Yan et al. 2016 | full_text | confirmed |
| C-004 | Chu and Yan 2021 | full_text | confirmed |
| C-005 | Heunisch et al. 2023 | full_text | confirmed |
| C-006 | Xu et al. 2020 | full_text | confirmed |
| C-007 | Stehlik et al. 2021 | full_text | confirmed |

## Appendix C: Limits of this review

- All external sources were read as arXiv versions, not the published ones; the correction to [19] and reference [40] were not opened.
- Values from figures were read from rendered panels, with about ±0.002 Φ/Φ0 in insets and ±1.5 MHz for g_eff near 0.46.
- The anharmonicity, collision and ZZ calculations are this review's, on a single-coupler-mode model with parameters fitted or taken from the paper; the coupler capacitance was inferred from the 4.00 GHz minimum.
- No raw data or code were available.
