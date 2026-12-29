# Review of "Anisotropic transport of Josephson vortices in atomic-layer superconductors on vicinal surfaces"

| | |
|---|---|
| Paper | arXiv:2608.01196v1 (also published as Phys. Rev. B 114, 055422; that version was not read) |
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

The paper images step-bound vortices on √7×√3-In and compares sheet resistance with current across and along parallel atomic steps. The images are convincing and consistent with earlier work, and the two sets of films differ strongly in field: near 0.1 T their low-temperature resistances differ by a factor of several hundred or more. The interpretation goes further than the data. Each current direction was measured on different films, the films probed across steps are fully resistive by 0.14 T at every temperature, and the mechanisms named (pinning-free one-dimensional flow, quantum tunneling) are not tested against ordinary explanations. The most important gap is the lack of a both-directions measurement on one film.

**In plain language.** The authors look at magnetic whirlpools in an extremely thin superconductor with a staircase-like surface. They show the whirlpools sit on the step edges, and that electrical resistance behaves very differently in films wired along versus across the steps. Because different films were used for the two directions, how much of that difference is due to direction, and why it happens, is not yet settled.

## 2. What the paper establishes

- The surface is a roughly parallel step array near the design spacing (A-01), with a superconducting gap consistent with earlier values (A-05).
- Elongated vortices sit on steps (A-07), in line with earlier imaging (A-03, A-02).
- The raw transport observations for A1 and B1: a zero-field transition near 3.0 K (B-01), resistance onset between 0.06 and 0.16 T across steps (B-03), and none resolved along steps up to 0.16 T, with a rise above 0.22 T (B-04, B-07).
- A and B films differ systematically, and each pair agrees in ordering (B-08, narrowed).
- The averaged ratio α plotted in Fig. 5 reaches 10^2-10^3 along the Ttrans∥ line (E-03).
- R = BΦ0µ is correct (B-11), and Ttrans⊥ agrees with the scaling-derived Tc2 (C-01). The dopant control rests on earlier work (A-04).
- Done well: R(T) is shown at many fields for the main films, two films per direction are used, and crossover definitions are stated.

## 3. Main problems

### 3.1 Critical

None.

### 3.2 Major

#### I-1: Direction is confounded with film (B-09, B-10)

A1/A2 carry current across the steps and B1/B2 along them; no film is measured both ways (p. 4). The paper has points in its favour: two films per direction, close agreement of A1 with A2, similar normal-state values (160 and 170 Ω) and zero-field transitions, and earlier films of similar miscut agree closely in coherence length [C-005]. But B1 and B2 differ by about 0.06 T in threshold, and the A films reach the whole normal resistance at 0.14 T down to 0.4 K (Figs. 3a, 4f), where Tc2 from the B films is about 1.9 K and free flux flow with the paper's Bc2 = 0.28 T would give about half. Either the A films lose superconductivity at a lower field, or their resistance is not free vortex motion alone. So the resistance contrast is in the data, but its identification with a vortex-mobility ratio, and the statement that vortices are mobile only along steps between Ttrans∥ and Tc2, are not established. Resolve with an L-shaped or crossed pattern on one film; a rotated-probe measurement on one sample of this surface has been done before [C-004].

![Low-temperature resistance against field for the four films](figures/fig4f.png)

*What to look at: the A films (blue) saturate at the normal value by 0.14 T; the two B films (red, pink) differ from each other by about 0.06 T. From Fig. 4(f) of Qian et al., arXiv:2608.01196v1; cropped.*

#### I-2: "Pinning-free one-dimensional flow" and the mechanism map are not shown (D-07, D-08, E-02)

Free flux flow gives R ≈ RN·B/Bc2 through the origin [C-001], slope about 3.6 T⁻¹ for Bc2 = 0.28 T. Fig. 4f shows zero below a threshold and then slopes of about 10-19 T⁻¹. A Josephson-junction array need not follow that magnitude, so this is "not shown" and not "contradicted". The A films at 0.14-0.16 T look like normal films, and the upper end of the 0.10-0.20 T window is set by B1; B2 is already strongly resistive at 0.18-0.20 T. What stands is that the A films lose their activation barrier near 0.10 T while the B films keep one. The phase diagram's crossover lines stand; its mechanism labels depend on this issue and on I-3.

#### I-3: Quantum tunneling is not tested (D-09)

The only evidence is that resistance levels off at low temperature. Saturation of this kind has been removed by filtering in other thin films [C-002], and a review the paper cites asks that it be shown to be intrinsic [C-006]. The main text states no bias current, filtering or thermometry check; the Methods supplement could not be read. Repeat with filtered lines and several currents. The paper's further suggestion of an anisotropic anomalous metal (D-10) rests on the same saturation.

