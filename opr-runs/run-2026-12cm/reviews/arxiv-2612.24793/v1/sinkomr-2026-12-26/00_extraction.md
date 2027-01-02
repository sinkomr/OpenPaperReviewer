# Extraction

## 1. Bibliographic header
- Title: Large-deformation thermoviscoelastic constitutive response of an open-cell polymeric foam material
- Authors as printed: Xiangyu Sun, Jialiang Tao, Beijun Shen, Alexander K. Landauer, Thao D. Nguyen, David L. Henann, Christian Franck
- Server: arXiv (cond-mat.soft); "Preprint submitted to Elsevier"
- Identifier and version: arXiv:2612.24793v1, submitted 15 Dec 2026; 28 pages
- Public: yes
- Notices: none found on https://arxiv.org/abs/2612.24793v1 (one version listed, no withdrawal or comment about corrections)

## 2. Abstract (verbatim; the listing matches)
"Viscoelastic polymeric foams are widely used in engineering applications where their low density, high compliance, and large compressibility are desirable. However, understanding their mechanical response is challenging because of their heterogeneous microstructure and highly rate- and temperature-dependent viscoelastic behavior. In this study, we characterized an open-cell polyurethane foam through uniaxial tension and compression experiments over a wide range of temperatures and strain rates. Digital image correlation (DIC) was employed to capture deformation fields, revealing pronounced strain localization during compression, whereas a more homogeneous deformation was observed under tension, leading to nonlinear tension-compression asymmetry. Moreover, the foam exhibited strongly rate- and temperature-dependent behavior, posing significant challenges for constitutive modeling. Here, we developed and calibrated a finite-deformation constitutive model, incorporating both temperature and rate effects to capture the nonlinear viscoelastic response under compression. The model accounts for the high compressibility associated with pore compaction, pronounced volumetric-distortional coupling, and the temperature- and rate-sensitive non-equilibrium response. Furthermore, unloading behavior was described through the incorporation of a back-stress contribution to the non-equilibrium response. The proposed model showed good agreement with experimental results under uniaxial compression across a wide range of temperatures and strain rates. These results suggest that the model can be applicable to a broad class of open-cell polymer foams undergoing compression-dominated finite deformations."

## 3. Figures, tables, equations
- Fig. 1 (p. 3): optical micrograph and µCT of the foam.
- Fig. 2 (p. 5): chamber and fixtures (renderings).
- Fig. 3 (p. 6): TTS master curve 25 °C reference, E' about 0.07 to 17 MPa; shift-factor inset (+10 at -30 °C to about -11 at 110 °C); tan delta peaks about 45 to 68 °C.
- Fig. 4 (p. 7): 28 °C, 0.1 /s stress-strain with DIC u, v; compression to about 0.83, tension to 0.46.
- Fig. 5 (p. 8): incremental axial strain maps; compression scale 0-0.06, tension 0-0.02.
- Fig. 6 (p. 9): probability densities of incremental strain (plateau); drawn to 0.12; one test per condition.
- Fig. 7 (p. 10): compression, 4 temperatures x 3 rates x 3 specimens. Plateau at 0.3 strain (±10 kPa) at 1, 0.1, 0.01 /s: -20 °C about 430, 370, 365; 0 °C 320, 285, 240; 28 °C 165, 112, 83; 50 °C 70, 40, 27.
- Fig. 8 (p. 11): tension; cold tests end at 0.11-0.23 strain, warm at about 0.45-0.48.
- Fig. 9 (p. 12): effective Poisson ratio; compression 0.3 to 0.05; tension about 0.35 warm, 0.2 at -20 °C.
- Fig. 10 (p. 13): cyclic, strain about ±0.02, 5 temperatures, 4 frequencies. Tensile peak at 28 °C about 58, 45, 30 kPa at 1, 0.1, 0.01 Hz; at 40 °C 28, 17, 11 kPa.
- Fig. 11 (p. 13): large-amplitude cyclic at 40 °C.
- Fig. 12 (p. 14): rheological schematic.
- Eqs. 4.1-4.23 (pp. 15-19): invariants, Landauer free energy, tanh form for G_eq (4.5) and m (4.22), exponentials for G_neq and G_back (4.20), power-law flow with densification hardening.
- Fig. 13 (p. 20): rate series and 24 h relaxation data (10^-6 /s); equilibrium prediction.
- Tables 1-3 (pp. 20-21): parameters. T_ref 0 °C, beta 2.1, G_eq 60.6/37.1 kPa, Delta_eq 2.03 °C, G_neq 2307, G_back 346 kPa, N_T 29.4 °C, Delta_neq 0.08 °C, m_g 0.069, m_r 0.113.
- Fig. 14 (p. 23): model against data, 12 conditions, all used in calibration.
- Fig. 15 (p. 24): Poisson ratio, model against data.
- Fig. A.16 (p. 26): per-temperature parameters and fitted functions.

## 4. Methods
- Sample: Team Wendy open-cell PU helmet-liner foam, about 58 kg/m3 (p. 3). One material.
- DMA (p. 4): TA Q800; tension strips 25-110 °C, 0.02-20 Hz, 0.1 %; compression cubes -30 to 25 °C, 0.048-4.77 Hz, 0.05 %.
- Compression (pp. 4-5): 12.7 mm cubes, alumina powder lubrication, 0.01, 0.1, 1 /s, -20, 0, 28, 50 °C, stated maximum 0.80; three specimens per condition (p. 9).
- Tension (pp. 4-5): ASTM D3574 geometry, bonded grips; specimen number not stated.
- DIC (pp. 4, 6, 8): ALDIC, 32 px subset, 8 px step, incremental; one test per condition for statistics.
- Lateral strain (p. 11): boundary segmentation, central region.
- Cyclic (p. 12): 12.7 x 12.7 x 20 mm, bonded to platens.
- Calibration (pp. 19-21): shape parameters from 28 °C, 4.5e-4 /s; G_eq(28) from DMA; other quantities fitted per temperature by iterative adjustment, then smoothed.
- Unstated: DIC noise floor and frame rate; lateral-strain uncertainty; load-cell capacity and calibration; specimen conditioning and humidity; number of tension and cyclic specimens; recovery measurements; model error metrics.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
Data "upon reasonable request after publication" (p. 25); no code statement.

## 7. Headline claims
Localization in compression against uniformity in tension (B-01, tier 2); low-temperature heterogeneity (B-04, 2); no rate dependence of localization (B-05, 2); strong rate and temperature dependence (C-01, 1); rate sensitivity falls on cooling (C-04, 2); crack damage (C-10, 2); compression and tension Poisson ratios (C-12, C-13, 2); back stress and unloading (E-06, 2); model agreement (E-07, E-08, 2); broad applicability (E-11, 2).

## 8. Open questions
- Q-1: Do Figs. 7a and 7b show equal plateaus at -20 °C, as the text says? (p. 10)
- Q-2: Is Fig. 10 consistent with "negligible strain-rate effects"? (p. 12)
- Q-3: Which data fix a transition at 0 °C and the widths Delta_eq, Delta_neq? (pp. 21, 26)
- Q-4: Was any condition predicted and not fitted? (pp. 21-22)
- Q-5: What are the dissipated energies? (p. 22)
- Q-6: What is the DIC strain noise? (p. 8)
- Q-7: Maximum compressive strain 0.80 or 0.83-0.87? (p. 5)
- Q-8: Where are the images showing cracks? (p. 11)
- Q-9: Where is the recovery measurement? (p. 7)
- No text addressed to a reviewer or AI system was found.
