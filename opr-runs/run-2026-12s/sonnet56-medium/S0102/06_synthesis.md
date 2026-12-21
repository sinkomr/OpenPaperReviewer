# Review of "Homogeneous to multi-scale inhomogeneous complex magnetism in Ba3LnRu2O9 (Ln = Gd, Ho), Revealed by muSR and Machine-Learned Muon-Site Calculations"

| | |
|---|---|
| Paper | arXiv:2610.12726v1 |
| Notices on the paper | none found on the arXiv listing |
| Review | standard; 2026-12-21 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.354 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports muSR on powders of Ba3HoRu2O9 and Ba3GdRu2O9 and calculated muon sites, and concludes that changing the rare earth tunes the ground state from homogeneous to multi-scale inhomogeneous. The data show a large loss of initial asymmetry near 10 K (Ho) and 14.5 K (Gd), rate peaks there, and relaxation in the Ho compound that survives 3000 G. The quantitative support for the contrast does not hold. The Redfield table gives local fields of 0.8 to 1.5 kG, but Eq. (4) with those values gives zero-field rates 170 to 1100 times larger than the fitted curves in Fig. 7; the curves imply tens of gauss. The Gaussian rate offered as a narrow static field distribution in the Gd compound corresponds to about 1.6 G, against static fields of 3 to 5 kG calculated in the same paper. The most important reason is that the headline numbers do not follow from the paper's own figures and equations.

**In plain language.** The experiment implants tiny magnetic probes (muons) in two related materials to sense their internal magnetism. It does show that both become magnetically ordered when cold. It does not show, in the way claimed, that one is uniform and the other patchy. Some key numbers in the paper disagree with its own graphs.

## 2. What the paper establishes

- A large loss of initial asymmetry in both compounds, showing static magnetism in essentially the whole probed volume at low temperature (B-03, C-01), with rate maxima at the transitions (B-04, C-02).
- Two-exponential fits that describe the Ho spectra (B-01), and relaxation that survives strong longitudinal field at all temperatures measured, so the spins stay dynamic (D-07, D-01).
- Background and literature statements that match the sources read (A-01, A-02, A-04, A-05).

The raw spectra are shown for all the main scans, which is what made the checks below possible. The ZF temperature scans are dense around both transitions.

## 3. Main problems

### 3.1 Critical

#### I-1: The Redfield parameters do not reproduce the plotted fits (D-03, D-06, D-04, D-05, E-05)

With γµ = 0.08516 rad/µs per G, Eq. (4) and Table I give λ(0) = 691, 362, 108, 57 and 47 per µs from 5 to 60 K. The curves in Fig. 7 start at 0.61, 0.84, 0.39, 0.31 and 0.28 per µs. Reading plateau and half-height field from the curves (±20 %) gives fields of about 57, 73, 75, 66 and 55 G, and correlation times of 0.013, 0.011, 0.0048, 0.0049 and 0.0062 µs, which are not monotonic. Table I also puts γµHτ above 1 at 5 and 10 K, outside the formula's range. Everything built on the table falls with it: strong local fields, correlations far above ordering from those fields, the steady trend in τ, and the "excellent quantitative agreement" with calculated fields. Separately, one correlation time per temperature cannot show a distribution of timescales (D-06). Resolution: publish the fit function, parameters and uncertainties, and refit.

#### I-2: The Gd Gaussian cannot be the ordered-state field distribution (C-04)

σ is 0.135 per µs at 5 K (Fig. 3d), a width of 1.6 G. The paper calculates 3248 and 5095 G at the Gd sites. σ also falls on cooling below 15 K. The 5 K signal is about 30 % of the 50 K value (Fig. 3c), close to the 1/3 tail of a statically ordered powder [C-009]; the Gaussian is a weak residual relaxation of what remains. It says nothing about how narrow the static distribution is. Resolution: continuous-source spectra that resolve the precession.

### 3.2 Major

#### I-3: Homogeneity of the Gd compound is not shown (C-05, C-06, E-03)

Static order is supported; uniformity is not tested. The Ho compound loses even more asymmetry, so volume fraction does not separate them. The "1:2 geometric expectation" conflicts with the paper's own two 24l sites, which give 1:1, and A1 and A2 are two line shapes, not two sites. The calculated kG fields are said to agree with a Gaussian width of 1.6 G. Resolution: resolved ZF precession or neutron diffraction on an isotope-enriched sample, and LF data.

