# Review of "Gate-tunable weak localization and magnetoconductance in La-doped SrSnO3 thin-film devices"

| | |
|---|---|
| Paper | arXiv:2611.37817, v1 (27 Nov 2026) |
| Notices on the paper | none found (arXiv abstract page checked on 2026-12-12) |
| Review | standard; 2026-12-12 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.1.0 |
| Model | Claude Opus 5.5 (claude-opus-5-5); effort: medium |
| Tool | Claude Code 2.1.346 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports that Al2O3 capping raises the carrier density and mobility of a 15 nm La:SrSnO3 film, and that the capped channel shows weak localization (WL). Its coherence length is 23-112 nm between 20 and 1.7 K, the WL scales with the perpendicular field, and a top gate tunes it. The paper then infers electron-electron dephasing, D'yakonov-Perel spin relaxation and gate-enhanced spin-orbit coupling. The observations hold: capping effect, WL, perpendicular-field scaling, gate tuning. The mechanistic inferences do not hold as stated. Read through the paper's own Eq. (9), the reported spin-orbit lengths imply a slightly weaker, not stronger, Rashba coupling at positive gate. The gate dependence of the coherence length (constant tau_phi, Lphi proportional to sigma^(1/2)) does not follow the AAK form the paper fits. The DP evidence is in supplementary material that is not available. The single most important reason is that the fitted spin-orbit parameters put the system in the antilocalization regime, while the data shown, and the excluded window below 0.1 T, do not show antilocalization. So the spin-orbit parameters on which the spin conclusions rest are themselves in question.

**In plain language.** The authors made a thin oxide semiconductor film and showed that its electrical resistance responds to a magnetic field the way quantum interference of electrons predicts, and that a gate voltage changes this. Those measurements look sound. From fits to the data they then argue which processes destroy the electrons' quantum coherence and how the electron spin relaxes. Several of these conclusions do not follow from the numbers they report, and one runs against them. Key supporting figures are in a supplement that is not available.

## 2. What the paper establishes

- **Capping raises density and mobility in this sample (A-08, A-02, A-03, A-05, A-07).** The same sample before and after ALD shows n2D up 62% and mu_H up 67% at room temperature. The Hall, mobility and resistivity values are mutually consistent when recomputed.
- **WL at low temperature (B-01, B-02).** Fig. 3(a) shows a large, cusp-like positive magnetoconductance that grows on cooling and vanishes above about 100 K. Classical and Zeeman/EEI contributions have the wrong sign or size to explain it.
- **Quasi-2D, perpendicular-field-controlled coherent transport (C-01, C-02, C-03).** Curves at five tilt angles collapse onto the perpendicular field below about 1 T, and Lphi exceeds the film thickness. These are two independent indications.
- **Gate tuning of WL (D-01, D-02, D-04).** In a separate device, the 4 T magnetoconductance roughly doubles from 0 to 4 V. Lphi grows from about 48 to 68 nm, exactly as sqrt(D) with tau_phi constant.
- **Sound practice.** The paper explicitly sets aside low-temperature data from the high-resistance uncapped channel because of lock-in loading and out-of-phase artefacts (A-10). The fit window avoids classical MR (B-03). Literature numbers cited in the introduction match their sources (F-01, F-02).

## 3. Main problems

### 3.1 Critical

**Gate-enhanced spin-orbit coupling is contradicted by the paper's own numbers (E-06).** The paper infers stronger Rashba coupling at positive gate from the decrease in tau_so (5.7 to 4.1 ps). Under its own model, DP relaxation with linear Rashba coupling (Eq. 9; Knap et al. [C-005] Eq. 38), L_so = sqrt(D tau_so) is proportional to hbar^2/(m* alpha_R), independent of tau_tr and kF. A shorter tau_so is then the expected consequence of a longer momentum-scattering time at fixed alpha_R. L_so, the disorder-independent measure, increases from 38.54 to 44.46 nm (Fig. 5b), which implies alpha_R about 13% smaller at 4 V (for constant m*). The direction of the gate field relative to the stack's built-in asymmetry is not discussed. To resolve: extract alpha_R(Vg) from B_so with an independently known m*, together with the low-field data under 3.2.

