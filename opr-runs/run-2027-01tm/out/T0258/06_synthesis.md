# Review of "Anomalous and Topological Hall Effects in Antiferromagnetic EuSn2As2 Nanostructures"

| | |
|---|---|
| Paper | arXiv:2603.15277v1 |
| Notices on the paper | none found (arXiv abstract page, opened 2027-01-02) |
| Review | standard; 2027-01-02 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports magnetotransport on three exfoliated EuSn2As2 flakes and concludes that, besides multiband ordinary and anomalous Hall terms, there is a topological Hall effect from chiral spin textures. The magnetoresistance, its saturation fields and a sign-reversing low-field Hall feature below TN = 24 K are shown, and the feature repeats in a second flake. The chiral-texture interpretation is not established. It is what remains after subtracting a 30 K curve and a fitted magnetization term, no measurement senses spin chirality, and the subtraction does not exclude ordinary multiband changes or a momentum-space anomalous Hall term that is not proportional to magnetization. Two cited sources do not support the statements attached to them in ways that matter: the MnBi2Te4 work reports no real-space chiral texture, and the ARPES work does not show that the bulk bands are unchanged across TN.

**In plain language.** The measurements show an unusual bump in the sideways voltage of this magnetic crystal at low temperature. The paper says tiny twisted patterns of magnetic moments cause it. The bump looks real, but more ordinary causes have not been ruled out, and nothing in the study observes such patterns.

## 2. What the paper establishes

- A resistance peak at 24 K and a dome-shaped negative magnetoresistance in the canted antiferromagnetic state, in three devices (A-03, A-09).
- Saturation fields of about 4.9 T (out of plane) and 3.6 T (in plane), equal to published bulk values (A-04), and J and Ku values that recompute from them (A-11, apart from a unit).
- A weak low-field magnetoresistance peak that follows the in-plane field component, at a field scale matching published antiferromagnetic domain alignment (A-07, A-08).
- A persistent non-linear ordinary Hall background, reasonably read as multiband (B-03); hole-dominated transport (B-01).
- Below TN, a Hall contribution that reverses sign near 2.5 T and so cannot be proportional to the magnetization (C-03, C-04). It is visible in Fig. 3c before any magnetization scaling, and appears in the 60 nm flake (C-07, with lower amplitude).
- The feature does not depend on which temperature above TN serves as background (Figs. S3, S6d).

The analysis steps are shown one by one (Fig. S1), and the authors state that the two-band parameters compensate each other.

## 3. Main problems

### 3.1 Critical

#### I-1: A subtraction residual is read as chiral spin textures (C-08, C-09, C-10, D-01)

The signal called topological is ρxy(T) − ρxy(30 K) − α[M(T) − M(30 K)] (Fig. 3d, SI C). The text calls a non-zero remainder "direct evidence" of scattering on chiral real-space defects. That needs the ordinary Hall term to equal the 30 K curve and every anomalous term to be proportional to M. Neither is shown. Open explanations:

1. The ordinary multiband term may change with magnetic order, and with field below Hs (I-2).
2. An intrinsic anomalous Hall term from momentum-space Berry curvature need not follow M in a canted state; this is reported for MnBi2Te4 [C-003][C-014].
3. Two anomalous channels of opposite sign, or domain-wall scattering unrelated to chirality [C-004].

The review the paper cites as [7] states that THE measurements in isolation should not be considered sufficient evidence for chiral spin textures [C-002]. A uniformly canted two-sublattice state is coplanar, so it has no scalar spin chirality; a texture would have to be an additional structure, and none is observed. Zero-field neutron diffraction finds collinear A-type order [C-008]. Of the candidates listed on p.6, the helix has no support in this compound (C-11) and the domain-wall source reports an effect unrelated to chirality (C-12).

The strongest reply from the paper is that the feature does not come from the choice of background temperature: 35 and 40 K residuals stay near zero (Fig. S3) and the 60 nm flake shows it with a 40 K background (Fig. S6d). That is right, but it compares states above TN with one another and senses no chirality.

A size estimate does not decide it (calculation; one carrier type and full spin polarization assumed): 0.29 µΩ cm / (1.1×10^-8 Ω m/T) ≈ 0.26 T of effective field, one flux quantum per (130 nm)^2.

What would resolve it: a probe of chirality under a c-axis field of 2–3 T (neutron or resonant x-ray scattering, or magnetic imaging of the flakes), together with a Hall analysis that bounds items 1–3. The claim of clear evidence "for the first time" (D-01) and the existence of textures (C-09) depend on the same result.

