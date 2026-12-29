# Review of "Maxwell viscoelastic sintering kinetics of alumina at hot pressing"

| | |
|---|---|
| Paper | arXiv:2611.39771v2 |
| Notices on the paper | none found on the arXiv listing (checked 2026-12-26) |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports six isothermal hot-pressing runs on submicron alumina (1300, 1350, 1400 C; 47 and 80 MPa), grain measurements on polished samples, and a Maxwell-type sintering theory. The empirical kinetics hold as descriptions of these runs: below about 20 % porosity the densification rate goes roughly as porosity cubed, the rate at equal porosity rises as about the third power of axial stress, and the apparent activation energy changes from about 230 to about 900 kJ/mol between the two temperature intervals. The explanation offered for the last two does not hold. In the paper's own viscoelastic-plastic model, evaluated with its quoted critical resolved shear stress, plasticity does not raise the stress exponent at the experimental loads for dense-material exponents of 1.5 to 3; its activation-energy argument omits a term, and with that term included plastic flow cannot lower the activation energy. The statement that dislocation glide is not thermally activated is contradicted by published work. The most important reason for caution is that the mechanism was never compared quantitatively with the data.

**In plain language.** The researchers squeezed hot alumina powder and measured how fast the pores closed. The measured trends look reasonable. The proposed reason, that tiny regions around pores yield like a metal, does not follow from their own equations. The grain-size measurements also do not clearly show that grains stayed the same size.

## 2. What the paper establishes

- A porosity history reconstructed from punch descent with a correct derivation and a measured end point (B-02), on alpha-alumina powder (B-01), with dwell conditions as programmed (B-05).
- Along each run the rate varies close to porosity cubed, and porosity falls roughly as time to the power -1/2 (C-02, C-01).
- At equal porosity the rate rises with temperature and load (C-08), with two-point stress exponents of 2.96, 2.96 and 3.11 (C-04).
- The temperature dependence is not a single Arrhenius line (C-05); interval values are about 230 and 900 kJ/mol at both loads (C-06).
- The linear Maxwell sintering equations, the chord-method relations, the power-law hollow-sphere result, the macroscopic shear estimate and the elastic pore-surface stress recompute correctly (A-03, B-04, A-05, E-10, E-08).

## 3. Main problems

### 3.1 Critical

#### I-1: The low activation energy is not explained (E-07, E-05, E-04)

The rate in Eq. (5.16) is omega_c times phi, and phi depends on the critical resolved shear stress tau_c through Eq. (5.18) or (5.20). Eq. (5.23) differentiates omega_c only. With the phi term, Q = Q_shear + (n - n_app) R T^2 d ln(tau_c)/dT, where n_app >= n is the model's apparent stress exponent (isostatic or uniaxial). If tau_c falls with temperature, as the paper assumes, Q >= Q_shear: plasticity raises the activation energy in this model. The other routes offered are non-thermal processes: particle fracture, not observed here, and athermal glide, which rests on a statement that conflicts with kink-pair controlled, strongly temperature-dependent slip in sapphire from 200 to 1800 C [C-001]. The measured value of about 230 +/- 60 kJ/mol is left without a supported cause. Resolution: recompute Q from the full rate, and test for temperature error and microstructure differences with repeat runs.

### 3.2 Major

#### I-2: Plasticity is not shown to raise the exponent at the stated conditions (E-06)

With tau_c = 60 MPa, Eq. (C10) places the onset of plastic flow at 109-129 MPa isostatic pressure for n = 2-3 and porosity 0.1 (133-164 MPa axial). At 47 MPa there is no plastic zone for any n >= 1 up to 50 % porosity, and at 5-20 % porosity the two-load exponent stays equal to n for n = 1.5-3. It approaches 3 from n = 1.5-2 only if tau_c is near 20 MPa, and then depends on porosity. The paper's 60 MPa pore-surface stress is the elastic value at p = 80 MPa (E-08); die pressing gives p = 73 MPa (43 MPa for the 47 MPa runs), and power-law relaxation lowers the peak further. The paper's appeal to non-spherical pores is not part of the model. Resolution: an independent CRSS at 1300-1400 C and a model curve against Fig. 13.

#### I-3: Grain growth is not excluded, and porosity may not act alone (D-01, D-02, D-03, E-02)

Table 5 has <C> at 60 min above that at 15 min in four of five series, by 10-70 %, and the 60 min micrographs below are visibly coarser than the earlier ones; the trend is not monotonic (values fall again at 120 min) and there is one sample per point. Growth would matter: with a grain-size exponent of -2 to -3, a 1.5-fold growth lowers the rate 2.3-3.4 times, against a 23-fold drop of the cubic law from 20 % to 7 % porosity. So the cube is a correlation along each run, not an isolated porosity law, and its attribution to sliding is untested. Rough intercept counts on three 60 min panels of Fig. 7 give 1.1-1.4 um, about twice the tabulated chord lengths (about +/-30 %; the 15 and 30 min panels are closer, within a factor of 1.4). The analysed fields may differ from those shown; chord counts would settle it.

