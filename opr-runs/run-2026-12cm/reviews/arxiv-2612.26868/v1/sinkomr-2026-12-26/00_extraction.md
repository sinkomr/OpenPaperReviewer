# Extraction

## 1. Bibliographic header

- Title: Resolving Grain-Boundary Migration Kinetics in Nanocrystalline Metals through Machine Learning
- Authors as printed: Yichen Yang, Yazhuo Liu, Ting Zhu, Olivier Pierron, Josh Kacher
- Venue: arXiv preprint. Identifier: arXiv:2612.26868v1, submitted 16 Dec 2026. 30 pages including supplement. Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2612.26868v1, opened 2026-12-26) shows no correction or withdrawal and no ancillary files.

## 2. Abstract (verbatim)

"Grain-boundary (GB) migration during deformation is typically inferred from changes in average grain size, which obscure the kinetics of individual GBs. Here, we introduce a machine-learning-assisted framework integrating GB segmentation, temporal tracking, and image registration to quantify GB migration directly from in situ transmission electron microscopy (TEM) videos. Analysis of over 5,500 GB tracks in nanocrystalline Ni and Al films reveals that, during loading transients, GB migration velocities in Ni decrease with decreasing strain rate and increase upon reloading, whereas those in Al remain comparatively constant. GBs in the coarser-grained Al film exhibit higher migration velocities, despite the generally expected reduction in GB-mediated plasticity with increasing grain size. Although migration velocity correlates weakly with local GB curvature and segment length within individual specimens, analysis of triple-junction motion suggests that the enhanced migration activity at larger grain sizes could result from reduced geometrical constraints imposed by the surrounding GB network. By extending conventional GB migration analysis from selected boundaries to large populations of individual GBs, the present methodology provides an experimental basis for identifying the factors governing GB migration kinetics and developing physically based models of deformation-induced microstructural evolution."

The listing abstract matches.

## 3. Figures, tables and equations

- Fig. 1 (p.4): MEMS device; IPF maps of Ni (d, bar 50 nm) and Al-200 (e, bar 150 nm), "adapted from Refs. [17] and [19]".
- Fig. 2 (p.6): pipeline; (d) cumulative distances, Al-200.
- Fig. 3 (p.9): centerlines; (d) automated (solid) vs manual (dashed) for nine GBs; time axis labelled 0–2 s; final distances about 0.1 to 6.7 nm (±0.1).
- Fig. 4 (p.11): monotonic, Ni and Al-200. (b) v: Ni ≈0.0105→0.0134 nm/s over 132 s; Al-200 ≈0.0128→0.0226 nm/s over 140 s (±5%). (c) strain increments 0.16% and 0.26%.
- Fig. 5 (p.13): transients. Ni (a–c): v ≈0.009–0.03 nm/s over 5 min; reload at Δε≈1.1%; ρ = 0.84, 0.62. Al (d–f): Al-100 ≈0.033, Al-200 ≈0.076 nm/s over 3 min; strain to ≈0.5–0.7%; rate ≈0.15–0.5×10⁻⁴ s⁻¹; ρ = 0.13, 0.37.
- Fig. 6 (p.14): (a) means (diamonds) Ni ≈0.029, Al-100 ≈0.036, Al-200 ≈0.062 nm/s; medians ≈0.023, 0.027, 0.046 (±5%). (b) mean (L, κ): Ni ≈(20 nm, 0.038 nm⁻¹), Al-100 ≈(25, 0.027), Al-200 ≈(42, 0.018). (c,d) log–log fits, no coefficients.
- Fig. 7 (p.16): (b1–b3) ρ = 0.55, 0.28, 0.29; slopes 8.60, 3.43, 1.58 °/nm; intercepts ≈5–7°. (c1) ρ = 0.47, 0.63, 0.70; m = 0.49, 0.58, 0.73. (c2) ρ = 0.29, 0.47, 0.62; m = 0.27, 0.46, 0.55. (c3) ρ at s = 5 nm ≈0.51, 0.64, 0.69; at 10 nm ≈0.29, 0.47, 0.62.
- Fig. S1: apparent strain and rate, Ni transient (+1.2% in 5 min; 6.8→1.8×10⁻⁵ s⁻¹). Fig. S2: probability map. Fig. S3: overlays (a) nearly unloaded, (b) transient. Fig. S4: nine Ni GBs. Fig. S5 (two figures carry this number): stress–strain schematics; maps of accepted tracks.
- Eqs. (1)–(5): affine transform, Green–Lagrange strain, axial projection, inverse mapping, normal displacement. SI: V = mean of |net normal displacement|/interval; D = ∫V dt; L and κ definitions.

