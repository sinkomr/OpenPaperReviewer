# Phase 0: extraction

## 1. Bibliographic header
- Title: Comparing Bragg coherent diffraction imaging and molecular statics simulations to investigate three-dimensional strain field in metallic nanocrystals
- Authors: Maxime Dupraz, Guillaume Beutier, Marc Verdier, Steven J. Leake, Ewen Bellec, Corentin Chatelier, David Simonne, Clément Atlan, Eugen Rabkin, Tobias Schulli, Stéphane Labat, Marie-Ingrid Richard
- Server and version: arXiv:2612.02753v1 [cond-mat.mtrl-sci], 1 Dec 2026, 19 pages. Public, CC BY 4.0 (licence link on the abstract page).
- Published version: Crossref lists J. Appl. Cryst., doi:10.1107/s1600576726010733 (issue dated 2027-02), title "... 3D strain fields ...", with supplement xx5109sup1.pdf. journals.iucr.org answered 403 to every request, so neither was read. This review is of arXiv v1.
- Notices: none found on the arXiv abstract page or in the Crossref record.
- No text addressed to a reviewer or AI system was found.

## 2. Abstract (verbatim)
"Understanding three-dimensional (3D) strain and displacement fields in metallic nanocrystals is essential for linking structure to function at the nanoscale. Here, we compare Bragg coherent X-ray diffraction imaging with atomistic modeling to resolve and interpret 3D strain distributions in individual nanocrystals. Bragg coherent X-ray diffraction imaging reveals detailed defect structures and heterogeneous surface relaxation. These features are quantitatively reproduced through simulations of nanocrystals, typically a few tens of nanometres in size, using interatomic potentials, from which diffraction patterns, as well as three-dimensional displacement and strain fields, are computed, enabling direct comparison with experiment. We assess how material choice, interatomic potential, particle size, voxel resolution and boundary conditions shape the resulting strain maps. For supported metal nanocrystals, we show that the 3D strain distribution is governed by the relaxation of free surfaces toward the equilibrium crystal shape, together with interfacial strain arising from thermal mismatch during sample preparation. We further highlight the potential of emerging machine-learning interatomic potentials to bridge the gap between current atomistic models and realistic large-scale simulations."
The arXiv listing abstract is the same.

## 3. Figures, tables, equations
- Fig. 1 (p.3): modelling workflow; NanoSCULPT and MERLIN shapes.
- Eq. 1-4 (pp.3-5): kinematic intensity with exp(-2πi q·r); density ρ exp(+2πi g·u); u_g = g·u = φ/2π; strain = derivative of u_g along g.
- Fig. 2 (p.4): Au Wulff NC, 3D intensity, 220 reflection.
- Fig. 3 (p.6): iFT versus OVITO fields. Voxel 12.7609 Å; OVITO radius 10 Å. u ±1.13 Å; ε ±0.0027.
- Fig. 4 (p.6): Au 25 and 170 nm, 002 patterns, line cuts, u002 maps (±0.2 Å).
- Fig. 5 (p.8): NC650 experiment (±1.5e-4, voxel 8.23 nm) and Foiles simulations: b 31.8 nm, -0.51 %, voxel 0.61 nm, ±2.7e-3; c 79.5 nm, -0.26 %, 1.22 nm, ±1.08e-3; d 159 nm, -0.1 %, 3.05 nm, ±3.92e-4.
- Fig. 6 (p.8): 22 nm THH, voxel 0.254-0.761 nm; (-1-1-1) facet mean about -3.7e-3 to -0.8e-3 (read from panel e, ±0.3e-3); text gives -3.5e-3 and -0.9e-3.
- Fig. 7 (p.10): NC650 experiment (±1.5e-4) and 32 nm simulations (±2.5e-3): b Foiles -0.51 %; c Zhou -0.51 %; d Zhou +0.51 %; e Zhou free.
- Fig. 8 (p.11): slices. a NC300 experiment (voxel 6.67 nm); b Foiles -0.26 %; c Zhou 0; d Zhou -0.51 %; e Zhou -1.02 %; f Zhou +0.51 %. Two colour bars: data ±2e-4 (top), simulation ±2.18e-3 (bottom).
- Fig. 9 (p.12): Au 002 patterns: experiment and five 50 nm models; caption gives +0.22 % for f.
- Fig. 10 (p.13): NC650 (±1.5e-4) and NC300 (±2.5e-4) experiment; 200 nm simulations (±4e-4, voxel 4.12 nm). Potential and in-plane strain of c, d not stated.
- No tables in the main text.

