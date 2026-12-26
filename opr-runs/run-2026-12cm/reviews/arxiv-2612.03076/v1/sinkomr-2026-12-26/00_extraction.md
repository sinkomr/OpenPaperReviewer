# Phase 0: Extraction

## 1. Bibliographic header

- Title: Shear and confinement control bacterial accumulation in narrow ducts
- Authors (as printed): Andy S. García-Gordillo, Ameya G. Prabhune, Nuris Figueroa-Morales
- Server: arXiv (cond-mat.soft). Identifier: arXiv:2612.03076; version reviewed v1, submitted 2 Dec 2026. Publicly available.
- Notices on the landing page (https://arxiv.org/abs/2612.03076v1): none found (no withdrawal or correction comment).
- Scope check: the paper reports new microfluidic measurements, so it is in scope.

## 2. Abstract

"Bacterial transport through confined environments influences microbial dispersal, surface colonization, and biofilm formation, yet how confinement and flow determine bacterial accumulation remains unclear. Here, we show that motile Escherichia coli accumulate to concentrations up to fourteen times that of the supplying reservoir in straight microfluidic channels, without bacterial growth or imposed chemical gradients. Accumulation increases with confinement and decreasing flow velocity. Long-duration measurements at multiple positions along the channels reveal a downstream-propagating concentration front that advances substantially more slowly than the carrier fluid, with local concentrations taking several minutes to tens of minutes to reach steady state. We find that the concentration enhancement arises from two contributions: activity-induced differences in bacterial fluxes entering the channels and retention through competing downstream and upstream transport. A two-population model captures the internal transport dynamics across 24 combinations of confinement and flow, with proposed functional forms for the times spent in each state. This allows us to infer exchange rates inaccessible to conventional short-trajectory measurements. These rates also determine the longitudinal dispersion of the advancing front. Our results provide a quantitative framework for understanding microbial transport and retention in natural and engineered confined environments."

The listing abstract matches apart from LaTeX markup.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): device; image at inlet; C/C0 vs time at x = 3.58 mm, motile (C) and non-motile (D, stays ≈1). In C, at t=0, C/C0 ≈ 3.5-4 (30, 50 µm), ≈1.5-2 (100-200 µm), ±0.5 read.
- Fig. 2 (p. 3): Css/C0 vs width and Vmax (A-C; 30 µm, 63.5 µm/s: 14.3 ± 0.9, SD); D upstream/downstream positions; E transverse profiles (edge values ≈ 20-30).
- Fig. 3 (p. 4): A transients at 3.58, 6.07, 10.74 mm; B position vs τss; C velocities at Vmax 63.5: Vave 32.1, 36.7, 37.8, 38.9, 39.9, 40.7 µm/s (±0.5) for 30-200 µm; ⟨vb⟩ 9-20; vfront 8.7-22.5 µm/s; D J/J0 at 3.58 mm ≈ 4.57, 4.09, 2.89, 2.25, 2.15, 2.1 (±0.05); 30 µm falls to 4.05 at 10.74 mm.
- Eqs. (1)-(11) (pp. 5-7): two-population advection-diffusion-exchange model; kDU = a/w, kUD = γ̇ b (1 + ℓc/w); r = A/(γ̇(w+ℓc)); Deff (Eq. 10).
- Fig. 4 (p. 6): A measured and model C/C0(t) at 63.5 and 128.4 µm/s; B model vs measured Css/C0 (logarithmic axes); C model profiles (30 µm Wfront ≈ 5.5 mm at 7 min, 7.6 mm at 14 min); D Wfront² vs t (30 µm: 30 mm² at 7 min, 77 mm² at 17.7 min, ±2); E τDU vs width, a straight line from 30 s at 30 µm to 200 s at 200 µm (±3 s); F, G τUD (63.5 µm/s: ≈24 s at 30 µm, ≈66 s at 200 µm, ±2 s); H model with Cin = C0 (30 µm plateau 3.6); I Css/C0 and (J/J0)(Vave/veff) (30 µm 14.3 and ≈16.4).
- Fig. S1 (p. 11): τss landscape. Fig. S2 (p. 12): simulated "τDU" 1.2-7.3 s. Fig. S3 (p. 12): SSE vs a, minimum ≈ 4130; ≈4190 at a = 1.0, ≈4170 at 1.5 (±20). Fig. S4 (p. 13): transients at 202.7 and 265.5 µm/s. Fig. S5 (p. 13): r measured and model. Fig. S6 (p. 14): Css, r, βD, βU vs x (30 µm: Css 14.3, 13.7, 11.7). βD at 3.58 mm: .79, .76, .76, .75, .775, .76; βU: .36, .325, .32, .305, .285, .256 (±0.005). r: .695, .59, .555, .48, .363, .337. Fig. S7 (p. 15): Deff = 2.3, 3.85, 5.08, 6.25, 7.82, 7.90 ×10³ µm²/s (±0.1).

