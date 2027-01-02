# Review of "Topological surface states revealed by the Zeeman effect in superconducting UTe2"

| | |
|---|---|
| Paper | arXiv:2604.04883, v1 |
| Notices on the paper | none found on the arXiv abstract page |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports vector-field scanning tunnelling spectroscopy of UTe2 and argues that a magnetic field gaps topological surface states (TSS) through the Zeeman effect. The measurement itself is clear: under a field along the chain axis the shallow gap on Te sites deepens strongly, reversibly, and much more than on U sites. What is not established is the cause. The Zeeman level shift (46 μeV at 0.8 T for g = 2) is smaller than the stated temperature and modulation allow one to resolve directly, the model is not broadened or compared quantitatively, other field effects are not tested, and the surface mirror symmetry in the paper's own model reference restricts which field directions can gap these states. That last point is the reviewer's derivation and should be checked by a specialist.

**In plain language.** The authors see the superconducting signal on certain atoms become cleaner when a magnet is turned on, which is an interesting and apparently solid observation. They say this reveals special surface electrons predicted by theory. The data fit that idea loosely, but other explanations have not been ruled out.

## 2. What the paper establishes

- Site-dependent spectra at zero field, with Te chains much less gapped than U sites in the mapped area (B-01, B-02, A-01, A-02).
- A large field-induced deepening on Te sites for B along a, with unchanged peak positions, seen at both polarities on line cuts, and recovering on return to zero field on a second sample with a second tip (C-01, C-02, C-04, C-05).
- Under a c* field, a polarity-independent zero-bias feature in a defect-rich region and deeper gaps beside it (D-01, D-03); under a b* field, a one-sided change beside a vortex (D-07).
- Within the model, in-gap surface branches carry mainly Te weight (E-01, E-02); the Zeeman energy quoted is right for gμB B (C-09).

Methods done well: site assignment from topography recorded with each map, a same-area field series, reversibility and tip-change checks, both field polarities, and open statement of the Te1/Te2 ambiguity.

## 3. Main problems

### 3.1 Critical

#### I-1: The field effect is not shown to be a Zeeman gapping of surface states (F-01, F-02, F-03)

The headline rests on one observation and one model. The level shift is (g/2) μB B = 46 μeV at 0.8 T (g = 2), against a thermal width 3.5 kT = 90 μeV at 0.3 K and about 110-135 μeV with the 40 μV modulation. The measured change covers ±0.25 mV at fixed peak positions, shows no resolved mass-edge features, and partly reverses above 0.8 T. U sites change too. Untested explanations include orbital (Doppler) effects, field polarization of moments or suppression of magnetic pair breaking, and density-wave order. As an order of magnitude, ħ vF/(2r) is about 0.13 meV for an assumed vF = 1e4 m/s and r = 25 nm. An enhanced gap beside vortices on this surface has been attributed by others to magnetization currents [C-009]. None of this shows the proposal is wrong: it is a candidate that has not been discriminated. Resolution: a field-rotation series tested against a computed selection rule, plus a broadened model.

### 3.2 Major

#### I-2: The model does not support quantitative or full agreement (E-04, E-05, E-07)

No theory-experiment overlay or metric is given. The U bands in Fig. 5a-c are unchanged, but in Fig. 5d-f the integrated U coherence peaks fall from about 1.18 to none, while the measured U spectra keep their peaks. The Te zero-energy value runs 0.10, 0.02, 0.05 over the three fields. The curves are unbroadened and the Zeeman term is not specified. What holds: for B2u with B along a, Te-weighted surface branches move away from zero energy.

#### I-3: Field direction and pairing symmetry (D-04, D-06, E-06, F-05)

The paper argues that non-zero d-vector components ensure a response to any field direction. The surface keeps a mirror, x to -x with x along a, and B2u and B3u surface states transform oppositely under it [C-001]. In a two-state surface model with those representations, a field in the b*-c* plane cannot gap or shift B2u states on the kx = 0 line (the Γ-Y line), and a field along a cannot open a B3u gap at Γ (derivation in claim D-06; off that line a field can still reshape the states). No c* calculation is shown. Supp. Fig. 9c (B3u, field along a) opens at Γ, Y and X but still has branches reaching zero energy, so it shows only part of the claimed robustness. The opening at Γ is not what the argument above allows; either the unstated Zeeman term breaks the mirror or the two-state argument does not apply. No constraint on the pairing state is stated. If the derivation is right, the same directional rule is the most useful test of the whole proposal.

![Supplementary Fig. 9 of the paper](figures/figS9_b3u.png)

