# Review of "Magnetoconductance evolution across the topological-trivial phase transition in Inx(Bi0.3Sb0.7)2-xTe3 thin films"

| | |
|---|---|
| Paper | arXiv:2512.15185v1, with its ancillary supplement |
| Notices on the paper | none found on the arXiv page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper follows nine nominal In compositions of PLD (Bi0.3Sb0.7)2Te3 films from weakly resistive, antilocalizing behaviour to strong insulation, and reports that the low-field magnetoconductance changes sign from negative to positive. The crossover in resistance near x ≈ 15 %, the sign change and its trends with temperature, field and x are shown clearly. The headline interpretation is not: the topological transition at x ≈ 7 % rests on two fitted transport parameters and on work on a different material, and no calculation of the proposed Raikh mechanism is compared with any curve. The most important reason is that no measurement or quantitative test separates the proposed explanations from ordinary disorder effects. In addition, several quoted hopping temperatures do not match the plotted resistance.

**In plain language.** The authors add indium to a thin film and watch it turn from a conductor into an insulator, and a magnetic field's effect on it flips sign. Those observations look solid. The claim that the material also changes "topological class" at a particular indium level was not measured. The explanation of the flipped effect is a proposal that has not yet been checked with numbers.

## 2. What the paper establishes

- The resistance rises by orders of magnitude between x = 10 % and 18 %, with x = 15 % in between (B-05, B-07).
- Magnetoconductance is negative up to x = 15 % and positive at low field from x = 18 % (E-01), turning negative at higher field at low temperature; the crossover field grows with temperature and x (E-04).
- HLN plus a quadratic term describes the negative curves (C-01); the fitted α peaks near x = 7 % (C-02), and the lφ exponent falls with x (C-05).
- XRD and Raman show disorder rising with x (A-05).
- The lifetime collapse reported for (Bi1−xInx)2Se3 is cited correctly (D-04).
- The magnetoconductance data set, across four insulating compositions, 2–30 K and 0–7 T, is extensive.

## 3. Main problems

### 3.1 Critical

#### I-1: The topological transition and its link to hopping are not established (D-01, D-02, D-05)

The evidence for a band inversion near x ≈ 7 % is a maximum of α and a minimum of a fitted activation energy in one film per composition (Fig. 4a). Neither quantity tells inverted from normal bands: spin–orbit coupled films antilocalize either way [C-007], and α is 0.86 at x = 10 %, beyond the proposed transition, higher than at x = 0. The 7 % figure matches measurements on (Bi1−xInx)2Se3 [C-001, C-002], a different host, whereas calculations for that selenide give about 17 % [C-006]. The abstract's "clear experimental link" between the transition and hopping is not shown by any observable; the paper itself separates the two concentrations. **Resolution:** ARPES or optical gap data on these films across x, and a series that varies disorder without varying topology.

#### I-2: The proposed mechanism is not tested against the data (E-09, E-08, E-12)

The abstract says the features are "naturally captured" by the Raikh mechanism with wave-function shrinkage. No expression is fitted or evaluated; Fig. 6 is a schematic; the qualitative agreement offered (sign pattern, trends with T and x, fall of T0 in field) does not test the expression, and the supplement asserts a density-of-states factor H > 1. Its argument (Supp. Eqs. 11–13) widens the energy window needed for a hop, which lowers conductance rather than raising it. The low-field interference explanation is plausible but its linear law and field scale are not tested: in Fig. 5 many curves bend away from the drawn lines almost at once. The cited support for the density-of-states effect is an experiment on 2D δ-doped GaAs [C-004, abstract only]. **Resolution:** fits of Δσ(B,T) with both terms, with hop length, localization length and field scale checked.

### 3.2 Major

#### I-3: The variable-range-hopping analysis is inconsistent (B-08, B-10)

For x = 15 %, T0 = 2.03 K, so the mean hop (3/8)(T0/T)^(1/4) is 0.38 localization lengths at 2 K and 0.17 at the quoted upper limit of 50 K; hopping theory needs it above 1 [C-008]. The slopes of Fig. 1c give T0 ≈ 3.4×10³ K for x = 18 % (quoted 480) and 8.5×10³ K for x = 25 % (quoted 4430). The paper's own fit lines (Supp. Fig. 5) have the Fig. 1c slopes. Supp. Fig. 9 reproduces the quoted values but its x = 18 % curve lies about a factor of 5 below Fig. 1c at 2.5 K. The exponent 1/4 is not compared with 1/2 or 1/3. **Resolution:** one resistance data set per film, stated fit windows, and a reduced-activation-energy analysis. Insulating behaviour at x ≥ 18 % is not in doubt.

