# Review of "Semi-Dirac States and Quantum Linear Magnetoresistance in Helimagnetic Pnictide MnP"

| | |
|---|---|
| Paper | arXiv:2609.09781v1 |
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

The paper reports magnetometry, XMCD and magnetotransport on MnP crystals with DFT for three magnetic states. The measured core holds: a very clean crystal (RRR 467) with magnetoresistance near 780 % at 14.8 T and 4 K that is linear in field above about 5.5 T. The two main interpretations do not. The quantum-limit (Abrikosov) explanation has no demonstrated pocket or measured density, rests on an undetermined phase factor, and gives no account of how a tiny pocket could govern a metal with about 10²² carriers per cm³. The assignment of the anomalous Hall effect to skew scattering omits the temperature dependence of the magnetisation; including it moves a large part of the signal, often more than half, into the term usually read as intrinsic.

**In plain language.** The authors measured how strongly a magnetic field raises the electrical resistance of a manganese phosphide crystal, and the large, straight-line rise is well documented. Their explanation, that a very small group of electrons behaves in an extreme quantum way, is not shown. Their reading of a second effect, a sideways voltage from magnetism, leaves out that the magnetism itself changes with temperature.

## 2. What the paper establishes

- Structure, orientation and transition behaviour (A-01, A-02, B-01, B-02, B-03): refinements at two temperatures and clear magnetisation anomalies near 0.85 and 4.5 T along [101].
- XMCD tracks bulk magnetisation (B-06).
- Large non-saturating MR (C-01), linear from about 5.5 to 15 T at 4, 9 and 20 K (C-02), with a drop at the FAN-FM2 boundary (C-03) and negative MR above 100 K (C-05). Digitizing the vector curves confirms these.
- Simple electron-hole compensation is disfavoured by the linear field dependence and positive Hall slope (F-02, in narrowed form).
- A disorder-driven origin of the linear MR is unlikely (F-01), and the quoted order of carrier density agrees with the Hall data shown (F-03).
- A Hall signal that departs from the simple ordinary-plus-anomalous form in the FAN phase, consistent with an earlier report (D-05, in narrowed form).

## 3. Main problems

### 3.1 Critical

#### I-1: The quantum-limit explanation of the linear MR is not established (F-06, F-07, F-04, E-05, G-02)

- No pocket is shown: one band path, no Fermi surface, no density, no quantum oscillations (Fig. 8; E-05).
- The quoted critical fields use the lowest end of a phase factor γ that the cited CrAs work says cannot be determined [C-001]. Over γ = 0 to 1 the fields at 0 K are 2.4-5.4 T (FM2), 3.3-7.3 T (FAN) and 9.4-20.8 T (SCR). For FM2 and FAN all of these are within reach of 15 T, so the obstacle is the missing pocket, not γ.
- Linear MR persists at 20 K, where kT = 1.7 meV exceeds ħeB/m* = 1.0 meV at 5.5 T, against the condition in Eq. 9.
- Eq. 8 gives R = 1/(n0 e). For n0 ≤ 3×10¹⁸ cm⁻³ this means ρxy ≥ 10³ µΩ cm at 5 T, against measured values below 0.5 µΩ cm. So the pocket can only be a minority channel (of order 3×10⁻⁴ of carriers or less) in parallel with the rest, and nothing shows it can control ρxx up to an 800 % change.
- Ordinary transport is not excluded: with n ≈ 10²² cm⁻³ and ρ0 = 0.139 µΩ cm, µ ≈ 0.45 m²/Vs and µB ≈ 7 at 15 T (about 1 for n = 6×10²² cm⁻³). The Hall sign and the linear shape disfavour simple compensation, not open orbits or other multiband effects.
- The explanation offered for the non-linear FAN phase is untested (F-05, minor).

What would resolve it: Shubnikov-de Haas analysis of the pocket, its mobility, and a two-channel conductivity calculation reproducing ρxx and ρxy.

#### I-2: The AHE scaling omits the change of magnetisation (D-02, D-03)

