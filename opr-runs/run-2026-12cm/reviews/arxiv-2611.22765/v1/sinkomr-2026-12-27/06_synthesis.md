# Review of "Universal scaling of brine migration in ice"

| | |
|---|---|
| Paper | arXiv:2611.22765v1 |
| Notices on the paper | none found |
| Review | standard; 2026-12-27 |
| Concerns given | none (standard review) |
| Method | OpenPaperReviewer 0.2.6 |
| Model | Claude Sonnet 5.6 (claude-sonnet-5-6); effort: medium |
| Tool | Claude Code 2.1.358 |
| Citation verification | all |
| Human check | none |

This is an AI-assisted review. It assesses the paper's claims and evidence, not its authors.

## 1. Summary

The paper reports a way to trap many brine inclusions in a thin ice cell and measure how fast they migrate towards warmer ice for four salts. The measurements are the strong part: velocity rises with gradient and towards the front, and normalising by gradient brings the NaCl data close together. The quantitative interpretation does not hold as written. The migration law carries the inclusion conductivity factor twice, the temperature gradient ignores the glass slides, the tabulated diffusivities disagree with the paper's own literature extrapolation, and the ordinate of the collapse figure does not match the table and per-salt data. The most important reason: the step from measured velocity to diffusivity and "master curve" depends on modelling that is not yet right or not yet tested.

**In plain language.** Salty pockets trapped in ice creep towards the warmer side, and the authors filmed many of them. The raw motion looks solid. The numbers said to describe how fast salt spreads inside the pockets are probably too low, by a factor of roughly 1.3 to 2.5. The claim that one curve describes all salts and earlier studies is broader than the data show.

## 2. What the paper establishes

- A protocol that seeds and tracks many brine inclusions (A-01).
- At a given temperature the velocity rises with gradient (B-01), and it rises towards the front (B-02).
- Interfacial phase change is fast compared with migration (C-02).
- Earlier measurements are few (E-07).
- With narrowing: NaCl data scaled by gradient nearly coincide (B-04), concentration has a weak effect (B-03), and chloride velocities follow roughly 1/(T0−T) above a few kelvin (B-05, C-05).

Averaging per trajectory before averaging across trajectories is a sound design. The plotted points reproduce the tabulated fit constants.

## 3. Main problems

### 3.1 Critical

None. Each headline claim survives in a narrower form.

### 3.2 Major

#### I-1: Migration law carries the geometry factor twice (C-04, D-01, D-02, D-04)

No salt enters ice, so at a moving boundary c (u − v_b) = D ∂x c. With the liquid nearly at rest and c = c*(T), v_b = D G_b/(T0−T), with G_b = A_λ Gi once. Methods 6 instead imposes an internal flow v_b(G_b−Gi)/G_b (0.36 v_b for a cylinder), which volume conservation does not allow, and obtains A_λ². At the paper's own Gi the diffusivities become about 497, 379, 308 and 114 µm²/s (KCl, NaCl, CaCl2, MgSO4) instead of 316, 241, 196 and 86 (calculation; the neglected ice–water density difference would lower these by about 8–20%). MgSO4 in addition does not follow the fitted law, so its value has no clear meaning.

#### I-2: Gradient in the ice ignores the glass (A-03)

Eq. (2) treats the cell as ice and water only. Two glass slides carry heat alongside the 100 µm sample. For slide thicknesses between 0.15 and 1 mm (not stated) a parallel-conduction estimate gives Gi ≈ 0.85–0.96 G0, not 0.63 G0 (hypothesis: glass λ ≈ 1 W/m/K, 1D). This stretches the temperature axis by 1.3–1.5×. It would also push A_λ towards 1; combined with I-1 the NaCl value could be near 590 µm²/s. A measured profile or front position would falsify either picture.

#### I-3: The diffusivities do not agree with the extrapolations the paper compares them with (D-03)

