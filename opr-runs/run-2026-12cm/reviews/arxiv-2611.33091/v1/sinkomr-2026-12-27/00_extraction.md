# Phase 0: Extraction

## 1. Bibliographic header

- Title: A model colloidal gel former for the measurement of inter-particle forces
- Authors (as printed): Rui Cheng, Kristian Thijssen, Abraham Mauleon Amieva, Tanniemola B. Liverpool, Malcolm A. Faers, Robert L. Jack, C. Patrick Royall
- Server: arXiv:2611.33091 [cond-mat.soft], v1, submitted 24 November 2026; listing comment "submitted to J. Chem Phys". Publicly available (CC BY 4.0).
- Notices: the abstract page (https://arxiv.org/abs/2611.33091v1) showed no correction, withdrawal or retraction.
- Scope check: the paper reports new confocal measurements, so it is in scope for this batch.

## 2. Abstract (verbatim from the paper)

> Tracking of particle coordinates in colloidal model systems is an established technique. Recently, an emulsion system has been introduced where not only the coordinates, but also contacts and compressive forces between the droplets can be determined [Dong et al., J. Chem. Phys. 156 214907 (2022)]. Here we develop this system to control both the density mismatch and refractive index contrast between the emulsion droplets and the solvent. The former is important in minimizing sedimentation due to gravity and the latter is necessary for 3d imaging with confocal microscopy. By mapping our system carefully to computer simulation, we quantify interdroplet forces and packing geometries in depletion gels and probe the relationship between local structure and compressive stress. The simulations also provide ensemble measurements of the attractive part of the force between droplets and related quantities such as the stress tensor. Finally, we implement an improved measure of local stress in our experiments, which can be directly compared with the corresponding quantity in simulations. We find that locally rigid minimum energy clusters are associated with regions of higher stress in the gel network.

The listing abstract differs only in markup.

## 3. Figures, tables, equations

- Fig. 1 (p. 5): (a,b) photographs of vials at water mass ratio r_w; (c) I(z)/Imax with exponential fits for r_w = 0, 0.2, 0.4, 0.6, 0.8 up to z = 50 µm; (d) attenuation length ξ vs r_w with fit of Eq. 2. Read at 300 dpi: peak point ξ ≈ 150 ± 3 µm at r_w = 0.48; neighbours ≈ 99 (0.47), 115 (0.49); ξ ≈ 82 (0.52), 85 (0.55). Text: r_w^opt = 0.482, no uncertainty.
- Eq. 1: I = A exp(−z/ξ). Eq. 2: ξ = A/|r_w − r_w^opt|^ν + C.
- Table I (p. 6): X_dense = 0.33, 0.20, 0.14, 0.11, 0.09; l_g/d = 4.98, 10.98, 18.28, −7.71, −5.03; Δρ (g/cm³) = 0.05, 0.02, 0.01, −0.05, −0.03.
- Fig. 2 (p. 6): (a) xz slice of a creaming sample; (b) log(φ(z)/φ(0)) vs z for X_dense = 0.09, 0.14, 0.33. Read at 300 dpi: at z = 25 µm the 0.14 fit is −0.48 ± 0.03; the 0.33 fit is −1.05 ± 0.05 at 17 µm; the 0.09 fit is +0.42 ± 0.03 at 9.5 µm.
- Eq. 3: barometric profile. Eq. 4: AO potential. Eq. 5: extended law of corresponding states. Eq. 6: Morse. Eq. 7: βε = 4πRg³z_p/3. Eq. 8: Langevin. Eq. 9: Princen force F = (γ/R̃) A, with A taken to scale as v^(2/3). Eq. 10: Irving-Kirkwood stress. Eq. 11: contact-based experimental stress.
- Fig. 3 (p. 9): phase diagram, φ 0.01–0.29, c_p/c_p(gel) up to 6.4; 10 gel, 2 cluster, 5 fluid points (approximately); images (b–d).
- Fig. 4 (p. 11): (a) g(r) at c_p/c_p(gel) = 2.67, 3.33, 5.33, 6.67, 11.70, offset by 1; g(r) is non-zero from r/d ≈ 0.5 for the two weakest. (b–d) renderings of droplets and contacts at 6.7.
- Fig. 5 (p. 11): confocal slices at 5.33, 6.67, 11.7.
- Fig. 6 (p. 12): (a) P(Z), (b) P(N_con), (c) P(v_c/<v_c>), (d) P(v_c^(2/3)/<v_c^(2/3)>), legends 5.3 (blue), 6.7 (orange), 11.7 (green). Read at 300 dpi: in (a) the green (11.7) curve peaks at Z = 5 (0.19), orange at Z = 8 (0.15), blue (5.3) at Z = 8–9 (0.145). In (b) green peaks at 5 (0.195), orange 6–7 (0.155), blue 8 (0.15). In (c,d) distributions drop steeply at ≈1.4–1.6 times the mean.
- Fig. 7 (p. 12): (a) two-sided distributions, axis labelled σ_rep (k_BT d⁻³), −1200 to +1200; caption says "inferred from all forces". (b) simulation P(N_con) for 5.3, 6.7, 11.7: peaks all at ≈7, 5.3 shifted slightly to larger N, 11.7 to smaller.
- Fig. 8 (p. 13): P(σ_rep) vs σ_rep/<σ_rep>, experiment and simulation, labelled c_p/c_p(gel) = 5, 6, 11.
- Fig. 9 (p. 13): renderings coloured by σ_rep (a experiment, b simulation; 0–1000) and σ_full (c simulation; ±200).
- Fig. 10 (p. 14): joint distribution of σ_full and σ_rep, simulation; Pearson r = 0.34; σ_rep 0–1800, σ_full −1100 to +1100.
- Fig. 11 (p. 15): N_c/N of TCC clusters m = 3, 4, 5, 6, 8, 10. (a) experiment at c_p/c_p(gel) ≈ 2.7, 3.0, 5.3, 6.7, 11.7; (b) simulation at ε/ε_gel ≈ 3, 5, 6, 11. Read at 300 dpi (±0.01):
  - exp m=3: .96, .98, .94, .90, .95
  - exp m=4: .70, .76, .90, .89, .83
  - exp m=5: .52, .58, .82, .81, .72
  - exp m=6: .11, .13, .34, .28, .23
  - exp m=8: .09, .11, .48, .50, .35
  - exp m=10: .00, .00, .12, .11, .03
  - sim (3,5,6,11) m=3: .77, .82, .82, .78; m=4: .66, .91, .90, .89; m=5: .56, .81, .79, .79; m=6: .10, .12, .11, .09; m=8: .31, .38, .36, .36; m=10: .15, .07, .07, .06
- Fig. 12 (p. 15): P(σ_full), all particles and members of each cluster type, simulation.
- Fig. 13 (p. 16): P(σ_rep), all particles and cluster members, (a) experiment, (b) simulation, 0–2000 k_BT d⁻³.

## 4. Methods as stated

- Droplets: PDMS from DMDES (p. 3–4); dialysis; 1 mM SDBS; Nile red; depletion fractionation (about five rounds). d = 2.7 µm, polydispersity 10% (p. 4).
- Continuous phase: water/glycerol; viscosity 6 mPa·s; 10 mM KCl, stated Debye length 6 nm; xanthan, R_g "194 nm in a similar system"; τ_B ≈ 11 s (p. 4).
- RI matching: colloidal fluids φ = 0.32 in 50 µm cells, five 3d images per sample (p. 5).
- Density matching: PFT as X_dense of oil phase; 10% volume fraction in 30 µm cells; 50 3d images per sample (p. 5).
- Contacts: two Otsu filters, weighted midpoints, sphere-like structure dilated, "iterate this process four times" (p. 6).
- Mapping: q = 0.182, α ≈ 39.048/d, ε* = 3.337 k_BT; c_p = [0.08, 0.1, 0.16, 0.2, 0.35] g/L → ε = [8.9, 11.1, 17.6, 22.3, 39.0] k_BT; also ε = [2.6, 3.3] (p. 7).
- Simulation: 7 sizes 0.841d–1.159d, λ′ = 10, Δt = 0.001 τ_sim, t_w = 5×10⁴ τ_sim, typically 5 runs, LAMMPS (p. 8).
- Stress: boxes of side 1.5d; γ = 9.2 mN/m from Ref. 85; simulation averaged over 5 τ_B; image acquisition "~5 s for a droplet" (p. 8–9).
- Appendix: Leica SP8 with white-light laser; excitation and detection wavelengths (p. 16–17).

Lists of samples: methods (p. 7) c_p = 0.08, 0.1, 0.16, 0.2, 0.35 g/L; p. 10 "three polymer concentrations: 0.16, 0.20, 0.35", the others "weak gels"; p. 14 "0.10 g/L to 0.15 g/L (3.33 to 5)", "0.20 (6.7)", "0.35 (11.3)" and "(11.7)"; Fig. 8 labels 5, 6, 11; Fig. 4a 2.67–11.70; Fig. 11a five points.

Left unstated: r_w and X_dense of the gel samples; which solvent was used in the density tests; sample age (waiting time) before imaging the gels; number of independent samples, images, droplets and contacts behind Figs. 4–13; droplet volume fraction of the gel samples analysed; tracking error; optical resolution, voxel size, STED settings; how the absolute experimental stress scale was obtained; how experimental uncertainties on Table I were evaluated.

## 5. Supplementary material

None supplied and none referred to; the abstract page lists no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim (short) | Location | Tier |
|---|---|---|
| Added PFT controls droplet density, giving much improved density matching | Abstract; p. 6; Conclusion | 2 |
| Solvent composition optimises RI matching, enabling deeper imaging | Abstract; p. 5; Conclusion | 1 |
| Contacts and compressive forces between droplets are measured | Abstract; Conclusion | 2 |
| Careful mapping to simulation quantifies interdroplet forces | Abstract; Sec. II E | 2 |
| Excellent agreement in structure between experiment and simulation | Conclusion p. 16 | 2 |
| Excellent agreement in repulsive forces/stress | p. 12; Conclusion | 2 |
| Simulations give ensemble measurements of attractive forces | Abstract; Conclusion | 2 |
| Improved local stress measure in experiments, directly comparable with simulation | Abstract; p. 9 | 2 |
| Rigid minimum-energy clusters are associated with higher stress | Abstract; p. 14; Conclusion | 2 |

## 8. Open questions

- Q-1 (p. 6): Do Table I's Δρ values follow from its l_g/d values with d = 2.7 µm?
- Q-2 (p. 5–6): Is the matching point between X_dense 0.14 and 0.20, as the text says, or between 0.11 and 0.14, as the signs in Table I say?
- Q-3 (p. 10, 12): Do the trends in Z and N_con in the text match the legends of Fig. 6?
- Q-4 (p. 11–12): Do Fig. 7b and Fig. 6b show "a trend similar" to each other?
- Q-5 (p. 14–15): Do the described trends in cluster populations match Fig. 11a?
- Q-6 (p. 13): Does a tendency for high repulsive stress to coincide with negative stress agree with r = +0.34 and Fig. 10?
- Q-7 (p. 8, 12): Are contact areas implied by piconewton forces and γ = 9.2 mN/m resolvable optically?
- Q-8 (p. 6, 12): Is the sharp upper cut-off of the contact-volume distributions set by the dilation procedure?
- Q-9 (p. 7): Does Eq. 7 agree with the contact value of Eq. 4?
- Q-10 (p. 4): Is the Debye length at 10 mM KCl 6 nm?
- Q-11 (p. 12): Is Fig. 7a σ_full (caption, text) or σ_rep (axis)?
- Q-12 (p. 4, 9, 15): Is STED used, and where is it described?
- Q-13 (p. 16): Is the association of clusters with stress separable from coordination number?
- Q-14 (p. 5): How uncertain is r_w^opt from a four-parameter divergent fit?
- No text addressed to a reviewer or AI system was found.
