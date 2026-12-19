# Review of "Kibble–Zurek dynamics beyond the thermodynamic limit"

| | |
|---|---|
| Paper | arXiv:2610.40755, v1 (29 Oct 2026), cond-mat.mtrl-sci |
| Notices on the paper | none found (arXiv landing page opened 2026-12-18: no correction, expression of concern or retraction; v1 only) |
| Review | standard; 2026-12-18 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.5 (claude-sonnet-5-5); effort: high |
| Tool | Claude Code 2.1.353 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper proposes an "ensemble-finite-size" extension of the Kibble–Zurek mechanism (EFS-KZ), in which grains of a polycrystal truncate the correlation length at the grain size, and compares it with vortex densities measured by PFM in polycrystalline ErMnO3 cooled at four rates (10^-2 to 10^1 K/min). It reports a weaker cooling-rate dependence than in single crystals (nominal exponent 0.25 against 0.58) and states that the model predicts this from the measured grain-size distribution without fitting. What holds: the measurements show a polycrystal whose vortex density rises by a factor of about 3 between 10^-2 and 10^0 K/min and then does not rise further, the grain-size statistics are internally consistent, and the model, which I reproduced from the supplement, gives a smooth crossover from a saturated to a bulk exponent. What does not: the exponent is not determined with an uncertainty (a weighted fit of the values read from Fig. 3e gives 0.24 ± 0.18 for three points and 0.13 ± 0.09 for four), the model's prediction for the experimental window depends on a mapping of model units to K/min that the paper does not give (with the single-crystal length scale the model predicts the bulk exponent, 0.59), and the grain-size distribution, which the conclusions attribute the effect to, is never varied. The most important single reason is the last one: the attribution to system-size heterogeneity is a model-compatible reading of four data points, not a demonstrated cause.

**In plain language.** When a material is cooled through a phase transition, tiny whirl-like defects (vortices) freeze in, and cooling faster freezes in more of them. In single crystals the number grows with cooling rate by a well-known power law. The authors cooled a ceramic made of many small crystal grains and found the number grows more slowly, and they argue the grain boundaries, which cap how large ordered regions can grow, cause this. The measurements are consistent with that idea, but too few and too uncertain to prove it, the calculation was not tied to the experiment's rate scale without adjustment, and no test varied the grain size.

## 2. What the paper establishes

- A-01, A-03, A-04: phase-pure polycrystalline ErMnO3 with a unimodal, near-log-normal grain-size distribution (⟨L⟩ = 14.9 µm, σL = 7.0 µm; the two numbers reproduce the stated log-normal parameters to 0.5% and 2%) and no visible crystallographic texture.
- B-01, B-05: finer domain structures at faster cooling in the images, and an established single-crystal reference exponent of about 0.58, supported by [23] and, with caveats, [31].
- Across the first three cooling rates the polycrystal's vortex density rises by a factor of about 3.1 over two decades (two-point slope 0.245), less than the single-crystal trend (D-01, D-03, nominally).
- The model: from the supplement's equations I obtained the shape of Fig. 1c (local exponent 0 at slow rates, 0.57 at fast rates, bulk 0.573); it reduces the apparent exponent where the correlation length saturates (C-02), and its output is insensitive to moderate rounding of the cutoff in a check I made (C-03, not shown in the paper).
- Methods done well: fixing the microstructure at 1750 K for all samples and changing only the rate near Tc isolates the rate; the grain statistics use 8894 grains; internal-conduction thermal lag is negligible by two orders of magnitude (E-01); the supplement is detailed enough to re-implement the model.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The predicted exponent depends on an unstated mapping of model units to the experiment (D-04, D-05, D-06)

