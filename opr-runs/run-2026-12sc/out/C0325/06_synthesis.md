# Review of "Signatures of a ferro-Josephson effect in twisted graphene"

| | |
|---|---|
| Paper | arXiv:2608.25257, v3 |
| Notices on the paper | none found |
| Review | standard; 2026-12-26 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a narrow resistance peak at zero in-plane field in twisted graphene, which needs current to appear and breaks up into dV/dI resonances that move with microtesla fields, and it attributes them to current-driven precession of magnetic domain-wall moments (a ferro-Josephson effect). The peak, its current dependence and the dispersing resonances are well shown. The attribution is a hypothesis that the data do not yet isolate. The most important reason is that the paper's own threshold model, once thermal noise is added at the measurement temperatures, would give almost no resonance at all for the observed thresholds (a calculation of this review, under stated assumptions). The threshold also does not go to zero at zero field, several resonances do not move with field, and no frequency test of the Josephson relation was made.

**In plain language.** A very small magnetic field changes how this graphene device resists a very small current, and the measurements showing that are convincing. The authors propose that the current makes tiny magnets inside the device spin like a motor. That is possible, but the experiment does not yet show it, and a simple estimate suggests that heat jitter would blur the effect in their version of the idea.

## 2. What the paper establishes

- A sharp Rxx peak of 25-30 % within about ±0.2 mT of B∥ = 0 at fillings near ν = 3, absent at control fillings on the same contour (A-02, B-01).
- The peak needs current: it is gone at 0.4 nA (B-03), and a lock-in at nA excitation averages over dV/dI peaks (B-04).
- Narrow dV/dI resonances that move with B∥ over hundreds of pA, seen at several out-of-plane fields and both in-plane axes (B-05). Mapping the full in-plane field plane at fixed current is a strong way to show the symmetry.
- Strong dependence on history: gate sweeps change the MR profile and field training switches it off, reproducibly at four temperatures (D-01, D-02).
- The zero-temperature threshold algebra is correct (C-05), and the proposed Shapiro-step test is a good one (E-04).

## 3. Main problems

### 3.1 Critical

None. Each headline claim stands at least in a narrower form.

### 3.2 Major

#### I-1: Thermal noise is missing from the mechanism (C-04, E-02)

*Established from the paper:* the model is a single overdamped wall angle with threshold Ic = eM∥|B∥|/ħ (Eqs. 8-13). *Calculation:* that fixes the energy of the washboard at M∥B = ħIc/e, 1-3 µeV for the base-temperature thresholds of 0.25-0.8 nA, comparable to kBT at 10-25 mK. Adding the noise that must accompany the damping, the largest differential resistance is at most about 1.3 Rdw even at 10 mK, with no sharp peak (05_methods.md, Topic 4). At 700 mK and 1 mT the same model gives at most about 1.4 % MR, against 4-5 % in Fig. 3e. The paper argues the opposite, that robustness to temperature favours this mechanism. The MR in fact falls from about 30 % to 5 % between 25 and 700 mK (ED Fig. 6a). The 700 mK bound assumes a slope near the observed one; a slope above about 4 nA/mT with Rdw much larger than the background would evade it. A companion study finds the analogous t2+2 peak very weak by 200 mK [C-003], and a stochastic wall model has no intrinsic pinning at any nonzero temperature [C-013].

*Assumptions and sensitivity:* one rigid coordinate, noise from a bath at the fridge temperature, spin-torque efficiency of at most ħ per electron. A hotter electron system makes it worse. A torque gain above one, non-thermal stabilization or a many-coordinate wall would change the conclusion. What stands is that a current-driven, field-controlled nonlinearity exists; its precessing-wall origin remains a hypothesis.

**Resolve with:** the temperature dependence of one resonance, fitted with a thermally rounded threshold, and an explicit statement of the barrier height.

#### I-2: The data do not follow the threshold law as stated (B-06, C-02)

