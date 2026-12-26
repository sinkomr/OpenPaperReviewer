# Phase 0: Extraction

## 1. Bibliographic header

- Title: Unraveling hidden structures in embedded nanoparticle Moiré patterns using multislice electron ptychography
- Authors: Aaditya Bhat, Junghwa Kim, Yeghishe Tsaturyan, Nazar Delegan, Bonnie Lin, David D. Awschalom, James M. LeBeau
- Venue: arXiv preprint, cond-mat.mtrl-sci; arXiv:2612.25580v1, submitted 15 December 2026 (PDF dated 17 December 2026). Publicly available. 21 pages.
- Notices: none found on https://arxiv.org/abs/2612.25580v1 (read in this run). No ancillary files are listed there. No published version was found.
- Acknowledgments state that Claude (Anthropic) assisted with analysis code, figure generation and debugging. No text addressed to a reviewer or AI system was found.

## 2. Abstract (verbatim; the listing's abstract is the same)

"Embedding nanoparticles in crystalline films offers the opportunity to engineer new material properties into well-established platforms. However, understanding the defects within and around these particles is required to predict behavior and guide fabrication. A particularly compelling material platform is silicon-on-insulator (SOI) with embedded silicon carbide (SiC) nanoparticles, where the latter hosts single-photon emitters and optically addressable spin qubits relevant for quantum technologies. Such a material platform can serve as a model system in which the atomic structure of particles, interfaces, and defects shape the quantum landscape. Here, we investigate the SiC-SOI composite via aberration-corrected scanning transmission electron microscopy (STEM) and multislice electron ptychography (MEP). In conventional transmission electron microscopy, Moiré patterns arise from overlapping, mismatched SiC and silicon structures, obscuring the underlying crystal structure, defects, and distortions. To overcome this, we use MEP to quantify the depth-resolved structure of the particles and surrounding matrix. We identify several defect types within the particles, ranging from point defects to stacking faults that are otherwise hidden in the Moiré pattern of conventional imaging. We also measure the strain and interfacial distortions accompanying the nanoparticles. Observations across multiple nanoparticles highlight the rich diversity of structural features present in this system, which can guide further simulation and engineering efforts."

## 3. Figures and equations

No numbered equations or tables in the main text.

- **Fig. 1 (p. 5).** (a) Inverted virtual BF map of the Si layer; (b) on-focus HAADF of the boxed region; (c) 3D rendering of four particles in a 13.3 × 13.3 × 20 nm volume (d at the top surface, g at the bottom surface, e at a lateral face); (d–g) slice crops. What quantity (c) renders is not stated.
- **Fig. 2 (p. 7).** (a) slice ~1 nm deep; (b) phase vs depth (1–20 nm) and position (0–5.4 nm); (c) simulated slice and {111} fringes; (d) slice ~9 nm deep; (e) fringes, yellow and white arrows; (f) Si-suppressed image with one white arrow and three solid black arrows. No dashed black arrows are visible (900 dpi crop), although the text (p. 9) refers to them.
- **Fig. 3 (p. 10).** (a) large composite particle (Si-suppressed), about 5.5 nm wide and 8 nm long by its 2 nm bar; (b) smaller particle with lines labelled "SiC {110}" and "Si {110}" meeting at an interface; lines differ in direction by about 45 ± 3° (read from the embedded image); (c) FT of larger particle; SiC rectangle top edge tilted about 2.5°; (d) FT of smaller particle; SiC reflection directions differ from the nearest Si {111} directions by about 22–25°; (e) small particle with disordered core; (f) line profile along 3.15 nm, peak phase 0.035–0.10 rad, one dumbbell marked.
- **Fig. 4 (p. 12).** (a) 3D rendering with extended defects in red and a 9 nm slice inset; (b, c) crops with five-membered rings and dashed lines; (d, e) schematics.
- **Fig. 5 (p. 14).** (a) 10 nm slice; (b) Si-suppressed inset labelled 3C | 4H | 3C; (c, d) principal strain maps (±3 % scale), dashed circle of radius ≈ 2.2 nm; (e) radial strain vs radius (2.2–5.9 nm) and depth (1–19 nm), most negative ≈ −0.48 % at 12–13 nm depth; (f) radial strain at 6 nm and 10 nm depth and their difference. Read from (f) at 600 dpi (± 0.02 %): 10 nm −0.31 % at 2.17 nm; 6 nm +0.15 % at 2.17 nm; both ≈ −0.23 % at 4.2 nm; difference −0.46 % at 2.17 nm, ≈ 0 beyond 4 nm. The caption mentions fits; no fit curve is drawn.

