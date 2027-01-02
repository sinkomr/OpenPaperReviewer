# Extraction

## 1. Bibliographic header

- Title: Thermodynamic inference from excursions into hidden states: theory and quantum-dot experiment
- Authors (as printed): Guilherme Fiusa, Jann van der Meer, Tan Van Vu, Vivek Wadhia, Natalia Ares, Gabriel T. Landi, Pedro E. Harunari
- Server: arXiv, cond-mat.stat-mech. Identifier: arXiv:2611.37763, version v1 (submitted 27 Nov 2026; PDF dated 30 Nov 2026). 22 pages. Publicly available.
- Notices: the arXiv abstract page shows one version and no withdrawal notice or ancillary files.
- Scope (batch rule): experimental. The paper reports charge-sensor time traces of a double quantum dot (three runs: +0.855 V, −0.955 V, +0.705 V) alongside theory.

## 2. Abstract (verbatim)

> Inferring thermodynamic quantities from partially accessible data is a central problem in stochastic thermodynamics, where one is interested in what can be learned when only a part of the system is visible. We introduce an inference paradigm, where an observer resolves a single region of a Markov jump process and treats the rest as a black box, in which transitions are blurred or missed, and states are unresolved or hidden. Each time the system leaves the visible region and returns, performing an excursion, the observer records only a time-antisymmetric counting observable and the excursion duration. From the joint distribution of these two numbers we obtain a symmetry required by detailed balance, whose violation certifies that the hidden region is out of equilibrium, a lower bound on the largest affinity among cycles that are never directly observed, and an entropy production estimator. We apply all three results to a time trace showing the charge occupation of a double quantum dot in a cotunneling regime. We detect a violation of detailed balance within the first 1% of the record, and both bounds come close to the values of a generator fitted to the full trace, as expected when a single cycle dominates.

The listing abstract is the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a,b) generic network and trajectory; (c) four charge states 1=(00), 2=(10), 3=(01), 4=(20)/(02), A={3}, ±1 on 1↔3; (d) SEM of a similar device; (e) 1 s of signal; (f) histogram, state 4 = 0.2 % of samples.
- Eqs. (1)-(2) (p. 2): master equation; counting observable.
- Eq. (3) (p. 3): P(q)=P(−q), P(t|q)=P(t|−q). Eq. (4): cycle affinity. Eq. (5): ln P(q)/P(−q) ≤ Amax(q), under Condition 1 or 2. Eqs. (6)-(7): σ and σ̂exc = K Σ P(q) ln P(q)/P(−q) ≤ σ.
- Fig. 2 (p. 4), +0.855 V: (a) duration histograms, n+ = 2254, n− = 490; (b) F+−F−, line maximum 0.083 ± 0.003 (read at 800 dpi) against D ≃ 0.09 in text; (c) ln P(+1)/P(−1) at 10 record fractions, ≈1.53 throughout, dashed 1.57; (d) σ̂exc from 1.28 (10 %) to 1.41 s⁻¹ (100 %), dashed 1.47 s⁻¹.
- Main text (p. 4-5): record 1915 s; 6424 excursions, 3680 with q=0; K ≃ 3.354 s⁻¹; D ≃ 0.09, p = 4.5×10⁻³; p < 10⁻³ after 12.5 s; ln ratio 1.53 [1.43, 1.63], lower limit 1.44; σ̂exc 1.41 [1.25, 1.57] s⁻¹, lower limit 1.21; Δt = 1/58.1 s; escape rates 10-26 s⁻¹.
- Fig. 3 (p. 9): counterexample sketches.
- Eqs. (8)-(16) (p. 8-9): |A|>1 relations, proofs.
- Eqs. (S1)-(S29) (SM p. 1-7): proofs, |A|>1 corrections (S18-S19, S23-S25), unicyclic saturation.
- Eq. (S32) (p. 9 of SM): fitted generator at 0.855 V; π = (0.3270, 0.4009, 0.2696, 0.0026); σΔt = 1.472 s⁻¹ (S34).
- Table I (SM p. 11): affinities of seven cycles at both biases.
- Fig. S1-S2: setup; Fig. S3: ten emulations, excursion estimators below exact values in all.
- Fig. S4: run at 0.705 V, level 4 weight 0.77 %.
- Fig. S5: −0.955 V: edge counts 320/284, 284/323, 299/292, 30/1, 33/1; D ≃ 0.11, p = 0.048; lower limits ln ≥ 1.88 (point 3.50), σ̂ ≥ 0.015 (point 0.060) s⁻¹; Amax 4.93 (3.2-8.6), σΔt 0.083 (0.051-0.147) s⁻¹; state 4 occupied 0.07 %.
- Eq. (S36): generator at −0.955 V.

