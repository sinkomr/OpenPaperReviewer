# Review of "Reentrant Landau Levels in a Dirac topological insulator"

| | |
|---|---|
| Paper | arXiv:2511.16806v1 (published later as doi:10.1038/s41467-026-72885-9; v1 is the text reviewed) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetoresistance of flux-grown ZrTe5 to 60 T with oscillations that are not periodic in 1/B, and explains them by Zeeman-driven Landau levels that turn back and cross the Fermi energy again. The observation stands, and the temperature dependence of the amplitude is clearly non-monotonic. The explanation does not stand as presented. With the stated Fermi energy, the formula fitted to the extremum fields has the opposite sign of the Zeeman term to the level index that follows from the paper's own spectrum, and that spectrum, as plotted in Fig. 3, has no level crossing between about 1.1 and 13.9 T, where four of the nine measured extrema lie. The unification of 1/B and non-1/B samples, the field-induced band flattening and the increasing phase offset are likewise not established.

**In plain language.** The material's electrical resistance wiggles as the magnetic field is raised, with an unusual spacing; the measurements of that are reasonably convincing. The paper's explanation is that quantum energy levels swing back and are counted twice. When the paper's own calculation of those levels is compared with the measured wiggles, they do not line up.

## 2. What the paper establishes

- Semiconducting R(T) (A-02) with a 5 meV activation energy (A-03).
- Oscillations whose spacing is far from constant in 1/B (B-03), continuing to high field (B-04), nearly linear in ln B like earlier reports (B-05), with extrema that do not move noticeably with temperature (B-06).
- A local minimum in amplitude against temperature at all five analysed fields (D-01).
- The structure shifts smoothly with field angle (E-01).
- As model statements: F(B) is spin- and band-independent (C-02), and n ≥ 1 levels of a Zeeman-shifted Dirac spectrum turn over and re-cross a fixed EF (C-06).
- g = 27 is taken from a source that reports it (C-05).
- Methods done well: checks for pulsed-field heating and hysteresis, measurements to 0.7 K, two rotation planes, and (in the published version) a second sample and deposited source data.

## 3. Main problems

### 3.1 Critical

#### I-1: The explanation of the oscillations does not follow from the model (C-03, C-07, F-03)

**Established fact.** A resistance or density-of-states extremum recurs when the Landau index n at the Fermi energy advances by one.

**Derivation.** From the paper's Eq. 2, n(B) = F0/B + constant + g²µB²B/(8eħv²). The supplementary Eq. 11 says the same. Main Eq. 5 (supplementary Eq. 15) has a minus sign on the last term, because the derivative F = ∂n/∂(1/B) was inserted into the phase F/B as if F were constant. With the correct sign the index has a minimum near 4 T and rises above it; the measured index runs monotonically with a roughly ln B spacing.

**The best reply, and why it does not rescue the account.** The direction of the index is arbitrary, so the fitted curve is also the correct level index if the Fermi energy lay inside the gap (|EF| ≈ 3.3 meV, not the stated 6 meV in the valence band). Then no level reaches EF below about 2 T, where three measured extrema lie, and no level crosses twice, so nothing is reentrant.

**Direct comparison.** The plotted levels cross EF at 0.35, 0.49, 1.06, 13.9, 29.9, 37.2, 52.9 and 60.1 T. Extrema at 1.50, 2.68, 5.21 and 10.7 T have no counterpart. Fig. 3b, c of v1 shows the same gap.