Eq. 4 has ρ_AHE proportional to M, but Fig. 7b fits ρ_AHE itself against ρxx while M falls from about 1.07 (100 K) to 0.8 µB/f.u. (260 K) and further toward TC (Fig. 3e). The highest points turn down and miss the fit by up to 28 %. This review refitted digitized points. Without M, the ρxx² term is 3-5 % of the signal for the points up to 250 K. Divided by M it is 55-71 % for the same points, and 27-69 % for all twelve depending on whether M is taken at 5 T or extrapolated to zero field. The split is not determined by the analysis shown. The dominant "phonon skew" term also runs against the finding of the work that introduced this form, in Fe films, that phonons add little skew scattering [C-002]. The refit uses values read from figures and shows that the conclusion depends on the omission; it does not by itself fix the mechanism.

What would resolve it: ρ_AHE/M scaling with M measured on the Hall crystal, and crystals of different residual resistivity.

### 3.2 Major

#### I-3: Topological origin of the Hall residual, especially in the screw phase (D-05, D-06)

The residual is what is left after a baseline with a single-carrier ordinary term. No R0, S_H or fit window is listed, and no two-band alternative is tried, although ρxx changes by hundreds of percent with field at low T. The fan-phase anomaly is visible and was reported before [C-003]. In the screw window only a small excess over a baseline that itself jumps at the transition is shown.

#### I-4: Semi-Dirac form and meV-scale shifts from DFT (E-01, E-02)

One branch is shown along two directions. The "quadratic" fit contains an unreported linear coefficient. Spin-orbit coupling, convergence and the Fermi-level method are not reported, while the conclusion turns on differences down to 0.5 meV.

#### I-5: Growth of the T² coefficient read as s-d scattering (C-07)

The largest α_mag is at 5 T, in FM2, where the paper's Discussion says s-d scattering is strongly suppressed. Orbital MR can also change the fitted T² coefficient.

## 4. Minor and cosmetic points

- C-06: two figures disagree on the resistivity at 2 T. Fig. 5a and Table III give ρ(2 T)/ρ(0) − 1 ≈ 120 % at about 5 K; Fig. 6a gives about 264 % at 4 K and 146 % at 9 K. At 5 T Table III (224 %) and the 4 K curve (235 %) agree, and the headline results come from Fig. 6a, but the protocol behind the difference needs stating.
- F-02: compensation is set aside reasonably in its simple form only.
- F-05: the explanation for the FAN phase is a hedged, untested proposal.
- A-03: a TEM image cannot show absence of disorder.
- B-04: Mn²⁺-like XAS in surface-sensitive yield may reflect surface oxide; a high-spin Mn²⁺ value (about 5 µB) is far from 0.59 µB.
- B-05: sum-rule inputs and uncertainties missing.
- C-04: FM1 MR at 60 and 80 K is zero within scatter, not weakly negative.
- C-08: Kohler violation across phase boundaries does not count scattering processes.
- D-01: R0 not listed; ρxy is negative at 20 K.
- D-04: the departure from Eq. 4 depends on the single-carrier baseline.
- D-07: cone-phase explanation is unmeasured.
- E-03 (Contradicted): the stated uncertainties are not in Appendix C.
- E-04: line colour does not show growing hole character; the featured pocket is electron-like.
- E-06: the cited source of the FAN structure describes a different fan [C-007].
- G-01: earlier MnP MR work is not cited [C-006].

![Fig. 5a low-temperature region beside Fig. 6a](figures/fig5a_fig6a.png)

*What to look at: at 2 T the 5 K value in the left panel (blue, about 0.31 against 0.14 µΩ cm) is far below what the 4 K and 9 K curves on the right imply. From Figs. 5a and 6a of Chowdhury et al., arXiv:2609.09781v1; cropped and placed side by side.*

## 6. References

Supports: [8], [12], [23], [53]. Supports in part: [11] (no value of γ), [34] (abstract only), [35] (no screw-phase chirality stated). Does not support: [62] for the FAN arrangement described. Could not access: [32], [33]. Record check of 56 linked references: no real mismatch.

