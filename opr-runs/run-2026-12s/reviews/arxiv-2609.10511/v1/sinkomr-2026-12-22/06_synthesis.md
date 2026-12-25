# Review of "Hydrodynamic magnetotransport in a GaAs Corbino geometry"

| | |
|---|---|
| Paper | arXiv:2609.10511v1 (Levin et al.), with supplement |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2026-12-22 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.3 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.355 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures a large positive magnetoresistance, close to quadratic in B up to 0.2 T, in six GaAs Corbino devices of three outer radii from about 7-10 to 60 K, and analyses it with a finite-slip Stokes-Ohm model to extract a Gurzhi length and a second-harmonic relaxation rate. The size of the signal and its temperature and radius trends are clear and reproducible, and the model is solved correctly. The extraction is supported over a narrower range than presented: for the 11 and 12 um devices between about 10 and 40 K. Outside it, the paper's own parameters cannot produce the data (18 um, about 30-55 K) or an inversion reverses the reported trend (60 K). At low temperature the traces are not purely quadratic, the model ignores the field dependence of the viscosity that its own relaxation times imply, and agreement with Hall bars is partly built in by priors. No headline claim fails in every form.

**In plain language.** The resistance of small ring-shaped devices rises sharply in a magnetic field, and this is measured well. Much of that rise is expected from ordinary electron transport in this shape. The paper reads the remaining shortfall as a sign that the electrons flow like a viscous liquid. That reading is plausible at low temperature but has not been tested well enough, and some plotted quantities come from a fitted formula more than from the data.

## 2. What the paper establishes

- A positive magnetoresistance, close to quadratic in B, that falls with temperature and rises with outer radius (B-01, B-03, B-08), reproduced on two devices per radius (B-04). It is straight against B^2 at high temperature.
- The finite-slip solution of the Stokes-Ohm annulus problem is correct as mathematics; it reduces to the known no-slip result and to the Stokes limit, and slip has a large effect on it (C-01, C-02, C-04).
- With a stated rho0(T), ls = 4 um and alpha fitted up to 0.2 T, the 11 and 12 um data from 10 to 40 K lie below the Ohmic value by an amount a viscous model can describe with a residual rate near 2e11 s^-1, a slip length like that of Hall bars, and a T^2 term (D-05 to D-08 in the narrower form given below).
- Basic inputs are consistent (A-01, A-02).

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: The extracted quantities follow a formula where the data do not support them (D-03, D-04, D-05, D-06)