## 4. Methods
- Samples by place: Intro/modelling: Pt THH, twinned Au, faceted Pt. Results: NC650 (650×660×450 nm; 635×665×445 on p.5), NC300 (320×310×220), THH (460×410×340), Au twinned (360×324×138). Supplement: "Ni particles". Abstract: "supported metal nanocrystals". Conclusion: none named.
- Samples with experimental data shown: NC650 (Figs. 5a, 7a, 10a), NC300 (Figs. 8a, 10b), Au (Fig. 9a). THH: none (Fig. 1a support only). Ni: none.
- Simulation: MERLIN/ASE/NanoSCULPT; EAM (Mishin; Williams; Grochola; Foiles; Zhou; Sheng); LAMMPS conjugate gradient, 0 K; PyNX kinematic patterns; OVITO.
- THH synthesis; Pt dewetting 30 nm film, 24 h, 1100 °C, air; Au: "20-nm thin Pt film", 10 h, 1100 °C (p.15).
- BCDI: ID01 9 keV (THH); P10 8 keV, 3° in 0.012° steps (Pt NCs); I13-1 9.7 keV, 1° in 0.005° (Au).
- Phasing: PyNX RAAR/ER/HIO, best 50 of 300, refraction correction, phase ramp and offset removed.
- Unstated: temperature and gas cell for NC650/NC300 in Methods (450 °C, Ar in text); spatial resolution; strain uncertainty; isosurface values; fit criterion for "best agreement"; the potential and strain for Fig. 10c,d and for the Au models.

## 5. Supplementary material
Not supplied: no ancillary files on arXiv; publisher refused access. Referred to: Supplementary Table 1; Figures 1-9, 11, 13; Section 9.

## 6. Data and code availability
"available from the corresponding author on reasonable request" (p.15). No code.

## 7. Headline claims
1. Abstract: BCDI reveals defect structures and heterogeneous surface relaxation (tier 1).
2. Abstract/Conclusion: these features are quantitatively reproduced by simulations much smaller than the particles (tier 2).
3. Results p.7: experimental trends very well reproduced with Foiles, independent of size (tier 2).
4. Abstract: parameters (potential, size, voxel, boundary conditions) shape the maps (tier 1).
5. Abstract: strain governed by free-surface relaxation plus thermal-mismatch interfacial strain (tier 2).
6. Conclusion: consistent simulation gives the full displacement field and strain tensor (tier 2).

## 8. Open questions
- Q-1 (p.8): Do facet-by-facet signs agree between Fig. 5a and 5b-d?
- Q-2 (p.6, p.8): Why do simulation colour scales differ by 2.6 to 18 times from experiment?
- Q-3 (p.5): Is the OVITO averaging length smaller than the voxel?
- Q-4 (p.12, p.11): Is the Au in-plane strain 0.5 % or 0.22 % at 50 nm?
- Q-5 (p.11): Do the simulated slices of Fig. 8, on their own scale (±2.18e-3), match the data after size rescaling?
- Q-6 (p.15): Au nanocrystals from a Pt film?
- Q-7 (p.8, p.15): Are the NC650/NC300 data new, or those of ref. 51?
- Q-8 (p.3-5): Is the sign in Eq. 2 consistent with Eq. 1, and are the units of Eq. 3 right?
- Q-9 (p.4): Why does the text describe 2,000-15,000 patterns per "dataset" that no result uses?
- Q-10 (p.7): How can an imposed strain "scale with the size" while it falls as size grows?
- Q-11 (p.9): Do the cited Pd results say what p.9 says they say?