Table I: KCl 316 against 582–1043 and NaCl 241 against 435–824 at 253–273 K; MgSO4 86 against 147–289. Only CaCl2 overlaps. With I-1 corrected the chloride values come close to the extrapolations, so the failure is one of the printed numbers.

#### I-4: The collapse figure's ordinate does not match the table (E-03)

Matched point for point, Fig. 3 equals Fig. 6 divided by 619, 461, 349 and 156 µm²/s for KCl, NaCl, CaCl2 and MgSO4, which is 1.8–2.0 times Table I. The four factors agree within 10%, so the new data's mutual agreement is hardly affected. How literature points were normalised is not stated, so their agreement with the new data cannot be checked.

#### I-5: The master curve and its generality are broader than the data (E-01, E-02)

Each salt is divided by its own fitted constant, so vertical agreement is built in. The paper's text reports two branches. MgSO4 departs, and much of its data (and of KCl) lies below the equilibrium eutectic (269.29 K and 262.41 K) [C-001].

#### I-6: Diffusion-limited migration is shown for the chlorides only (C-05)

Above about 3 K the three chloride salts follow 1/(T0−T) closely (exponents −0.96 to −1.02). MgSO4 does not (−1.4 overall, −0.7 to −2 by range). The paper notes the MgSO4 deviation on p. 4, but the abstract's regime statement is not restricted by salt.

#### I-7: The concentration range is wider in the abstract than in the data shown (A-02)

Methods 1.1 also lists 1e-1 M, but no result identifies it. Only 1e-2 and 1e-3 M are compared, and the NaCl diffusivity comes from those six series alone. A table of experiments would settle this.

#### I-8: Real seawater was not tested (E-05)

Only single-salt solutions were measured.

## 4. Minor and cosmetic points

- A-04: the latent-heat ratio is about 40–50 near the front, not above 100.
- B-03: 1e-2 M series are 8–18% faster than 1e-3 M, beyond the error bars.
- B-04: the NaCl collapse has about ±20% spread.
- B-05: the inverse-temperature law holds above about 3 K rather than 1.5 K; D changes by about 3% with that cut.
- C-01: D_T/D is about 1e2–6e2, not 1e4.
- C-03: the transverse Péclet number is not ≪ 1 for large round inclusions.
- C-06: the proposed cause of the near-front deviation is untested.
- E-04: no shape data support the spherical-inclusion explanation.
- E-06: predictions for sea ice are order-of-magnitude only.
- E-08: the three-orders-of-magnitude gradient range could not be checked.
- Harrison (1965) measured NaCl, KF and KI droplet migration in ice and is not cited [C-004].

## 6. References

[20] supports the setup description (read as preprint) [C-003]. [15] supports the geometry dependence (abstract only) [C-005]. [2] and [9] exist and concern brine migration, but the plotted numbers, gradients and shapes could not be checked (abstracts only) [C-006, C-007].

## 7. Methods

Tracking and averaging are well designed but parameters and counts are missing. The thermal model omits the cell walls. The salt balance has the error in I-1. Fits reproduce but use a fixed slope and one cut-off. Phase stability is not discussed. Data and code are promised, not deposited.

## 8. What would settle the open questions

Smallest set for the Major findings, in order (there are no Critical ones):

1. Measure the temperature profile or front position in the cell and state the slide thickness.
2. Redo the salt balance and recompute D.
3. Redraw Fig. 3 with one stated set of constants, including the literature points.
4. Fit a free exponent and vary the lower cut-off.
5. Restrict MgSO4 and KCl to the liquid range, or show supercooled brine.
6. Run at 1e-1 M and with artificial seawater.
7. Deposit binned data and scripts.

## 9. Assessment of the headline claims

| Headline claim | Assessment |
|---|---|
| A-01: method to trap and monitor inclusions | established |
| A-02: range of conditions | established in part |
| C-05: diffusion-limited except near the front | established in part |
| E-01: collapse onto a master curve | established in part |
| E-02: many solutes regardless of phase diagrams | established in part |
| D-04: velocity informs directly on D | established in part |