![Fig. 7 panels](figures/fig7_30min_vs_60min.jpg)

*Top: 1300 C, 80 MPa at 30 min (panel f, tabulated <C> = 0.498 um) and 60 min (panel g, 0.598 um). Bottom: 1400 C, 80 MPa at 15 min (p, 0.554 um) and 60 min (r, 0.612 um). All scale bars are 2 um. The visible coarsening is the point. From Fig. 7 of Gusarov et al., arXiv:2611.39771v2; panels cropped and rearranged for comment.*

#### I-4: Mechanism assignment is not tested (E-01, E-03)

No measurement separates grain-boundary sliding from the alternatives. The paper notes that climb-accommodated sliding gives n = 2 and cannot explain its n = 3; the mixture offered instead has no rate law. Resolution: grain-size exponent, more stress levels, direct evidence of sliding.

#### I-5: The framework is not shown for arbitrary load (A-01)

The linear isotropic law is general. The porous nonlinear and plastic relations are solved for external pressure only, the uniaxial versions combine them with a linear-theory shear term, and no second stress state is tested.

## 4. Minor and cosmetic points

- Rate and w are per minute, not s^-1: Table 4, Figs. 6, 13, 14 are 60 times too large as labelled (C-03). Exponents and Q are unaffected. Anyone reusing w should divide by 60.
- Q uncertainty is +/-60-64 kJ/mol, not 10 % (C-07).
- Table 1 says no samples at 47 MPa/1350 C although that run has data; Fig. 7 row "1350 C 47 MPa" looks like the 1400 C series (B-06).
- Eq. (5.15) and the exponential-decay conclusion do not apply in the measured porosity range (A-06).
- Thermodynamic condition on W should read sigma:D:W:sigma >= 0 (A-02); "exact at any density" overstates Eq. (2.24) (A-04).
- Blank-run curve not shown (B-03); aligned-grain statement has no statistics (D-04).
- 894-931 kJ/mol exceeds the quoted lattice-diffusion range (E-09); "several processes" is one reading (E-11).
- Spark plasma sintering studies described as hot pressing (F-01, F-02); [12], [13] attribution and the 60 MPa value not checkable (F-03, F-04); "1 mm" grain size is probably 1 um (F-05); the literature gap was not searched (F-06).
- Fig. 6 caption says quadratic, means cubic (C-09). Table 5 gives 0.466 um where Figs. 11b, 12a plot about 0.427 um. "X2c" and "0.4 to 0.6 mm" on p. 22.

## 6. References

One source the review brought in was read in full and contradicts the athermal-glide statement [C-001]. Abstracts were read for Mendelson's intercept relation [C-002] and for [30], [31], [16], [14]: [16] supports the paper's use in part; [30] and [31] could not settle the exponent ranges or the 60 MPa value. [8], [15], [32], [33], [34] and [11]-[13] were confirmed as records only; what the paper attributes to them is unverified. All identifiers checked matched except [24], which the registry used does not hold.

## 7. Methods

Sound: dilatometric reconstruction with a blank correction and independent end porosity; a clear tracing workflow; correct stereology and hollow-sphere algebra. Gaps: one run per condition, two loads, no fit or differentiation details, no temperature calibration, no grain counts, no model-to-data comparison, data on request only.

## 8. What would settle the open questions

Smallest set for the Critical finding: (1) recompute Q in the plasticity model including phi(T); (2) repeat the 1300 and 1350 C runs with a calibrated temperature.

Then: (3) solve Eq. (5.20) at 47 and 80 MPa with a measured CRSS; (4) load-jump tests at fixed porosity, with three or more stresses; (5) grain statistics over several fields and samples with counts; (6) correct units, Table 1 and Fig. 7 labels, and deposit d(t).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: Maxwell framework for arbitrary load | established in part |
| C-01: porosity decays as t^-1/2 | established |
| C-02: rate proportional to porosity cubed | established |
| C-04: stress exponent about 3, independent of T | established |
| C-06: Q from 230 to 900 kJ/mol, independent of pressure | established |
| D-01: no grain growth | established in part |
| D-03: porosity is the principal parameter | established in part |
| E-01: consistent with grain-boundary sliding | established in part |
| E-02: porosity law related to sliding | established in part |
| E-03: n = 3 from combined accommodation | established in part |
| E-05: low Q from non-thermal glide | not established |
| E-06: plasticity explains raised n | established in part |
| E-07: plasticity explains low Q | contradicted |