**DP spin relaxation cannot be evaluated (E-07).** The "confirms" rests on Fig. S5 (tau_so vs 1/tau_tr) and Supplementary Notes 3 and 5, none of which was available. The main text gives one DP-compatible hint: L_so changes by only 15% while D doubles. It lacks the MC minimum that Knap et al. call the definite DP signature [C-005]. Because tau_tr, kF and alpha_R all change with gate, tau_so proportional to 1/tau_tr would also need n(Vg), which is not given. To resolve: the supplementary figure and notes, with Hall n(Vg).

### 3.2 Major

**The fitted spin-orbit parameters imply antilocalization that is not shown (E-03, B-05).** At every temperature and gate voltage the fits give L_so < Lphi (B_so/B_phi of about 8 at 1.7 K and 1.6-2.3 in the gated device). The paper's own sources identify this as the weak-antilocalization regime: Niu et al. state "System shows WAL when the phase coherence length is larger than the spin-relaxation length and WL otherwise" [C-004], and Knap et al. give the MC minimum as the DP signature [C-005]. The data below 0.1 T, where that feature would appear, are excluded from the fits and used as the zero reference (Ba = 0.1 T). At 1.7 K, B_phi (0.013 T) also lies an order of magnitude below the fit window, and A_ILP is free, with no values or correlations reported. Either a WAL feature exists and is hidden by the processing, or the L_so (and to some extent Lphi) values are not physical. The temperature and gate trends of Lphi are robust; the absolute values and their 0.4-4% uncertainties are not. To resolve: show and fit the 0-0.2 T data without the 0.1 T reference, and report A_ILP and the B_phi-B_so correlation.

**The gate analysis does not establish electron-electron dephasing (D-05, D-07, D-08).** Lphi rises by a factor 1.41 while sigma rises by 1.98, i.e. Lphi is proportional to sigma^(1/2) with tau_phi constant. The paper's Eq. (8) evaluated at its own conductances (g = sigma h/e^2 = 1.26-2.50) predicts Lphi changing by a factor 1.00 (ln g goes from 0.235 to 0.918), and the AAK rate (ref. [26] [C-003]) predicts tau_phi falling from about 24 to 12 ps. A constant tau_phi is the opposite of the AAK conductance dependence. The "linear fitting according to the AAK theory" in Fig. 5(d) has a large intercept (about 29 nm) and is not the AAK functional form. With g of about 1-2.5, the condition sigma >> e^2/h under which ref. [26] applies the formula is not met. The narrower statement that stands: the temperature exponent (p about 1.2-1.36) is compatible with e-e dephasing, as found earlier in La:SSO by ref. [13] [C-001]. To resolve: Lphi(T) at several fixed Vg, compared with the AAK form with m* fixed.

**The ILP-over-HLN preference does not show the presence of SOC (E-01, B-04).** HLN also contains a spin-orbit field, so a smaller ILP residual cannot show that SOC is present. The comparison itself is in the missing Supplementary Note 2. To resolve: fits with B_so = 0 against B_so free, with residuals and a criterion.

**The capping mechanism is not identified (A-09).** "Consistent with dielectric-induced modulation doping and improved screening" is true but not discriminating. Surface-depletion passivation, which refs. [6] and [9] identify as the limiting factor in thin SSO films [C-002, C-007], and process-induced doping during the 200 C ALD step predict the same result. The cited prior report of modulation doping (ref. [19]) could be read only as an abstract, which does not mention it [C-008]. To resolve: an anneal-only control and C-V data on the gate stack.

**The significance statement outruns the results (F-04).** Electrostatic control of WL is demonstrated. "Quantitative gate modulation" and the dephasing and spin-relaxation "insights" rest on E-06, E-07, D-05 and D-07.

## 4. Minor and cosmetic points