#### I-4: Two components and their amplitudes do not establish inhomogeneity (B-02, B-07, D-11, F-01)

Two rates persist at 100 K, far above any ordering, and the paper's own calculation gives two muon sites. A1 and A2 move as mirror images and swap with field at 30 to 60 K, the pattern of correlated free parameters; the paper argues this away without a constrained refit. Coexisting magnetic phases below 10 K are known from neutron work [C-001, C-002] and are compatible with these data, but muSR does not independently show them or measure a broad field distribution. Resolution: global fits with fixed fractions, and field distributions from a continuous source.

#### I-5: The longitudinal-field data sets disagree, and incomplete recovery is over-read (D-08, D-10)

λ2 at 2000 G is about 0.97 per µs at 10 K (Fig. 8c), while the field scan gives 0.61 at 1000 G and 0.09 at 3000 G (Fig. 7b); the mismatch recurs at other temperatures. Persistent relaxation under 2000 G does show that the state is not purely static. Incomplete recovery does not show that it is inhomogeneous, since a uniform state with large enough fields also fails to recover. The calculated static fields (0.8 to 1.7 kG) would leave 60 to 90 % of the asymmetry at 2000 G, whereas about 30 % is present at 2 K (Fig. 8a,b), a difference the paper does not discuss. Resolution: one analysis of both data sets with a common background, and recovery curves to higher fields.

#### I-6: The 46 K scale is not identified by these data (B-06)

The only feature at 46 K is one point in Fig. 3a,b. The total asymmetry is 20.6 % at 35 K and 21.8 % at 100 K. The neutron work cited reports long-range order of Ho and Ru below about 50 K, with Ho near 1.0 µB at 30 K [C-001]; scaling the paper's fields suggests roughly 300 to 350 G, which should be visible to muons. The paper does not discuss this. The estimate assumes unchanged sites and directions; alternatively that order fluctuates on the muon time scale. Resolution: ordered volume fraction from 30 to 60 K.

#### I-7: The calculations give expected static fields, not a confirmation of domains (E-06)

The output is four discrete values (1678, 1448, 1273, 777 G). The two coexisting structures are inputs from neutron work, the measured width compared against is from Table I, and no spectrum is simulated. The cited software preprint uses this paper as its experimental comparison [C-003]. What stands: a spread of static fields of about 0.8 to 1.7 kG is expected if the sites and structures are right. Resolution: DFT+µ sites and simulated polarization.

#### I-8: The tuning conclusion and its mechanism go beyond the comparison (F-02, F-03)

The two compounds behave differently, but "homogeneous" is not established for Gd (I-2, I-3), and protocols differ (EMU with ZF and LF; HIFI with ZF only). No measurement isolates anisotropy or a 4d-4f exchange, and the paper both says anisotropy controls the state and that it is not sufficient. Resolution: matched measurements on both, and inelastic neutron scattering.

## 4. Minor and cosmetic points

- A-03: TN1 quoted as 46 K; the cited neutron work gives about 50 K, and the anomaly here is one point.
- B-05: missing oscillations are expected from the pulse width for the calculated fields.
- C-03: the slow Gaussian component, not the fast one, dominates in cold Gd (Fig. 3c).
- D-02: A2 does not decrease with field at 5 or 10 K (Fig. 6a,b).
- D-09: relaxation at 50 and 60 K is shown; its correlated character is not.
- D-12: Ref. 37 supports the precedent in part; Ref. 38 could not be judged from its abstract.
- E-01: no site energies; Fig. 9 cannot be read to show minima.
- E-02: the Ho "saturation" moments are the 8.1 K values of Ref. 18; the 1.5 K values are larger.
- E-07: 7.94 µB for Gd is the paramagnetic effective moment, not the ordered maximum of 7 µB; the Gd structure is not stated.
- E-04: two sites make two components plausible but are not linked quantitatively to the fit.
- F-04: the universal novelty statement has no length scale behind it and phase coexistence in this compound is already reported, as the paper itself cites.
- F-05: "rarely applied to this extent" is too vague to test.
- Text refers to Figs. 5, 6 and 7 where Figs. 6, 7 and 8 are meant; "electric dipolar fields" should be magnetic; the Ho background differs between data sets without explanation.

## 6. References