## 4. Methods

- Samples: methods list "Ni (100 nm thick) and Al (100 and 200 nm thick, denoted Al-100 and Al-200)". Abstract: "nanocrystalline Ni and Al films". Monotonic: Ni, Al-200. Transients: Ni (two), Al-100 (one), Al-200 (one). Conclusions: "nc Ni and Al films". One specimen each as far as stated.
- Grain size (manual tracing): 16±4, 55±14, 93±29 nm.
- Tecnai F30, 300 kV; OneView 3.2 fps; about every 10th frame (3.1 s); 0.6–0.75 nm/pixel. Monotonic at nominal 10⁻⁴ s⁻¹; transients after ≈4% plastic strain at fixed actuator displacement. Estimated stresses 1.8 GPa, 400 MPa, 430 MPa.
- U-Net: 1,000 synthetic images (850/150), 80 epochs. RANSAC affine registration on Shi–Tomasi/Lucas–Kanade features; Savitzky–Golay smoothing of strain (11 points, order 3).
- Validation (one Al-200 transient video): 79% of traceable GBs tracked (≈22% of all); 81% of 1450 correspondences; temporal coverage 61%; mean absolute difference 0.31 nm (nine GBs).
- Unstated: length of the velocity averaging window; which calibration applies to which specimen; association thresholds; segmentation accuracy metrics; number of grains traced; how TJ angles are measured (arm length); number of TJs; track counts for monotonic data; whether acceptance thresholds were set in advance.

## 5. Supplementary material

Supplied in the PDF: Sections S1–S3, Figs. S1–S5. Not supplied: Videos S1–S3 (no ancillary files on arXiv).

## 6. Data and code availability

No statement.

## 7. Headline claims

A-11 (framework quantifies kinetics, tier 2); A-12 (5,500 tracks, 1); B-02 (Ni decreases and rebounds, 2); B-04 (Al constant, 2); B-05 (material dependence, 2); C-02 (coarser Al faster, 2); C-05 (weak geometry correlation, 2); C-06 (velocity increases with grain size, 2); D-07 (TJ constraint explanation, 2).

## 8. Open questions

- Q-1: What window length Δt converts displacement to velocity, and what velocity does a stationary boundary give? (p.7, SI S1)
- Q-2: Why do the Fig. 7c1 labels differ from the text values on p.15?
- Q-3: Why is the Fig. 3d axis 0–2 s when tracking uses 3.1 s steps?
- Q-4: Why are image-derived monotonic strain rates (≈1–2×10⁻⁵ s⁻¹) far below the nominal 10⁻⁴ s⁻¹? (pp.4, 11)
- Q-5: Is the grain-size effect separable from film thickness? (p.3)
- Q-6: Does the 93 nm Al-200 film match the Fig. 1e map from Ref. [19]? (pp.3–4)
- Q-7: Why are tracked Ni segments (≈20 nm) longer than the 16 nm grain size? (p.14)
- Q-8: Why does the Fig. 6a Ni mean (0.029) differ from Fig. 5 (≈0.015)?
- Q-9: Does TJ angle change per nm simply scale with 1/length? (p.15)
- No text addressed to a reviewer or AI system was found.