#### I-4: Orbital origin is overstated (E-06, E-07)

One film (x = 18 %) at an unstated temperature shows an out-of-plane response about two to three times the in-plane one (Fig. 4c). That indicates an orbital part. The large in-plane signal of the same shape is not explained, so spin-related contributions are not ruled out. **Resolution:** angle dependence against temperature for several films.

#### I-5: Surface-state and defect readings of the transport parameters (B-02, B-03, C-03)

Metallic R(T) is read as surface-state transport, though x = 10 %, trivial by the paper's placement, behaves alike. The activation energies come from a model shown for three of five films, with visible misfit and no uncertainties. The step from α = 0.41 to 0.97 is read as one to two topological surfaces through defect engineering; the cited preprint contains no α, and reports activation energies that rise with In in its films [C-005]. **Resolution:** gate, thickness or Hall data; all fits with parameters.

## 4. Minor and cosmetic points

- A-01: compositions are nominal; x % is not defined.
- A-02: extra XRD reflections; x = 25 % is nearly featureless.
- A-03: c ≈ 27 Å should be about 30.4 Å by the paper's own peaks (Cu Kα assumed).
- A-04: the Raman peak at 85 cm−1 is not A1g(1), which is near 66 cm−1 at this composition [C-009].
- B-01: metallic only over an intermediate temperature range.
- B-04: ln T contributions not separated; Supp. Eqs. (2)–(3) have reversed signs.
- B-06: g = 2.6–4.7 is not ≫ 1.
- B-09: the quoted upper limits of the hopping range (50–150 K) imply mean hops shorter than (x = 15–20 %) or about equal to the localization length [C-008]; no conclusion uses them.
- B-11: the ln T to Mott crossover at x = 15 % cannot be resolved.
- C-04: lφ ∝ T^(-1/2) conflicts with γ = 0.16 at x = 15 %; lφ = (Dτφ)^(1/2).
- D-03: the source's 3–7 % window includes surface hybridization.
- E-02: σ0 = e²/πħ should be e²/2π²ħ (g = 1/π) [C-003].
- E-03: a 2D threshold applied to films analysed as 3D.
- E-05: data stop at 30 K, below the quoted VRH limits.
- E-10: exclusion of weak localization rests on g ≪ 1, not on a test.
- E-11: T0 rises again at 7 T for x = 18 %; Supp. Fig. 9 curves appear offset without saying so.

## 6. References

Supports: [55]. Supports in part: [24] and [26] (selenide host), [54] (formula differs), [37] (2D GaAs), supplementary [17] (no α). Could not access: [36] (record only), [58] (not reached).

## 7. Methods

Sound: a wide composition series with XRD, Raman and SEM, and extensive field and temperature coverage. Gaps: nominal composition and no replicates; lattice parameter and one Raman assignment; hopping exponent assumed and values inconsistent; fit windows, β and uncertainties absent; no quantitative mechanism test; no data statement.

## 8. What would settle the open questions

The first two are the smallest set that addresses the Critical findings.