The abstract says the reduced exponent "emerges quantitatively ... without fitting to the measured vortex densities". What is taken from the experiment is f(L). The model is run in dimensionless units with ξ̄0 = 1 and τ0/Tc = 1 (Suppl. S1C, p. 10), so the microscopic correlation length equals the mean grain size; Fig. 1c has dimensionless axes; no relation between R̄ and K/min is given. In my reproduction the local exponent goes from 0 to 0.57 over about two decades of R̄, so the exponent over a window depends on where the window sits. Using the single-crystal scale (a length of 2.2 µm near 1 K/min: the correlation length [23] gives at the YMnO3 crossover, and n^(-1/2) for the ErMnO3 single-crystal n ≈ 0.2 µm^-2 at 1 K/min in Fig. 3e), the model predicts 0.59 over 10^-2 to 10^1 K/min, the bulk value. An exponent of 0.25 over the first three rates requires a bulk freeze-out length at 1 K/min of 8 µm (12 µm for all four points), 3.6 to 5.5 times the single-crystal value. Read literally (R̄ = R in K/min with ξ̄0 = 1), the model puts the bulk length at 1 K/min at 12.9 µm and is flat from 10^-2 to 10^-1 K/min where the measured density rises, then 3.6 times higher at 10 K/min where it falls. The density scale uses α = 12, an "empirical normalization" chosen against the data, and under the paper's definition n = α^d ξ^-d with ξ̃ ≤ ⟨L⟩ it implies a saturation density of 0.65 µm^-2, 5 to 16 times the measured values. The comparison with the data (D-05) is "quantitatively consistent" only at the level of an exponent uncertainty of ±0.18. What would resolve it: the model parameters in physical units, fixed before the comparison, and the curve for the four rates drawn from them (Section 8).

#### I-2: The exponent rests on four points, no stated fit, and one excluded point (D-01, D-02)

The nominal exponent (0.25, "approximately half" of 0.58) comes from four polycrystal values, one sample per rate and about 20 grains each, with error bars of unstated meaning (Fig. 3e). A weighted fit of the values read from the figure (600 dpi crop, ±3%) gives 0.24 ± 0.18 for the three rates up to 1 K/min and 0.13 ± 0.09 for all four. The 10 K/min value, lower than the 1 K/min value and the model, is attributed to "anti-KZ behavior" (D-02) without a measurement, while the single-crystal data in the same figure keep rising to 10 K/min; [31] reports anti-KZ behaviour only in single crystals, with the ErMnO3 density still rising up to about 70 K/min in its Fig. 3, and reports a batch-to-batch spread up to a factor of four and an annihilation deficit at the slowest rates (C-002). The polycrystal at 10^-1 and 10^0 K/min falls within the single-crystal scatter (up to a factor 8 at one rate); the difference from the bulk trend arises at the two ends. The statement that the density rises "approximately 400%" is a factor 3.1 (+210%) in the figure (B-03). What would resolve it: replicate pellets at six or more rates spanning 10^-3 to 10^2 K/min, defined errors, a fit with uncertainty with and without the 10 K/min point, and single-crystal references from the same furnace.

#### I-3: The attribution to system-size heterogeneity is not tested, and an equally consistent alternative is not excluded (E-03, F-01, F-02)

The grain-size distribution is measured once and never varied, so its role is not tested; the abstract's "emergent statistical scaling regime" is, within the paper's own model, a crossover over which the local exponent changes continuously, described elsewhere in the abstract as an "apparent power law". The supplement's alternative, strain-induced reduction of the dimensionality from 2 to 1, predicts µ = 0.287 for ν = 0.672 and z = 2, as consistent with the data as the model's 0.25; the test the paper uses to prefer finite-size scaling (Fig. S6b, n against inverse stripe period) has three points with horizontal error bars of about ±50% and cannot fix its exponent to ±0.34 (E-02). Strain-driven vortex annihilation in the same polycrystals [25] and rate-dependent annihilation in single crystals [31] are not discussed. The closing claim that microstructure is established as a control parameter, with a general strategy for engineering scaling behaviour (F-02), rests on one microstructure and one material. What would resolve it: the same cooling-rate series on polycrystals with different mean grain sizes (the model predicts the crossover moves as about L̄^-3.5, 1.7 decades for a factor 3) and on a narrow-distribution sample.

#### I-4: The EFS-KZ model is a phenomenological ansatz, not an established extension (C-01)

The sharp truncation is justified by a mean-field calculation that the paper says does not capture 3D XY critical fluctuations, the ensemble is averaged at the level of ξ with one freeze-out although each grain is described as having "independent KZ dynamics", and τ̃ = ξ̃^z is assumed. The per-grain alternative shifts the crossover by about half a decade in R̄ in my calculation (slope over one decade centred on log10 R̄ = 0: 0.18 against 0.36). No comparison with a simulation of a grain-structured quench is shown. What would resolve it: such a simulation, or the per-grain average alongside Eq. (5).

## 4. Minor and cosmetic points

