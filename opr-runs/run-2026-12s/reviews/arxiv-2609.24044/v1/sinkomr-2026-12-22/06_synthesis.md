# Review of "Carrier duality from the convergence of Dirac fermions and high-order van Hove singularities"

| | |
|---|---|
| Paper | arXiv:2609.24044v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports heat capacity, transport, torque quantum oscillations and ARPES on Co3In2S2 and argues that light Dirac electrons carry the current while heavy electrons at a fourth-order van Hove singularity dominate thermodynamics, with a two-pocket model explaining the resistivity. The enhanced Sommerfeld coefficient (42 mJ mol⁻¹ K⁻²), heavy cyclotron orbits (up to 9.8 m0), a flat band just below E_F and a field-dependent resistivity exponent are shown. The model explanation does not hold: the data above 100 K are not proportional to T^0.53 (the fit needs ρ0 = −87 µΩ cm), the model allows only a non-negative offset, and its stated temperature window is not met. The assignment of the heavy and mobile carriers to particular bands is not demonstrated.

**In plain language.** The material does show signs of heavy electrons and very clean conduction. The paper's explanation of how two special kinds of electrons produce its unusual resistance does not fit its own numbers. Several supporting analyses are in a supplement that is not available.

## 2. What the paper establishes

- A large electronic specific heat (A-01, A-04) and no Kondo upturn (F-03).
- A near-T² resistivity at zero field (B-02) and a fitted exponent falling to about 1.5 in high field for one sample (B-03); a Kadowaki–Woods value of the order quoted (B-07; about 1.1 × 10⁻⁶ from the S1 inset against 1.4 × 10⁻⁶).
- Heavy quantum-oscillation masses; the Lifshitz–Kosevich fits reproduce on recomputation (D-01).
- ARPES features broadly matching DFT (C-06), with a narrow band near M̄ and a quartic form along one branch with quoted coefficient errors (parts of C-02, C-03).

## 3. Main problems

### 3.1 Critical

#### I-1: The two-pocket model does not describe the measured resistivity (E-01)

Fig. 2c gives ρ(300 K)/ρ(100 K) ≈ 3.6. The model is an impurity term plus a T^(3/α) term, so with 3/α = 0.48 the ratio cannot exceed 1.69. Even adding the model's high-temperature linear term it cannot exceed 3. The cited model holds for µ_V ≪ T ≪ µ_d [C-001]; here µ_d is 18–30 meV (210–350 K) and µ_V about 11 meV (130 K). A fourth-order band would give 3/α = 0.75. Phonons could steepen the curve, but the paper excludes them, and the match of 0.48 with 0.53 would then not test the model. To resolve: an absolute calculation with the measured parameters.

### 3.2 Major

#### I-2: The high-temperature resistivity is not a T^0.53 law (B-01, E-02)

A pure T^0.53 law misses the digitized curve by about 13–14 µΩ cm rms, while ρ0 + A·T^0.53 needs ρ0 = −87 µΩ cm. What is shown is concavity. Phonon scattering with saturation is not excluded by the n ≥ 1 argument.

#### I-3: Field-induced non-Fermi-liquid behaviour is not separated from magnetoresistance (B-04, E-03)

The field adds about +140% at 2 K and +70% at 20 K (read from Fig. 2d inset). Sizeable linear magnetoresistance was reported in this compound [C-003]. The Zeeman model is not supplied, and the Zeeman energy at these fields is small beside the VHS offset for g = 2.

#### I-4: The high-mobility half of the duality rests on unshown data (B-06, E-04)

No Hall data, fit, densities or carrier signs are given. Prior work supports a mobility near 10⁴ cm² V⁻¹ s⁻¹ [C-004], but also reports a hole-dominated Hall response [C-003]; this does not exclude mobile electrons, so the abstract's "high-mobility electrons" needs the Hall fit.

#### I-5: Carriers are not assigned to the Dirac and HOVHS bands (C-01, D-03, E-05)

The Dirac crossings (about −18 and −30 meV) and upper cones are drawn as guide lines, without a fit; nothing is shown above E_F for these cuts. No oscillation frequency is assigned to a sheet; the 2.5 m0 orbit is omitted from the quoted mass agreement; the ARPES mass depends on E_VHS^(−1/2).

#### I-6: The fourth-order evidence is partial and the DOS exponent does not follow from it (C-03, C-05)

A quartic fit is shown for one branch, without a range test or a stated E_VHS. That indicates a higher-order VHS [C-002], but a saddle quartic in both directions gives β = 0.5 [C-001] (quartic in one only: 0.25 [C-002]), not 0.68.

#### I-7: Broader conclusions exceed the evidence (E-06, F-01)

Interaction-governed transport and a unique place among kagome metals are not demonstrated.

## 4. Minor and cosmetic points

- Susceptibility, Wilson ratio and Kohler scaling cannot be checked (A-02, A-03, E-07); ref. [28] is on Sr2RuO4, not a heavy-fermion compound.
- ρ0 range slightly narrow (B-05); A/γ² alone does not show two carrier types (B-08).
- The flat band sits about 11 meV below E_F (C-02).
- E_c from the quoted coefficients is 0.040 meV, not 0.4 meV (C-04).
- "Comparable to f-electron" masses is generous (D-02); abstract framing and design claims are broad (F-05, F-06).
- Refs. [8-9] concern trilayer, not bilayer, graphene (F-04).
- The suggested new quantum ground state is not shown; the sentence is hedged and nothing else rests on it (F-02).
- Zero-field exponent: 1.93 in text, about 1.96 in Fig. 2e.

## 6. References