#### I-4: Activation energies are apparent values from different films (D-01)

The low-field Arrhenius slopes are taken at 2-3 K, near Tc. A constant barrier of 5.7 meV would need a prefactor of order 10^12 Ω (from R ≈ 10 Ω at 1/T ≈ 0.38 K⁻¹ in Fig. 4b) against RN ≈ 170 Ω, so the barrier must depend on temperature and the fitted values are apparent slopes. They also compare different films. What stands: activated-like behaviour with larger apparent slopes in the B films. The core-energy explanation of the difference (D-05, minor) is at most a possible contribution.

## 4. Minor and cosmetic points

- A-06: the zero-field gap map is only in the unavailable supplement (Cannot Evaluate).
- A-10: geometry factor not available (Cannot Evaluate).
- E-01: priority statement not checkable with a limited search (Cannot Evaluate).
- A-08: scan jumps show rearrangement, not motion along steps.
- A-09: pinned cores at constrictions are assumed, not shown, to be irrelevant.
- B-06: the ratio above 10^3 at 0.16 T is for A1/B1. B2 has R(Tmin)/RN ≈ 0.07 there (Fig. 4f), about 12 Ω if its RN is near 170 Ω, giving about 14. Quote the ratio per film pair. The order 10^3 in Fig. 5 near 0.10-0.12 T is unaffected (the separate question of film identity is I-1).
- B-02: the "0.1 Ω" residual looks like noise; no cause tested.
- B-05: zero resistance shows a percolating path, not a large superconducting fraction.
- B-08: B1 and B2 thresholds differ by about 0.06 T.
- C-02: Fig. 3c collapses only near the adjusted point, spreads over more than a decade at x ≈ 1, and labels a 0.00 T trace that these axes cannot hold. The cited method source limits the scaling to above about Tc0/2.
- C-03: manual Tc2 adjustment does not show uniqueness.
- C-04: low-temperature saturation of Bc2 is an eye guide; no point shows it.
- D-02: 3 and 6 meV are apparent values with no stated fit windows.
- D-03: single-vortex regime asserted from few points.
- D-04: Eq. (4) uses 2.0×10²⁸ eV⁻¹m⁻³, the two-spin free-electron value for In; with one spin the estimate is 2.0 meV (2.8 meV with the measured gap), still within the 2-4 meV it is compared with.
- D-05: matching a rough estimate to apparent slopes from different films does not identify core energy as the cause.
- D-06: the logarithm fits only an intermediate range; "Uact∥ for B ≥ 0.05 T" should read Uact⊥.
- D-10: an anomalous metal is suggested from saturation not shown to be intrinsic.
- D-11 (cosmetic): Fig. 4c caption swaps the sample grouping relative to legend and text.
- E-04: no heat-flow measurement; "demonstrated" should be "suggested".
- Methods note (no claim): with 89 nm parallel terraces, the step resistance reported in [3] would predict kilohm-scale resistance across steps, against 160 Ω measured; worth explaining (Topic 2).

## 6. References

[3] and [18] support their use. [8] supports free flux flow as R ∝ H, not a threshold-linear law. [41] supports the scaling method only in a narrower temperature range than used. [44] describes the anomalous metal but asks for controls first. [17] gives comparison values; its films of similar miscut agree closely, which favours the paper on film scatter. Tamir et al. (2019), not cited, bears on the tunneling claim. All were read as arXiv versions.

## 7. Methods

STM characterization and presentation of R(T) are sound. Gaps: direction confounded with film; near-isotropic normal state unexplained; low-temperature controls not reported; fits without windows or intervals; data on request only and a placeholder supplement link.

## 8. What would settle the open questions