- B-03 (Contradicted): the text says about +400%, Fig. 3e gives a factor of 3.1 (+210%); the exponent 0.25 matches the figure.
- C-04 (Contradicted): the printed bound ΔTc < 10^-6 K for Ls ≥ 1 µm fails by the paper's own formula (3.2 µK at 14.9 µm, 0.70 mK at 1 µm; the 7.8 × 10^-7 K of Eq. S17 is for 30 µm); whether it is negligible depends on ξ0: with the DFT value in [31] the freeze-out offset exceeds the shift for nearly all grains, with the 0.06 Å of [23] it is comparable with the shift at the mean grain size.
- A-02: microstructure shown for the extreme two rates only; grain-size equality for all four samples is not shown, nor is replicate pellet-to-pellet variation.
- A-05: decoupling of grains is shown by the final domain pattern [25], not during the transition.
- B-02: vortex counting rule for tilted and stripe-only grains, selection of grains, counts and error definitions are not given.
- B-04: "periodicity" is plotted in µm^-1 (Fig. S5) but used with the opposite sense in the text; factor 1.8, not 2.
- C-02, C-03, C-05: the exponent depends on ξ0, τ0 and the window as well as f(L); rounded-cutoff robustness and τ̃ = ξ̃^z are asserted.
- D-03, D-07, E-01, E-02, F-04: see the claim blocks.
- Fig. 3e legend reads "Meier et al., 2018" for a 2017 paper; Suppl. S5 cites "Fig. 3d" for a result in Fig. 3e; µbulk is printed as 0.58 where the stated exponents give 0.573; the arXiv preprint of [23] prints "≈ 0.29" for an expression that evaluates to 0.58.
- F-03 (Cannot Evaluate): the novelty claim needs a literature search beyond this review.

## 5. Concerns raised at intake

Not applicable (standard review; the intake question was not asked because the run was automated).

## 6. References

[23] Griffin et al. (C-001): supports the freeze-out formulation and the single-crystal exponent; it gives ξ0 ≈ 0.06 Å and, for YMnO3, a correlation length of about 2.2 µm at the crossover out of KZ scaling near 1 K/min, which the paper's dimensionless model does not use. [31] Meier et al. (C-002): supports 0.58 and anti-KZ behaviour in single crystals; reports a batch-to-batch spread up to a factor of four, batch dependence and annihilation at the slowest rates, none of which the paper discusses; its Fig. 3 puts the ErMnO3 single-crystal turn-around well above 10 K/min (the density still rises up to about 70 K/min), and it does not show anti-KZ behaviour of a polycrystal at 10 K/min. (The "huge spread" it mentions, from 1000 to 4, is the spread across the RMnO3 series; an earlier draft of this review described it as a spread within ErMnO3 and was corrected in Phase 7.) [25] Schultheiß et al. (C-003): supports confinement of the domain pattern by grains; reports strain-driven vortex annihilation in the same polycrystals. [24] (C-004) and [36] (C-005) were not opened; statements that rest on them (C-01, C-04, C-05) are marked unverified. [30] and the other references (C-006 to C-018) were not opened.

## 7. Methods

Sound: the isolation of cooling rate from microstructure; the size of the EBSD sample; the details of the supplement that make the model reproducible. Gaps: replicates, defined errors, counting rule and blinding for vortices; a mapping of model to experiment; atmosphere and thermocouple position; the time near Tc differing by 1000×; no data or code statement. Details in `05_methods.md`.

## 8. What would settle the open questions