- A-04: the low-T density drop is called carrier freeze-out. Ref. [13], cited by the paper, tested and rejected freeze-out for the same observation in La:SSO and attributed it to the EEI correction to R_H [C-001].
- A-06: "likely surface roughness scattering" is not tested. Degenerate ionized-impurity and neutral-defect scattering are also temperature-insensitive. Ref. [18] concerns Si MOSFET field-dependent mobility [C-012].
- B-06: p = 1.32 +/- 0.03 is reproduced only by an unweighted fit. Weighting by the stated error bars gives 1.21 (chi-squared about 9 for 2 degrees of freedom), and point-to-point exponents drift from 1.36 to 1.17.
- B-07: the dimensionality of e-e dephasing is set by L_T = sqrt(hbar D/kB T) (about 28 nm at 1.7 K, 8 nm at 20 K), not by Lphi. The exponent's drift with T is opposite to a 2D-to-3D crossover.
- C-04: of the two origins offered for the high-field tilt deviation, finite-thickness orbital dephasing would raise, not lower, the MC. An isotropic Zeeman/EEI term fits the sign and is not considered.
- D-03: absolute tau_phi rests on D from the missing Supplementary Note 3.
- D-06: in bilayer MoS2 [C-006] the e-e assignment rests on the temperature exponent, and tau_phi increased with density.
- E-02: L_so(T) is in the missing Fig. S4.
- E-04: tau_so values are 0.70-0.75 of tau_phi (L_so/Lphi)^2 required by Eq. (5) (8.1 and 5.5 ps expected vs 5.7 and 4.1 ps given).
- Eq. (8) prefactor is 4 times that of its cited source, ref. [26] Eq. (3) [C-003].
- F-03: gate-tuned WL-regime transport in La:SSO was reported with ion-gel gating in ref. [14] [C-010]. The present values (Lphi = 112 nm, p = 1.32) are not compared with ref. [13] (260-460 nm, 1.36).
- The gated device (Lphi 48 nm, 0.049 mS) and the Hall bar (112 nm, about 0.13 mS) differ substantially, without comment. No gate leakage, n(Vg) or hysteresis data are given.
- The ILP closed form (Eq. 4, "three values of v_j") has no derivation in the main text. Marinescu et al. [C-009] derive a closed form of this three-mode kind and are not cited.
- Cosmetic: "New Figure 5.3" heading; the Fig. 5 caption says "under zero magnetic field" for field sweeps; "red line" in Fig. 5(d) is blue; Fig. 4(b) caption abs(B cos theta) vs axis abs(B cos(theta - theta0)), with theta0 undefined; F-02 "over 10^11" vs "about 10^11" in ref. [8] [C-014].

## 5. Concerns raised at intake

Not applicable (standard review).

## 6. References

Nine deep-dives (04_references/). Supports: [6] (F-01) [C-002], [13] as a WL report [C-001], [14] as a WL report [C-010], [20] for the ILP/DP theory [C-005]. Supports in part: [9] (screening, thick films; also points to surface compensation) [C-007], [23] (the e-e assignment in MoS2 comes from T-dependence) [C-006], [24] (same analysis in Te; its WAL criterion and L_so-based SOI reading work against E-03 and E-06) [C-004], [26] (AAK formula, applied in the sigma >> sigma_q regime and with a prefactor 4 times smaller than Eq. 8) [C-003]. Could not access: [19], abstract only, which does not settle the modulation-doping attribution [C-008]. Ref. [9] carries a notational correction that does not affect its use here [C-015]. Not read beyond the record: [1]-[5], [10]-[12] (abstract of [12] read [C-011]), [15]-[18] (abstract of [18] read [C-012]), [21], [22], [25] (the AAK result was taken from its statement in [26]).

## 7. Methods

- Hall and capping comparison: internally consistent. Mechanism untested; one sample (Topic 1).
- WL fitting: the window and the 0.1 T reference exclude the fields that set B_phi and B_so. A_ILP is free and unreported. The fitted parameters imply antilocalization that is not shown (Topic 2).
- Validity: kF l is about 1-3 and several subbands are possibly occupied, at the edge of the perturbative theory and outside the regime where AAK was applied in ref. [26] (Topic 3).
- Gated device: gate tuning is clear. Leakage, n(Vg) and hysteresis are missing (Topic 4).
- Derived quantities: the Hall and Lphi-D-tau_phi chains are consistent. tau_so, the Eq. (8) prefactor and the weighting of p are not (Topic 5).
- Electronics: low excitation; artefacts in the high-resistance channel are identified and handled. Symmetrization note missing (Topic 6).
- Angle data: clear collapse; theta0 undisclosed (Topic 7).
- Availability: data on request; the supplement is not posted (Topic 8).

## 8. What would settle the open questions