1. Both current directions on one film (L-shaped pattern), with Bc2 per film. This is the single most decisive measurement.
2. Low-temperature saturation repeated with filtered lines and a current series.
3. Current-voltage curves and a flux-flow magnitude test at 0.10-0.20 T.
4. Arrhenius analysis with stated windows and U(T).
5. Films with different miscut to vary step density.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-07: Josephson vortices imaged at steps | established |
| B-09: anisotropy ~10^3, proportional to mobility | established in part |
| D-01: activated creep with anisotropic Uact | established in part |
| D-07: 1D pinning-free flow at 0.10-0.20 T | established in part |
| D-09: quantum tunneling at lowest T | established in part |
| E-02: phase diagram of mechanisms | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | step array as designed | 1 | Supported | none | High |
| A-02 | steps act as Josephson junctions | 1 | Supported | none | High |
| A-03 | core size 80-100 nm | 1 | Supported | none | High |
| A-04 | substrate dopants negligible | 1 | Supported | none | Medium |
| A-05 | energy gap and ratio | 1 | Supported | none | High |
| A-06 | gap homogeneous at zero field | 1 | Cannot Evaluate | Minor | High |
| A-07 | Josephson vortices observed at steps | 1 | Supported | none | Medium |
| A-08 | vortices mobile along steps | 2 | Partially Supported | Minor | Medium |
| A-09 | cores pinned at constrictions do not affect transport | 2 | Unsupported | Minor | Medium |
| A-10 | shadow-mask current path gives quantitative resistance | 1 | Cannot Evaluate | Minor | High |
| B-01 | zero-field transition near 3.0 K | 1 | Supported | none | High |
| B-02 | residual 0.1 Ω attributed to stray field | 1 | Unsupported | Minor | Medium |
| B-03 | parallel resistance rises between 0.06 and 0.16 T | 1 | Supported | none | High |
| B-04 | perpendicular resistance below 0.1 Ω up to 0.16 T | 1 | Supported | none | Medium |
| B-05 | large portion of the sample superconducting | 1 | Partially Supported | Minor | High |
| B-06 | anisotropy above 10^3 at 0.16 T | 2 | Partially Supported | Minor | High |
| B-07 | B1 rises only above 0.22 T | 1 | Supported | none | High |
| B-08 | second films reproduce the behaviour | 1 | Partially Supported | Minor | High |
| B-09 | anisotropy of order 10^3, proportional to mobility anisotropy | 2 | Partially Supported | Major | Medium |
| B-10 | mobile only in the parallel direction between Ttrans∥ and Tc2 | 2 | Partially Supported | Major | Medium |
| B-11 | R = BΦ0µ | 1 | Supported | none | High |
| C-01 | Ttrans⊥ tracks the thermodynamic transition | 1 | Supported | none | Medium |
| C-02 | Ullah-Dorsey collapse | 2 | Partially Supported | Minor | High |
| C-03 | Tc2 uniquely determined | 1 | Unsupported | Minor | High |
| C-04 | Bc2 saturates at low temperature | 1 | Unsupported | Minor | High |
| D-01 | thermally activated creep with anisotropic Uact | 2 | Partially Supported | Major | Medium |
| D-02 | 3 meV and 6 meV | 2 | Partially Supported | Minor | Medium |
| D-03 | single-vortex regime from low density | 2 | Unsupported | Minor | Medium |
| D-04 | core-energy difference 4.0 meV | 1 | Partially Supported | Minor | Medium |
| D-05 | anisotropy of Uact due to core energy | 2 | Unsupported | Minor | Medium |
| D-06 | logarithmic field dependence | 2 | Partially Supported | Minor | High |
| D-07 | one-dimensional pinning-free flow at 0.10-0.20 T | 3 | Partially Supported | Major | Medium |
| D-08 | field dependence indicates pinning-free flow | 2 | Unsupported | Major | Medium |
| D-09 | quantum tunneling at the lowest temperatures | 3 | Partially Supported | Major | Medium |
| D-10 | anisotropic anomalous metal | 3 | Unsupported | Minor | Medium |
| D-11 | Fig. 4c caption sample labels | 1 | Contradicted | Cosmetic | High |
| E-01 | directional step pinning never probed | 2 | Cannot Evaluate | Minor | Low |
| E-02 | phase diagram of mechanisms | 2 | Partially Supported | Major | Medium |
| E-03 | α enhanced along the Ttrans∥ line | 2 | Supported | none | Medium |
| E-04 | control of heat-flow directionality demonstrated | 2 | Unsupported | Minor | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Tsen et al., Nat. Phys. 12, 208 (2016) | full_text (arXiv) | confirmed |
| C-002 | Tamir et al., Sci. Adv. 5, eaau3826 (2019) | full_text (arXiv) | confirmed |
| C-003 | Yoshizawa et al., PRL 113, 247004 (2014) | full_text (arXiv) | confirmed |
| C-004 | Uchihashi et al., PRL 107, 207001 (2011) | full_text (arXiv) | confirmed |
| C-005 | Yoshizawa et al., Nat. Commun. 12, 1462 (2021) | full_text (arXiv) | corrected |
| C-006 | Kapitulnik et al., Rev. Mod. Phys. 91, 011002 (2019) | full_text (arXiv) | confirmed |
| C-007 | Saito et al., Nat. Commun. 9, 778 (2018) | full_text (arXiv) | confirmed |

## Appendix C: Limits of this review

- The supplemental material (Methods, Figs. S1-S3) was not available: none in arXiv v1, publisher HTTP 403, repository host blocked.
- The published version was not read; findings may not apply to it.
- Sources were read as arXiv versions. Books and [2], [29-31], [39], [47] were not opened; no verdict rests on them.
- The density-of-states point (D-04) rests on textbook relations not opened here.
- Plot values carry reading uncertainty of a few percent; raw data were not available.