## 4. Methods

- Strain: E. coli AB1157 with GFP, grown at 30 °C to OD≈0.8, washed, motility medium without division, diluted 1:10, 0.02% PVP40, 1 µm beads; fills inlet and outlet reservoirs. Non-motile: 0.5% sodium azide.
- Device: PDMS, six channels 30, 50, 70, 100, 150, 200 µm wide, 12.4 µm high, 14 mm long.
- Flow: ElveFlow OB1; Vmax from bead tracking; flush at ≈2300 µm/s for 5 min; then Vmax = 63.5, 128.4, 202.7, 265.5 µm/s (γ̇ = 9.8, 19.9, 31.4, 41.1 s⁻¹).
- Imaging: Olympus IX-83, 10×, 30 fps, 10 ms; positions cycled: inlet, 3.58, 6.07, 10.74 mm, 5 s each, ~1 h. The Results text names three positions.
- Analysis: Trackpy; concentration = count in field / channel volume, normalised by C0; Css = time average of final 20 min after τss; direction from sign of axial velocity; transverse profiles over 5 min.
- Sample lists: six widths and four flows everywhere (24 combinations); Fig. 3 and S6 only 63.5 µm/s.
- Left unstated: how C0 was measured; number of independent experiments, devices and cultures; depth of field and detection efficiency against the 12.4 µm height; values of vD, vU, DD, DU used in the model; numerical scheme; the value of Cin for each of the 24 conditions; how ±0.03 on a was obtained; uncertainties on A and ℓc; how J was computed; the inlet-position data; the length ℓ in the simulations.

## 5. Supplementary material

Figs. S1-S7 and the text on pp. 11-15 are in the PDF. "Supporting video 1" and "Supporting video 2" are cited and not supplied; the arXiv source lists no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Concentrations up to 14× reservoir (abstract) — tier 2.
2. Accumulation increases with confinement and slower flow (abstract) — tier 1.
3. Downstream front slower than the fluid (abstract) — tier 2.
4. Front advances at the mean bacterial velocity (conclusions) — tier 2.
5. Two contributions: entering flux and retention (abstract) — tier 2.
6. Two-population model captures dynamics across 24 combinations (abstract) — tier 2.
7. Exchange rates inferred (abstract) — tier 2.
8. Rates determine longitudinal dispersion of the front (abstract) — tier 2.

## 8. Open questions

- Q-1 (p. 6): Fig. 4E reaches 200 s at 200 µm while the text gives 24-160 s. Which value of a do Figs. 4C-H use?
- Q-2 (p. 6, 15): Do Fig. 4C-D and S7 follow from a = 1.24 µm/s and the measured velocities?
- Q-3 (p. 7): Is J measured independently of Css, or is Fig. 4I an identity?
- Q-4 (p. 4-7): "nearly identical mean fluid velocities" against Fig. 3C's 32-41 µm/s?
- Q-5 (p. 5): Where is Cin measured?
- Q-6 (p. 2): Why is C/C0 at t=0 up to 4 after the flush?
- Q-7 (p. 12): How do simulated τDU of 1-7 s relate to fitted 24-160 s?
- Q-8 (p. 8): How was C0 determined, and how many independent runs are there?
- Q-9 (p. 2): "Vmax < 200 µm/s" against flows of 202.7 and 265.5 µm/s.
