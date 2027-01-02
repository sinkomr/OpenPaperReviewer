# Review of "Anomalous Phase-Coherence Scaling in a Quantum-Critical Dirac Semimetal"

| | |
|---|---|
| Paper | arXiv:2605.07085v1 (journal reference J. Phys. Soc. Jpn. 95, 063703; published version not opened) |
| Notices on the paper | none found on arXiv or in the Crossref record; publisher page not reachable |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper measures low-field magnetoconductivity of pressurized α-(BEDT-TTF)2I3 from 1.05 to 1.7 GPa, fits the zero-field cusp with the Hikami–Larkin–Nagaoka (HLN) formula, and reports that the dephasing exponent p falls from about 1/2 to about 0.3 as charge order is approached, while the coherence length Lφ stays at 700–800 nm. It reads this as quantum-critical Dirac dephasing and as support for a nearly gapless transition. The cusp data are clear and extend across the transition, and with one common fitting procedure the effective exponent does fall. The interpretation is not established. The main reasons are that no ordinary cause of a small effective exponent is tested, no quantum-critical regime or critical prediction is shown, and a surviving cusp cannot show that the bulk transition is gapless. The numbers themselves are also less firm than stated: Lφ and p depend strongly on a fit window that is not given (refitting the paper's own plotted points gives p from about 0.4 to 1.1 at 1.25–1.3 GPa), and diffusive transport, which the HLN formula assumes, is not shown.

**In plain language.** The team measured how the electrical conduction of an organic crystal under pressure changes in a weak magnetic field. There is a real, sharp feature, present on both sides of a change from a conducting to an insulating state. The numbers drawn from it depend on how the curve is fitted, and the data are also consistent with a simple picture in which only a shrinking part of the crystal conducts.

## 2. What the paper establishes

- Magnetotransport data over 1.05–1.7 GPa (A-01).
- A sharp low-field WAL-like cusp in ρxx, absent in ρxy (A-02, A-03), that persists to pressures on the charge-ordered side (D-06) without reversing sign (E-01).
- With one fitting procedure, a lower effective exponent at lower pressure (C-05, in part) and a fitted length that varies little with pressure at fixed window (C-06, in part).
- A fine pressure series across the transition, with σxx obtained from both resistivity components, is a sound design.

## 3. Main problems

### 3.1 Critical

#### I-1: No evidence for a new critical scattering channel or a quantum-critical fan (D-03, D-04, D-01, D-05, F-05, F-06)

p stays near 0.3 from 1.15 to 1.05 GPa, where σxx is 5000 times lower than at 1.5 GPa: a step, not a fan around Pc, and no crossover temperatures or scaling are shown. Ordinary causes of a small effective exponent are not tested: narrow percolating paths (quasi-1D dephasing gives p = 1/3), saturation by magnetic impurities [C-013], electron heating, and fit bias. The theory cited for a suppressed p does not contain it: refs. 4 and 5 do not treat dephasing [C-001, C-002], and refs. 28 and 29 concern spin and boson models [C-007, C-008]. The interplay with spin–orbit coupling and the "unique platform" statement rest on these.

#### I-2: Persistence of the cusp does not show a gapless or continuous transition (D-07, D-02, E-02, E-03, E-04)

From 1.5 to 1.05 GPa, α falls by 3×10³ and σxx by about 5×10³, while the relative cusp height stays at about 9–35% and Lφ changes little. This is what a conducting fraction f of unchanged local properties gives (σ = fσm, Δσ = fΔσm, so α ∝ f). Lφ probes only the paths that conduct, so it cannot exclude coexistence or show homogeneity, and "no suppression of quantum interference" is at odds with the fall of α. The authors' earlier preprint reports gaps of about 12 K and 8 K at 1.05 and 1.15 GPa [C-004], far above 0.5 K; Liu et al. report a first-order charge-ordering transition with likely coexistence near Pc [C-010]; ref. 31 finds massive Dirac fermions just below Pc [C-009]. Ref. 18, cited as having demonstrated a gapless transition at 1.2 GPa, is a theoretical suggestion with measurements on a thin crystal on a substrate [C-003]. Whether conduction is through domains, walls or edges is a hypothesis; a bulk-like volume fraction of 100% at 1.05 GPa, shown by a local probe, would refute it.

### 3.2 Major

#### I-3: Lφ and the exponent are only effective, window-dependent values (B-03, C-01, C-03, C-06, C-05, C-02)

No fit window, background model or uncertainty is given. The plotted HLN curves fall below the data at higher field, at 0.5 K and 1.2–1.3 GPa by 30–35% of the cusp height at 0.1 T and 57–65% at 0.2 T. The reviewer extracted the points of Fig. 2b–g from the PDF and refitted them (methods Topic 2): at 1.25–1.3 GPa p is 0.4–0.5 for |B| < 0.02 T, 0.58 for 0.04 T, 0.8 for 0.07 T and 1.1 for 0.1 T; Lφ at 0.5 K ranges from about 360 to 1200 nm. The lower exponent at 1.1–1.15 GPa survives for windows of 0.04 T and more, but its value does not. Each power law rests on three or four temperatures spanning a factor of at most 3.6. Separately, vF = 4.5×10⁴ m/s and τtr = 7×10⁻¹¹ s (p. 9) give l = 3.15 µm, against Lφ ≈ 0.7 µm; a diffusive formula needs l ≪ Lφ, so either this τtr is wrong (F-01) or the formula does not apply. What survives is a comparison of effective values at a common fitting procedure (B-03, C-05, C-06).

![Data of Fig. 2d with the published curve and a refit, and p against fit window](figures/fig2_refit.png)

*Left: the black points leave the red curve above about 0.04 T. Right: p depends on the window; the ordering of pressures largely survives. Redrawn from the vector data of Fig. 2 of Nakamichi et al., arXiv:2605.07085v1; refits and the right panel are the reviewer's.*

Resolution: raw data, a stated window and background, p and Lφ against both, error bars, more temperatures, and a measured mean free path.

#### I-4: Conventional dephasing at high pressure is shown only as consistency (C-04)

With the authors' fit p is consistent with the 2D electron–electron value, as p. 6 says. That is the only evidence: p depends on the fit (I-3), and diffusive transport is not shown. The magnitude of τφ is not compared with the electron–electron prediction.

#### I-5: Model choice: dimensionality (B-01, A-05)

The paper suggests 3D WAL from a field-direction-independent cusp (data not shown; ref. 21 does not call it WAL [C-004]), then uses a 2D formula and 2D exponents. A small α does not show 2D confinement.

#### I-6: α does not validate the analysis (B-06, B-05)

In Fig. 1e α is linear in σxx with α = 0 near 27 Ω⁻¹cm⁻¹, not proportional. Across pressures the proportionality in Fig. 3c concerns the cusp height, not the width that gives Lφ.

#### I-7: Further statements to narrow (E-02, E-03, E-04, D-01, D-05, F-05, F-06)

The interference amplitude is suppressed by three decades, so "no suppression of quantum interference" holds only for Lφ and the sign of the response. The homogeneity and no-coexistence arguments are covered in I-2; the cited theory and the outlook claims in I-1.

## 4. Minor and cosmetic points

- A-05: 3D WAL is asserted without data; the paper does not build on it.
- B-05: in Fig. 1e α is linear in σxx with α = 0 near 27 Ω⁻¹cm⁻¹, not proportional.
- F-01, F-02: ref. 36 gives a zero-Landau-level lifetime in a field at 0.1 K, not a zero-field transport time [C-005]; only the side estimate of E_SO uses it.
- The authors' ref. 15 calls the spin–orbit effect on the electronic structure negligible [C-011]; the paper does not discuss this (F-04).
- A-04: the cited ref. 21 preprint does not identify the earlier low-field term as WAL; ref. 15 does report WAL [C-011].
- B-02: the SOC energy is sourced [C-006]; the scattering-time condition is inferred.
- B-04: that Lφ is a lower limit is not shown.
- C-07: α falls by about 3.5 decades, not four.
- F-03: ħ/τφ is 0.07–0.19 meV, not 0.1–0.3 meV, and bounds a rate.
- F-04: dominance of SOC over valley and Berry-phase effects is not shown.
- F-07: the anomalous Hall scaling is unpublished and cannot be evaluated.
- Fig. 4c gives p = 0.37 at 1.2 GPa, not 0.3 (C-05). Fig. 1d gives 650 nm, not 700 nm (C-01).
- Symmetrization of the data is not mentioned.

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Support their use: 15, 24 (energy scale), 31, 34. In part: 18, 21. Do not support the statement: 4, 5, 28, 29, 36 (as a transport time). Relevant and uncited: Liu et al., PRL 116, 226401 (2016). Refs. 19, 20, 22, 23, 27, 30 and 35 were not opened; no finding rests on them. All sources read were arXiv preprints; published versions were not opened.

## 7. Methods

Sound: tensor inversion, a pressure series across the transition, clearly resolved cusps. Gaps: fit window and background (the largest), narrow temperature range, no uncertainties, no check of the diffusive condition, no tests that separate the alternatives, no data statement (05_methods).

## 8. What would settle the open questions

Smallest set for the Critical findings: (2) and (3), with (1).

1. Release ρxx(B) and ρxy(B); show p and Lφ against fit window and background model, with errors.
2. Measure Lφ(T) over at least a decade, with a current-independence test.
3. Measure ρ(T) activation and hysteresis across 1.05–1.25 GPa, and a local probe of the conducting or Dirac volume fraction.
4. Field-angle dependence of the cusp.
5. An in-plane mean free path at the measured pressures.
6. A calculated τφ(T) for the proposed quantum critical point.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-03: HLN gives Lφ reliably | established in part |
| C-03: p close to 0.5–0.55 at high pressure | established in part |
| C-04: diffusive electron–electron dephasing | established in part |
| C-05: p suppressed to about 0.3 | established in part |
| C-06: Lφ 700–800 nm, weak pressure dependence | established in part |
| D-03: nontrivial scattering from Dirac criticality | not established |
| D-04: quantum-critical V-shaped regime | not established |
| D-07: gapless or nearly gapless transition | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | were measured over a pressure range of 1.05 GPa to 1.7 GPa and… | 1 | Supported | none | High |
| A-02 | exhibits a cusp-like feature in the vicinity of zero magnetic field… | 1 | Supported | none | High |
| A-03 | no corresponding anomaly is observed in ρ xy within the same field… | 1 | Supported | none | Medium |
| A-04 | This WAL-like behavior of the magnetoresistance is in good agreement… | 1 | Partially Supported | Minor | Medium |
| A-05 | This anisotropy-independent behavior suggests the emergence of 3D WAL… | 2 | Unsupported | Minor | High |
| B-01 | with a small prefactor α < 1 as shown in Fig. 1(d), suggests that the… | 2 | Unsupported | Major | High |
| B-02 | This condition is expected to hold in this system at temperatures… | 2 | Partially Supported | Minor | Medium |
| B-03 | the low-field magnetoconductivity is well described by the HLN… | 2 | Partially Supported | Major | Medium |
| B-04 | Thus, the obtained L ϕ likely provides a lower limit for the true… | 2 | Unsupported | Minor | Medium |
| B-05 | The observed scaling relationship α ∝ σ xx (0) in Fig. 1(e) suggests… | 2 | Contradicted | Minor | High |
| B-06 | as shown in Fig. 3(c) demonstrates the validity of evaluating Lϕ . | 2 | Unsupported | Major | High |
| C-01 | The phase coherence length reaches approximately 700 nm at 0.5 K,… | 2 | Partially Supported | Major | High |
| C-02 | Lϕ at each pressure follows a power-law Lϕ ∝ T −p . | 2 | Partially Supported | Major | High |
| C-03 | In the high-pressure Dirac semimetal regime, the exponent p shown in… | 2 | Partially Supported | Major | High |
| C-04 | characteristic of electron–electron scattering in diffusive… | 2 | Partially Supported | Major | Medium |
| C-05 | As pressure decreases to Pc , a pronounced suppression of p is… | 3 | Partially Supported | Major | High |
| C-06 | Lϕ remains as large as 700–800 nm at 0.5 K and shows little pressure… | 2 | Partially Supported | Major | High |
| C-07 | The value of α decreases by approximately four orders of magnitude… | 1 | Partially Supported | Cosmetic | High |
| D-01 | In contrast, theory predicts that massless Dirac fermions can… | 3 | Unsupported | Major | High |
| D-02 | we have demonstrated that this system undergoes a quantum phase… | 3 | Contradicted | Major | High |
| D-03 | This anomalous scaling suggests nontrivial inelastic scattering… | 3 | Unsupported | Critical | High |
| D-04 | Near Pc , a quantum-critical V-shaped regime emerges, where anomalous… | 3 | Unsupported | Critical | High |
| D-05 | In the related quantum-critical V-shaped regime extending to finite… | 3 | Unsupported | Major | High |
| D-06 | WAL behavior is observed even in the charge-ordered phase, where the… | 2 | Supported | none | Medium |
| D-07 | The persistence of WAL across the transition supports a gapless or… | 3 | Unsupported | Critical | High |
| E-01 | our magnetotransport results show that WAL persists continuously… | 2 | Supported | none | High |
| E-02 | with no sign of reversal or suppression of quantum interference. | 2 | Partially Supported | Major | High |
| E-03 | which remains nearly pressure-independent, indicates electronic… | 2 | Unsupported | Major | High |
| E-04 | The absence of such a suppression rules out any macroscopic phase… | 3 | Unsupported | Major | High |
| F-01 | and the transport scattering time τtr ∼ 7 × 10−11 s. | 2 | Unsupported | Minor | High |
| F-02 | These values yield D ∼ 0.07–0.15 m2 /s and a phase coherence time τϕ… | 2 | Unsupported | Minor | High |
| F-03 | we obtain a lower limit for the spin–orbit scattering energy scale of… | 2 | Partially Supported | Minor | High |
| F-04 | The SOC in the present system is not a negligible perturbation but… | 2 | Partially Supported | Minor | Medium |
| F-05 | this points to an intrinsic interplay between the critical Dirac… | 3 | Unsupported | Major | High |
| F-06 | These findings establish α-(BEDT-TTF)2 I3 as a unique platform for… | 3 | Unsupported | Major | Medium |
| F-07 | anomalous Hall transport in the same system exhibits an… | 2 | Cannot Evaluate | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | I. F. Herbut, V. Juričić, O. Vafek, Relativistic Mott criticality in graphene, Phys. Rev. B 80, 075432 (2009) | full_text | confirmed |
| C-002 | D. T. Son, Quantum critical point in graphene approached in the limit of infinitely strong Coulomb interaction, Phys. Rev. B 75, 235423 (2007) | full_text | confirmed |
| C-003 | Y. Unozawa et al., Quantum Phase Transition in Organic Massless Dirac Fermion System α-(BEDT-TTF)2I3 under pressure, J. Phys. Soc. Jpn. 89, 123702 (2020) | full_text | confirmed |
| C-004 | R. Kobara et al., Universal Behavior of Magnetoresistance in Organic Dirac Electron Systems, J. Phys. Soc. Jpn. 89, 113703 (2020) | full_text | confirmed |
| C-005 | A. Mori et al., Narrow Zero Mode in Organic Massless Dirac Electron System α-(BEDT-TTF)2I3, J. Phys. Soc. Jpn. 91, 045001 (2022) | full_text | confirmed |
| C-006 | S. M. Winter, K. Riedl, R. Valentí, Importance of spin-orbit coupling in layered organic salts, Phys. Rev. B 95, 060404 (2017) | full_text | confirmed |
| C-007 | I. Frérot, T. Roscilde, Reconstructing the quantum critical fan of strongly correlated systems using quantum correlations, Nat. Commun. 10, 577 (2019) | full_text | confirmed |
| C-008 | H. Yu, S. Chakravarty, Quantum critical fans from critical lines at zero temperature, Phys. Rev. B 108, 155143 (2023) | full_text | confirmed |
| C-009 | K. Yoshimura, M. Sato, T. Osada, Experimental Confirmation of Massive Dirac Fermions in Weak Charge-Ordering State in α-(BEDT-TTF)2I3, J. Phys. Soc. Jpn. 90, 033701 (2021) | full_text | confirmed |
| C-010 | D. Liu et al., Insulating Nature of Strongly Correlated Massless Dirac Fermions in an Organic Crystal, Phys. Rev. Lett. 116, 226401 (2016) | full_text | confirmed |
| C-011 | N. Tajima et al., Evidence for Three-dimensional Dirac Semimetal State in Strongly Correlated Organic Quasi-Two-dimensional Material, J. Phys. Soc. Jpn. 92, 123702 (2023) | full_text | confirmed |
| C-012 | H.-Z. Lu, J. Shi, S.-Q. Shen, Competition between Weak Localization and Antilocalization in Topological Surface States, Phys. Rev. Lett. 107, 076801 (2011) | full_text | confirmed |
| C-013 | F. Pierre et al., Dephasing of Electrons in Mesoscopic Metal Wires, Phys. Rev. B 68, 085413 (2003) | full_text | confirmed |

## Appendix C: Limits of this review

- The published version and publisher page were not opened.
- The refits use points extracted from the figures, not raw data; 1.5 and 1.05 GPa were not refitted; the quoted ± on p are fit errors from few points.
- All outside sources were read as arXiv preprints.
- The refitted values at 1.2 GPa depend on how the zero-field value is set (05_methods, Topic 2).
- Refs. 19, 20, 22, 23, 27, 30, 35 were not opened; the exponents 1/2 and 3/4 are used as the paper states them, and no finding rests on those references.
- The analysis of a conducting fraction is a hypothesis that the data permit; it is not demonstrated.
