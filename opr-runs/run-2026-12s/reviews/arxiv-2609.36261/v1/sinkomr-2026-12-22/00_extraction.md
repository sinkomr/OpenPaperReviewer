# Phase 0: Extraction

## 1. Bibliographic header
- **Title:** Unveiling Three-Dimensional Skyrmion Transitions Through Vortices and Monopoles
- **Authors (as printed):** M. E. Henderson, D. Kurebayashi, B. Heacock, W. Chen, C. W. Clark, D. G. Cory, D. Sarenac, S. Watson, J. S. White, L. DeBeer-Schmitt, O. A. Tretiakov, D. A. Pushin
- **Server / identifier:** arXiv:2609.36261v1 [cond-mat.mes-hall], submitted 28 Sep 2026 (title page dated September 30, 2026). Public.
- **Version reviewed:** v1, 17 PDF pages (main text pp. 1-9, supplementary material pp. 10-17). PDF page numbers are used below.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.36261v1) showed no correction, withdrawal or retraction notice, one version only, and no ancillary files. No journal reference.

## 2. Abstract (verbatim)
"Magnetic skyrmions represent vortex-like spin configurations that provide a robust platform for next-generation spintronic technologies. Although they are often treated as two-dimensional objects with integer topological charge, their extension into three-dimensional strings realizes other composite structures with unique device functionalities that transcend planar frameworks. Unfortunately, a lack of bulk probes has failed to realize such higher-dimensional topological structures and their implementations. Here, we report the first experimental visualization of three-dimensional topological Q = 0 skyrmion structures using neutron scattering tomography techniques across the equilibrium phase of a Co8Zn8Mn4 sample. Disordered skyrmion states reveal metastable skyrmioniums and composite topological objects novel to bulk systems. Vortex-antivortex lattices mediate changes in topology, with unprecedented transition pathways via a coupling of merons and monopoles. The present realization of bulk Q = 0 quasiparticles and meron-mediated dynamics paves the way for higher-dimensional spintronic frameworks through multi-bit encoding architectures, unidirectional transport schemes, and monopole-mediated controls."

The arXiv listing abstract matches.

## 3. Figures, tables, equations
- **Eq. 1 (p.1):** Q = (1/4π)∫ n·(∂n/∂x × ∂n/∂y) dx dy.
- **Fig. 1 (p.2):** illustration (not data) of 4 tubes merging into a skyrmionium with MP/AMP pairs; inset S±, B± defects. Caption: "possible ... pathway".
- **Fig. 2 (p.3):** experimental skyrmionium. (a) Mz = -0.5 contours over "a height of 72 nm"; (b) one slice; Q of slice "0.006"; (c) energy-density terms across the diameter. Read from the 300 dpi crop: x from about 15 to 300 nm in steps of about 14 nm; curves "Free Energy", "DM Interaction", "Exchange Interaction"; energy axis has no unit. Free-energy minimum about -0.47 near 172 nm; local minima about -0.37 near 28 nm, -0.27 near 86 nm, -0.26 near 257 nm (±0.02); maxima about -0.18 near 57 nm, -0.16 near 129 nm, -0.15 near 228 nm. No depth is given for the slice, no field or state label.
- **Fig. 3 (p.4):** experimental. (a) mz = -0.5 contour with ρ_em blobs (purple, red, orange, green), no scale bar, no height, no ρ_em threshold; (b)-(g) slices, depths not given, no scale bar; black boxes with monopole dots. Colour background is light (Mz ≈ +1); skyrmion/ring regions dark (Mz ≈ -1). Visible voxels are coarse (several voxels across a tube wall). Box dots per panel: b one (green); c one (orange); d two (orange, green); f one (red); g two (red, purple).
- **Fig. 4 (p.5):** Monte Carlo simulation, contour plus slices b-e (caption says "b-g"). No scale bar.
- **Table I (p.5):** Q of highlighted regions in Fig. 5. a (0.015 T, D): 0.26, -0.15, 0.31, 0.3, -0.22, -0.13, 0.14, 0.05. b (0.025 T, O): 0.04, 0, 0.07, 0.02.
- **Fig. 5 (p.6):** topological charge density slices with in-plane arrows; colour bar ±0.075, unit not given; ellipses mark selected regions. No scale bar.
- **Supp. Fig. 1 (p.12):** schematic; reconstructed volume (scale bar 1 µm) and slice; simulation with A = 10e-12 J/m, D = 3.93e-3 J/m², H = 0.14 T, Ms = 1e6 A/m; simulation scale bar 0.12 µm.
- **Supp. Fig. 2 (p.14):** experimental bound meron-antimeron structure, disordered 0.025 T.
- **Supp. Fig. 3 and Supp. Table I (p.16):** Q of selected regions. a (0.015 T, D) as Table I a; b (0.025 T, D): 0.04, 0.08, 0.2, 0.03, 0.33; c (0.025 T, O): 0.04, 0, 0.07, 0.02; d (0.035 T, O): 0, 0.32, 0.0, 0.38, 0; e: all zero.