The text says the activation current grows linearly with B∥ and collapses toward zero. Ridges traced in Fig. 2c and 2e sit at 0.15-0.3 nA at B∥ = 0 (reading uncertainty about ±0.05 nA), about 40-65 % of their value at 0.1 mT. The text's floor of 10 neV (about 0.09 mT) does not cover this, and p. 5 mentions a residual only in passing. Branches near -0.8 nA and ±0.7-1.0 nA hardly move with field. Eq. 11 also gives a threshold that grows without limit, but the -0.5 mT trace of Fig. 2b is flat although about 1.3 nA is expected, ED Fig. 4 branches end near 0.5-0.6 mT inside the current window, and the peak width in Fig. 2a grows about 1.8 times when the current grows 6 times. Fig. 2b has sharp peaks at exactly B∥ = 0, where Eq. 11 gives no threshold. "The sole mechanism ... consistent with all observations" is therefore not shown. The paper's own remarks on multiple walls and residual anisotropy could cover some of this, but are not worked out.

**Resolve with:** fitted Ic(B∥) for each branch over a wider field range, with intercepts, and a model that states which walls give which branch.

#### I-3: The Josephson attribution and the "probe" claim are not yet tested (C-03, E-03)

What identifies a Josephson-type effect is the relation between voltage and frequency [C-004]. Only a threshold and its field dependence are seen. No frequency, phase, emf or imaging measurement shows a wall or its motion. Anisotropy-set wall motion [C-012], domain-state switching and other collective modes are not separated from precession of a pinned wall (C-01). The signatures are consistent with the proposal in part; nonlinear transport is shown to be a sensitive probe of something that responds to microtesla in-plane fields, not yet of isospin domain-wall dynamics.

**Resolve with:** Shapiro-type locking under a radio-frequency or microwave drive, or local magnetometry under bias.

## 4. Minor and cosmetic points

- B-02: the rule that the peak appears only where the anomalous Hall effect does holds for the first-sweep data. After gate cycling, Fig. 3d shows MR of about -40 % at ν ≈ 2.5-2.7, where Fig. 1c-d show no hysteresis; Rxy was not shown for that state. The paper's half-metal picture allows this, so the conclusions about broken isospin degeneracy stand.
- A-04: the "without precedent" statement is not backed by a comparison, and t2+2 already shows a similar scale.
- B-07: B⊥ insensitivity holds above about 9 mT only; flux correction of B⊥ is not stated.
- B-08: at 10 mK the bias (up to 5.6 µeV) is not much smaller than kBT (0.86 µeV).
- B-09: ED Fig. 7 alone does not show the four characteristics for t2+2; cite the companion work for each and note that its threshold does not reach zero.
- C-01: the reproducibility argument against depinning ("recurring on every sweep") sits uneasily with "not observed in every scan".
- C-06: the N∥ estimate has about an order of magnitude of freedom; ν = 3 counts three carriers per cell, while the net spin is at most one.
- C-07: Eq. 13 gives dV/dI → R0 + Rdw, not the conventional value.
- C-08: the spin-motive force of a moving wall was also observed in permalloy nanowires [C-011].
- C-09: the B⊥ argument needs Γ to scale with N∥, which is not said.
- D-03, D-04: a soft magnetic component is a good reading of Fig. 3e; that it is a spin domain of low anisotropy is a model. The Methods call the half-metal an XY ferromagnet, while the cited measurement gives only a bound on its anisotropy.
- The threshold balance is written with 2N∥µB on p. 4 and with N∥µB for Ic.
- Methods give Iac < 1.5 nA; Fig. 2a uses up to 9.6 nA.
- The ED Fig. 8 caption calls ±9.5 mT a Bx,coil intercept; the plotted intercepts are about 0.3 mT.
- νH is defined as nH/ns while ν = n/(ns/4).

## 6. References

Twenty outside sources were opened, some as abstracts only. Refs. 3, 4, 12, 13, 18, 19, 21, 29 and 30 support their use as far as read. Ref. 22 supports the wall moment only as a possibility in rhombohedral graphene, and only above a Hund-to-spin-orbit ratio. Ref. 23, a companion study, supports several t2+2 traits but not a threshold that vanishes at zero field. Refs. 10-11 image orbital and valley domains, not spin domains, which is less than the sentence "robust spin and valley domains" says. Ref. 24 supports the wall-width estimate in part: its Chern walls are sharper than a moiré length, and its valley-wall widths depend on the substrate potential. Refs. 14-15 support the report of the effect, not that it was the only one. Refs. 1, 2, 5-9, 16, 17, 20 and 25-28 were checked as records only; Ref. 6 carries a published correction that was not opened.

## 7. Methods