## Appendix A: Verdict for every claim

| Id | Claim (short) | Tier | Verdict | Severity | Confidence |
|---|---|---|---|---|---|
| A-01 | Seeding and tracking method | 2 | Supported | none | Medium |
| A-02 | Range of conditions | 1 | Partially Supported | Major | High |
| A-03 | Temperature gradient in the ice | 2 | Unsupported | Major | Medium |
| A-04 | Latent-heat term | 1 | Contradicted | Minor | High |
| B-01 | Velocity rises with gradient | 1 | Supported | none | High |
| B-02 | Velocity rises towards the front | 1 | Supported | none | High |
| B-03 | Concentration dependence | 2 | Partially Supported | Minor | High |
| B-04 | NaCl collapse | 2 | Partially Supported | Minor | High |
| B-05 | Inverse-temperature law (NaCl) | 2 | Partially Supported | Minor | High |
| C-01 | Thermal to solute diffusivity ratio | 1 | Contradicted | Minor | High |
| C-02 | Local equilibrium at the interface | 1 | Supported | none | Medium |
| C-03 | Transverse diffusion | 1 | Partially Supported | Minor | High |
| C-04 | Eq. (1) prefactor | 2 | Contradicted | Major | High |
| C-05 | Diffusion-limited migration | 2 | Partially Supported | Major | High |
| C-06 | Cause of the near-front deviation | 2 | Unsupported | Minor | Medium |
| D-01 | NaCl diffusivity | 2 | Unsupported | Major | High |
| D-02 | KCl, CaCl2 and MgSO4 diffusivities | 2 | Unsupported | Major | High |
| D-03 | Agreement with extrapolated literature D | 2 | Contradicted | Major | Medium |
| D-04 | Velocimetry as a diffusivity probe | 2 | Partially Supported | Major | High |
| E-01 | Collapse onto a master curve | 2 | Partially Supported | Major | High |
| E-02 | Generality across solutes | 2 | Partially Supported | Major | High |
| E-03 | Ordinate of Fig. 3 | 1 | Contradicted | Major | High |
| E-04 | Spherical inclusions and the second branch | 2 | Unsupported | Minor | Medium |
| E-05 | Applicability to real seawater | 2 | Unsupported | Major | High |
| E-06 | Predictions for sea ice | 2 | Partially Supported | Minor | Medium |
| E-07 | Scarcity of earlier measurements | 1 | Supported | none | Medium |
| E-08 | Three orders of magnitude in gradient | 2 | Cannot Evaluate | Minor | Low |

## Appendix B: Sources

| Citation id | Source | Access | Status |
|---|---|---|---|
| C-001 | Zarriz et al., eutectic temperatures | full_text | confirmed |
| C-002 | Chasnitsky et al., gradient stage | full_text | confirmed |
| C-003 | Dedovets et al., gradient stage | full_text | confirmed |
| C-004 | Harrison, brine droplet migration | abstract | confirmed |
| C-005 | Tiller, zone migration | abstract | confirmed |
| C-006 | Hoekstra et al. | abstract | confirmed |
| C-007 | Light et al. | abstract | confirmed |
| C-008 | Double-emulsion freezing paper | full_text | confirmed |

## Appendix C: Limits of this review

- The supplementary movie and data were not available.
- [2], [9], [15] read only as abstracts; [28], [29] (the diffusivity sources) not opened, so Table I extrapolations were not checked.
- [20] and others read as arXiv versions.
- Some publisher, university, US Army library and journal hosts were not reachable.
- Plotted values were extracted from the PDF's vector graphics and reviewer refits are not the authors' analysis.
- The wall-conduction estimate assumes a glass conductivity from general knowledge and one-dimensional conduction.