### 3.2 Major

#### I-2: The temperature-independent background is assumed, not shown (B-06, B-07, C-01)

The subtraction rests on temperature-independent carriers (p.4, SI C). The paper's own two-band fits give nh for the 110 nm flake rising from about 1.3×10^20 (2 K) to 4×10^20 cm−3 (30 K) and ne falling about tenfold (Fig. S2); the fits are degenerate, so the densities are not determined either way. The nearly constant high-field slope (Fig. 3a) and a bulk study reporting a carrier concentration unaffected by magnetic order [C-009] (abstract) speak for the authors. Above TN the choice of background also matters little: residuals at 35 and 40 K stay within about 0.07 µΩ cm (Fig. S3), well below the 0.29 µΩ cm signal. None of this shows that the non-linear ordinary term is the same below TN, where it is subtracted.

The support cited for unchanged bands, ref. [1], reports no observable change of the topological surface states across TN, and says the expected bulk reconstruction was not identified because of low intensity [C-001] (preprint read).

α is then set so that the residual averages zero above 10 T, so the anomalous Hall term (C-01) is whatever high-field mismatch remains, and the statement that the residual vanishes above Hs is partly by construction (C-05). An anomalous Hall effect in this compound is reported elsewhere [C-005][C-012], so its presence is credible; its size and field dependence here are not fixed.

What would resolve it: an ordinary term constrained below TN (a global fit including the magnetic terms, or quantum oscillations), and α with its uncertainty.

#### I-3: The MnBi2Te4 precedent and the generalization are not supported (D-02, D-03)

The abstract says real-space chiral spin texture was "already reported" in MnBi2Te4. Ref. [16] reports an intrinsic anomalous Hall effect from momentum-space Berry curvature of a canted structure, with no topological Hall effect and no real-space texture [C-003]. Later work on MBE films explains the non-linear scaling by canting without planar chiral textures [C-014]. Other MnBi2Te4 reports of Hall humps may exist; the paper cites none and none was opened. EuIn2As2 does have a reported THE [C-010]. With this compound (I-1) and MnBi2Te4 unestablished, the suggested generality has little behind it.

## 4. Minor and cosmetic points

- A-01: the Hall residual exists for two flakes, not "all".
- A-02: the contact explanation of the resistivity spread is untested.
- A-05: isotropic MR is compatible with ref. [21] but does not single it out.
- A-06: J differs from ref. [15] by a factor 1.56; an 11 % magnetization uncertainty cannot explain it (the implied µ0Ms is about 0.40 T against 0.62 T).
- A-10: a maximum at TN is not resolved on the 60 nm temperature grid.
- A-11: He is a field; it is printed in J/m3 (1.8 T is 1.4×10^6 A/m).
- B-02: bulk crystals are not uniformly linear. The preprint of ref. [19] reports a Hall kink near 3.2 T below TN [C-005]; the paper should discuss it.
- B-04: free four-parameter fits do not "confirm" an electron population.
- B-05: 1/(e·slope) is an effective Hall number, not the total carrier density.
- C-02, C-05: Δρ30K is not constant above Hs, and the 2 K residual reaches ±0.08 µΩ cm near 10 T.
- C-06: a 0.065 µΩ cm residual remains at 27 K, above TN, in the 60 nm flake (Fig. S6d).
- C-07: 60 nm amplitudes are 20–27 % lower and the 17 K shape differs.
- C-14: "no hysteresis" is asserted; no sweep directions are shown.
- C-11, C-12, C-13: the helix is speculative; ref. [5] reports a domain-wall anomalous Hall effect that it calls irrelevant to spin chirality, not a topological Hall effect; it does not call EuAl2Si2 van der Waals.
- p.4 says the negative MR is "two times smaller than in [17]"; the abstract of [17] gives 13 % against 4–5 % here [C-009].
- The legend of Fig. S7b lists a 0° trace, which cannot be plotted against H sin θ.
- "Data for 140 nm was published before" has no reference.

## 6. References

Support their use: [12] (EuIn2As2 THE), [18] and [22] (domain field), [23] (domain imaging), [28] (EuZn2As2 THE; a correction notice is on its record and was not opened). Support in part: [1], [14], [15], [17], [19], [24]. Do not support or contradict: [16] (no chiral texture in MnBi2Te4), [7] (warns against the inference drawn), [5] (anomalous, not topological, Hall effect). The others are background and were checked at record level or not at all. Bac et al. (arXiv:2103.15801) is relevant work the paper does not cite [C-014].

