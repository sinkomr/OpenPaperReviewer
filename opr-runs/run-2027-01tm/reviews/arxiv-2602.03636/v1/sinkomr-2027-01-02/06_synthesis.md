# Review of "Probing quantum geometric nonlinear magnetization via second-harmonic magneto-optical Kerr effect"

| | |
|---|---|
| Paper | arXiv:2602.03636v1 (journal reference: Phys. Rev. B 113, L041407; published version not opened) |
| Notices on the paper | none found |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | partial |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors. The supplementary material was not available.

## 1. Summary

The paper reports a second-harmonic polar Kerr rotation in a current-biased WTe2 flake and attributes it to an electric-field-induced, mainly orbital, nonlinear magnetization linked to the quantum Christoffel symbol. The signal itself is well shown: quadratic in current at 8 K and still detected at 200 K, with no first-harmonic counterpart. That it is magnetization is not shown. Joule heating and field-induced changes of WTe2's optical anisotropy would also rotate the polarization at twice the drive frequency, and the graphene control does not test either in WTe2. The two scaling tests support less than is drawn from them.

**In plain language.** The authors shine light on a thin crystal while passing an alternating current through it and see the light's polarization wobble in step with the square of the current. They say this shows a new kind of magnetism. Heating or other non-magnetic effects of the current could produce a similar wobble, and the tests reported do not rule them out. The measurement may be right, but its meaning is not yet established.

## 2. What the paper establishes

- A 2ω rotation quadratic in current on the a axis, reaching about 0.39 µrad at 1000 µA (B-03), detected to 200 K (B-04), with a first-harmonic null at about 10 nrad (B-01, B-02). The optical noise floor is a methods strength.
- The symmetry requirement for M_c and the residual mirror of ideal few-layer WTe2 (A-01, A-02, A-04); crystal axes and linear contacts (A-05, A-06).
- Within the toy model, orbital response far exceeds spin, and the quoted magnetizations follow from Fig. 4b (D-03, D-04).

## 3. Main problems

### 3.1 Critical

#### I-1: The rotation is not shown to be magnetization (C-04, C-01, C-02)

No measurement gives the signal a signature that only magnetization has: no incident-polarization dependence, ellipticity or sign test is reported (p. 3). In orthorhombic WTe2, reflection along a and b differs, so a temperature oscillation at 2ω (Joule power ∝ I²) or a quadratic electro-optic change rotates the polarization at 2ω unless the light is polarized along a crystal axis; the angle is not stated. A rough estimate (assumptions in C-01: ~0.1 K rise; dθ/dT of 10⁻⁶–10⁻⁵ rad/K, both assumed) gives 0.1–1 µrad, comparable to the signal, so the channel cannot be dismissed. It is not shown to be the cause. The rise of θ/E² with σaa (Fig. 4c) does not argue against it, since Joule power at fixed field also grows with σaa. Graphene is optically isotropic in plane and thermally different, so its null does not transfer, and an optical third-order susceptibility [C-012] does not bound a DC-field effect. Comparable Kerr studies varied the probe polarization [C-004, C-005] and monitored 2ω reflectivity [C-006]. A related tension: mirror Ma allows a linear magnetization for a-axis current, reported in WTe2 by other means [C-003, C-001], yet none is seen and this is not discussed.

Resolution: 2ω rotation and ellipticity versus polarization angle, with ΔR/R on the same spot. An angle-independent rotation would support the paper; a sin 2φ dependence would point to anisotropy.

### 3.2 Major

#### I-2: The premise that Ma is broken rests on a weak signal of unestablished origin (A-08)

The b-axis nonlinear Hall signal is weak and noisy, though positive at the higher voltages (Fig. 2e). Current-path or probe geometry can mix in the larger a-axis response [C-001]; how much is needed to explain it is unknown, and a slight misalignment may not suffice. An angular scan would settle it.

#### I-3: The two scaling tests support less than is drawn from them (E-01, E-02, E-03, E-04, E-05)

- Fig. 4c: the linear fit has a non-zero intercept (x-intercept about 0.7×10⁶ S/m), so θ/E² is not proportional to σ as α ∝ τ requires.
- The departure called "slight" and "below 20 K" reaches about 40% and may include a 30 K point (temperatures inferred by matching Fig. 3e).
- It is attributed to Fermi-surface broadening, which shrinks on cooling (~6 meV full width at 20 K).
- Fig. 4d: E⊥/E² does not scale as τ; its intrinsic part is disorder independent [C-002], and in few-layer WTe2 it follows ξσ² + η [C-001].
- By Eq. (2), spin and orbital parts share the factor τ, so no σ scaling can tell them apart.