- **Transport:** small-excitation dV/dI maps are sound; thresholds are not fitted.
- **Field calibration:** the coil-misalignment analysis is a good check; the in-plane zero relies on the peak itself and corrections to B⊥ are not stated.
- **Samples and reproducibility:** training protocols are repeated across temperature; the number of devices, cooldowns and successful scans is not given.
- **Model:** correct at zero temperature; no thermal analysis.
- **Alternatives:** control fillings are good; moving-wall and switching explanations are open.
- **Availability:** source data are mentioned but not attached to the arXiv record.

## 8. What would settle the open questions

1. **(Smallest set for I-1 and I-3)** Temperature dependence of a resonance with a thermally rounded fit.
2. **(Smallest set for I-3)** Shapiro-type steps at V = hf/e under an applied drive.
3. Line cuts and fitted Ic(B∥) per branch with intercepts (I-2).
4. Rxy recorded in the Fig. 3d state (B-02).
5. Scan statistics, probe pairs, flux-corrected axes and deposited data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: sharp Rxx peak at B∥ = 0 | established |
| B-03: peak vanishes at low current | established |
| B-05: resonances disperse on µT, pA scales | established |
| C-03: signatures consistent with ferro-Josephson | established in part |
| C-04: arise from wall precession | established in part |
| E-03: probe of wall dynamics far below kBT | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | t1+3 device, 1.29° | 1 | Supported | none | Medium |
| A-02 | AHE near ν = 3 | 2 | Supported | none | High |
| A-03 | peak first reported in t2+2 | 1 | Supported | none | High |
| A-04 | sensitivity without precedent | 2 | Partially Supported | Minor | Low |
| B-01 | sharp Rxx peak at B∥ = 0 | 2 | Supported | none | High |
| B-02 | only where AHE appears | 2 | Partially Supported | Minor | Medium |
| B-03 | peak vanishes at low current | 2 | Supported | none | High |
| B-04 | Rxx peak is summed dV/dI peaks | 1 | Supported | none | Medium |
| B-05 | resonances disperse on µT, pA scales | 2 | Supported | none | High |
| B-06 | threshold linear, collapses to zero | 3 | Partially Supported | Major | Medium |
| B-07 | in-plane isotropic, B⊥ insensitive | 2 | Partially Supported | Minor | High |
| B-08 | bias and Zeeman ≪ kBT | 2 | Contradicted | Minor | High |
| B-09 | same traits in t2+2 | 2 | Partially Supported | Minor | Medium |
| C-01 | not current-driven depinning | 2 | Partially Supported | Minor | Medium |
| C-02 | only consistent mechanism | 3 | Unsupported | Major | Medium |
| C-03 | signatures consistent with ferro-Josephson | 3 | Partially Supported | Major | Medium |
| C-04 | arise from wall precession | 3 | Partially Supported | Major | Medium |
| C-05 | threshold model algebra | 2 | Supported | none | High |
| C-06 | N∥ ~ 200, slope within 2× | 2 | Partially Supported | Minor | High |
| C-07 | dV/dI returns to conventional value | 1 | Contradicted | Minor | High |
| C-08 | reported only once before | 2 | Contradicted | Minor | Medium |
| C-09 | model explains B⊥ growth of MR | 2 | Unsupported | Minor | Medium |
| D-01 | domains set by gate sweeps | 2 | Supported | none | Medium |
| D-02 | training removes MR | 2 | Supported | none | High |
| D-03 | zero-coercivity spin domain required | 3 | Partially Supported | Minor | Medium |
| D-04 | low- and high-anisotropy spin domains | 3 | Partially Supported | Minor | Medium |
| D-05 | half-metal anisotropy much smaller | 2 | Supported | none | High |
| E-01 | MR seen at 700 mK | 1 | Supported | none | High |
| E-02 | robustness consistent with ferro-Josephson | 3 | Unsupported | Major | Medium |
| E-03 | probe of wall dynamics far below kBT | 3 | Partially Supported | Major | Medium |
| E-04 | Shapiro steps would test it | 2 | Supported | none | Medium |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Kuiri, M. et al., Spontaneous time-reversal symmetry breaking in twisted double bilayer graphene, Nat. Commun. 13, 6468 (2022) | full_text | confirmed |
| C-002 | Waters, D. et al., Topological flat bands in a family of multilayer graphene moiré lattices, Nat. Commun. 15, 10552 (2024) | full_text | confirmed |
| C-003 | Gao, Z. et al., Metastable magnetic domains and the anomalous B∥ = 0 resistance peak in twisted double bilayer graphene, arXiv:2608.25263 (2026) | full_text | confirmed |
| C-004 | Berger, L., Possible existence of a Josephson effect in ferromagnets, Phys. Rev. B 33, 1572 (1986) | abstract | confirmed |
| C-005 | Das, M., Wei, N. & Huang, C., Multicomponent magnetic domain walls in rhombohedral graphene, arXiv:2608.26104 (2026) | full_text | confirmed |
| C-006 | Tschirhart, C. L. et al., Imaging orbital ferromagnetism in a moiré Chern insulator, Science 372, 1323 (2021) | full_text | confirmed |
| C-007 | Grover, S. et al., Chern mosaic and Berry-curvature magnetism in magic-angle graphene, Nat. Phys. 18, 885 (2022) | full_text | confirmed |
| C-008 | Yang, S. A. et al., Universal electromotive force induced by domain wall motion, Phys. Rev. Lett. 102, 067201 (2009) | abstract | confirmed |
| C-009 | Arp, T. et al., Intervalley coherence and intrinsic spin-orbit coupling in rhombohedral trilayer graphene, Nat. Phys. 20, 1413 (2024) | full_text | confirmed |
| C-010 | Ambegaokar, V. & Halperin, B. I., Voltage due to thermal noise in the dc Josephson effect, Phys. Rev. Lett. 22, 1364 (1969) | abstract | confirmed |
| C-011 | Hayashi, M. et al., Time-domain observation of the spinmotive force in permalloy nanowires, Phys. Rev. Lett. 108, 147202 (2012) | abstract | confirmed |
| C-012 | Tatara, G. & Kohno, H., Theory of current-driven domain wall motion: spin transfer versus momentum transfer, Phys. Rev. Lett. 92, 086601 (2004) | full_text | confirmed |
| C-013 | Duine, R. A., Núñez, A. S. & MacDonald, A. H., Thermally assisted current-driven domain-wall motion, Phys. Rev. Lett. 98, 056605 (2007) | full_text | confirmed |
| C-014 | Auerbach, N. et al., Visualizing isospin magnetic texture and intervalley exchange interaction in rhombohedral tetralayer graphene, arXiv:2503.14146 (2025) | full_text | confirmed |
| C-015 | Yang, S. A. et al., Topological electromotive force from domain-wall dynamics in a ferromagnet, Phys. Rev. B 82, 054410 (2010) | abstract | confirmed |
| C-016 | Sichau, J. et al., Resonance microwave measurements of an intrinsic spin-orbit coupling gap in graphene, Phys. Rev. Lett. 122, 046403 (2019) | full_text | confirmed |
| C-017 | Banszerus, L. et al., Observation of the spin-orbit gap in bilayer graphene by one-dimensional ballistic transport, Phys. Rev. Lett. 124, 177701 (2020) | full_text | confirmed |
| C-018 | McCann, E. & Koshino, M., Spin-orbit coupling and broken spin degeneracy in multilayer graphene, Phys. Rev. B 81, 241409 (2010) | full_text | confirmed |
| C-019 | Kwan, Y. H. et al., Domain wall competition in the Chern insulating regime of twisted bilayer graphene, Phys. Rev. B 104, 115404 (2021) | full_text | confirmed |
| C-020 | Dutta, S. et al., Reconfigurable chiral superconductivity, arXiv:2605.13303 (2026) | full_text | confirmed |

## Appendix C: Limits of this review

- Refs. 13, 14, 15, the Ambegaokar-Halperin paper and Hayashi et al. were read as abstracts only (open copies were searched for; the one listed for Ref. 15 did not resolve).
- Refs. 3, 4, 10, 11, 18, 19, 21, 24, 29, Tatara-Kohno and Duine et al. were read as arXiv versions, not the published ones. The correction on Ref. 29 was not opened.
- Refs. 22 and 23 and the paper share authors; they were read as sources, not as independent confirmation.
- Values read from figures come from 300 dpi renderings; no source data were available.
- The thermal estimate is this review's calculation and has not been checked against data or by an expert.