*Panel c: branches open at Γ but still reach zero energy between Y and Γ. Panels d-f: the zero-energy value, small already at zero field, hardly changes. From Supp. Fig. 9 of Zhu et al., arXiv:2604.04883v1; cropped, reproduced for comment.*

#### I-4: Site selectivity: U sites and replication (C-06, C-07, C-08)

The U-site zero-bias conductance and gap size change little, but Fig. 3b shows the U-site gap depth, the paper's own measure, rising from 0.27 to 0.38 (+43%). Convergence of three surface spectra therefore does not show that only surface states respond while the bulk is unaffected. The second sample shows Te sites only, so the contrast between sites is not shown to reproduce. Resolution: site-resolved data on sample #2 and uncertainties.

#### I-5: Out-of-plane data cited as support (D-08)

Only one side of the b*-field vortex changes, and refs. 49-51 explain their vortex asymmetries by magnetization currents, vortex distortion of surface states and a field-induced order parameter [C-009, C-010, C-011], not by a Zeeman gap.

## 4. Minor and cosmetic points

- A-04: MSF crystals have a much larger residual resistivity ratio, not smaller [C-007, C-008].
- B-03, B-04: the MSF dip in Supp. Fig. 2 is about twice as deep as the CVT ones; disorder is not excluded as a partial cause.
- C-03: Fig. 2c gives 2.3, not 2.5 (cosmetic).
- A-03: Te 5p, not 2p (cosmetic) [C-014].
- D-02: ξ ≈ 20 nm is a by-eye half-extent; published fits are 12-15 nm along a [C-009, C-010, C-011].
- D-05: the c*-versus-a strength comparison is across different areas with no numbers.
- E-03: refs. 46-48 concern topological insulators, not UTe2 [C-004, C-005, C-006].
- F-04: related surface-band evidence on the same cleave plane is not cited [C-015].
- The shaded bands in Figs. 2c and 3b are undefined; Supp. Fig. 8e shows zero-field Te spectra with a peak, unlike the dip of Fig. 3a.

## 6. References

Refs. 36 and 43 support their use; ref. 39, opened for the density-wave alternative, reports field-sensitive charge density waves [C-018]. Refs. 40 and 49 support it in part. Refs. 46, 47, 48, 50 and 51 do not support the statement they are cited for. Refs. 41 and 42 contradict the sentence on the residual resistivity ratio. All were read as arXiv versions. Refs. 6, 32, 33, 37, 38, 44 and 45 were not deep-dived; of these only ref. 37 was opened.

## 7. Methods

- Site assignment: sound; normalization and set-point tests are missing.
- Gap depth: undefined uncertainty bands, one definition only.
- Field series: reversibility and tip change done well; no control that isolates the cause.
- Energy resolution: not stated or folded into the model.
- Vortex analysis: both polarities; no profile fit or orbital analysis.
- Model: Zeeman term, parameters and c*/b* calculations missing.
- Data, code and sample counts: not provided.

## 8. What would settle the open questions