1. The model parameters in physical units, fixed before comparing, with the curve for 10^-2 to 10^1 K/min (smallest set for I-1).
2. Cooling-rate series on polycrystals with at least two other mean grain sizes (a factor of 3 apart) and one narrow distribution (I-3).
3. At least three pellets per rate over six or more rates from 10^-3 to 10^2 K/min, error bars defined, and a stated fit with and without the 10 K/min point (I-2).
4. A simulation of a quench of a grain-structured XY or time-dependent Ginzburg-Landau model against Eq. (5) and against the per-grain average (I-4).
5. Counts per grain with orientation from EBSD and a blind repeat count (B-02).
6. Sample-to-furnace lag measurement, and stoichiometry of the slowest and fastest samples.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: an ensemble-finite-size extension of the KZM is established | established in part (a phenomenological model reproduced; not validated) |
| D-01: vortex density follows an apparent power law with an exponent about half the single-crystal one | established in part (nominal 0.25 against 0.58 without a stated uncertainty; 0.13 to 0.24 by my fits) |
| D-06: the reduced exponent emerges quantitatively from the measured grain-size distribution without fitting | established in part (the model can produce a weak exponent; no independent fixing of its scales) |
| F-01: finite-size effects reorganize KZ scaling into an emergent statistical regime governed by system-size heterogeneity | established in part (compatible with the data; the size distribution is not varied) |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Phase purity by XRD | 1 | Supported | none | High |
| A-02 | Microstructure unchanged across cooling rates | 2 | Partially Supported | Minor | Medium |
| A-03 | Grain-size distribution | 1 | Supported | none | Medium |
| A-04 | Random grain orientation | 1 | Supported | none | Medium |
| A-05 | Grains act as decoupled subsystems | 2 | Partially Supported | Minor | Medium |
| B-01 | Morphology versus cooling rate | 1 | Supported | none | Medium |
| B-02 | Vortex counting procedure | 2 | Partially Supported | Minor | Medium |
| B-03 | "Approximately 400%" increase of vortex density | 1 | Contradicted | Minor | High |
| B-04 | Stripe periodicity factor of two | 1 | Partially Supported | Minor | Medium |
| B-05 | Single-crystal KZ exponent of 0.58 | 1 | Supported | none | Medium |
| C-01 | The EFS-KZ extension (headline) | 2 | Partially Supported | Major | Medium |
| C-02 | Systematic reduction of the apparent exponent | 2 | Partially Supported | Minor | High |
| C-03 | Insensitivity to the sharpness of the cutoff | 2 | Unsupported | Minor | Medium |
| C-04 | Negligible finite-size shift of Tc | 1 | Contradicted | Minor | High |
| C-05 | Dynamical scaling unaffected by truncation | 2 | Unsupported | Minor | Low |
| D-01 | Exponent about half the single-crystal value (headline) | 2 | Partially Supported | Major | Medium |
| D-02 | The 10 K/min point attributed to anti-KZ behaviour | 2 | Unsupported | Major | Medium |
| D-03 | Weaker rate dependence than the single crystals | 2 | Partially Supported | Minor | Medium |
| D-04 | The model predicts µeff ≈ 0.25 over the accessible window | 2 | Unsupported | Major | Medium |
| D-05 | Data quantitatively consistent with 0.25 | 2 | Partially Supported | Major | Medium |
| D-06 | Prediction "without fitting" (headline) | 2 | Partially Supported | Major | Medium |
| D-07 | α = 12 sets the density scale | 1 | Unsupported | Minor | Medium |
| E-01 | Thermalization negligible | 2 | Partially Supported | Minor | Medium |
| E-02 | Fit of n against inverse stripe period | 2 | Unsupported | Minor | Medium |
| E-03 | Reduction of µ attributed primarily to finite size | 2 | Unsupported | Major | Medium |
| F-01 | Emergent statistical scaling regime (headline) | 2 | Partially Supported | Major | Medium |
| F-02 | Microstructure as a control parameter (headline) | 3 | Unsupported | Major | High |
| F-03 | Finite-size KZ in real materials is unexplored | 1 | Cannot Evaluate | Minor | Low |
| F-04 | Applicability to other systems | 1 | Unsupported | Minor | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | S. M. Griffin et al., Scaling behavior and beyond equilibrium in the hexagonal manganites, Phys. Rev. X 2, 041022 (2012) (read as arXiv:1204.3785) | full_text | confirmed |
| C-002 | Q. N. Meier et al., Global formation of topological defects in the multiferroic hexagonal manganites, Phys. Rev. X 7, 041014 (2017) (arXiv:1703.08321) | full_text | corrected |
| C-003 | J. Schultheiß et al., Confinement-driven inverse domain scaling in polycrystalline ErMnO3, Adv. Mater. 34, 2203449 (2022) (arXiv:2204.07979) | full_text | confirmed |
| C-004 | J. H. Luscombe, M. Luban, J. P. Reynolds, Finite-size scaling of the Glauber model of critical dynamics, Phys. Rev. E 53, 5852 (1996) | metadata | unverified |
| C-005 | V. L. Ginzburg, L. P. Pitaevskii, On the theory of superfluidity, Sov. Phys. JETP 7, 858 (1958) | none | unverified |
| C-006 | S. C. Chae, N. Lee, Y. Horibe, M. Tanimura, S. Mori, B. Gao, S. Carr, S.-W. Cheong, Direct observation of the proliferation of ferroelectric loop domains and vortex-antivortex pairs, Phys. Rev. Lett. 108, 167603 (2012) | metadata | unverified |
| C-007 | C.-W. Liu, A. Polkovnikov, A. W. Sandvik, Dynamic scaling at classical phase transitions approached through nonequilibrium quenching, Phys. Rev. B 89, 054307 (2014) | metadata | unverified |
| C-008 | A. Chandran, A. Erez, S. S. Gubser, S. L. Sondhi, Kibble-Zurek problem: Universality and the scaling limit, Phys. Rev. B 86, 064304 (2012) | metadata | unverified |
| C-009 | M. E. Fisher, M. N. Barber, Scaling theory for finite-size effects in the critical region, Phys. Rev. Lett. 28, 1516 (1972) | metadata | unverified |
| C-010 | R. Belrhiti-Nejjar, M. Zahn, P. Limelette, M. Haas, L. Feger, I. Monot-Laffez, N. Horny, D. Meier, F. Giovannelli, J. Schultheiss, G. F. Nataf, Domain-wall driven suppression of thermal conductivity in a ferroelectric polycrystal, Adv. Sci. 12, e06931 (2025) | metadata | unverified |
| C-011 | K. Binder, Finite size effects on phase transitions, Ferroelectrics 73, 43 (1987) | none | unverified |
| C-012 | K. A. Hunnestad, J. Schultheiss, A. C. Mathisen, I. Ushakov, C. Hatzoglou, A. T. J. van Helvoort, D. Meier, Quantitative mapping of chemical defects at charged grain boundaries in a ferroelectric oxide, Adv. Mater. 35, 2302543 (2023) | none | unverified |
| C-013 | K. Wolk, R. S. Dragland, E. Chavez Panduro, M. E. Hjelmstad, L. Richarz, Z. Yan, E. Bourret, K. A. Hunnestad, C. Tzschaschel, J. Schultheiss, D. Meier, Coexistence of multi-scale domains in ferroelectric polycrystals with non-uniform grain-size distributions, Matter 7, 3097 (2024) | none | unverified |
| C-014 | R. B. Bergmann, F. G. Shi, H. J. Queisser, J. Krinke, Formation of polycrystalline silicon with log-normal grain size distribution, Applied Surface Science 123-124, 376 (1998) | none | unverified |
| C-015 | M. Tomczyk, A. M. Senos, P. M. Vilarinho, I. M. Reaney, Origin of microcracking in YMnO3 ceramics, Scripta Materialia 66, 288 (2012) | none | unverified |
| C-016 | F. Xue, X. Y. Wang, Y. Shi, S.-W. Cheong, L.-Q. Chen, Strain-induced incommensurate phases in hexagonal manganites, Phys. Rev. B 96, 104109 (2017) | none | unverified |
| C-017 | Y. Pang, Y. Li, Z. Gao, X. Qian, X. Wang, J. Hong, P. Jiang, Thermal transport manipulated by vortex domain walls in bulk h-ErMnO3, Materials Today Physics 31, 100972 (2023) | none | unverified |
| C-018 | H. Satoh, T. Shoji, J. Iwasaki, N. Kamegashira, High-temperature enthalpy and heat capacity of ErMnO3, Thermochimica Acta 261, 47 (1995) | none | unverified |

