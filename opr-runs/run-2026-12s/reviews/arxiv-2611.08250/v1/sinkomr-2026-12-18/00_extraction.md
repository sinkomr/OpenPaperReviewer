# Phase 0: Extraction

Page numbers are the printed page numbers ("Page n of 18"). The PDF has two unnumbered front pages (graphical abstract, highlights), so PDF page = printed page + 2. Figures were read from the images embedded in the PDF; values read off plots are marked "read".

## 1. Bibliographic header

- Title: Finite-element reconstruction of molten-zone dynamics and chemical segregation in optical floating-zone grown Ni–Mn–Ga
- Authors as printed: Denys Musiienko, Taras Kovaliuk, Petr Harcuba, Oleg Heczko, Ross H. Colman
- Venue: arXiv preprint, cond-mat.mtrl-sci, "Preprint submitted to Elsevier"; submitted 5 Nov 2026.
- Identifier: arXiv:2611.08250v1 (arXiv-issued DOI 10.48550/arXiv.2611.08250)
- Version reviewed: v1 (the only version), fetched 2026-12-18 from https://arxiv.org/pdf/2611.08250v1
- Publicly available: yes
- Notices: the arXiv abstract page (https://arxiv.org/abs/2611.08250v1, fetched 2026-12-18) shows no correction, withdrawal, expression of concern or retraction, no comments field, no journal reference and no ancillary files.

## 2. Abstract (verbatim)

"Homogeneous single-crystal growth of Ni–Mn–Ga magnetic shape-memory alloys is limited by incongruent melting, Mn reactivity, and longitudinal composition segregation. We report a modified optical floating-zone method in which growth is performed inside a transparent sapphire crucible, stabilising the molten zone while preserving optical heating and visual monitoring. The resulting crystals show improved growth reproducibility and controlled macroscopic geometry. To interpret the measured segregation profiles, a transient finite-element heat-transfer model in COMSOL Multiphysics was coupled to an effective molten-zone mass-balance calculation. The model reveals that the local solidification velocity is not fixed by the imposed translation speed but varies strongly as the molten-zone geometry evolves. The calculated solidification-front geometry is independently supported by EBSD analysis of a quenched growth interface, while the coupled mass-balance calculation reproduces the dominant features of the measured composition profiles. These results show that deviations from ideal Scheil–Pfann behaviour arise from the evolving molten-zone geometry and solidification conditions. The experimentally constrained model therefore provides a practical means of reconstructing otherwise inaccessible growth conditions and a basis for optimisation of sapphire-confined floating-zone growth of incongruently melting alloys."

The abstract on the arXiv listing is identical to the abstract in the paper (compared sentence by sentence; only the typographic dash differs: "Ni--Mn--Ga" in the listing's LaTeX form).

## 3. Figures, tables and equations

Fig. 1 (p. 3): a. photograph and b. schematic of the four-mirror OFZ furnace with the sapphire crucible (i), feed rod (ii), seed (iii), lamps (iv), mirrors (v). Shows the set-up, not a growth. No dimensions on the schematic.

Fig. 2 (p. 4): a. photo of the grown ingot (seed + "re-crystallised rod", 0 to ~63 mm scale); b. XRF Mn (at.%) against z; c. calculated Scheil–Pfann and Scheil–Gulliver Mn profiles for k = 0.89, l = 0.152, C0 = 28 at.%.
- b (read, ±0.3 at.% in Mn, ±0.5 mm in z): Mn ≈ 22.5 at z = 0; ≈ 23.7 at z = 7.3 mm, then a step to ≈ 25.2 at z ≈ 8 mm; ≈ 28.2 at z = 18; ≈ 27.7 at z = 21; ≈ 29.3 at z = 33 and at 39.5; minimum ≈ 27.1 at z = 45; ≈ 30.0 at z = 56; rising to ≈ 34 at z = 62.
- c (read): Scheil–Pfann starts at ≈ 25.5 (z = 0.5), flat at ≈ 28.4 over z ≈ 25 to 56 mm, rises to ≈ 32.6 at z = 63; Scheil–Gulliver starts at ≈ 25.4 and passes 34 at z ≈ 62.
- Caption: panel labels are "a, b, e" in the caption text ("e. calculated macroscopic segregation") while the figure has a, b, c; the text cites "Fig. 2c" (p. 4).

Table 1 (p. 5): physical parameters of the heat-transfer model: P_integral 65 W; v_vert 5 mm/h; T_m 1393 K; ΔT_m 20 K; L 223 kJ/kg; ρ 6900 kg/m³; h_conv 20 W m⁻² K⁻¹; ε 0.2; T_amb 300 K.

Fig. 3 (p. 5): axisymmetric temperature maps and phase-change-rate (dΘ2/dt) bands at ten times from 0.7 ks to 32.6 ks; z axis 0 to ~66 mm; focal position z_f marked.
- Read: at 0.7 ks the molten zone (between the red melting band and the blue solidification band) spans z ≈ 8 to 22 mm (≈ 14 mm); at the middle snapshots (≈ 14 ks) ≈ 26 to 35 mm (≈ 9 mm); the last snapshot (32.6 ks) shows the lower blue band at z ≈ 56 mm. Colour bar T: 704 to 1512 K.

Fig. 4 (p. 6): measured Mn and Ga profiles (open symbols, XRF) with the model (lines); K*_Mn ≈ 0.9 and K*_Ga ≈ 1.065 arrows at the tail.
- Read (±0.2 at.%): tail Mn plateau before the jump ≈ 30.25 and model level after ≈ 33.8; Ga before ≈ 20.5, after ≈ 19.2. Ratios 30.25/33.8 = 0.895 and 20.5/19.2 = 1.068. The last XRF Mn points (z ≈ 58 to 62 mm) rise continuously from ≈ 31 to ≈ 34, with no plateau in the measured data; the model line is flat at 33.8 for z > 59 mm. The XRF scan ends at z ≈ 62 mm; the modelled bar is 66 mm.
- Read: model–data residuals in Mn are up to ≈ 0.7 at.% (data above model at z ≈ 35 to 42 mm; data below at z ≈ 44 to 45 mm).

Fig. 5 (p. 7): a. EBSD map, martensite; b. EBSD map, austenite (IPF colours); c. calculated solidus profile, with a 1 mm scale bar in c only. Caption: "a quenched solidification interface from an independently grown Ni–Mn–Ga ingot". Panels a and b have no scale bar and no statement of position along the rod.
- Text (p. 8): R_exp = 31.1 mm and R_mod = 30.7 mm (1.3 %); for diameter 7.0 mm, centre-to-edge heights ≈ 0.198 and 0.200 mm; h/a ≈ 0.056 and 0.057.
- Read from panel a at 300+ dpi equivalent (embedded image 656 ppi; 7 mm ≈ 1700 px): the red (single-crystal) region boundary has local roughness (standard deviation of the boundary row inside bins) ≈ 0.09 mm and a centre-to-edge height of ≈ 0.07 mm (±0.1 mm, asymmetric between the left and right edges), against the quoted 0.198 mm. This is my reading of a thresholded image, not a fit of the authors.
- Below the boundary: red crystal (orientation near ⟨001⟩ in the austenite IPF key) with fine twinning. Above: blue/violet columnar grains.

Fig. 6 (p. 9): top, model Mn and Ga against z; middle, weighted-average molten-zone height h_w against z_s; bottom, weighted-average solidification velocity v_s against z_s; dashed line at 5 mm/h; three vertical dot-dashed lines.
- Read (±0.3 mm, ±0.2 mm/h): h_w ≈ 15.2 mm at z_s ≈ 7.4 mm; minimum ≈ 8.4 mm at z_s ≈ 28.5 mm; maximum ≈ 19.8 mm at z_s ≈ 46.2 mm; falls to ≈ 8 mm at z_s ≈ 58 mm. v_s rises to ≈ 9.7 mm/h at z_s ≈ 8.2 mm, falls to ≈ 5.6 at 28.5 mm, minimum ≈ 4.2 at z_s ≈ 43 mm (a dip to ≈ 3.8 at 46 mm), then rises to ≈ 9.7 mm/h at z_s ≈ 58 mm.

Fig. 7 (p. 12): flow chart of the COMSOL calculation process (no values).

Fig. 8 (p. 13): inward heat fluxes along z at ≈ 0.5 t_growth: deposited flux peak ≈ 0.147 W/mm² at z ≈ 35.8 mm, radiative and convective terms, effective flux peak ≈ 0.078 W/mm², and dT/dz (red) ranging from ≈ +20 K/mm to ≈ −19 K/mm.
- Check: the integral of a Gaussian of peak 0.147 W/mm² and σ = ω/2 = 8 mm is 0.147 × √(2π) × 8 ≈ 2.95 W/mm; times π × 7 mm = 64.8 W, agreeing with P_integral = 65 W.

Table 2 (p. 14): variable model parameters: P_integral 65 W; ω 0.016 m; v_vert 5 mm/h; z_init 17.8 mm; t_heatup 1500 s; t_growth (l_bar − z_init − 0.28 cm)/v_vert; T_m 1393.15 K; ΔT_m 20 K; L 223 kJ/kg; ρ 6900 kg/m³; l_bar 66 mm; d_bar 7 mm; h_conv 20; ε 0.2; T_amb 300 K; C_Mn^master 0.290; C_Ga^master 0.21; z_seedTopEnd 10.5 mm; K*_Mn 0.900; K*_Ga 1.065.

Fig. 9 (p. 15): XRF Mn and Ga along the as-grown crystal with the initial composition used in the model (seed shaded 0 to 11 mm; "master" beyond).
- Read: model "master" levels Mn = 29.0, Ga = 21.0 at.% (matching Table 2); seed linear initial profiles; the XRF data in the first ≈ 11 mm show the composition step at z ≈ 7.5 mm.

Fig. 10 (p. 16): measured and modelled profiles with arrows 1 to 5 marking the features the model was adjusted to (1 start of re-solidification, 2 kink when the melting interface disappears, 3 where dV_L/dt changes sign, 4 seed top end, 5 where lamps were switched off).

Equations: (1) Scheil–Gulliver, C(f) = k C0 (1 − f)^(k−1), p. 4; (2) Scheil–Pfann, two-branch, p. 4; (3) heat equation; (4) Fourier's law; (5) k(T) three-region; (6) Cp(T) four-region; (7) radiative boundary; (8) convective boundary; (9) Gaussian heat flux P(z,t) = P_axisym/(ω√(π/2)) exp[−2((z − z_f(t))/ω)²]; (10) apparent heat capacity; (11) smoothed Heaviside; unnumbered mass-balance global variables and ODEs (A.3 to A.6), pp. 13 to 15.
- Check on Eq. (2): the first branch C0[1 − (1 − k)e^(−kf/l)] and the second branch C0[1 − (1 − k)e^(−k(1−l)/l)]·((1 − f)/l)^(k−1) agree at f = 1 − l; they are the standard Pfann zone-melting and final-zone forms. Taking C0 = 28 at.%, k = 0.89, l = 0.152 gives 24.9 at f = 0 and 28.4 on the plateau.
- Check on the Gaussian: the text (p. 5) gives ω = 0.016 m (ω = 2σ) and "FWHM = √(2 ln 2) ω ≈ 0.0188 m". With σ = ω/2 = 8 mm, FWHM = 2.355 σ = 18.8 mm = √(2 ln 2) × 16 mm, so the number is consistent.

## 4. Methods

Samples and materials (pp. 2 to 3):
- Alloy: Ni (99.995 %), Ga (99.999 %), Mn (99.98 %, etched in dilute HNO3), weighed to nominal Ni50Mn28.5Ga21.5 (p. 2). RF induction pre-alloying in an alumina crucible under Ar, 4.5 kW, 30 s hold, drop-quenched into a Cu mould (6 mm × 80 mm). "high-density polycrystalline ingots with homogeneous composition along the length" (p. 2): no data shown for this statement.
- Seed: oriented single crystal, 10 mm long, austenite [100] along growth axis. Appendix A.2 (p. 13): seeds were "cut from similarly grown crystals", their "exact lengths and initial composition gradients were not recorded".
- Sapphire tube: 7 mm inner diameter, 150 mm long (CRYTUR). Feed rod and seed "slightly smaller" than the tube.
- Furnace: four-mirror OFZ, Crystal Systems FZ-T-4000-VI-VPM-PC, 1000 W halogen lamps, modified for high vacuum; evacuated to < 10⁻⁵ mbar, Ar 99.9999 % at 2.4 bar overpressure. Zone established over ≈ 3 h to ≈ 10 mm height "typically at 42 % of the furnace power". Growth without rotation at 5 mm/h over the full length.
- Number of growths: not stated. One growth gives the composition profile (Figs. 2, 4, 6, 9, 10). One quenched growth (Fig. 5) is called "an independently grown Ni–Mn–Ga ingot" (Fig. 5 caption, p. 7) and "one growth" (Sec. 3.4, p. 7).
- Sample for XRF/EBSD: mechanically ground and polished, then chemically etched ("blue poison", p. 3).

Characterisation (p. 3):
- XRF: EDAX Orbis PC, Rh anode, 50 µm microcapillary, dynamic vacuum. Not stated: calibration or standards, counting time, line step (the plotted points are about 0.5 mm apart), radial position of the scan, uncertainty.
- EBSD: Zeiss Auriga Compact SEM, EDAX Velocity detector, in-situ heating stage, 20 kV, OIM Analysis. Quenched crystals obtained "by switching off the furnace lamps before complete re-melting of the feed rod". Not stated: step size, field of view, position of the map along the rod, quench rate, the number of quenched samples.

Modelling (pp. 5, 6, 10 to 16):
- COMSOL 6.2, axisymmetric, structured square mesh of 0.1 mm (0.5 mm for the "case-specific identification", p. 16). Only the Ni–Mn–Ga rod is modelled: conduction, radiation to ambient (ε = 0.2, constant, solid and liquid), convection h = 20 W m⁻² K⁻¹, Gaussian boundary heat flux moving with the focus. Sapphire is not in the geometry. No fluid flow.
- Thermophysical data from Brillo et al. [30]; latent heat, density, T_m from [30].
- Mass balance: homogeneous melt, K*_Mn and K*_Ga applied to the freezing material; Ni is the balance.
- Parameters adjusted by hand to the measured profile (p. 16): total power, l_bar, z_init, z_seedTopEnd, C_Mn^master and C_Ga^master. K*_Mn and K*_Ga were taken from the tail. The seed composition was a linear fit to the XRF data of this crystal.
- Stated model–experiment checks: the composition profile (fitted); the interface curvature (Fig. 5; "the interface shape itself was not fitted", p. 8).

Left unstated that a reader would need: number of growths and which growth Fig. 5 belongs to; the power and focal position used for the Fig. 5 sample; XRF calibration, counting statistics and radial position; uncertainty on K*; the measured feed-rod composition and its homogeneity (and the XRF measurement of the feed rod referred to in Sec. 3.3); the quench time and cooling rate in the EBSD sample; the position and scale of the EBSD maps; whether the grown crystal is single-crystalline along its full length (EBSD is on a quench-sample section only); evidence of Mn loss by evaporation; any measured molten-zone height; reproducibility evidence behind "improved growth reproducibility"; the actual absorbed power measured; the mesh convergence study.

## 5. Supplementary material

None supplied; the paper has no supplementary file and the main text refers to none, apart from the appendix and a Zenodo record. Abstract page: no ancillary files. The Zenodo data set and COMSOL template are described as "will be made publicly available on Zenodo on the date of publication" (p. 10). Three different identifiers are given: doi 10.5281/zenodo.23474761 (Data availability, p. 10) and doi 10.5281/zenodo.21069774 with URL https://zenodo.org/records/21069775, "v2" (reference [47], p. 18). I tried to open all three on 2026-12-18; zenodo.org was not reachable from this environment (the proxy refused the host), so none was checked.

## 6. Data and code availability

"Data and COMSOL model template files supporting the findings of this study will be made publicly available on Zenodo on the date of publication at https://doi.org/10.5281/zenodo.23474761." (p. 10); not available at the time of review.

## 7. Headline claims

| # | Claim (verbatim, trimmed) | Location | Tier |
|---|---|---|---|
| H1 | "Sapphire confinement enables stable optical floating-zone growth of Ni–Mn–Ga." / "stabilising the molten zone while preserving optical heating and visual monitoring" | Highlights; Abstract | 2 |
| H2 | "The resulting crystals show improved growth reproducibility and controlled macroscopic geometry." | Abstract | 2 |
| H3 | "Electron backscatter diffraction of a quenched sample confirms the convex solidification-front geometry predicted by the model." / "supporting the physical validity of the reconstructed thermal field" | Highlights; Abstract; Sec. 3.4, 5 | 2 |
| H4 | "the coupled mass-balance calculation reproduces the dominant features of the measured composition profiles" | Abstract; Sec. 3.3 | 2 |
| H5 | "the local solidification velocity is not fixed by the imposed translation speed but varies strongly as the molten-zone geometry evolves" | Abstract; Sec. 3.5; Fig. 6 | 2 |
| H6 | "These results show that deviations from ideal Scheil–Pfann behaviour arise from the evolving molten-zone geometry and solidification conditions." | Abstract; Sec. 5 | 2 |
| H7 | "The experimentally constrained model therefore provides a practical means of reconstructing otherwise inaccessible growth conditions and a basis for optimisation" | Abstract; Sec. 4, 5 | 2 |
| H8 | "The EBSD also confirms adoption of the seed crystal orientation ... despite contact of the melt with the single crystalline sapphire crucible." | Sec. 5, p. 10 | 1 |

## 8. Open questions

- Q-1 (p. 3, 8): The abstract says the sapphire crucible preserves "visual monitoring", but Sec. 3.1 (p. 5) says the molten-zone size "cannot be reliably monitored due to wetting of the sapphire by the melt". Which is it, and was any zone height or interface position measured to compare with the model?
- Q-2 (p. 2): What data support "improved growth reproducibility"? The number of growths, the reference process (conventional OFZ) and the measure of reproducibility are not given.
- Q-3 (p. 6, 16, 14): Sec. 3.3 says the initial solid composition was "prescribed from the experimentally measured longitudinal composition profiles of the seed crystal and polycrystalline feed rod". Appendix A.2 and Table 2 say the master composition (Mn 0.290, Ga 0.21) was adjusted to fit the result, and nominal is 28.5 / 21.5 at.%. Was the feed rod measured?
- Q-4 (p. 4, 14): Three values of the feed Mn content appear: 28.5 at.% nominal (p. 2), C0 = 28 at.% in the Scheil–Pfann curve (Fig. 2c) and 29.0 at.% in the model (Table 2, Fig. 9). Which one is the actual feed composition, and does the Scheil–Pfann comparison use the same feed composition as the model?
- Q-5 (p. 14, 16): How many parameters were fitted to the one XRF profile (P, l_bar, z_init, z_seedTopEnd, C_Mn^master, C_Ga^master, plus K*_Mn, K*_Ga and a linear seed profile), and what is the fit quality (residual, uncertainty)? How non-unique is the solution?
- Q-6 (p. 8): Fig. 5 is an "independently grown" ingot, but the model was tuned to "this particular growth" (p. 8). Which power and focal position were used to calculate Fig. 5c, and were they those fitted to the composition-profile growth?
- Q-7 (p. 7, 8): Does the EBSD boundary in Fig. 5 mark the solidification front (crystal / quenched melt) or the melting front (quenched zone / unremelted feed rod)? Sec. 3.4 says "between the re-solidified crystal and the remaining unremelted feed rod"; Sec. 4 says "between the grown crystal and quenched melt". How does the quench rule out epitaxial continuation of the crystal into the melt?
- Q-8 (p. 8, 16): The convexity (0.198 mm over a 7 mm diameter) is below the mesh used for the identification (0.5 mm) and about two elements at 0.1 mm. How is "R_mod = 30.7 mm" resolved, and what is the uncertainty on R_exp = 31.1 mm?
- Q-9 (p. 6): K*_Mn and K*_Ga are obtained from the "plateaus" at the tail, but the measured Mn rises continuously to the last point (≈ 34 at.%, z ≈ 62 mm) and the scan ends 4 mm before the end of the 66 mm bar. How well defined is the "after" composition, and does it equal the melt composition at lamp-off?
- Q-10 (p. 4, 6, 14): Is the melt well mixed? The growth is without rotation, fluid flow is not modelled, and K* absorbs "incomplete melt mixing". Does a good fit then say anything about the zone-geometry mechanism?
- Q-11 (p. 2, 14): Mn evaporation is named as a problem (p. 2) but is not in the mass balance; the tube is under Ar at 2.4 bar for about 9 h. Was Mn loss assessed (for example by the mass of the rod before and after, or deposits on the sapphire)?
- Q-12 (p. 4, 8, 9): Does a model with a constant zone length and the same K* (or an ordinary Scheil–Pfann with the real seed profile and initial transient) fail to reproduce the data? Without that comparison, can the attribution of the deviations "from the evolving molten-zone geometry" be tested?
- Q-13 (p. 5, 12): The sapphire tube, the gap between the 6 mm feed rod and the 7 mm tube, and heat conduction through the tube are not in the model; P = 65 W is a fitted number against lamps of 1000 W at 42 %. How is the absorbed power related to the lamp power, and how sensitive are the results (h_w, v_s) to ε, P and the omitted tube?
- Q-14 (p. 2, 5): Initial zone ≈ 10 mm from the visual observation (p. 3), against h_w ≈ 15 mm at the start of growth in Fig. 6. Is there a discrepancy?
- Q-15 (p. 4, Fig. 2): The caption text says "b. ... and e. calculated macroscopic segregation"; the figure has a, b, c. Typographical.
- Q-16 (p. 10, 18): Three different Zenodo identifiers; the data are not yet public.
- Q-17 (p. 2, Refs. [40], [41]): Ref. [40] (a review of hydrogen use in metallurgy) is cited for the oxide crust persisting under 5 % H2, and [41] (a PhD thesis on manganites) for zone destabilisation. Do they report what the text attributes to them?
- Q-18 (p. 2): "∼ 28 K/at.%Mn" in the martensitic transformation temperature, cited to [22]; is that the value there?
- Q-19 (p. 3, 8): Is the full 66 mm crystal single-crystalline? The EBSD shown is a ≈ 7 mm section of the quenched ingot; no orientation data are shown for the long crystal whose composition is profiled.
- Q-20 (p. 7): The text states K values "close to" those from the Bridgman study [29] (0.89 / 1.04 / 1.06), then uses the closeness as support for use at similar growth rates (5 against 2 mm/h). The comparison is made with [39] in the text ("previous BS study [39]") but with [29] earlier in the same section; which is meant?