Values in text (pp. 10–11, 13): lattice mismatch 19.7 %; rotations 2.7° and 24.3°; particle strain (larger) +1 % along [001], −1 % along [110]; (smaller) +4 %, −0.2 %; matrix radial −0.1 % and azimuthal 1 % average, −0.5 % and 1.1 % at boundary, 0 % and 0.8 % "6 nm from the particle"; global strain ≈ 0.2 %; decay exponent 2.3; NRR RMS 0.064 % (undistorted), max 0.33 %, 0.083 % (distorted).

## 4. Methods (pp. 15–17)

- Samples: Soitec p-type SOI (B 1×10¹⁵ cm⁻³), 205 nm {100} Si on 400 nm oxide; C implantation 100 keV, 4.135×10¹⁶ cm⁻², 500 °C; anneal 1200 °C, 30 min.
- Specimens: Figs. 5 and 3a wedge polished + Ar milled; Figs. 1, 2, 3b FIB + Ar milled (2 kV to 0.5 kV). Figs. 3e, 4 not assigned.
- STEM: Themis Z at 200/300 kV. ADF at 300 kV, 25 mrad, 72–200 mrad. NBD at 300 kV, 0.47 mrad, 0.93 nm step. MEP: EMPAD, overfocus ~10 nm, 1 ms dwell, 20 pA; other parameters in Table S1.
- Reconstruction: phaser; Adam (object, probe), SGD (positions); patterns padded to 192²; parameters in Table S1, "tuned empirically".
- Image simulations: multislice, frozen phonon (Einstein), 20 configurations.
- Strain validation: 5 nm 3C-SiC sphere in 10 × 10 × 20 nm Si; matrix displacement ∝ r⁻², interface radial strain 1 %.
- Strain: elastix NRR; near-surface slices as reference.
- Lists of samples or particles: abstract "multiple nanoparticles"; Methods name specimens by figure only; results show the four particles of Fig. 1, the particle of Fig. 2, those of Fig. 3a, 3b, 3e, Fig. 4 and Fig. 5; the conclusion speaks of "smaller particles" and "larger particles". No total count is given, and the correspondence between particles across figures is not stated.
- Unstated in the main text: beam zone axis; MEP beam energy, convergence angle, scan step, dose per area, slice thickness, depth resolution; specimen thickness for each dataset; Fourier mask shapes and sizes; NRR parameters; number of particles examined; how particle size was measured.

## 5. Supplementary material

Not supplied and not found (no arXiv ancillary files; no published version). Referred to: Figures S1–S6, Table S1, Supplementary Notes 1 and 2.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; no code statement beyond naming the phaser and elastix packages.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | MEP recovers depth-resolved structure of buried particles that conventional imaging hides | abstract; pp. 6, 15 | 2 |
| H2 | Simulations: depth of a particle alone suppresses its signature in conventional STEM | p. 6 | 1 |
| H3 | Defects from point defects to stacking faults are identified | abstract; p. 15 | 2 |
| H4 | Strain and interfacial distortions around particles are measured | abstract; pp. 13–15 | 2 |
| H5 | Size-dependent accommodation of mismatch (rotation and strain vs extended defects) | conclusion | 2 |

## 8. Open questions

- Q-1: Does Fig. 3d show SiC {111} reflections "collinear" with Si {111} reflections at a 24.3° rotation (p. 9)?
- Q-2: What planes do the lines in Fig. 3b mark, given that they are about 45° apart (p. 10)?
- Q-3: Are small particles single crystalline (p. 9) when Fig. 5b shows 3C and 4H domains?
- Q-4: What are the uncertainties on the particle strains of 1 %, −1 %, 4 %, −0.2 % (p. 11)?
- Q-5: Which dose, thickness and depth resolution support single antisite and vacancy identification (p. 11)?
- Q-6: Where are the "dashed black arrows" of Fig. 2f (p. 9)?
- Q-7: Is "6 nm from the particle" consistent with the radial axis of Fig. 5e,f (p. 13)?
- Q-8: Does the decay exponent 2.3 depend on the offset and fit range (p. 14)?
- Q-9: Can decay "toward the reference slice" attribute strain to the particle (p. 15)?
- Q-10: What is the beam zone axis, and are Figs. 3 and 4 axis labels consistent with it?
- Q-11: Which particles are shown in which figures, and how many were analysed?
- Q-12: Does ref. 27 (Si in graphene) support a SiC fine-structure assignment (p. 4)?