#### I-4: The model does not connect to the measured angle (D-05)

No Kerr angle is computed, so "sufficient to be detected" is asserted. Published scales cannot stand in: monolayer CrI3 [C-008] would put 1.3×10⁻⁶ µB/nm² near 0.5 nrad per layer, while resonantly probed monolayer MoS2 [C-004] would put it near 6–30 µrad. The measured 0.39 µrad lies between, so the comparison neither supports nor refutes the model.

#### I-5: Orbital and Christoffel attributions go further than the calculation (D-06, D-07, F-02)

Orbital dominance is shown for one parameter set of a two-dimensional gapped model. The orbital polarizability has two terms and only one is the Christoffel term; Fig. 4b does not separate them. The experiment tests neither.

## 4. Minor and cosmetic points

- A-03: the cited works do not show that Ma is typically broken in WTe2.
- A-07: nonlinear Hall signal "clear" along a only.
- B-05: quadratic form not testable at 200 K.
- B-06, C-03, D-01: evidence only in the unavailable supplement.
- D-02: model is a minimal one, not fitted to the device.
- F-03: sensitivity shown, magnetic selectivity not. F-04: outlook only. F-05: disorder also contributes to the nonlinear Hall effect [C-002].
- Fig. 3d and 3e differ by about 20% in amplitude if the 82 Ω of Fig. 2d applies (B-03).
- Reference [57] holds a placeholder URL ("xx.xxxxxx") and an unresolved "76? –81" in v1.
- "SMOKE" is also long used for surface magneto-optic Kerr effect (recollection, not checked).

## 5. Concerns raised at intake

None; the run was not interactive.

## 6. References

[19] supports scaling analysis in general but not the Fig. 4d argument [C-002]. [59], cited for weak mirror breaking, treats Ma as intact and reports a linear magnetization [C-003]. [58] and [60] concern other materials and do not show it ([60] judged from its record and a search summary only, unverified); [61] shows interface symmetry lowering in another system (abstract-level reading). [62] could not be judged. [47], [54], [18] and [17] support their background uses, [17] in part.

## 7. Methods

Sound: balanced 2ω polarimetry with a low floor; internally consistent units and model numbers. Gaps: no polarization-angle or thermal control; a weak b-axis transport signal; scaling plots without error bars or temperature labels; no computed Kerr angle; no data statement and no accessible supplement.

## 8. What would settle the open questions

Smallest set for the Critical issue: (1) and (2).