## 7. Methods

Crystal quality, structure and magnetometry are sound, and the high-field MR is clean. Gaps: crystal-to-figure mapping, field history and alignment; M normalisation and baseline tests in the Hall analysis; DFT convergence and SOC; no uncertainties on fitted or DFT quantities; no data statement. Raw Hall data are antisymmetrised as stated; MR curves are evidently symmetrised, which is not stated.

## 8. What would settle the open questions

1. Shubnikov-de Haas analysis (dρ/dB against 1/B, several T and angles) for pocket density, mass and phase. (Smallest set for I-1, with item 2.)
2. Multiband fit of σxx and σxy and a two-channel estimate of the pocket's share.
3. Scaling of ρ_AHE/M with crystals of different ρ0. (Resolves I-2.)
4. One stated protocol for ρ(T, H) and ρ(H) on one crystal.
5. THE residual under alternative baselines, with uncertainties.
6. DFT with SOC, convergence and 3D Fermi surfaces.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| C-01: nearly 800 % MR at 4 K, 15 T | established |
| C-02: linear MR in FM2 | established |
| D-02: skew-scattering AHE | not established |
| D-05: THE in FAN | established in part |
| D-06: THE in SCR | established in part |
| E-01: semi-Dirac crossing at Y | established in part |
| E-02: crossing approaches E_F | established in part |
| F-06: pocket reaches the extreme quantum limit | not established |
| F-07: LPMR explained by Abrikosov theory | not established |
| G-02: magnetic state tunes quantum magnetotransport | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | No structural transition to 30 K | 1 | Supported | none | High |
| A-02 | Face and growth direction | 1 | Supported | none | High |
| A-03 | Absence of disorder | 1 | Partially Supported | Minor | High |
| B-01 | TC and screw transition | 1 | Supported | none | High |
| B-02 | Field-induced transitions along [101] | 1 | Supported | none | Medium |
| B-03 | No FAN phase along b | 1 | Supported | none | High |
| B-04 | Mn valence | 2 | Unsupported | Minor | Medium |
| B-05 | Sum-rule moment | 1 | Partially Supported | Minor | Medium |
| B-06 | XMCD follows bulk magnetisation | 1 | Supported | none | High |
| C-01 | Size of the magnetoresistance | 2 | Supported | none | High |
| C-02 | Linearity in FM2 | 2 | Supported | none | High |
| C-03 | Drop at the FAN-FM2 boundary | 1 | Supported | none | High |
| C-04 | Sign pattern at 50-90 K | 1 | Partially Supported | Minor | High |
| C-05 | Negative MR at and above 100 K | 1 | Supported | none | High |
| C-06 | Two-term fit and its coefficients | 1 | Partially Supported | Minor | High |
| C-07 | α_mag and s-d scattering | 2 | Unsupported | Major | High |
| C-08 | Kohler violation | 1 | Partially Supported | Minor | Medium |
| D-01 | Sign of R0 | 2 | Partially Supported | Minor | Medium |
| D-02 | Skew-scattering-dominated AHE | 2 | Unsupported | Critical | Medium |
| D-03 | Fitted AHE coefficients | 2 | Partially Supported | Major | High |
| D-04 | Hall data depart from Eq. 4 | 1 | Partially Supported | Minor | Medium |
| D-05 | Topological Hall effect in FAN | 2 | Partially Supported | Major | Medium |
| D-06 | Topological Hall effect in SCR | 2 | Partially Supported | Major | Low |
| D-07 | Origin of the screw-phase signal | 2 | Unsupported | Minor | Medium |
| E-01 | Semi-Dirac-like crossing | 2 | Partially Supported | Major | Medium |
| E-02 | Crossing approaching the Fermi level | 2 | Partially Supported | Major | Medium |
| E-03 | Stated uncertainties are absent | 1 | Contradicted | Minor | High |
| E-04 | Growing hole-like character | 2 | Unsupported | Minor | Medium |
| E-05 | Existence of a small pocket | 2 | Unsupported | Major | Medium |
| E-06 | FAN input structure | 1 | Partially Supported | Minor | Medium |
| F-01 | Disorder mechanism set aside | 1 | Supported | none | Medium |
| F-02 | Compensation set aside | 2 | Partially Supported | Minor | Medium |
| F-03 | Carrier density | 1 | Supported | none | Medium |
| F-04 | Estimated critical fields | 2 | Partially Supported | Major | High |
| F-05 | Why FAN is not linear | 2 | Unsupported | Minor | Medium |
| F-06 | Access to the extreme quantum limit | 3 | Unsupported | Critical | Medium |
| F-07 | LPMR explained by Abrikosov theory | 3 | Unsupported | Critical | High |
| G-01 | Gap statement | 1 | Partially Supported | Minor | Medium |
| G-02 | Model system with tunable quantum transport | 3 | Partially Supported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Q. Niu et al., Quasilinear quantum magnetoresistance in pressure-induced nonsymmorphic superconductor chromium arsenide, Nat. Commun. 8, 15358 (2017) | full_text | confirmed |
| C-002 | Y. Tian, L. Ye, X. Jin, Proper scaling of the anomalous Hall effect, Phys. Rev. Lett. 103, 087206 (2009) | full_text | confirmed |
| C-003 | Y. Shiomi, S. Iguchi, Y. Tokura, Emergence of topological Hall effect from fanlike spin structure as modified by Dzyaloshinsky-Moriya interaction in MnP, Phys. Rev. B 86, 180404 (2012) | abstract | confirmed |
| C-004 | T. Yamazaki et al., Novel magnetic chiral structures and unusual temperature hysteresis in the metallic helimagnet MnP, J. Phys. Soc. Jpn. 83, 054711 (2014) | full_text | confirmed |
| C-005 | D. J. Campbell et al., Topologically driven linear magnetoresistance in helimagnetic FeP, npj Quantum Mater. 6, 38 (2021) | full_text | confirmed |
| C-006 | A. Takase, T. Kasuya, High field magnetoresistance in MnP, J. Phys. Soc. Jpn. 49, 489 (1980) | abstract | confirmed |
| C-007 | N. Jiang et al., Chirality memory stored in magnetic domain walls in the ferromagnetic state of MnP, Phys. Rev. Lett. 126, 177205 (2021) | full_text | confirmed |
| C-008 | Q. Niu et al., Nonsaturating large magnetoresistance in the high carrier density nonsymmorphic metal CrP, Phys. Rev. B 99, 125126 (2019) | full_text | confirmed |
| C-009 | M. M. Parish, P. B. Littlewood, Non-saturating magnetoresistance in heavily disordered semiconductors, Nature 426, 162 (2003) | full_text | confirmed |
| C-010 | J.-G. Cheng et al., Pressure induced superconductivity on the border of magnetic order in MnP, Phys. Rev. Lett. 114, 117001 (2015) | full_text | confirmed |
| C-011 | A. A. Abrikosov, Quantum linear magnetoresistance, Europhys. Lett. 49, 789 (2000) | metadata | unverified |
| C-012 | C. T. Chen et al., Experimental confirmation of the x-ray magnetic circular dichroism sum rules for iron and cobalt, Phys. Rev. Lett. 75, 152 (1995) | abstract | confirmed |
| C-013 | A. Takase, T. Kasuya, Temperature dependences of electrical resistivity in MnP, J. Phys. Soc. Jpn. 48, 430 (1980) | abstract | confirmed |

## Appendix C: Limits of this review

- Values from Figs. 5 and 6 were digitized from vector paths; values from Figs. 3e and 7b were read by eye, and the AHE refit depends on them.
- Abrikosov's papers were not read; Eqs. 8-9 are used as the paper states them.
- [34], the two 1980 MnP transport papers and the sum-rule paper were read as abstracts only; the other sources as arXiv versions.
- The M(T) normalisation in the refit uses five or six temperatures read from Fig. 3e with interpolation; the resulting share is indicative.
- No raw data or DFT inputs were available.
- Benchmarks for the THE-baseline and DFT checklist items are unverified judgement.