## Appendix C: Limits of this review

- References [24] and [36] were not opened (statements resting on them are unverified); [30], [9], [10], [33], [34], [38]-[43] and the rest were not opened (C-006 to C-018, all unverified). Phase 1 record checks (Crossref) cover only the references for which an identifier could be supplied; the paper's background references [1]-[8], [11]-[21], [28], [29], [32], [35], [37], [40] are not relied on and have no entry.
- The PRX version of [23] was not opened; the arXiv preprint was read. The preprint prints "≈ 0.29" next to an expression that evaluates to 0.58.
- Values from Fig. 3e, S5 and S6b were read from plots (600 dpi crop for Fig. 3e, ±3%, re-read independently in Phase 7 with the same results); the ErMnO3 turn-around in Fig. 3 of [31] was read from a 300 dpi render; the error bars' meaning is not stated, so fits treat them as symmetric 1σ in log10 n, which is an assumption.
- The model was re-implemented from the supplement (dimensionless, ν = 0.672, z = 2, log-normal f with ⟨ln L⟩ = 2.60, σ = 0.44); the code is a scratch file and is not part of this review. The Phase 7 agent re-implemented the model independently and reproduced the local exponents, the predicted exponents for bulk lengths of 2.2, 8 and 12 µm, and the per-grain alternative; it could not reproduce an earlier estimate of the freeze-out offset in C-04, which was replaced. The molar volume used in the E-01 check is my estimate from lattice parameters, not a number from the paper.
- Raw PFM images, vortex counts, the EBSD data and the paper's solver were not available.
- The novelty claim (F-03) was not assessed beyond one general web search.