![Measured oscillations with the indexed extrema and the fields where the paper's calculated levels cross EF](figures/crossings.png)

*What to look at: the red marks (level crossings) are absent over the shaded range while the black trace completes two periods. Redrawn by this review from the source data for Figs. 2 and 3 of Kaufmann Ribeiro et al., doi:10.1038/s41467-026-72885-9 (CC BY-NC-ND 4.0); the trace is bin-averaged on a logarithmic field grid, and crossing fields were computed from the deposited level curves.*

Consequences: with the paper's parameters, the statement that a minimal Dirac Hamiltonian captures all features (F-03) is contradicted. What would resolve it: crossing fields computed with correct quantization, for some stated (v, EF, M, g), that fall on the nine extrema. I have not shown that no such set exists with M and g also free.

#### I-2: Unification of the two kinds of sample is not shown (F-02)

No 1/B-periodic data set and no second non-1/B data set is fitted; the argument is that a larger EF hides the Zeeman term. A cited 1/B sample with nearly the same b-axis frequency oscillates only at low field, where either picture gives 1/B behaviour. Resolution: one quantitative model applied to both kinds of data.

### 3.2 Major

#### I-3: Fit parameters and derived quantities inherit the fit (C-04, C-08, C-09, E-02)

v and EF come from Eq. 5 and are fixed largely by the assumed g and M; read with the physical sign, the same curve gives |EF| ≈ 3.3 meV. The assignment of field ranges to particular spin and band levels is not supported by the crossing fields. The argument that log-like spacing needs no discrete scale invariance uses the wrong-sign expression. The zero-field frequencies depend on that expression and, for the in-plane axes, on extrapolation from data below 70°. Resolution: refit with the correct relation, or extract low-field frequencies independently.

#### I-4: Fixed Fermi energy (C-10)

Argued from a possible reservoir and back-bending, not shown. At the quoted density the Fermi energy in the lowest level should change strongly with field. Resolution: solve for EF(B) at fixed density, or show the reservoir.

#### I-5: Masses, phase and the interference picture (D-02, D-05, D-06)

The two-term amplitude formula fits, but its parameters do not connect to the model. The amplitude depends on ϕ only through cos ϕ; on one branch the high-field values of ϕ/2 (1.24, 1.14 rad) equal or lie below the low-field ones (1.21–1.28 rad), so the reported increase is a branch choice. The model itself gives a field-independent offset. The Dirac model has no band flattening and predicts masses of about 0.1 me at low field against 0.005–0.015 me fitted at 0.8 T.

#### I-6: Novelty relative to prior work (F-01)

The same oscillations were reported to 58 T (ref. 34), and ref. 35 already fitted them with Zeeman-shifted Dirac levels, as 1/B plus linear-in-B terms. A 2020 theory of Zeeman-driven oscillations beyond the quantum limit in Dirac materials is not cited. What is new here should be stated against these.

## 4. Minor and cosmetic points

- B-02: extremum positions, especially below 5 T, depend on the background polynomial; no position uncertainty or stability test is given. The non-1/B structure itself stands.
- C-01: Eq. 2 and Fig. 3 give four n = 0 levels where the cited source has one per spin; one crossing in the plot (13.9 T with that source's signs) is spurious.
- A-04: Ea = Δ/2 assumes EF in the gap, while the fit puts it 1 meV inside a band.
- B-01: "exceeding 2000%" depends on an undefined R0; supplementary R(T) suggests about 1400%.
- D-03: χ is printed with B in the numerator and m in the denominator; the fits used the correct form.
- D-04: fitted masses are poorly determined at 0.8 T and not unique at 35 T.
- E-03: density has no Hall check.
- E-04: ref. 26 and ref. 34's hole density are 6 to 50 times below 1.5 × 10¹⁶ cm⁻³; only ref. 34's electron density agrees.
- E-05: the larger-Fermi-surface explanation is a model argument; no 1/B data set is fitted.
- F-04: ref. 35's Zeeman analysis is not mentioned.
- Cosmetic: Fig. 2 caption (e) refers to panel (b) for data shown in (d); p. 12 cites Eq. 6 for Eq. 7; ref. 32 is Phys. Rev. X and ref. 39 Phys. Rev. B; v is 1.01, 1.03 and 1.06 × 10⁵ m/s in different places; "only two free parameters" omits θ; A′ = A/2 in the log expansion is not exact.

## 6. References

Read in full: Sun et al. supports g = 27. Jiang et al. supports the Hamiltonian but not the doubled n = 0 level (preprint read). Wang H. et al. supports the earlier observation, and agrees on density only for electrons. Xing et al. supports the Rashba proposal but also contains the Zeeman analysis the paper omits. Mutch et al. supports growth and quotes other work for a gap near 10 meV, not the density comparison. Tang et al. (preprint) gives 15.7, 9.2 and 1.18 T, one value outside the quoted range. The two-component amplitude reference (McCollam et al.) and Shoenberg's book were not opened.

## 7. Methods

- Pulsed-field transport: sound, with heating checks.
- Background subtraction: no robustness test; positions depend on it.
- Indexing and fit: the central gap (wrong-sign relation, no comparison with crossings).
- Temperature analysis: amplitude algebra correct; identifiability and model consistency missing.
- Samples and density: no Hall data; fixed EF.
- Data: source data deposited with the published version; no code.

## 8. What would settle the open questions

Smallest set for the Critical findings (1 and 2):

1. Compute crossing fields, or a broadened density of states, from the spectrum with the n = 0 level corrected, and overlay them on all extrema; fit (v, EF, g, M) to that.
2. Apply the same to one published 1/B data set and one other non-1/B set.

Then:

3. Solve for EF(B) at fixed density and measure Hall resistivity to 60 T.
4. Show extremum positions for several background methods.
5. Refit the temperature data with ϕ on one branch and compare masses with the model.
6. To separate Zeeman-driven crossings from discrete scale invariance: predict where extrema must appear outside the present window or on changing EF by strain, and measure.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: oscillations are not 1/B periodic | established |
| B-04: they persist beyond the quantum limit | established |
| C-06: Zeeman competition back-bends levels (model) | established |
| C-07: reentrant levels are the origin of the oscillations | contradicted |
| D-01: amplitude minimum below 15 K | established |
| D-02: level interference explains the temperature dependence | established in part |
| F-01: a novel quantization regime | established in part |
| F-02: the framework reconciles the two regimes | not established |
| F-03: a minimal Dirac Hamiltonian captures all features | contradicted |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Quantum-limit physics as motivation | 1 | Supported |  | Medium |
| A-02 | Semiconducting R(T) | 1 | Supported |  | High |
| A-03 | Activation energy 5 meV | 1 | Supported |  | Medium |
| A-04 | Gap of 10 meV from the activation energy | 1 | Partially Supported | Minor | Medium |
| B-01 | MR exceeds 2000% at 60 T | 1 | Partially Supported | Minor | Low |
| B-02 | Oscillations visible over the whole range | 2 | Partially Supported | Minor | Medium |
| B-03 | Oscillations are not periodic in 1/B | 2 | Supported |  | Medium |
| B-04 | Oscillations persist beyond the quantum limit | 2 | Supported |  | Medium |
| B-05 | Same apparent log(B) periodicity as ref. 34 | 1 | Supported |  | Medium |
| B-06 | Extremum fields do not move with temperature | 1 | Supported |  | Medium |
| C-01 | Landau-level energies (Eq. 2) | 1 | Partially Supported | Minor | High |
| C-02 | F(B) is spin- and band-independent | 1 | Supported |  | High |
| C-03 | Extremum condition F(B)/B + θ = r (Eqs. 4, 5) | 2 | Contradicted | Critical | High |
| C-04 | Fitted v and EF | 2 | Unsupported | Major | High |
| C-05 | g = 27 from flux-grown samples | 1 | Supported |  | High |
| C-06 | Zeeman competition back-bends levels so that they re-cross EF | 2 | Supported |  | High |
| C-07 | Reentrant levels are the origin of the oscillations | 3 | Contradicted | Critical | High |
| C-08 | Which levels give the low- and high-field oscillations | 2 | Unsupported | Major | High |
| C-09 | Log(B) spacing follows from Eq. 5 | 3 | Unsupported | Major | High |
| C-10 | A fixed Fermi energy is justified | 2 | Unsupported | Major | Medium |
| D-01 | Amplitude has a local minimum below 15 K | 2 | Supported |  | Medium |
| D-02 | Interference of two level branches explains the temperature dependence | 2 | Partially Supported | Major | High |
| D-03 | LK damping formula | 1 | Contradicted | Minor | High |
| D-04 | Two distinct masses, both increasing with field | 2 | Partially Supported | Minor | Medium |
| D-05 | Field-driven mass enhancement signals band flattening | 3 | Unsupported | Major | High |
| D-06 | The phase offset increases with field, as the model predicts | 2 | Contradicted | Major | High |
| E-01 | The oscillations change with field angle | 1 | Supported |  | High |
| E-02 | Zero-field frequencies and an ellipsoidal Fermi surface | 2 | Partially Supported | Major | Medium |
| E-03 | Carrier density 1.5 × 10¹⁶ cm⁻³ | 2 | Partially Supported | Minor | Medium |
| E-04 | The density coincides with refs. 26 and 34 | 1 | Partially Supported | Minor | High |
| E-05 | A larger Fermi surface explains 1/B behaviour elsewhere | 2 | Partially Supported | Minor | Medium |
| F-01 | A novel quantization regime | 3 | Partially Supported | Major | High |
| F-02 | The framework reconciles both regimes in ZrTe5 | 3 | Unsupported | Critical | High |
| F-03 | A minimal Dirac Hamiltonian captures all the features to 60 T | 3 | Contradicted | Critical | High |
| F-04 | Rashba effect as the earlier explanation of the intermediate-field data | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Jiang et al. 2017 (arXiv version) | full_text | confirmed |
| C-002 | Sun et al. 2020 | full_text | confirmed |
| C-003 | Wang H. et al. 2018 | full_text | confirmed |
| C-004 | Xing et al. 2024 | full_text | confirmed |
| C-005 | Mutch et al. 2019 | full_text | confirmed |
| C-006 | Tang et al. 2019 (arXiv version) | full_text | confirmed |
| C-007 | Wang, Lu and Xie 2020 (arXiv version) | full_text | confirmed |
| C-008 | McCollam et al. 2005 | none | unverified |
| C-009 | Shoenberg, Magnetic Oscillations in Metals | none | unverified |

## Appendix C: Limits of this review

- v1 came without its supplementary material. The supplementary information and source data used are from the published version (PubMed Central open-access set) and may differ from what existed for v1. The published main text was not compared with v1, so some problems may have been changed there. The journal's peer-review file was not opened.
- Source data for Fig. 1 cover only 20–60 K.
- The background-robustness and refit checks are this review's own, on deposited data, with simple methods.
- McCollam et al. and Shoenberg were not opened. Jiang, Tang and Wang-Lu-Xie were read as preprints.
- Introduction references [1–12] and most background references were checked for record only.
- Nobody has checked this review.