## 4. Methods

- Device: DQD, Ge/SiGe heterostructure, 180 mK; charge sensor dot read by rf reflectometry (115/114/115 MHz, −20 dBm), PCA of two quadratures per run, standardized by median and MAD.
- Sampling: Δt ≃ 17 ms (17.2 ms at 0.855 V); "integration time for the acquisition card ... was set to 5 ms" (SM p. 8).
- Level assignment: EM fit of Gaussians plus uniform-between-levels components; level 4 placed at densest point beyond 4.5 σ above level 3 (fitted at 0.705 V); nearest level in units of width; single-sample visits discarded except state 4; repeated labels merged.
- Statistics: exact binomial test; KS with 2×10⁴ label permutations; bootstrap over excursions; Clopper-Pearson and Garwood limits with Bonferroni.
- Benchmarks: maximum-likelihood generator from the same processed trajectory.
- Samples list: one device. Runs: +0.855 V (main text), −0.955 V (run 6013, App. 7), +0.705 V (run 5515, App. 8). The abstract speaks of "a time trace".
- Left unstated: voltage at the sample (as opposed to the source setting); gate voltages and stability diagram; tunnel couplings; how the three runs were chosen and whether others exist; number of samples per trace and number discarded by the single-sample filter; rule for the duration of a discarded sample; lock-in filter settings; record length at 0.705 V.

## 5. Supplementary material

The Supplemental Material [46] is part of the PDF. Nothing referred to is missing from it.

## 6. Data and code availability

"The measurement traces as well as the code for analysis is publicly available on GitHub [66]." Not opened in this run (see prompt.md).

## 7. Headline claims

1. New inference paradigm from excursions (abstract, conclusions). Tier 2.
2. Detailed balance implies P(q,t)=P(−q,t) (abstract, Eq. 3). Tier 2.
3. Lower bound on the largest cycle affinity (abstract, Eq. 5). Tier 2.
4. Entropy production lower bound (abstract, Eq. 7). Tier 2.
5. Violation of detailed balance detected within 1 % of the record (abstract). Tier 1.
6. Both bounds come close to fitted-generator values (abstract). Tier 1.
7. Detection from a single visible state and counting observable without reconstructing hidden dynamics (conclusions). Tier 2.
8. At negative bias a rare directed channel through a seldom-occupied state is singled out (conclusions). Tier 2.

## 8. Open questions

- Q-1: How does an observer of the right dot alone tell 3→1 from 3→2 (p. 4-5)?
- Q-2: Does the affinity bound hold for a sampled trajectory (p. 5; SM p. 10-11)?
- Q-3: Are excursions i.i.d. after noise, averaging and the single-sample filter (p. 5; SM p. 9)?
- Q-4: Where is the test that asymmetries do not depend on processing choices (p. 5)?
- Q-5: Is Eq. (S23) correct when |A|>1 (SM p. 6)?
- Q-6: Is 0.855 V the voltage across the sample (p. 4; SM p. 8)?
- Q-7: What shows the cotunneling regime (abstract, p. 4)?
- Q-8: Is a 5 ms integration time consistent with the emulation's full-interval averaging (SM p. 8, p. 11)?
- Q-9: Are the level-4 samples at −0.955 V real visits (SM p. 12)?
- Q-10: How much of Eq. (7) and Eq. (5) follows from earlier snippet-estimator work (p. 1-3)?
- Q-11: Is the fitted affinity "independent" of the excursion counts (Fig. 2 caption)?
