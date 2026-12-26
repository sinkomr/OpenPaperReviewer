# Extraction

## 1. Bibliographic header
- **Title:** Field-dependent magnetic states in dipole-coupled halves within Fe3O4@SiO2 nanoellipsoids
- **Authors (as printed):** Tatiana Smoliarova, Patrick Steinkraus, András Kovács, Marina Spasova, Ecem Tiryaki, Verónica Salgueiriño, Rafal E. Dunin-Borkowski, Michael Farle
- **Venue:** arXiv preprint (cond-mat.mtrl-sci); listing comment "14 pages, 5 figures, submitted to ACS Nanoscience Au"
- **Identifier:** arXiv:2612.18446v1, 11 Dec 2026. Publicly available: yes.
- **Notices:** none found on the arXiv abstract page (no withdrawal or correction; one version). No ancillary files listed.

## 2. Abstract (verbatim)
"Field-dependent magnetic states in Fe3O4@SiO2 nanoellipsoids arise from a two-halves morphology of the Fe3O4 core, which consists of two dipole-dipole-coupled ferrimagnetic halves separated by a narrow gap. Here, electron tomography is used to reconstruct the three-dimensional morphology of an individual Fe3O4@SiO2 nanoellipsoid and to generate a digital twin for micromagnetic simulations of magnetic states along the corresponding hysteresis loop. The tomography-derived model reveals a substantially narrow field interval over which the two halves adopt an antiparallel magnetization configuration compared with a manually constructed model based on two-dimensional TEM projections. The reversal process is governed by the interplay between dipole-dipole coupling and the shape anisotropy of the two ferrimagnetic halves, while surface curvature and geometrical protrusions locally modify the demagnetizing field and influence the magnetization-reversal pathway. Guided by the simulated hysteresis loop, off-axis electron holography measurements were performed on an individual nanoellipsoid and experimentally resolved the parallel and antiparallel magnetic configurations. The results demonstrate that minor geometrical features can substantially alter the magnetization-reversal pathway, emphasizing the importance of realistic three-dimensional particle geometries for accurately describing hysteresis and magnetization reversal in polycrystalline soft magnetic materials."
The listing abstract has the same wording.

## 3. Figures and equations
- **Fig. 1 (p. 3):** (a) HAADF and EDXS maps (200 nm bar); (b) BF-TEM (100 nm bar); (c) 4D-STEM orientation map with IPF key 001 red, 101 green, 111 blue, label "z"; (d) tilt series ±80° and reconstructed surface in a 200×200×500 nm box. In (c) the two halves are magenta-pink (sampled RGB ≈ (255,23,137), (249,49,133)) and the central strip azure (≈ (16,128,255)). In (b) the outer length is ≈ 650 ± 20 nm and the side bead ≈ 65 ± 5 nm across (measured on a 500 dpi render against the bar). In (a) the length is ≈ 580 ± 40 nm.
- **Fig. 2 (p. 4):** (a) simulated loops, tomography twin (black) and idealized model of [30] (blue); (b–i) states. Read at 600 dpi: red marker (e) is at −40 ± 1 mT, m_z ≈ −0.94; (d) −30 mT, m_z ≈ −0.37; (c) −20 mT, m_z ≈ 0.66; (i) +50 mT. Black loop: remanence m_z ≈ 0.90 ± 0.01; descending branch crosses zero near −27 mT, has a short step at m_z ≈ −0.43 between about −32 and −35 mT, and reaches m_z ≈ −0.93 by −37 mT; ascending branch has a shelf m_z ≈ 0.66–0.69 from about +34 to +45 mT and completes at +46 ± 1 mT. Blue loop: plateaus at m_z = ±0.060 ± 0.005. In (d) the right half is reversed (black) and the left is not; in (h) the right half is aligned with the positive field. Twin length ≈ 515 ± 15 nm against the 100 nm bars.
- **Fig. 3 (p. 6):** φ_E, φ_M, cos(25 φ_M), B map of "a representative" particle; contour spacing 2π/25. The "100 nm" labels of (a–d) have no visible bar line.
- **Fig. 4 (p. 7):** (a) descending branch with markers B1 = 100, B2 = −30, B3 = −40, B4 = −70 mT; B3 sits at m_z ≈ −0.94. (b–e) induction maps "of a representative" particle with drawn arrows; spacing π/7. In (c), (d) the left arrow is reversed and the right is not.
- **Fig. S1 (p. 13):** holography scheme, hologram (200 nm bar), sidebands, phase image (labelled "Magnetic phase shift φM", captioned "total phase"), tilts of 70°. Outer length in (b) ≈ 830 ± 30 nm, side bead ≈ 93 ± 6 nm.
- **Equations (pp. 13–14):** φ = C_E∫V dz − (e/ħ)∫A_z dz; φ_E, φ_M as half sum and half difference; B_x^proj = (ħ/e) ∂φ_M/∂y, B_y^proj = −(ħ/e) ∂φ_M/∂x.