1. **(Critical set)** Magnetoconductance from 0 to 0.2 T at 1.7 K for each Vg, at high field resolution and without the 0.1 T reference subtraction, fitted together with the higher-field data (E-03, B-05, E-06, E-07).
2. **(Critical set)** alpha_R(Vg) extracted from B_so with m* known independently, and Hall n(Vg) at 1.7 K. Together with item 1, this decides E-06.
3. **(Critical set)** Fig. S5 and Supplementary Notes 2, 3 and 5, with the tau_tr derivation (E-07, B-04, D-03).
4. Lphi(T) at several fixed Vg, compared with the AAK form with m* fixed and no free intercept (D-05, D-07, D-08).
5. A nested fit comparison with B_so = 0 against free, with residuals and an information criterion (E-01).
6. An anneal-only (no-Al2O3) control and C-V data on the gate stack (A-09).
7. n_H(T) tested against Arrhenius and ln T forms (A-04).
8. A 90 deg (in-plane) field sweep and the value of theta0 (C-02, C-04).

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-08: Capping enhances carrier density and mobility | established |
| A-09: ...consistent with modulation doping and improved screening | established in part |
| B-01: Large positive MC characteristic of WL | established |
| B-05: Lphi from 23.3 nm (20 K) to 112.1 nm (1.7 K) | established in part |
| C-02: Low-field MC governed by the perpendicular field | established |
| C-03: Predominantly in-plane (quasi-2D) coherent transport | established |
| D-01: WL tunable by a top gate | established |
| D-08: e-e interaction dominant at 1.7 K, from the gate dependence | established in part |
| E-06: Gate-enhanced spin-orbit coupling | contradicted |
| E-07: DP spin relaxation confirmed | not established |
| F-04: Electrostatic control of WL; quantitative gate modulation established | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | 15.4 nm film by hMBE | 1 | Supported | none | Medium |
| A-02 | Capped channel lower resistivity | 1 | Supported | none | High |
| A-03 | n2D 2.76 to 2.16 x 10^13 cm^-2 | 1 | Supported | none | High |
| A-04 | Density drop is freeze-out | 2 | Unsupported | Minor | Medium |
| A-05 | mu_H 47.80 to 37.37; alpha = 0.063 | 1 | Supported | none | High |
| A-06 | T-insensitive scattering, likely surface roughness | 2 | Partially Supported | Minor | Medium |
| A-07 | Non-ALD lower n and mu | 1 | Supported | none | High |
| A-08 | Capping enhances n and mu | 1 | Supported | none | Medium |
| A-09 | Consistent with modulation doping and screening | 2 | Partially Supported | Major | Medium |
| A-10 | Non-ALD low-T data set aside | 1 | Supported | none | High |
| B-01 | Large positive MC, WL | 1 | Supported | none | High |
| B-02 | MC diminishes with T by decoherence | 1 | Supported | none | High |
| B-03 | Fits restricted to 4 T | 1 | Supported | none | High |
| B-04 | ILP fits slightly better than HLN | 2 | Cannot Evaluate | Minor | Medium |
| B-05 | Lphi 23.3 to 112.1 nm | 2 | Partially Supported | Major | Medium |
| B-06 | p = 1.32 +/- 0.03 | 2 | Partially Supported | Minor | Medium |
| B-07 | p between 2D and 3D, thickness comparable to Lphi | 2 | Partially Supported | Minor | Medium |
| C-01 | MC(9 T) decreases with tilt | 1 | Supported | none | High |
| C-02 | Collapse at low B_perp | 2 | Supported | none | Medium |
| C-03 | In-plane / quasi-2D coherent transport | 2 | Supported | none | Medium |
| C-04 | High-field deviation from in-plane-field contribution | 2 | Partially Supported | Minor | Medium |
| D-01 | WL tuned by top gate | 2 | Supported | none | High |
| D-02 | Lphi 48.05 to 67.54 nm with gate | 2 | Supported | none | Medium |
| D-03 | tau_phi gate-independent, 12.6 ps | 2 | Partially Supported | Minor | Medium |
| D-04 | Lphi increase due to D | 1 | Supported | none | Medium |
| D-05 | Constant tau_phi implies e-e dephasing | 2 | Contradicted | Major | Medium |
| D-06 | Similar trends in MoS2 and Te | 1 | Partially Supported | Minor | High |
| D-07 | Linear Lphi-sigma fitted by AAK shows e-e | 2 | Contradicted | Major | Medium |
| D-08 | e-e dominant at 1.7 K from gate analysis | 2 | Partially Supported | Major | Medium |
| E-01 | ILP residuals indicate SOC (Rashba) | 2 | Unsupported | Major | Medium |
| E-02 | L_so(T) 39.6 to 28.2 nm | 2 | Cannot Evaluate | Minor | Medium |
| E-03 | L_so 38.54 to 44.46 nm with gate | 2 | Partially Supported | Major | Medium |
| E-04 | tau_so 5.7 to 4.1 ps | 2 | Contradicted | Minor | High |
| E-05 | Larger D explains longer L_so | 1 | Supported | none | Medium |
| E-06 | Gate-enhanced spin-orbit coupling | 2 | Contradicted | Critical | Medium |
| E-07 | DP spin relaxation confirmed | 2 | Cannot Evaluate | Critical | Low |
| F-01 | 70 cm^2/Vs at 1e20 in 12 nm (ref. 6) | 1 | Supported | none | High |
| F-02 | FE mobility > 65; on/off > 1e11 (refs 7, 8) | 1 | Supported | none | Medium |
| F-03 | WL reported before; angle/gate study missing | 2 | Partially Supported | Minor | Medium |
| F-04 | Electrostatic control of WL; quantitative gate modulation | 2 | Partially Supported | Major | Medium |

