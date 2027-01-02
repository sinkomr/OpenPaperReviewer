# Review of "Topological Lifshitz transition-induced bipolarity of anomalous Nernst effect in kagome magnet YCo3"

| | |
|---|---|
| Paper | arXiv:2605.29297v1 (journal version: doi:10.1002/qute.202501010, not reviewed) |
| Notices on the paper | none found on the arXiv listing or Crossref; publisher page not read |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports anomalous Hall and Nernst effects in La-containing YCo3 crystals and says that the Nernst sign reversal near 100 K is caused by a temperature-induced topological Lifshitz transition, with an intrinsic mechanism dominating both effects. The Nernst sign reversal is real in the raw field sweeps. The rest of the chain is not established. The main reason: the "abrupt change" and "piecewise-linear" behaviour of the intrinsic Hall conductivity come from a two-line fit, while the Hall conductivity actually measured, recomputed here from the paper's own figures, is smooth through 100 K and is smaller than, and in the paper's fit opposite in sign to, the extracted intrinsic part. No calculation or measurement shows a change in Fermi-surface topology.

**In plain language.** This material produces a sideways voltage from heat, and that voltage changes direction as it warms past about 100 degrees above absolute zero. That observation holds up. The explanation offered, a sudden change in the shape of the electronic states, is not shown: the quantity measured directly changes smoothly there.

## 2. What the paper establishes