1. 2ω rotation and ellipticity against incident polarization angle.
2. Simultaneous 2ω ΔR/R, and drive-frequency dependence.
3. Explain or bound the linear (ω) magnetization for a-axis current.
4. Angle-resolved nonlinear Hall measurement.
5. θ/E² and E⊥/E² against σaa with error bars and temperature labels.
6. Computed Kerr angle and separate Christoffel and moment terms.
7. Post the supplement and data.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-04: electric-field-induced nonlinear magnetization observed | not established |
| B-03: quadratic second-harmonic Kerr signal | established |
| B-04: persists to 200 K | established |
| D-06: dominated by the orbital contribution | established in part |
| E-01: scaling data agree with theory | established in part |
| D-07: linked to the quantum Christoffel symbol | established in part |
| F-02: direct link between geometry and magnetization | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Symmetry requirement for M_c | 1 | Supported | none | High |
| A-02 | Only Ma in ideal multilayer WTe2 | 1 | Supported | none | High |
| A-03 | Ma typically broken in devices | 2 | Partially Supported | Minor | Medium |
| A-04 | Ma forbids b-axis nonlinear Hall response | 1 | Supported | none | High |
| A-05 | Crystal axis identification | 1 | Supported | none | Medium |
| A-06 | Ohmic contacts | 1 | Supported | none | High |
| A-07 | Nonlinear Hall signals in both directions | 2 | Partially Supported | Minor | High |
| A-08 | b-axis signal as evidence of Ma breaking | 2 | Unsupported | Major | Medium |
| B-01 | Kerr resolution | 2 | Supported | none | Medium |
| B-02 | No linear Kerr signal, a axis | 2 | Supported | none | Medium |
| B-03 | Quadratic 2ω Kerr signal | 2 | Supported | none | High |
| B-04 | Signal persists to 200 K | 2 | Supported | none | Medium |
| B-05 | Quadratic up to 200 K | 2 | Partially Supported | Minor | High |
| B-06 | Reproducibility across devices | 2 | Cannot Evaluate | Minor | High |
| C-01 | Graphene excludes current heating | 2 | Unsupported | Major | High |
| C-02 | Graphene null rules out electro-optic effect | 2 | Unsupported | Major | Medium |
| C-03 | Laser power independence | 1 | Cannot Evaluate | Minor | High |
| C-04 | Signal is electric-field-induced nonlinear magnetization | 3 | Unsupported | Critical | Medium |
| D-01 | Boltzmann expression for α | 2 | Cannot Evaluate | Minor | Medium |
| D-02 | Effective model inherits WTe2 symmetry | 1 | Partially Supported | Minor | Medium |
| D-03 | Orbital exceeds spin in the model | 2 | Supported | none | Medium |
| D-04 | Computed magnetization values | 2 | Supported | none | Medium |
| D-05 | Magnetization large enough to be detected | 2 | Unsupported | Major | Medium |
| D-06 | Orbital contribution dominates the measured magnetization | 3 | Partially Supported | Major | Medium |
| D-07 | Orbital part linked to quantum Christoffel symbol | 3 | Partially Supported | Major | Medium |
| E-01 | α scales linearly with σ | 2 | Partially Supported | Major | High |
| E-02 | Deviation is slight and below 20 K | 1 | Contradicted | Major | High |
| E-03 | Deviation caused by Fermi-surface broadening | 2 | Contradicted | Major | High |
| E-04 | SMOKE–Hall linear scaling supports interpretation | 2 | Contradicted | Major | High |
| E-05 | Scaling analysis indicates orbital dominance | 3 | Partially Supported | Major | High |
| F-01 | Field largely unexplored | 1 | Supported | none | Low |
| F-02 | Direct link established | 3 | Partially Supported | Major | Medium |
| F-03 | Optical route for weak magnetic signals | 2 | Partially Supported | Minor | Medium |
| F-04 | Design perspective and emergent gravity | 1 | Unsupported | Minor | High |
| F-05 | Distinct from nonlinear Hall effect | 1 | Partially Supported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | K. Kang et al., doi:10.1038/s41563-019-0294-7 | full_text | confirmed |
| C-002 | Z. Z. Du et al., doi:10.1038/s41467-019-10941-3 | full_text | confirmed |
| C-003 | D. Li et al., doi:10.1103/PhysRevB.110.L100409 | full_text | confirmed |
| C-004 | J. Lee et al., doi:10.1038/nmat4931 | full_text | confirmed |
| C-005 | J. Son et al., doi:10.1103/PhysRevLett.123.036806 | full_text | confirmed |
| C-006 | C. Stamm et al., doi:10.1103/PhysRevLett.119.087203 | full_text | confirmed |
| C-007 | Q. Ma et al., doi:10.1038/s41586-018-0807-6 | full_text | confirmed |
| C-008 | B. Huang et al., doi:10.1038/nature22391 | full_text | confirmed |
| C-009 | S. Puri et al., doi:10.1021/acs.nanolett.4c03880 | abstract | confirmed |
| C-010 | Y. Li et al., doi:10.1016/j.mattod.2024.11.003 | metadata | unverified |
| C-011 | Z. Zhang et al., doi:10.1038/s41467-025-56113-4 | abstract | confirmed |
| C-012 | Z. Xie et al., doi:10.1002/smll.202311621 | abstract | confirmed |
| C-013 | Z. Z. Du et al., doi:10.1103/PhysRevLett.121.266601 | full_text | confirmed |

## Appendix C: Limits of this review

- Supplementary material (SI–SIX, Figs. S6, S7) not supplied: no arXiv ancillary files; publisher and link.aps.org returned HTTP 403. A polarization-angle or thermal control there, if it exists, would change I-1.
- The published version was not opened.
- Sources were read as preprints where a finding rests on them; [58], [61], [62] at abstract level; [60] not opened.
- [15], [64], [38], [66–71] and [81] were checked as records at most.
- The temperature of each point in Fig. 4c and the thermal and Kerr-scale estimates are this review's inferences.
- No data were available.