1. Gap or surface-state spectroscopy across x = 0–15 % on the same films.
2. Quantitative fits of Δσ(B,T) to the interference, shrinkage and Raikh terms.
3. Reduced-activation-energy analysis from a single R(T) data set per film.
4. In-plane and out-of-plane magnetoconductance against temperature for several insulating films.
5. Measured composition, repeated films, gate or thickness dependence of α.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| D-01: Transition near x ≈ 7 % | not established |
| D-02: α and Ea signal the transition | not established |
| B-05: Crossover near x = 15 % | established |
| C-01: HLN describes diffusive MC | established |
| B-08: 3D Mott VRH for x ≥ 15 % | established in part |
| E-01: MC sign reversal | established |
| E-06: Orbital origin | established in part |
| E-08: Path interference gives low-field positive MC | established in part |
| E-09: Raikh mechanism captures the data | not established |
| D-05: Link between transition and hopping | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Stoichiometry preserved by PLD | 1 | Unsupported | Minor | Medium |
| A-02 | Highly oriented c-axis growth | 1 | Partially Supported | Minor | High |
| A-03 | c-axis parameter about 27 Å | 1 | Contradicted | Minor | High |
| A-04 | Raman mode assignment | 1 | Contradicted | Minor | Medium |
| A-05 | Disorder rises with In | 1 | Supported | none | Medium |
| B-01 | Metallic R(T) below x = 15 % | 1 | Partially Supported | Minor | High |
| B-02 | Metallicity shows surface states | 2 | Unsupported | Major | High |
| B-03 | Activation energy minimum at 7 % | 2 | Partially Supported | Major | Medium |
| B-04 | ln T from WAL and e-e | 1 | Partially Supported | Minor | Medium |
| B-05 | Crossover near x = 15 % | 1 | Supported | none | Medium |
| B-06 | g much larger than 1 below 15 % | 1 | Partially Supported | Minor | High |
| B-07 | Strong localization above 15 % | 1 | Supported | none | High |
| B-08 | 3D Mott VRH for x ≥ 15 % | 1 | Partially Supported | Major | High |
| B-09 | VRH range up to 50–150 K | 1 | Contradicted | Minor | High |
| B-10 | Quoted T0 values | 1 | Contradicted | Major | High |
| B-11 | x = 15 % crosses from ln T to Mott | 1 | Unsupported | Minor | High |
| C-01 | HLN describes diffusive MC | 1 | Supported | none | Medium |
| C-02 | α peaks near 7 % | 2 | Supported | none | Medium |
| C-03 | α from 1/2 to 1 means two surfaces | 2 | Unsupported | Major | High |
| C-04 | lφ ∝ T^(-1/2) at crossover | 1 | Contradicted | Minor | Medium |
| C-05 | Exponent γ falls with disorder | 1 | Supported | none | Medium |
| D-01 | Transition near x ≈ 7 % | 2 | Unsupported | Critical | High |
| D-02 | α and Ea signal the transition | 2 | Unsupported | Critical | High |
| D-03 | Brahlek: band inversion at 3–7 % | 1 | Partially Supported | Minor | High |
| D-04 | Wu: lifetime collapse | 1 | Supported | none | High |
| D-05 | Link between transition and hopping | 3 | Unsupported | Critical | High |
| E-01 | MC sign reversal | 1 | Supported | none | High |
| E-02 | Threshold σ0 = e²/πħ | 1 | Contradicted | Minor | High |
| E-03 | Threshold explains the sign change | 1 | Partially Supported | Minor | Medium |
| E-04 | Crossover field grows with T and x | 1 | Supported | none | High |
| E-05 | Positive MC across the VRH range | 1 | Partially Supported | Minor | High |
| E-06 | Orbital origin | 2 | Partially Supported | Major | Medium |
| E-07 | Spin mechanisms ruled out | 2 | Unsupported | Major | High |
| E-08 | Path interference gives low-field positive MC | 2 | Partially Supported | Major | Medium |
| E-09 | Raikh mechanism captures the data | 2 | Unsupported | Critical | High |
| E-10 | Not explained by WAL or WL | 1 | Partially Supported | Minor | Medium |
| E-11 | T0 falls with field | 1 | Partially Supported | Minor | High |
| E-12 | T0 drop reflects DOS enhancement | 2 | Unsupported | Major | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Brahlek et al. 2012 | full_text | confirmed |
| C-002 | Wu et al. 2013 | full_text | confirmed |
| C-003 | Hsu and Valles 1995 | abstract | confirmed |
| C-004 | Raikh et al. 1992 | abstract | confirmed |
| C-005 | Sharma et al., arXiv:2410.06291 | full_text | confirmed |
| C-006 | Liu and Vanderbilt 2013 | full_text | confirmed |
| C-007 | Lu and Shen, arXiv:1409.1299 | full_text | confirmed |
| C-008 | Jenderka et al., arXiv:1407.3596 | full_text | confirmed |
| C-009 | Sun et al., arXiv:2611.26010 | full_text | confirmed |
| C-010 | Raikh 1990 | metadata | unverified |
| C-011 | Nguen et al. 1985 | none | unverified |

## Appendix C: Limits of this review

- Raikh 1990 and Nguen et al. 1985 were not read; no verdict rests on them. The paper's statements attributed to these two sources were therefore not checked against them. Hsu–Valles and Raikh et al. 1992 were read as abstracts only.
- Several sources were read as preprints; for sources read in full, the passages bearing on the claims were read.
- Most background references have no printed identifier and were not checked.
- The published version linked from the arXiv page (10.1103/j9kd-3n7s) was not opened and may differ.
- Values read from plots carry reading uncertainty; T0 from Fig. 1c assumes that figure's axes are correct.
- No raw data are available.