## 4. Methods (as stated)
- **Sample:** one bulk Co8Zn8Mn4 sample, "cube shape" (p.11); dimensions, mass, orientation, crystal quality and source not stated.
- **Sample lists:** abstract: "a Co8Zn8Mn4 sample"; results (p.3): "a disordered Co8Zn8Mn4 bulk sample"; states: disordered 0.015 T and 0.025 T, ordered 0.025 T and 0.035 T (p.3). Supp (p.13): field "swept from 0 T to 0.035 T". Data shown: Figs. 2-3 (state of Fig. 2/3 not labelled in captions; text places them in disordered 0.025 T), Fig. 5 (0.015 D, 0.025 O), Supp. Fig. 3 (all four plus panel e). Discussion: no separate list.
- **Instrument:** GP-SANS, HFIR; horizontal-field magnet; sample and field rotated together; L1 = 19 m, L2 = 19.56 m, 4 mm aperture. Wavelength: **8 Å (main, p.3)** vs **central 10 Å, Δλ/λ ≈ 0.13 (supp, p.11)**; q0 = 0.0052 Å⁻¹.
- **Angles:** rotation ±10° and tilt ±5° in 1° steps (p.11). Whether both axes were combined or scanned separately is not stated. Counting time not stated.
- **Temperature:** 310 K.
- **Protocol:** disordered states by field increase from helical; ordered by sample rotation ±90° in field.
- **Reconstruction:** method cited to refs [21, 51]. Inputs: SANS images, 4πMs = 1900 G, Zeeman term h tuned to match <mz> from susceptibility [55] ("<mz> = 0 to <mz> = -0.66"). N = 128 x 128, dq = 3.3 µm⁻¹, dx = 14.8 nm, N' = 512, volume 1.9 x 1.9 x 7.6 µm.
- **Simulation:** Monte Carlo with random exchange field, DMI, cubic anisotropy and Zeeman (main p.4); supplement lists exchange, DMI and Zeeman only.
- **Unstated:** reconstruction cost function, initialisation, regularisation, convergence criterion, fit quality against data, number of independent runs or their spread, resolution in each direction, uncertainty on any quantity, background subtraction, definition of ρ_em and its contour level, how Q regions were chosen, units of energy density, how many skyrmioniums were found, Monte Carlo lattice size, temperature and schedule.

## 5. Supplementary material
Supplied in the same PDF (pp. 10-17): methods text, Supp. Figs. 1-3, Supp. Table I, supplementary references. Every supplementary item referred to in the main text is present. No ancillary files.

## 6. Data and code availability
No data or code availability statement.

## 7. Headline claims
1. First experimental visualization of 3D Q = 0 skyrmion structures (abstract; Discussion p.5). Tier 3.
2. Skyrmioniums are present in the disordered state of bulk Co8Zn8Mn4 (abstract; p.3; Fig. 2). Tier 3.
3. The skyrmioniums are metastable (abstract; p.6). Tier 2.
4. Other composite Q = 0 objects (bound meron-antimeron) new to bulk systems (abstract; p.3; Supp. Fig. 2). Tier 3.
5. Vortex-antivortex lattices pervade the skyrmion phase (p.4, p.6). Tier 2.
6. Vortex-antivortex lattices mediate changes in topology (abstract; p.5). Tier 3.
7. Transitions proceed via coupling of merons and (anti)monopoles (abstract; Figs. 3; p.5). Tier 3.
8. The method gives 3D access to bulk skyrmion systems (p.2). Tier 2.
9. Device outlook: multi-bit encoding, unidirectional transport, monopole control (abstract; p.6-7). Tier 2.

## 8. Open questions
- Q-1 (p.3, p.11): was the wavelength 8 Å or 10 Å?
- Q-2 (p.11): what depth resolution do ±10° / ±5° of rotation give, compared with the 72 nm height of Fig. 2a and the voxel-scale monopole pairs?
- Q-3 (p.11): how can a specific real-space object in a 1.9 x 1.9 x 7.6 µm volume be determined from SANS averaged over a 4 mm aperture?
- Q-4 (p.10, p.13): is there any validation of the reconstruction (synthetic data, repeated initialisations, fit to measured intensities)?
- Q-5 (p.12): simulation Ms = 1e6 A/m against experimental 4πMs = 1900 G; D/A and field: do they represent Co8Zn8Mn4?
- Q-6 (p.5, p.16): are the region-integrated "fractional" Q values meaningful, and how were regions chosen?
- Q-7 (p.6): are antivortices not required topologically in any lattice of skyrmions?
- Q-8 (p.3): what are the units in Fig. 2c, and are the described minima and symmetry there?
- Q-9 (p.13): sign of <mz> (negative) against the positive background in Figs. 3 and 5?
- Q-10 (p.5): Fig. 4 caption refers to panels b-g but shows b-e.
- Q-11 (p.6): "unique observation" of Q = 0 bundles in the disordered 0.025 T state vs "observed throughout the reconstructions" (p.2)?
- Q-12 (p.2): what did ref [21] already report from this technique and sample?
- Q-13 (p.4): where are the simulation results that in-plane ordering fields remove the structures?
No text addressed to a reviewer or an AI system was seen.