Counts: 19 Supported, 12 Partially Supported, 2 Unsupported, 4 Contradicted, 3 Cannot Evaluate.

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Yue et al., APL 115, 082102 (2019) [ref. 13] | full_text | confirmed |
| C-002 | Truttmann et al., APL 115, 152103 (2019) [ref. 6] | full_text | confirmed |
| C-003 | Shi et al., 2D Mater. 3, 034003 (2016) [ref. 26] | full_text | confirmed |
| C-004 | Niu et al., PRB 101, 205414 (2020) [ref. 24] | full_text | confirmed |
| C-005 | Knap et al., PRB 53, 3912 (1996) [ref. 20] | full_text | confirmed |
| C-006 | Papadopoulos et al., PRB 99, 115414 (2019) [ref. 23] | full_text | confirmed |
| C-007 | Truttmann et al., Commun. Phys. 4, 241 (2021) [ref. 9] | full_text | confirmed |
| C-008 | Saran Kumar Chaganti et al., APL 118, 142104 (2021) [ref. 19] | abstract | unverified |
| C-009 | Marinescu et al., PRL 122, 156601 (2019) (not cited by the paper) | full_text | confirmed |
| C-010 | Thoutam et al., ACS AMI 11, 7666 (2019) [ref. 14] | abstract | confirmed |
| C-011 | Wang et al., PRMaterials 1, 061601 (2017) [ref. 12] | abstract | confirmed |
| C-012 | Takagi et al., IEEE TED 41, 2357 (1994) [ref. 18] | abstract | confirmed |
| C-013 | Koo et al., IEEE EDL 47, 1133 (2026) [ref. 7] | abstract | confirmed |
| C-014 | Jung et al., AFM 36, e77854 (2026) [ref. 8] | abstract | confirmed |
| C-015 | Correction to Truttmann et al. 2021, Commun. Phys. (2022) | full_text | confirmed |

## Appendix C: Limits of this review

- No supplementary material was available (Notes 1-5, Figs. S3-S5). B-04, E-02 and E-07 are Cannot Evaluate for that reason, and D-03 and E-04 are judged without the D values.
- Ref. [19] was reached only as an abstract. The modulation-doping attribution in A-09 is therefore unverified (C-008). Refs. [12], [14], [18], [7], [8] were read only as abstracts, which settle the points they are used for.
- Refs. [15], [17], [21], [22], [25] were not opened. The AAK result was taken from its statement in ref. [26]; the HLN formula was not needed for any verdict.
- Raw (unsymmetrized) data and numerical fit outputs are not available. Values were read from rendered figures at 100-400 dpi, which limits resolution near zero field to about 0.01 T.
- The ILP closed form (Eq. 4) could not be reimplemented without the definitions in Supplementary Note 2. The statement that the fitted parameters imply antilocalization rests on the cited theory and its sources' criteria, not on a re-fit.
- The run used one agent for all phases (no sub-agent tool was available), so Phase 7 was not done in a fresh context.