- Step-like anomalous Hall and Nernst responses below the ordering temperature (B-07).
- The anomalous Nernst thermopower and conductivity change sign smoothly near 100 K (D-02, D-05), reaching about 0.98 µV/K near 40 K (D-01). The field sweeps are clear and Eq. 3 closes numerically between Fig. 5a and 5b.
- c is the easy axis, with 1.32 µB/f.u. at 10 K (B-03, B-04).
- R0 rises and then levels off (B-08). Most plotted Nernst values exceed the conventional-ferromagnet band (D-07) and are smaller than in Co3Sn2S2 (D-06).
- The calculation places Co states and several crossings near EF (E-01, E-03), and the cited database entry is consistent with likely Weyl states (E-02); a side-jump estimate is small (C-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The 100 K anomaly and the M-linearity come from the decomposition (C-01, C-02, C-03, C-04, C-05, C-06)

Values below are recomputed from Fig. 4b–e (reading uncertainty a few per cent).

| T (K) | 10 | 60 | 80 | 100 | 120 | 140 | 160 | 220 |
|---|---|---|---|---|---|---|---|---|
| measured σxy (Ω⁻¹cm⁻¹, magnitude) | 245 | 196 | 169 | 144 | 119 | 96 | 76 | 24 |
| fitted intrinsic (Fig. 4e) | 580 | 555 | 543 | 527 | 705 | 661 | 601 | 299 |

The measured value falls smoothly. The jump appears only in the fitted intrinsic term, and the implied skew term jumps the other way by a matching amount. The linearity of σint in M is the same fit replotted: σint/M is constant within 1 % on each branch because σint is slope × M. The two-line shape is not required by the points; one smooth quadratic fits them comparably. The form Eq. 2 also puts skew scattering on ρxx(T), where later work ties it to the residual resistivity (C-001), and the method's source says a single-sample temperature sweep cannot separate the terms uniquely (C-002). Linear σ(M) is therefore no evidence for Karplus–Luttinger behaviour.

To resolve: plot measured σxy(T) finely around 100 K; vary disorder to separate the terms.

#### I-2: The paper's own numbers do not give intrinsic dominance of the AHE (C-07)

At 10 K the measured σxy is about 242 Ω⁻¹cm⁻¹ and the fitted intrinsic part 580 of the opposite sign, so the skew part must be about 820. By the paper's decomposition skew scattering is the larger term at every temperature and sets the sign. A skew term that large at σxx ≈ 10⁴ is itself implausible (C-003, C-005), so the likelier reading is that the decomposition is unreliable and the mechanism is undetermined.

#### I-3: No evidence of a Lifshitz transition or of tuned Weyl topology (F-03, F-04, F-02, F-01)

The support offered is the fit jump (I-1), a smooth thermopower minimum at 120 K with no kink, and bands near EF at a single magnetic state. ρxx, M, Sxx and σxy are all smooth through 100 K, and the moment changes 4 % from 100 to 120 K. No node is computed against moment or temperature. A sign change of the Nernst signal can arise without any change of topology, from smooth band-structure and thermal-broadening effects or competing terms; none is excluded. To resolve: Fermi-surface measurements above and below 100 K, or fixed-moment calculations of nodes and αxy.

#### I-4: Intrinsic origin of the ANE is not shown (D-08)

Lying above a magnetization-scaling band does not identify the mechanism. No intrinsic α is calculated and no disorder dependence is measured.

### 3.2 Major

#### I-5: The chirality and calculation arguments (E-04, E-06)

B− is given a chirality with one sentence of method and no data (no node coordinates, Berry flux or Wilson loop). The calculations said to support intrinsic transport contain no Hall or Nernst conductivity.

#### I-6: One sign per temperature is not a thermopile pair (F-05)

Fig. 1b needs two legs of opposite sign in the same temperature gradient. The crystal is negative below about 100 K and positive above. The cited bipolar work uses two compositions (C-009, abstract). The narrower statement that stands: the sign reversal suggests composition tuning could give both signs at one temperature.

## 4. Minor and cosmetic points

- TC: the data show a 207–225 K transition (B-01). Fig. 3b indicates 207 K belongs to B∥c and 223 K to B∥ab, opposite to the text, and Fig. 3c's labels conflict (B-02).
- σxx tops out at 1.1×10⁴, not 1.1×10⁵ Ω⁻¹cm⁻¹, at the edge of the intrinsic regime (B-06).
- Fig. 5d's anomalous Nernst thermopower is about 0.7 of Fig. 5a's values (0.69 against 0.97 µV/K at 40 K) (D-03).
- a = V^(1/3) = 8.46 Å does not follow from the lattice constants (8.14 Å per cell) (C-09).
- The inline ANC formula has α on both sides (D-04).
- R-3m and R3m both appear; no refinement or EDX data are shown (A-01, A-02).
- The 2.7 % volume expansion is not shown to follow from 5–7 % La, nor the lower TC from either (A-03, A-04).
- The parent-compound TC values could not be checked (B-05).
- B+ is called the time-reversal partner of B−, but the state is ferromagnetic and B+ sits about 60 meV higher; symmetry partners must be at equal energy. No conclusion uses the pairing (E-05).
- Fig. 4d's ordinate is labelled T⁻¹, but dividing by µ0M in tesla would give about 0.08 at 10 K, not 1.04 (a factor near 4π). σint and σxy are unaffected because M cancels.
- Fig. 4d's legend gives 120–200 K for six points, which include 220 K.

## 6. References

Wang et al. (C-004) supports moment-driven Weyl evolution in Co3Sn2S2, by calculation the present paper does not repeat. Zeng et al. (C-002) supports the plot used but only with an assumption and an independent calculation. Onoda et al. (C-005) supports the side-jump estimate. Robredo et al. (C-007) supports the database statement: enforced-semimetal at four of five U values. Noguchi et al. (C-009) was read as abstract only. The literature lattice constants [40] and parent TC [47] were not read. Tian et al. (C-001), not cited, is directly relevant.

## 7. Methods

Raw Hall, Nernst and magnetization sweeps are shown and are mutually consistent enough to recompute σxy and α. Gaps: an underdetermined Hall decomposition; no thermometry or geometry; no uncertainties, replication or data statement; no composition table or refinement; DFT without moments, U or transport quantities.

## 8. What would settle the open questions

Smallest set for the Critical findings: (1) measured σxy(T) with fine steps from 60 to 160 K on more than one crystal; (2) a disorder or residual-resistivity series; (3) fixed-moment calculations of nodes, σxy and αxy.

Further: quantum oscillations or temperature-dependent ARPES; corrected Fig. 5d and Fig. 3c; EDX and CIF; thermometry description; data deposit.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| F-03: bipolar ANE driven by a topological Lifshitz transition | not established (the sign reversal itself, D-02, is established) |
| B-07: sizable AHE and ANE below TC | established |
| C-07: AHE dominated by the intrinsic mechanism | contradicted |
| D-08: ANE dominated by the intrinsic mechanism | not established |
| C-04: abrupt change near 100 K | not established |
| C-05: piecewise-linear σint(M) | not established |
| C-06: consistent with Karplus–Luttinger | not established |
| D-02: SAyx reverses sign near 100 K | established |
| F-04: temperature and magnetism govern Weyl topology | not established |
| F-05: basis for ANE thermopiles | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Space group from refinement | 1 | Cannot Evaluate | Minor | High |
| A-02 | La level of 5–7 % | 1 | Cannot Evaluate | Minor | High |
| A-03 | Lattice expansion attributed to La | 1 | Unsupported | Minor | Medium |
| A-04 | Reduced TC attributed to La-driven expansion | 2 | Unsupported | Minor | High |
| B-01 | TC ≈ 225 K | 1 | Partially Supported | Minor | High |
| B-02 | Which direction orders at 225 K and which at 207 K | 1 | Contradicted | Minor | Medium |
| B-03 | c is the easy axis | 1 | Supported | none | High |
| B-04 | Saturation moment 1.32 µB/f.u. | 1 | Supported | none | High |
| B-05 | Parent-compound TC of 328 K and 294 K | 1 | Cannot Evaluate | Minor | Medium |
| B-06 | Range of σxx | 1 | Contradicted | Minor | High |
| B-07 | AHE and ANE below TC | 1 | Supported | none | High |
| B-08 | Temperature dependence of R0 | 1 | Supported | none | Medium |
| C-01 | Separating intrinsic and skew terms by a straight-line fit | 2 | Unsupported | Major | High |
| C-02 | Two distinct linear branches | 2 | Partially Supported | Major | High |
| C-03 | Intrinsic AHC of 580 Ω⁻¹cm⁻¹ | 2 | Unsupported | Major | High |
| C-04 | Abrupt change near 100 K | 3 | Unsupported | Critical | High |
| C-05 | Piecewise-linear σint(M) | 2 | Unsupported | Critical | High |
| C-06 | Consistency with Karplus–Luttinger | 2 | Unsupported | Critical | Medium |
| C-07 | AHE dominated by the intrinsic mechanism | 2 | Contradicted | Critical | Medium |
| C-08 | Side jump is small | 1 | Supported | none | Medium |
| C-09 | a = V^(1/3) = 8.46 Å | 1 | Contradicted | Minor | High |
| D-01 | Maximum of 0.98 µV/K near 40 K | 1 | Supported | none | High |
| D-02 | Sign reversal of SAyx near 100 K | 2 | Supported | none | High |
| D-03 | SAyx(T) plotted in Fig. 5d | 1 | Contradicted | Minor | High |
| D-04 | Definition of the ANC | 1 | Contradicted | Cosmetic | High |
| D-05 | Sign reversal of αAyx | 2 | Supported | none | High |
| D-06 | Size compared with other materials | 1 | Supported | none | Medium |
| D-07 | Above the conventional-ferromagnet band | 1 | Supported | none | Medium |
| D-08 | ANE dominated by the intrinsic mechanism | 2 | Unsupported | Critical | Medium |
| E-01 | Co states dominate near EF | 1 | Supported | none | High |
| E-02 | Database indicates likely Weyl states | 2 | Supported | none | Medium |
| E-03 | Crossings within a few meV of EF | 1 | Supported | none | Medium |
| E-04 | B− has chirality −1 | 2 | Unsupported | Major | High |
| E-05 | B+ as time-reversal counterpart of B− | 2 | Contradicted | Minor | High |
| E-06 | Calculations support intrinsic AHE and ANE | 2 | Unsupported | Major | High |
| F-01 | Seebeck extremum as evidence for a Lifshitz transition | 3 | Unsupported | Major | Medium |
| F-02 | Moment evolution shifts EF relative to Weyl nodes | 3 | Unsupported | Major | High |
| F-03 | Bipolar ANE driven by a topological Lifshitz transition | 3 | Unsupported | Critical | High |
| F-04 | Temperature and magnetism govern Weyl topology and the ANE | 3 | Unsupported | Critical | High |
| F-05 | Bipolarity as a basis for ANE thermopiles | 2 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tian, Ye, Jin 2009 | full_text | confirmed |
| C-002 | Zeng et al. 2006 | full_text | confirmed |
| C-003 | Nagaosa et al. 2010 | full_text | confirmed |
| C-004 | Wang et al. 2018 | full_text | confirmed |
| C-005 | Onoda et al. 2006 | full_text | confirmed |
| C-006 | Guin et al. 2019 | full_text | confirmed |
| C-007 | Robredo et al. 2024 | full_text | corrected |
| C-008 | Shi et al., Y2Co3 preprint (table listing YCo3) | full_text | confirmed |
| C-009 | Noguchi et al. 2024 | abstract | confirmed |
| C-022 | Xu et al. 2020 (ref. [62], arXiv copy) | full_text | confirmed |

The checklist cards' own benchmark sources are listed in the citations table as unverified.

## Appendix C: Limits of this review

- The journal version was not read (publisher returned HTTP 403); findings apply to arXiv v1.
- Not read: [40] (closed), [47] (database), [41], [13], [28]–[33], [39], [53], [57]–[61], [63]. Noguchi: abstract only.
- Numbers from figures were read by eye from 400 dpi crops; small differences near 100 K are at that precision.
- No raw data are available; recomputations use plotted values.
- The La-expansion estimate uses recalled atomic volumes.
- The core checklist benchmarks were not opened in this run.