## 4. Methods
- **Samples (every listing):** abstract: "an individual Fe3O4@SiO2 nanoellipsoid" (tomography) and "an individual nanoellipsoid" (holography). Results (p. 2): "from the same synthesis batch" as [30]; (p. 4) tomography "from a single nanoellipsoid"; (p. 5) holography "on an individual" particle. Figures 1, 3, 4: "representative". Conclusion: "an individual Fe3O4@SiO2 nanoellipsoid to its magnetic switching behavior". Data: structure (Fig. 1), twin (Figs. 1d, 2, 4a), holography (Figs. 3, 4, S1).
- **Tomography (p. 4):** HAADF-STEM tilt series ±80°, SIRT in ETSpy/ASTRA, custom Python reduction, marching cubes, ~3.4e4 vertices.
- **Simulation (p. 4–5):** MuMax3; A_ex 1.2e-11 J/m; M_s 4.8e5 A/m [51]; l_ex 9.1 nm; no magnetocrystalline anisotropy; 4 nm cells; field along z; 1 mT steps within ±400 mT.
- **Holography (pp. 5, 13–14):** Titan 60-300 at 300 kV, Lorentz mode, K2 IS, stacks of 10 × 2 s, biprism 96 V, fringe spacing 2.7 nm, field from the objective lens with tilt.
- **Left unstated:** whether the tomography, holography and Fig. 1 particles are the same; the twin's half dimensions, volumes and gap width; segmentation threshold and missing-wedge treatment; damping and relaxation criterion; dimensions and material parameters of the [30] model; how each of Fig. 4b–e was formed (which holograms were subtracted); the field along and across the particle axis at each step; number of particles measured and repeats.

## 5. Supplementary material
Supplied in the PDF (pp. 13–14, Fig. S1). Every item the text refers to is present.

## 6. Data and code availability
No statement.

## 7. Headline claims
| Claim | Location | Tier |
|---|---|---|
| Two dipole-coupled ferrimagnetic halves separated by a narrow gap | Abstract 1 | 1 |
| Twin gives a much narrower antiparallel interval than the 2D-derived model | Abstract 3 | 2 |
| Minor geometrical features substantially alter the reversal pathway | Abstract 6 | 2 |
| Reversal governed by dipole coupling and shape anisotropy | Abstract 4 | 2 |
| Holography resolved parallel and antiparallel configurations | Abstract 5 | 2 |
| Holography confirms the simulated sequence | p. 8 | 2 |
| The tomography model gives a more realistic description of the field response | p. 8, Abstract 6 | 2 |

## 8. Open questions
- Q-1 (p. 7): Why is the −40 mT marker, described as antiparallel, on the nearly fully reversed part of the simulated branch?
- Q-2 (p. 5): Is state (e) at −40 or −50 mT?
- Q-3 (p. 3): Do the halves' colours in Fig. 1c correspond to [011]?
- Q-4 (p. 14): Do the signs of the B–phase relations follow from the phase equation on p. 13?
- Q-5 (pp. 3, 13): Do the scale bars of Fig. 1b and Fig. S1b agree for what looks like the same particle?
- Q-6 (p. 7): Are Fig. 4b–e states or difference images?
- Q-7 (p. 4): Is the plateau at 0.04 (text) or 0.06 (Fig. 2a)?
- Q-8 (p. 5): Can 1 mT steps explain a branch asymmetry of several mT?
- Q-9 (pp. 2, 5): Is the gap nonmagnetic if crystallites lie in it?
- Q-10 (p. 4): How large is the neglected cubic anisotropy compared with the switching fields?
- Q-11 (p. 8): Does the loop support an antiparallel state at zero field?
No text addressed to a reviewer or an AI system was found.