[32] supports the formula but not its use here. [11], [22], [26], [30] support their use. [29] supports the Fe-doping statement and also reports Hall and magnetoresistance results that the paper does not discuss. [28] supports only in part. [9] is on trilayer graphene; [8] was confirmed by record only.

## 7. Methods

Sound: field-symmetrized transport, repeated heat capacity, dilution-refrigerator torque with reproducible mass fits. Gaps: unreported fit offsets, no separation of magnetoresistance, one-branch dispersion fit with unstated DOS construction, no orbit assignment, data only on request and supplement absent.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) and (2).
1. ρ(T) fit parameters with range dependence, against a phonon-plus-saturation form.
2. The model evaluated in absolute units with measured µ_d, µ_V, including its validity window.
3. Hall and MR curves, two-band or mobility-spectrum analysis, Kohler plot.
4. Low-frequency and angle-dependent quantum oscillations with DFT orbit assignment.
5. Two-dimensional ARPES dispersion fit and the DOS code; above-E_F data on the Dirac cuts.
6. The supplementary material.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: sublinear T^0.53 above 100 K | established in part |
| B-04: field-induced non-Fermi liquid | established in part |
| C-01: Dirac fermions near E_F | established in part |
| C-03: fourth-order VHS | established in part |
| D-03: HOVHS dominate thermodynamics | established in part |
| E-01: two-pocket model explains sublinear transport | contradicted |
| E-03: model for field-induced NFL | not established |
| E-04: dual carrier regime | established in part |
| E-05: duality from Dirac plus HOVHS | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Sommerfeld coefficient | 1 | Supported | none | High |
| A-02 | Paramagnetic to 2 K | 1 | Cannot Evaluate | Minor | Medium |
| A-03 | Wilson ratio | 2 | Cannot Evaluate | Minor | Medium |
| A-04 | Heavy-electron thermodynamics | 2 | Supported | none | High |
| B-01 | Sublinear power law above 100 K | 2 | Partially Supported | Major | High |
| B-02 | Fermi-liquid exponent at zero field | 1 | Supported | none | Medium |
| B-03 | Exponent falls with field | 2 | Supported | none | Medium |
| B-04 | Field-induced non-Fermi liquid | 2 | Partially Supported | Major | Medium |
| B-05 | Residual resistivity | 1 | Partially Supported | Minor | Medium |
| B-06 | Two-band mobilities | 2 | Cannot Evaluate | Major | Medium |
| B-07 | Kadowaki–Woods value | 1 | Supported | none | Medium |
| B-08 | Meaning of small A | 2 | Unsupported | Minor | Medium |
| C-01 | Dirac fermions near E_F | 2 | Partially Supported | Major | Medium |
| C-02 | Flat band at E_F | 2 | Partially Supported | Minor | High |
| C-03 | Fourth-order VHS | 3 | Partially Supported | Major | Medium |
| C-04 | Crossover energy bound | 1 | Contradicted | Minor | High |
| C-05 | DOS exponent 0.68 | 2 | Unsupported | Major | Medium |
| C-06 | ARPES–DFT agreement | 1 | Supported | none | Medium |
| D-01 | Cyclotron masses | 2 | Supported | none | High |
| D-02 | Comparable to f-electron masses | 2 | Partially Supported | Minor | Low |
| D-03 | HOVHS dominates thermodynamics | 3 | Partially Supported | Major | Medium |
| E-01 | Model explains sublinear transport | 3 | Contradicted | Critical | High |
| E-02 | Phonons excluded | 2 | Unsupported | Major | Medium |
| E-03 | Model for field-induced NFL | 3 | Cannot Evaluate | Major | Medium |
| E-04 | Dual carrier regime | 3 | Partially Supported | Major | Medium |
| E-05 | Origin of duality | 3 | Partially Supported | Major | Medium |
| E-06 | Interactions govern transport | 3 | Unsupported | Major | High |
| E-07 | Kohler scaling shows three regimes | 2 | Cannot Evaluate | Minor | Medium |
| F-01 | Unique in mobility–γ plot | 3 | Unsupported | Major | Medium |
| F-02 | New quantum ground state | 3 | Unsupported | Minor | High |
| F-03 | No Kondo effect | 1 | Supported | none | High |
| F-04 | Bilayer graphene citation | 1 | Contradicted | Cosmetic | High |
| F-05 | Realization remains elusive | 2 | Partially Supported | Minor | Low |
| F-06 | Framework for materials design | 3 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | N. Peshcherenko et al. (2025) | full_text | confirmed |
| C-002 | N. F. Q. Yuan et al. (2019) | full_text | confirmed |
| C-003 | M. A. McGuire et al. (2021) | full_text | confirmed |
| C-004 | S. Lv et al. (2025) | abstract | confirmed |
| C-005 | L. Ye et al. (2024) | full_text | confirmed |
| C-006 | J. Huang et al. (2024) | full_text | confirmed |
| C-007 | Y. Maeno et al. (1997) | abstract | confirmed |
| C-008 | A. T. Pierce et al. (2025) | abstract | confirmed |
| C-009 | J. M. Park et al. (2021) | metadata | unverified |
| C-010 | N. Doiron-Leyraud et al. (2003) | metadata | unverified |

## Appendix C: Limits of this review

The supplementary material (ref. [27]) was not available. Refs. [28], [30] read as abstracts, [8] and [33] as records only; refs. not listed in Appendix B were not opened. Values from plots were read or digitized from the PDF figures. The orbit-size, Zeeman and Dirac-pocket estimates are rough and assume simple band shapes and g = 2. No raw data were available.
