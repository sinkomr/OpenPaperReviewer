# Phase 0: Extraction

## 1. Bibliographic header

- Title: Interfacial Anchoring and Tilting Control Topological Defect Structures in Nematic Microwells
- Authors as printed: Taha Andac, Aslı Karausta, Emre Bukusoglu, Livio N. Carenza
- Venue: arXiv preprint, cond-mat.soft, arXiv:2612.02708v1, submitted 1 Dec 2026 (dated December 3, 2026 on the PDF)
- Publicly available: yes. Abstract page https://arxiv.org/abs/2612.02708v1 opened in this run: no withdrawal, correction or comment notice, no ancillary files, no journal reference seen.
- Length: 11 pages.

## 2. Abstract (verbatim)

"Nematic liquid crystals confined in microscopic wells with fluidic interfaces offer a route to programmable materials with unique optical textures depending on the resulting director configurations, yet how competing interfacial anchoring conditions couple with sharp-edged geometric confinement remains poorly understood. Here we combine polarized optical microscopy and lattice Boltzmann simulations to study 5CB confined in rectangular epoxy microwells that present a tangential (water) or a homeotropic (air) anchoring condition at their open face, against walls whose easy axis is tilted from the normal. Under tangential anchoring, the director relaxes into a smooth defect-free configuration or, when defective, nucleates a single interfacial point defect (boojum). Under homeotropic anchoring, by contrast, the mismatch between the wall and top boundary conditions is instead accommodated by disclination lines pinned to the microwell edges. We show that the fate of these lines is set by the local splay or bend character of the director along the two edges they span. This mechanism explains the coexistence of stable and transient defective states observed experimentally, and links the microscopic dynamics of individual disclinations to the macroscopic optical textures of the confined LC. By showing how the interplay between wall tilt and interfacial anchoring can be leveraged to select, stabilize, or erase specific topological defects, this work provides design principles for LC-based micro-optical elements, reconfigurable topological substrates, and interfacially responsive microfluidic sensors."

The arXiv listing abstract matches.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): geometry, anchoring, baseline POM (experiment and simulation), simulated director.
  - 1a labels the well 50 µm × 100 µm × 13 µm. Text (p. 2) gives w = 25 µm, l = 50 µm, d = 13 µm.
  - 1c caption: "the LC–water interface induces homeotropic anchoring, whereas the LC–air interface induces tangential anchoring" (the drawing and all text say the reverse).
  - 1d: θ = 23.6° ± 6.2°.
  - 1e (water, experiment; 25 µm scale bar): well ≈ 54 × 35 µm read from the bar (±2 µm), aspect ≈ 1.6. Centre dark at 0° polarizers, dim grey-teal at 45°.
  - 1g (air, experiment): centre black at 0° (pixel mean RGB 0,0,0), purple at 45° (70,20,77; background 0,0,0), measured on a 600 dpi render.
  - 1h (air, simulation): centre dark at 0°, bright pale blue at 45° (170,207,223).
  - 1i, 1j: simulated director slices; the yz slices are about as tall as wide. In 1j the two end slices are mostly blue (n_z low), the two middle slices mostly red.
- Fig. 2 (p. 4): defective states.
  - 2a: bright field, water; a round object a few µm across at the centre of the well and several small spots.
  - 2b: POM experiment (50 µm bar; well ≈ 102 × 62 µm, ±4 µm) and simulation, boojum.
  - 2c, 2d: simulated director, boojum.
  - 2e–h: single transverse disclination line.
  - 2i–l: two lines. In 2k and 2l the isosurfaces run mostly through the depth (z), one at the middle of each long wall; in the xy slice (k1) they are short segments at mid-length of the two long walls.
- Fig. 3 (p. 6): dynamics.
  - 3a, 3b: annihilation frames, t = 0 to 1.32 s. Scale bar with no stated length.
  - 3c: frames t = 0, 0.12, 0.78, 2.90 s. The lower (+) end of the line is at about 0.26, 0.30, 0.35 and 0.51 of the well's long side (±0.03); the upper end stays near 0.55.
  - 3d: end-point position against time for three events. Longest: from +41 ± 1 µm and −20 ± 1 µm (separation 61 µm) to 0 at 3.3 s. Others: +8.3/−5.9 µm to 2.1 s; +7.2/−5.0 µm to 1.1 s.
  - 3e, 3f: one simulated snapshot each, with drawn arrows; no time series. 3g: cartoon; colour is cos β = T·Ω.