## 7. Methods

- Devices: qualitative transport repeats across three flakes; geometry and uncertainties are not given.
- Hall decomposition: steps are shown and the background temperature above TN matters little; the ordinary term below TN, the α window and smoothing are untested (gap).
- Magnetometry: the reference crystal has a second plateau the paper says the flakes lack (gap).
- Processing: smoothing windows, α values and sweep-direction data are missing.
- Replication: the low-temperature peak repeats in two flakes.
- Availability: no data or code statement.

## 8. What would settle the open questions

The first two items are the smallest set that would resolve the Critical finding.

1. A chirality-sensitive measurement or magnetic imaging under a 2–3 T c-axis field.
2. A Hall analysis with an ordinary term constrained below TN and a momentum-space term non-linear in M, showing whether a remainder survives.
3. Both sweep directions before antisymmetrization.
4. The same analysis for all three flakes, with M from a crystal free of the secondary phase.
5. Raw data and analysis scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-03: negative MR tied to canted AFM state | established |
| A-04: saturation fields 4.9 T and 3.6 T | established |
| B-03: non-linear ordinary Hall from several bands | established |
| C-01: anomalous Hall effect in the CAF state | established in part |
| C-08: topological Hall effect from chiral textures | not established |
| C-09: chiral textures exist in EuSn2As2 | not established |
| C-10: residual is direct evidence of chiral scattering | not established |
| D-01: first clear evidence of THE | not established |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Flakes behave alike | 1 | Partially Supported | Minor | High |
| A-02 | Contacts explain resistivity spread | 1 | Unsupported | Minor | Medium |
| A-03 | Negative MR tied to canted AFM | 1 | Supported | none | High |
| A-04 | Saturation fields | 1 | Supported | none | High |
| A-05 | Isotropy supports the MR theory | 2 | Partially Supported | Minor | Medium |
| A-06 | Crystal size explains the J discrepancy | 1 | Unsupported | Minor | High |
| A-07 | Low-field peak and AFM domains | 1 | Supported | none | Medium |
| A-08 | Peak depends on in-plane field | 1 | Supported | none | Medium |
| A-09 | No second-plateau kink in flakes | 1 | Supported | none | High |
| A-10 | Largest negative MR at TN | 1 | Partially Supported | Minor | Medium |
| A-11 | Exchange and anisotropy values | 1 | Partially Supported | Cosmetic | High |
| B-01 | Hole-dominated, weakly T-dependent Hall | 1 | Supported | none | High |
| B-02 | Flakes non-linear, unlike bulk | 2 | Partially Supported | Minor | Medium |
| B-03 | Multiband ordinary Hall response | 2 | Supported | none | Medium |
| B-04 | Majority holes and minority electrons confirmed | 1 | Partially Supported | Minor | High |
| B-05 | Carrier density from high-field slope | 1 | Partially Supported | Minor | High |
| B-06 | ARPES shows unchanged bands across TN | 2 | Unsupported | Major | Medium |
| B-07 | Carrier densities temperature independent | 2 | Unsupported | Major | Medium |
| C-01 | Anomalous Hall effect in the CAF state | 2 | Partially Supported | Major | Medium |
| C-02 | Saturates to non-zero value above Hs | 2 | Partially Supported | Minor | High |
| C-03 | Residual not proportional to magnetization | 2 | Supported | none | High |
| C-04 | Low-field peak below Hs | 1 | Supported | none | High |
| C-05 | Residual vanishes above Hs | 2 | Partially Supported | Minor | High |
| C-06 | Residual vanishes around TN | 1 | Partially Supported | Minor | High |
| C-07 | 60 nm flake reproduces the residual | 2 | Partially Supported | Minor | High |
| C-08 | Topological Hall effect from chiral textures | 3 | Unsupported | Critical | High |
| C-09 | Chiral textures exist | 3 | Unsupported | Critical | High |
| C-10 | Residual is direct evidence | 3 | Unsupported | Critical | High |
| C-11 | Tripod/helix candidate | 2 | Unsupported | Minor | Medium |
| C-12 | Domain walls as a THE source in EuAl2Si2 | 2 | Contradicted | Minor | High |
| C-13 | EuAl2Si2 analogy | 2 | Partially Supported | Minor | Medium |
| C-14 | No hysteresis | 1 | Unsupported | Minor | High |
| D-01 | First clear evidence of THE | 3 | Unsupported | Critical | High |
| D-02 | Chiral texture already reported in MnBi2Te4 | 2 | Unsupported | Major | High |
| D-03 | Generality across magnetic 3D TIs | 3 | Unsupported | Major | High |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Li et al., Dirac Surface States in Intrinsic Magnetic Topological Insulators EuSn2As2 and MnBi2nTe3n+1, Phys. Rev. X 9, 041039 (2019) | full_text | confirmed |
| C-002 | Kimbell et al., Challenges in identifying chiral spin textures via the topological Hall effect, Communications Materials 3, 19 (2022) | full_text | confirmed |
| C-003 | Lee et al., Spin scattering and noncollinear spin structure-induced intrinsic anomalous Hall effect in antiferromagnetic topological insulator MnBi2Te4, Phys. Rev. Research 1, 012011 (2019) | full_text | confirmed |
| C-004 | Xia et al., Giant Domain Wall Anomalous Hall Effect in a Layered Antiferromagnet EuAl2Si2, Phys. Rev. Lett. 133, 216602 (2024) | full_text | confirmed |
| C-005 | Li et al., Magnetic properties of the layered magnetic topological insulator EuSn2As2, Phys. Rev. B 104, 054435 (2021) | full_text | confirmed |
| C-006 | Golovchanskiy et al., Magnetic resonances in EuSn2As2 single crystal, Journal of Magnetism and Magnetic Materials 562, 169713 (2022) | full_text | confirmed |
| C-007 | Lv et al., Thickness-Dependent Magnetism and Topological Properties of EuSn2As2, ACS Applied Electronic Materials 4, 3212 (2022) | abstract | confirmed |
| C-008 | Pakhira et al., A-type antiferromagnetic order and magnetic phase diagram of the trigonal Eu spin-7/2 triangular-lattice compound EuSn2As2, Phys. Rev. B 104, 174427 (2021) | full_text | confirmed |
| C-009 | Chen et al., Negative Magnetoresistance in Antiferromagnetic Topological Insulator EuSn2As2, Chinese Physics Letters 37, 047201 (2020) | abstract | confirmed |
| C-010 | Yan et al., Field-induced topological Hall effect in antiferromagnetic axion insulator candidate EuIn2As2, Phys. Rev. Research 4, 013163 (2022) | full_text | confirmed |
| C-011 | Yi et al., Topological Hall effect driven by short-range magnetic order in EuZn2As2, Phys. Rev. B 107, 035142 (2023) | full_text | confirmed |
| C-012 | Ma et al., Layer-Dependent Transport Properties of the Magnetic Topological Material EuSn2As2 Down to a Two-Dimensional Limit, ACS Nano 20, 790 (2026) | abstract | confirmed |
| C-013 | Saatjian et al., Quantum decoherence by magnetic fluctuations in a magnetic topological insulator, npj Quantum Materials 10, 81 (2025) | full_text | confirmed |
| C-014 | Bac et al., Topological response of the anomalous Hall effect in MnBi2Te4 due to magnetic canting, npj Quantum Materials 7, 46 (2022) | full_text | confirmed |
| C-015 | Riberolles et al., Magnetic crystalline-symmetry-protected axion electrodynamics and field-tunable unpinned Dirac cones in EuIn2As2, Nature Communications 12, 999 (2021) | abstract | confirmed |
| C-016 | Takeda et al., Incommensurate magnetic order in an axion insulator candidate EuIn2As2 investigated by NMR measurement, npj Quantum Materials 9, 67 (2024) | abstract | confirmed |
| C-017 | Pakhira and Johnston, Antiferromagnetic domains in a single crystal of the A-type spin-7/2 trigonal topological insulator EuSn2As2 (2024) | full_text | confirmed |
| C-018 | Grigoriev et al., Universal negative magnetoresistance in antiferromagnetic metals from symmetry breaking of electron wave functions, Communications Materials 6, 252 (2025) | abstract | confirmed |

## Appendix C: Limits of this review

- Raw data are not available; values read from plots carry reading uncertainty, and the ordinary term below TN could not be tested.
- Read as preprints, published versions not opened: [1], [5], [12], [15], [18], [19], [23], [28], Bac et al. Findings on B-02 and B-06 rest on the preprints of [19] and [1].
- Abstract only: [14], [17], [21], [24], [27], [11].
- Not opened beyond the record: [2]–[4], [6], [8]–[10], [13], [20], [25], [26], [29].
- The correction notice on [28] was not opened.
- The published J and Ku of [15] could not be checked; the preprint does not print them.
- MnBi2Te4 Hall studies beyond refs. [16] and Bac et al. were not surveyed; others may report a topological Hall effect.