The model factor Phi cannot exceed 1, so alpha cannot exceed the Ohmic value for a given rho0(T). With Table I, the measured 18 um data exceed it by 1-7 % between about 30 and 55 K (the paper's own Fig. S3 shows this), yet Fig. 4a plots a Gurzhi length there. Fig. 4a also has points every 1 K from 7 K, including temperatures with no alpha in Fig. 3. Its curves are (vF/2) sqrt(tau2 tau_mr) with a T^2 rate to within 0.005 um, with a coefficient (Aee about 0.84) that matches neither Table I nor Fig. 4b; Fig. 4b points are exact T^2 laws reaching down to 4 K. Inverting alpha(T) directly (calculation by this review from the vector data of Fig. 3) gives, for 11 um, lG = 2.60, 1.77, 1.30, 1.00, 1.00, 1.37 um at 10-60 K; 12 um behaves alike. The total 1/tau2 rises roughly as T^2 up to 40 K (Aee about 0.6-0.9) and falls by 60 K. The reversal survives changes of ls to 3 um, rho0 by 5 % and alpha by 3 %; at high T Phi is close to 1 and lG is poorly determined. So a monotonic lG, a T^2 law and a collapse across radii are shown only for the smaller devices below about 40 K. Resolution: overlay the fitted model on Fig. 3, extract per temperature with uncertainties, and say how Fig. 4 was made.

#### I-2: The low-temperature response is not purely quadratic and the viscosity's field dependence is neglected (B-02, C-05)

In Fig. 2 the low-temperature traces curve upward in B^2: the local slope rises by about 30 % (11 and 12 um) and about 10 % (18 um) between low and high field, while high-temperature traces are straight. Table I gives 2 omega_c tau2 of about 4 at 10 K and 0.2 T. The dissipative viscosity then falls by 1/(1+(2 omega_c tau2)^2) [C-001], and the Corbino theory the paper cites neglects this only when lee is below the cyclotron radius [C-002]; here lee is about 14 um at 10 K and the radius 0.7 um at 0.2 T. Applying that factor gives a similar relative curvature but a coefficient about 1.7 times the measured one with Table I parameters. Inverting the low-field slopes instead moves lG at 10 K from 2.6-2.9 to 3.1-3.3 um. This estimate substitutes eta_xx(B) locally and ignores field effects on the slip condition. Resolution: fit alpha in smaller field windows and solve the model with eta_xx(B).

#### I-3: Priors carry much of the parameter determination and the Hall-bar agreement (D-02, D-10)

Aee is confined to 0.6-1 and two radii sit at 0.6 in Table I; the SM scan also confines lG(8 K), the quantity sought, to 2-3 um, and its fit RMS does not depend on ls (D-09); the phonon slope is scanned against the Corbino data, not taken from shown bulk data. The group's published Hall-bar fits span a wide range [C-005, C-006]. The Corbino data are compatible with Hall-bar values but do not independently confirm them. Resolution: relax the priors, report confidence regions, show the same-wafer Hall-bar data.

#### I-4: The attribution to a bulk viscous response is stronger than the evidence (E-01, E-02, E-03, E-04)

The signal is about 60-107 % of the Ohmic Corbino value, and above 30 K at least 83 %. The viscous information is only the shortfall, which depends on rho0(T) and could also arise from size or ballistic effects or contact regions; none is tested. The boundary term is never estimated, and the paper's own (lee/d)^2 scaling (invoked only for the Stokes regime) is not small at 10 K; the paper states that the full term is unavailable. The size ordering of the low-T shortfall (0.59, 0.63, 0.74 at 10 K) is compatible with the Stokes-Ohm picture. Resolution: a wider range of radii, a multiterminal or multi-Ra separation of boundary terms, and a ballistic comparison.

## 4. Minor and cosmetic points

- D-09: the accepted parameter region is set by the stated priors.
- B-06: a zero-field drop of about 28 ohm is far beyond the annulus or an estimated viscous contact drop, so it is not shown to be a Gurzhi effect.
- C-03: main-text "Ref. [1]", "[2]", "[3]" and "[3, 6, 18]" point to the wrong works; [41] has a placeholder URL; [40] and [42] are never cited in the main text.
- A-03: "almost two orders" holds against the sheet resistivity, not against the annulus at low T (300-800). B-07: Delta R/R0 is nearer 10^5 % than 10^4 %.
- A-04, A-05: I-V linearity and current independence are asserted without data.
- D-01: the Hall-bar origin of the Aee window is not shown.
- E-05, E-06: at high T the fitted response is essentially diffusive, and the measured ratio turns down above about 45 K.
- E-07: the data repository could not be reached from this run.
- The text mentions "our previous parametrization" and limits "requested for comparison", which a reader of this version cannot follow.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Levchenko and Schmalian [C-003] supports the no-slip limit. Alekseev [C-001] and Levchenko, Li and Andreev [C-002] state the field dependence that I-2 relies on. Levin 2025 [C-006] supports the slip-length comparison; Levin 2023 [C-005] supports the Aee scale only in part. Hui and Skinner [C-007], cited by number for the boundary theory, does not supply it. Raichev [C-004], the actual source, was read as an abstract only, so Gcorb, the potential-jump term and the (lee/d)^2 estimate were not checked against it; the review rests nothing on those formulae.

## 7. Methods

Sound: replication, a signal far above noise, cancellation of a field-independent contact term, consistent wafer parameters, a correct analytic solution. Gaps: two-terminal contacts with no field or current test; no overlay of model on data, no residuals or uncertainties; one fit window although low-T traces curve; field-independent viscosity; priors in place of shown bulk data.

## 8. What would settle the open questions

1. Overlay the Table I model on Fig. 3 and invert alpha(T) per temperature with uncertainties (I-1; there are no Critical findings).
2. Fit alpha over several field windows and include eta_xx(B) (I-2).
3. Show same-wafer Hall-bar rho(T) and fits; refit without priors (I-3).
4. Multiterminal or multi-radius devices to measure boundary terms; a ballistic/size-effect comparison (I-4).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: positive magnetoresistance | established |
| B-02: quadratic in B to 0.2 T | established in part |
| B-03: temperature and radius trends of alpha | established |
| C-02: slip shifts the crossover | established |
| D-05: monotonic lG(T) | established in part |
| D-06: T^2 electron-electron rate | established in part |
| D-07: residual rates | established |
| D-10: agreement with Hall bars | established in part |
| E-01: predominantly hydrodynamic response | established in part |
| E-02: boundary contribution is a correction | established in part |
| E-03: evidence for hydrodynamics | established in part |
| E-04: Corbino as a viscosity probe | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | wafer parameters | 1 | Supported | none | Medium |
| A-02 | large contact resistance | 1 | Supported | none | High |
| A-03 | size of the contact-to-bulk ratio | 1 | Partially Supported | Cosmetic | Medium |
| A-04 | linear I-V | 1 | Unsupported | Minor | Medium |
| A-05 | current independence of alpha | 1 | Unsupported | Minor | Medium |
| B-01 | positive magnetoresistance | 1 | Supported | none | High |
| B-02 | quadratic in B to 0.2 T | 2 | Partially Supported | Major | High |
| B-03 | temperature and radius trends of alpha | 1 | Supported | none | High |
| B-04 | two samples per radius | 1 | Supported | none | High |
| B-05 | nonmonotonic zero-field R | 1 | Supported | none | Medium |
| B-06 | zero-field drop attributed to Gurzhi effect | 2 | Unsupported | Minor | Medium |
| B-07 | relative magnetoresistance | 1 | Partially Supported | Cosmetic | High |
| B-08 | alpha against Rb | 1 | Supported | none | Medium |
| C-01 | finite-slip solution | 2 | Supported | none | Medium |
| C-02 | slip shifts the crossover | 1 | Supported | none | High |
| C-03 | misnumbered references | 1 | Partially Supported | Minor | High |
| C-04 | Stokes limit | 1 | Supported | none | High |
| C-05 | neglect of field dependence | 2 | Unsupported | Major | Medium |
| D-01 | Hall-bar constraint on Aee | 2 | Partially Supported | Minor | Medium |
| D-02 | bulk resistivity input | 2 | Partially Supported | Major | Medium |
| D-03 | Fig. 4a is not a point-by-point extraction | 2 | Contradicted | Major | High |
| D-04 | collapse of lG across radii | 2 | Unsupported | Major | High |
| D-05 | monotonic lG(T) | 2 | Partially Supported | Major | High |
| D-06 | T^2 electron-electron rate | 2 | Partially Supported | Major | High |
| D-07 | residual rates | 2 | Supported | none | Medium |
| D-08 | slip length against Hall bars | 2 | Supported | none | Medium |
| D-09 | constrained-fit stability | 2 | Partially Supported | Minor | High |
| D-10 | agreement with Hall bars | 2 | Partially Supported | Major | High |
| E-01 | predominantly hydrodynamic response | 2 | Partially Supported | Major | High |
| E-02 | boundary contribution is a correction | 2 | Partially Supported | Major | Medium |
| E-03 | evidence for hydrodynamics | 2 | Partially Supported | Major | Medium |
| E-04 | Corbino as a viscosity probe | 2 | Partially Supported | Major | Medium |
| E-05 | crossover regime | 2 | Partially Supported | Minor | High |
| E-06 | approach to diffusive limit | 2 | Partially Supported | Minor | High |
| E-07 | data availability | 1 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | P. S. Alekseev, Negative Magnetoresistance in Viscous Flow of Two-Dimensional Electrons, Phys. Rev. Lett. 117, 166601 (2016) | full_text | confirmed |
| C-002 | A. Levchenko, S. Li, A. V. Andreev, Hydrodynamic magnetoresistance in graphene Corbino devices, Phys. Rev. B 106, L201306 (2022) | full_text | confirmed |
| C-003 | A. Levchenko, J. Schmalian, Transport properties of strongly coupled electron-phonon liquids, Annals of Physics 419, 168218 (2020) | full_text | confirmed |
| C-004 | O. E. Raichev, Magnetohydrodynamic boundary conditions for the two-dimensional fermion gas, Phys. Rev. B 108, 125305 (2023) | abstract | confirmed |
| C-005 | A. D. Levin et al., Geometric engineering of viscous magnetotransport in a two-dimensional electron system, Phys. Rev. B 108, 115310 (2023) | full_text | confirmed |
| C-006 | A. D. Levin et al., Obstacle-induced Gurzhi effect and hydrodynamic electron flow in two-dimensional systems, Phys. Rev. B 111, 125302 (2025) | full_text | confirmed |
| C-007 | A. Hui, B. Skinner, Hydrodynamics of the electronic Fermi liquid: a pedagogical overview, J. Phys.: Condens. Matter 37, 363001 (2025) | full_text | confirmed |

## Appendix C: Limits of this review

- Raichev (2023) read as abstract only; its formulae were not checked.
- The Zenodo data set was not reachable; numbers come from the vector graphics of Figs. 2-4, not from the authors' data, and Fig. S3 was read by eye.
- The inversion assumes the paper's rho0(T), ls, ns and m* = 0.067 me.
- The eta_xx(B) estimate is a local substitution, not a re-solution of the boundary-value problem.
- Levin 2023 was read as arXiv v1, which may differ from the published table.
- References without printed identifiers were not record-checked.