- Table I (p. 8): lattice 64 × 128 × 64 (Lx × Ly × Lz), A0 = 0.13, χ = 2.95, L = 0.03, W = 0.05, θ0 = 24°, θtop = 0°/90°, λ = 0.7, γ^-1 = 1, η = 5/3, ρ = 2. No lattice spacing or time unit.
- Eqs. 1–10 (pp. 7–8): free energy, anchoring, Beris–Edwards, Navier–Stokes, disclination tensor D. Eqs. 11–16 (p. 9): Jones-matrix POM.

## 4. Methods

Stated:
- Materials (p. 7): 5CB, RM257, photoinitiator, DMOAP, acetone, toluene, ethanol, PDMS, OTS, methyl orange, epoxy (Epotek), water 18.2 MΩ cm.
- Microwells: epoxy cast from PDMS micropillar moulds, cured 2 days at room temperature; immersed in 2 vol% DMOAP in water for 1 h, rinsed, dried; filled with 5CB by spin coating at 1000 rpm for 5 min; water case in a cuvette of pure water.
- Imaging: Olympus BX53M with polarizer and analyzer.
- Tilt angle: sandwich cells of DMOAP-coated glass and "flat epoxy surfaces"; conoscopy with Bertrand lens; displacement of the cross. The Results (p. 2) say "a flat epoxy film and a DMOAP-coated glass slide".
- Simulation: hybrid lattice Boltzmann, Table I. Defect isosurfaces s = 0.03 (boojum), 0.1 (single line), 0.024 (two lines and Fig. 3e,f).

Sample lists: the paper never states a number of wells, preparations or events. Abstract: "rectangular epoxy microwells". Results: 13 µm deep, 25 × 50 µm wells, two top media. Fig. 1a: 50 × 100 × 13 µm. Figures show one well per state.

Left unstated: number of wells and fraction in each state; observation time of "long-lived" states; temperature; camera, frame rate, objective; how the homeotropic "quench" was done; how the flat epoxy in the tilt cells was treated (only the Methods C heading says DMOAP); conoscopy model, cell thickness, number of cells, meaning of ±6.2°; how end-point signs were assigned in experiments; how positions were tracked; lattice spacing and time unit; simulation initial conditions and time steps; optical constants and wavelength for simulated POM.

## 5. Supplementary material

None supplied; the text refers to none.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Under tangential anchoring the director is defect-free or has a single boojum (abstract; pp. 2–3). Tier 2.
2. Under homeotropic anchoring the mismatch is accommodated by disclination lines pinned to the edges (abstract; pp. 3–4). Tier 2.
3. Simulated textures and director fields reproduce the experiment with matched geometry (p. 3). Tier 2.
4. Lines with both ends on one long edge (or one end at a vertex) annihilate; lines spanning opposite edges are stable and static (p. 5). Tier 2.
5. The fate of lines is set by splay/bend character along the two edges (abstract; p. 5). Tier 2.
6. This mechanism explains the experimental coexistence of stable and transient states (abstract). Tier 2.
7. Wall tilt and interfacial anchoring can be used to select, stabilize or erase defects (abstract; title; p. 6). Tier 2.
8. Positive end points move faster than negative ones (p. 5). Tier 1.
9. The microwells serve as sensitive biosensing platforms (p. 6). Tier 2.

## 8. Open questions

- Q-1: Is the well 25 × 50 µm (text) or 50 × 100 µm (Fig. 1a)? Fig. 3d separations of 61 µm and the Fig. 2 scale bar exceed the former (pp. 2, 4, 6).
- Q-2: Do the 64 × 128 × 64 lattice and square yz slices match a 13 µm deep well (pp. 3, 8)?
- Q-3: Why is the air baseline centre lit at 45° if the director is vertical through the bulk (p. 2)?
- Q-4: Does the lower end point in Fig. 3c stay fixed (pp. 5–6)?
- Q-5: Do the two lines of Fig. 2i–l run along the long edges or through the depth (p. 4)?
- Q-6: Is the Fig. 1c caption reversed (p. 2)?
- Q-7: What is the round object at the centre of the Fig. 2a well (p. 4)?
- Q-8: How many wells and events were observed (throughout)?
- Q-9: Was the tilt varied anywhere, as the title implies (p. 1)?
- Q-10: Where are the conoscopy data and the model that turns cross displacement into surface tilt (pp. 3, 7)?
- Q-11: Does line tension alone explain why a line spanning opposite walls survives (p. 5)?
- Q-12: Where is the simulated time evolution behind Fig. 3e,f (p. 6)?
- Q-14: How long was the spanning line of Fig. 3c observed (p. 5)?
- Q-13: Are RM257, photoinitiator and methyl orange used anywhere (p. 7)?

No text addressed to a reviewer or AI system was found.