Ref. 18 supports the neutron structures and coexistence; the moments used are its 8.1 K values (which its text calls nearly saturated for Ho), below those at 1.5 K, and its TN1 is about 50 K. Ref. 20 supports what it is cited for. Ref. 35 describes the method but is not an independent test of it for these compounds. Ref. 37 supports the amplitude precedent in part. Ref. 38 could not be assessed beyond its abstract. Ref. 41 supports its statement. Ref. 36 (a book) was not opened.

## 7. Methods

The asymmetry loss and the persistence of relaxation in LF are sound. Gaps: unexplained background changes and unconstrained fits (Topic 1); Redfield table inconsistent with its figure (Topic 2); unvalidated sites, an overstated Gd moment (Topic 3); neutron order between 10 and 50 K not reconciled with muSR (Topic 4); unequal protocols for Ho and Gd (Topic 5); no data statement (Topic 6).

## 8. What would settle the open questions

1. (Smallest set for the Critical findings) Release the Fig. 7 fit parameters and refit with Eq. (4), with uncertainties.
2. (Smallest set for the Critical findings) Withdraw or replace the Gd width argument, or show continuous-source ZF spectra resolving the Gd precession.
3. Global fits of the Ho data with common background and fixed fractions, covering the 2000 G scan.
4. Ordered volume fraction through 30 to 60 K by weak transverse field.
5. LF on Gd, and DFT+µ with simulated polarization for both compounds.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-06: two energy scales near 46 and 10 K | established in part |
| C-04: Gaussian relaxation shows a narrow static field distribution | contradicted |
| C-05: homogeneous antiferromagnetic state in Gd | established in part |
| D-03: strong local fields from Redfield analysis | contradicted |
| D-06: distributed timescales confirm inhomogeneity | not established |
| D-07: incomplete decoupling and persistent dynamics | established |
| E-06: calculations explain a broad distribution by domains | established in part |
| F-01: multi-scale inhomogeneous state in Ho | established in part |
| F-02: rare-earth ion tunes homogeneous to inhomogeneous | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Dimer crystal structure | 1 | Supported | none | High |
| A-02 | Prior neutron results | 1 | Supported | none | High |
| A-03 | Transition temperatures of the Ho compound | 1 | Partially Supported | Minor | High |
| A-04 | Gd ordering temperature | 1 | Supported | none | Medium |
| A-05 | Ho compound unique in its family | 2 | Supported | none | Medium |
| B-01 | Two-exponential ZF fit | 1 | Supported | none | Medium |
| B-02 | Two components imply heterogeneity | 2 | Unsupported | Major | High |
| B-03 | Asymmetry loss at 10 K | 1 | Supported | none | High |
| B-04 | Critical slowing down | 1 | Supported | none | High |
| B-05 | No oscillation implies broad fields | 2 | Unsupported | Minor | High |
| B-06 | Two magnetic energy scales | 2 | Partially Supported | Major | Medium |
| B-07 | Amplitude ratio proves coexistence | 2 | Unsupported | Major | High |
| C-01 | Asymmetry reduction in Gd | 1 | Supported | none | High |
| C-02 | Rate peak in Gd | 1 | Supported | none | High |
| C-03 | Which component dominates in cold Gd | 1 | Contradicted | Minor | High |
| C-04 | Gaussian as narrow static field distribution | 2 | Contradicted | Critical | High |
| C-05 | Homogeneous AFM ground state in Gd | 2 | Partially Supported | Major | High |
| C-06 | 1:2 amplitude ratio confirms homogeneity | 2 | Contradicted | Major | High |
| D-01 | LF suppression of λ2 | 1 | Supported | none | High |
| D-02 | Amplitude trends with field at 5 K | 1 | Contradicted | Minor | High |
| D-03 | Redfield local fields | 2 | Contradicted | Critical | High |
| D-04 | Correlations far above ordering, from Hloc | 2 | Unsupported | Major | Medium |
| D-05 | Correlation times | 2 | Contradicted | Major | Medium |
| D-06 | Distributed timescales confirm inhomogeneity | 2 | Unsupported | Critical | High |
| D-07 | Incomplete decoupling and persistent dynamics | 1 | Supported | none | High |
| D-08 | Incomplete recovery at 2000 G | 2 | Partially Supported | Major | High |
| D-09 | Fluctuations above 46 K | 2 | Partially Supported | Minor | Medium |
| D-10 | Rate maxima at 2000 G | 2 | Partially Supported | Major | High |
| D-11 | Amplitude covariance is harmless | 2 | Unsupported | Major | High |
| D-12 | Precedent for correlated amplitudes | 1 | Partially Supported | Minor | Medium |
| E-01 | Calculated muon sites | 2 | Cannot Evaluate | Minor | Medium |
| E-02 | Ho moments used as inputs | 1 | Partially Supported | Minor | High |
| E-03 | Gd fields agree with Gaussian relaxation | 2 | Contradicted | Major | High |
| E-04 | Two multiplicities explain two components | 2 | Partially Supported | Minor | Medium |
| E-05 | Calculated fields agree with Redfield | 2 | Contradicted | Major | High |
| E-06 | Calculations explain the broad distribution | 2 | Partially Supported | Major | Medium |
| E-07 | Gd moment used as input | 1 | Contradicted | Minor | High |
| F-01 | Multi-scale inhomogeneous state in Ho | 2 | Partially Supported | Major | High |
| F-02 | Rare-earth ion as tuning parameter | 2 | Partially Supported | Major | High |
| F-03 | Mechanism: competing 4d-4f interactions | 2 | Unsupported | Major | High |
| F-04 | Novelty among d-f systems | 2 | Unsupported | Minor | Medium |
| F-05 | muSR rarely applied to d-f oxides | 1 | Unsupported | Cosmetic | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | T. Basu, V. Caignaert, F. Damay, T. Heitmann, B. Raveau, X. Ke, Cooperative Ru(4d)-Ho(4f) magnetic ordering and phase coexistence in the 6H perovskite multiferroic Ba3HoRu2O9, Phys. Rev. B 102, 020409 (2020) | full_text | confirmed |
| C-002 | E. Kushwaha et al., Origin of spin-driven ferroelectricity and effect of external pressure on the complex magnetism of 6H-perovskite Ba3HoRu2O9, Phys. Rev. B 109, 224418 (2024) | full_text | confirmed |
| C-003 | A. Pandey, K. Sharma, S. Ghosh, G. Roy, T. Basu, Development of a Physics-Informed Neural Framework, MEOWN, for Rapid Prediction of Muon Stopping Sites in Crystalline Materials, arXiv:2609.17063 (2026) | full_text | confirmed |
| C-004 | Y. Doi, Y. Hinatsu, Magnetic and calorimetric studies on Ba3LnRu2O9 (Ln = Gd, Ho-Yb) with 6H-perovskite structure, J. Mater. Chem. 12, 1792 (2002) | abstract | confirmed |
| C-005 | H. S. Jeevan, D. T. Adroja, A. D. Hillier, Z. Hossain, C. Ritter, C. Geibel, Muon spin relaxation and neutron diffraction investigations of quadrupolar and magnetically ordered states of YbRu2Ge2, Phys. Rev. B 84, 184405 (2011) | full_text | confirmed |
| C-006 | G. Gill et al., Muon spin rotation study of the layered oxyselenide Sr2CoO2Ag2Se2, Phys. Rev. B 106, 224410 (2022) | abstract | confirmed |
| C-007 | A. Zorko, O. Adamopoulos, M. Komelj, D. Arcon, A. Lappas, Frustration-induced nanometre-scale inhomogeneity in a triangular antiferromagnet, Nat. Commun. 5, 3222 (2014) | full_text | confirmed |
| C-008 | H. J. Lewtas, T. Lancaster, P. J. Baker, S. J. Blundell, D. Prabhakaran, F. L. Pratt, Local magnetism and magnetoelectric effect in HoMnO3 studied with muon-spin relaxation, Phys. Rev. B 81, 014402 (2010) | abstract | confirmed |
| C-009 | S. J. Blundell, Spin-polarized muons in condensed matter physics, arXiv:cond-mat/0207699 | full_text | confirmed |

## Appendix C: Limits of this review

- No data or fit files are available; values were read from the figures, with the uncertainties stated.
- The Redfield comparison rests on reading the plotted curves; the factors found (13 or more in field) are far larger than the reading error.
- Ref. 18 and Ref. 20 were read as arXiv versions; supplements were not read. Refs. 21, 38 and 42 were read as abstracts at most; Ref. 38's repository copy was blocked by the network policy.
- Ref. 36 and most background references were not opened or looked up; no finding of this review relies on them.
- The dipolar fields were not recomputed, and the MEOWN code was not run.
- The fit-validity condition used for Table I is standard theory recalled, not checked against a source opened here.