The four "established" kinetic claims are empirical descriptions of one run per condition.

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Framework for arbitrary load | 2 | Partially Supported | Major | Medium |
| A-02 | Thermodynamic restriction on W | 1 | Partially Supported | Minor | High |
| A-03 | Linear kinetic equations | 1 | Supported |  | High |
| A-04 | Shear rate at any density | 1 | Partially Supported | Minor | High |
| A-05 | Same exponent in shear and isotropic compression | 1 | Supported |  | High |
| A-06 | Low-porosity limit of the nonlinear model | 2 | Contradicted | Minor | High |
| B-01 | Powder is alpha alumina | 1 | Supported |  | Medium |
| B-02 | Porosity from punch descent | 1 | Supported |  | High |
| B-03 | Blank punch correction negligible | 1 | Cannot Evaluate | Minor | High |
| B-04 | Chord method relations | 1 | Supported |  | High |
| B-05 | Dwell temperature and time | 1 | Supported |  | Medium |
| B-06 | Sample list | 1 | Contradicted | Minor | High |
| C-01 | Porosity decays as t^-1/2 | 2 | Supported |  | Medium |
| C-02 | Rate proportional to porosity cubed | 2 | Supported |  | Medium |
| C-03 | Units of the rate factor | 1 | Contradicted | Minor | High |
| C-04 | Stress exponent about 3 | 2 | Supported |  | Medium |
| C-05 | Non-Arrhenius rate | 2 | Supported |  | Medium |
| C-06 | Apparent activation energy | 2 | Supported |  | Medium |
| C-07 | Uncertainty of Q | 1 | Contradicted | Minor | High |
| C-08 | w rises with T and load | 1 | Supported |  | High |
| C-09 | Fig. 6 caption | 1 | Contradicted | Cosmetic | High |
| D-01 | No grain growth | 2 | Partially Supported | Major | Medium |
| D-02 | Table of chord lengths | 2 | Partially Supported | Major | Medium |
| D-03 | Porosity as the only structural variable | 2 | Partially Supported | Major | Medium |
| D-04 | Aligned elongated grains | 1 | Unsupported | Minor | Medium |
| E-01 | Consistency with grain-boundary sliding | 2 | Partially Supported | Major | Medium |
| E-02 | Porosity cubed attributed to sliding | 2 | Partially Supported | Major | Medium |
| E-03 | n = 3 from combined accommodation | 2 | Partially Supported | Major | Medium |
| E-04 | Glide said to be athermal | 1 | Contradicted | Major | High |
| E-05 | Low Q from non-thermal glide | 3 | Unsupported | Critical | High |
| E-06 | Plasticity and the stress exponent | 2 | Partially Supported | Major | High |
| E-07 | Plasticity and the low activation energy | 3 | Contradicted | Critical | High |
| E-08 | Shear stress at a pore | 1 | Supported |  | High |
| E-09 | Upper Q and lattice diffusion | 2 | Partially Supported | Minor | Medium |
| E-10 | Macroscopic shear stress | 1 | Supported |  | High |
| E-11 | Several competing processes | 2 | Partially Supported | Minor | Medium |
| F-01 | Boldin et al. values | 1 | Partially Supported | Minor | Medium |
| F-02 | Field-assisted studies called hot pressing | 1 | Partially Supported | Minor | Medium |
| F-03 | Attribution to [12], [13] | 1 | Cannot Evaluate | Minor | Low |
| F-04 | CRSS of 60 MPa | 2 | Cannot Evaluate | Minor | Low |
| F-05 | Grain size in Clarisse et al. | 1 | Cannot Evaluate | Cosmetic | Medium |
| F-06 | Gap at 1300-1400 C | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Castillo-Rodriguez et al., kink-pair analysis of slip in sapphire, arXiv:2402.04016 | full text | confirmed |
| C-002 | Mendelson, J. Am. Ceram. Soc. 52 (1969) | abstract | confirmed |
| C-003 | [30] Cannon et al. 1980 | abstract | confirmed |
| C-004 | [31] Heuer et al. 1980 | abstract | confirmed |
| C-005 | [16] Boldin et al. 2022 | abstract | confirmed |
| C-006 | [14] Aman et al. 2011 | abstract | confirmed |
| C-007 | [33] Clarisse et al. 1999 | metadata | unverified |
| C-008 | [32] Chokshi 1990 | metadata | unverified |
| C-009 | [34] Ruano et al. 2003 | metadata | unverified |
| C-010 | [15] Antou et al. 2015 | metadata | unverified |
| C-011 | [8] Harmer and Brook 1980 | metadata | unverified |
| C-012 | [13] Santanach et al. 2011 | metadata | unverified |
| C-013 | [12] Langer et al. 2009 | metadata | unverified |
| C-014 | [11] Bernard-Granger and Guizard 2009 | metadata | unverified |

## Appendix C: Limits of this review

- Publisher and several repository hosts were blocked or returned errors, so most cited works were reached as abstracts or records only; see the reference files.
- No raw punch data were available. Values from Figs. 5-7 were read from the embedded images; slopes carry about +/-0.05-0.3 and grain intercepts about +/-30 %.
- The intercept counts on Fig. 7 are by eye. Phase 7 first withdrew the disagreement using a panel width of 3.38 um; the scale bar gives 6.8 um, so it was restored after Phase 7 (see the verification log).
- Model evaluations use the paper's equations with n and tau_c scanned; the paper does not state which n it has in mind for the plasticity model.
- No systematic literature search for the novelty or gap statement.