1. **Smallest decisive set:** rotate a fixed-magnitude field from a into the b*-c* plane on one area, and compare Te and U spectra with a computed selection rule for B2u and B3u (I-1, I-3).
2. **Also in the smallest set:** publish the Zeeman Hamiltonian and broaden the model to the experimental resolution, overlaid at all six fields (I-1, I-2).
3. Finer resolution (superconducting tip or lower temperature) to look for a mass gap of order 0.1 meV.
4. A control: a surface, defect-free region or material where no surface band is predicted, measured the same way.
5. Te and U data on a second sample, with uncertainties.
6. A model of orbital and magnetization effects.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| B-01: Te sites filled, neighbours gapped | established |
| C-01: field deepens the Te gap | established |
| E-05: model reproduces the response | established in part |
| E-07: quantitative agreement | established in part (qualitative only) |
| F-01: direct evidence of TSS | not established |
| F-02: Zeeman response of TSS | not established |
| F-03: fingerprint of TSS | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Te chains along a | 1 | Supported | none | High |
| A-02 | Te and U site assignment | 1 | Supported | none | Medium |
| A-03 | Fermi-level states are Te 2p | 1 | Contradicted | Cosmetic | High |
| A-04 | MSF crystals have smaller RRR | 2 | Contradicted | Minor | High |
| B-01 | Te sites filled, neighbours gapped | 2 | Supported | none | Medium |
| B-02 | Residual DOS, ±0.25 mV gap | 1 | Supported | none | High |
| B-03 | MSF residual DOS similar to CVT | 2 | Partially Supported | Minor | Medium |
| B-04 | Residual DOS is not from disorder | 2 | Partially Supported | Minor | Medium |
| C-01 | Field deepens Te gap | 2 | Supported | none | Medium |
| C-02 | Gap size unchanged | 1 | Supported | none | High |
| C-03 | Depth rises up to 2.5 times | 2 | Partially Supported | Cosmetic | High |
| C-04 | Saturation and weakening | 2 | Supported | none | Medium |
| C-05 | No vortex features for B along a | 2 | Supported | none | Medium |
| C-06 | Reproduced across samples and tips | 2 | Partially Supported | Major | High |
| C-07 | U sites negligibly changed | 2 | Partially Supported | Major | Medium |
| C-08 | Only surface states respond | 3 | Unsupported | Major | Medium |
| C-09 | Zeeman energy about 0.1 meV | 1 | Supported | none | High |
| D-01 | In-plane vortex state | 2 | Supported | none | Medium |
| D-02 | ξ about 20 nm | 2 | Partially Supported | Minor | Medium |
| D-03 | c* field deepens flanks | 2 | Supported | none | Medium |
| D-04 | c* deepening is Zeeman of TSS | 3 | Unsupported | Major | Medium |
| D-05 | c* weaker than a | 2 | Unsupported | Minor | Medium |
| D-06 | TSS respond to any field direction | 3 | Unsupported | Major | Medium |
| D-07 | b* field changes one side | 2 | Supported | none | Medium |
| D-08 | b* response is Zeeman, as reported | 3 | Unsupported | Major | High |
| E-01 | Surface states Te-weighted | 2 | Supported | none | Medium |
| E-02 | TSS proposed earlier | 1 | Supported | none | Medium |
| E-03 | Field response per refs. 46-48 | 2 | Unsupported | Minor | High |
| E-04 | Model U band unaffected | 2 | Partially Supported | Major | Medium |
| E-05 | Model reproduces response | 2 | Partially Supported | Major | Medium |
| E-06 | B3u gives similar effect | 2 | Partially Supported | Major | Medium |
| E-07 | Quantitative agreement | 3 | Partially Supported | Major | High |
| F-01 | Direct evidence of TSS | 3 | Unsupported | Critical | Medium |
| F-02 | Zeeman response of TSS | 3 | Unsupported | Critical | Medium |
| F-03 | Fingerprint of TSS | 3 | Unsupported | Critical | Medium |
| F-04 | Identification elusive until now | 2 | Partially Supported | Minor | Medium |
| F-05 | Constrains pairing symmetry | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Christiansen et al., arXiv:2503.11603 | full text | confirmed |
| C-002 | Ohashi et al., arXiv:2405.07593 | full text | confirmed |
| C-003 | Tei et al., arXiv:2302.09858 | full text | confirmed |
| C-004 | Qi et al., arXiv:0802.3537 | full text | confirmed |
| C-005 | Garate and Franz, arXiv:0911.0106 | full text | confirmed |
| C-006 | Yu et al., arXiv:1002.0946 | full text | confirmed |
| C-007 | Aoki, arXiv:2402.12740 | full text | confirmed |
| C-008 | Wu et al., arXiv:2305.19033 | full text | confirmed |
| C-009 | Yang et al., arXiv:2503.13143 | full text | confirmed |
| C-010 | Yin et al., arXiv:2503.21506 | full text | confirmed |
| C-011 | Sharma et al., arXiv:2503.17450 | full text | confirmed |
| C-012 | Jiao et al., arXiv:1908.02846 | full text | confirmed |
| C-013 | Gu et al. (pair density wave), arXiv:2209.10859 | full text | confirmed |
| C-014 | Theuss et al., arXiv:2307.10938 | full text | confirmed |
| C-015 | Gu et al. (surface state), arXiv:2501.16636 | full text | confirmed |
| C-016 | JCGM 100:2008, uncertainty guide | full text | confirmed |
| C-017 | Wilkinson et al., FAIR principles | full text | confirmed |
| C-018 | Aishwarya et al., arXiv:2207.09491 | full text | confirmed |

## Appendix C: Limits of this review

- Research papers were read as arXiv versions; their published versions were not opened.
- Refs. 1-35 (except 6's record), 38, 44 and 45 were checked at most as records; ref. 31 was not checked.
- The mirror-symmetry argument (I-3) is the reviewer's own derivation, re-derived in Phase 7, and has not been checked numerically or by a specialist.
- Values were read from figures; no raw data or code are available.
- Checklist benchmarks marked "unverified judgement" (P-25, P-28) have no opened source.
