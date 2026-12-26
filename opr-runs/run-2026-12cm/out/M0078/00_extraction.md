# Phase 0: Extraction

## 1. Bibliographic header

- Title: High-speed volumetric measurement in transparent soft solids with application to fracture
- Authors as printed: Xinyue Wei, Chenzhuo Li, John M. Kolinski
- Server: arXiv, cond-mat.soft. Identifier arXiv:2612.35691, version v1 (21 December 2026), 27 pages. Publicly available, CC BY 4.0.
- Landing page https://arxiv.org/abs/2612.35691v1 (read through a fetch sub-agent): no withdrawal, correction or retraction notice; no journal reference; no ancillary files.

## 2. Abstract (verbatim from the PDF)

"Background Rapidly evolving 3D processes in soft materials cannot be fully resolved by conventional imaging methods, creating a need for a measurement platform that combines volumetric imaging with high temporal resolution. This challenge is particularly acute in fracture, where the mechanical response evolves during propagation. Objective We aim to design and validate an integrated platform for high-speed volumetric measurement of transparent soft solids. Methods Scanning light-sheet microscopy and controlled mechanical loading are combined to acquire in-situ, high-speed volumetric image stacks of transparent soft samples. The material is fluorescently dyed to visualize the surface geometry, while light scattered from embedded tracer particles is used to track bulk deformation. Particle trajectories facilitate reconstruction of the displacement fields as the basis for kinematic and dynamic quantities using a constitutive response. Translation experiments and uniaxial tensile benchmarks validate the method. Results Benchmark translation experiments validate the particle tracking workflow by comparing prescribed rigid-body displacements with recovered particle motion and deformation gradients. Mechanical benchmark tests further verify the force and displacement measurements under uniaxial tensile loading. The platform is then used in fracture experiments, wherein the evolving crack surface and the surrounding three-dimensional displacement, deformation, and strain energy density fields are resolved during crack propagation. Conclusions An integrated platform for high-speed volumetric mechanical field measurement in transparent soft solids is presented. Volumetric imaging rates beyond conventional three-dimensional imaging methods are demonstrated. This experimental framework provides a quantitative approach for resolving coupled geometry and deformation fields in rapidly evolving soft-matter systems."

## 3. Figures, tables and equations

- Fig. 1 (p. 4), Fig. 9 (p. 13): schematic and photograph of the platform.
- Fig. 2 (p. 5), Eqs. 1-2 (p. 4): capacitive force sensor.
- Fig. 3 (p. 6): optical path, slices, one reconstructed volume (grid 200 um). Laser 525 nm.
- Fig. 4 (p. 8): timing; static (step-scan) and dynamic (continuous) modes. Mechanical signals are saved in the pauses of the static mode.
- Fig. 5 (p. 9): (a) z-translation vectors, colour scale 115-145 um, with a visible left-to-right colour trend; (b) tracked against stage displacement, about -205 to +205 um. Digitized from a 300 dpi crop (reading uncertainty about +/-1.5 um): departures from the 1:1 line up to about 10 um (x, z); least-squares slopes x 0.956 +/- 0.010, y 1.002 +/- 0.011, z 0.962 +/- 0.016.
- Fig. 6 (p. 9): (a) particle displacements in uniaxial stretch; (b) stress-stretch, 11 tests, neo-Hookean line mu = 20 kPa. One data set reaches 26.4 +/- 0.5 kPa at lambda = 1.555 +/- 0.01 (line: 22.8 kPa).
- Fig. 7 (p. 11): (a) map of det(F)-1; mostly negative (blue) for x below about 700 um, mostly positive above about 1300 um; (b) CDF, p50 1.39 %, p95 4.86 %, p99 8.10 %.
- Fig. 8 (p. 12): three snapshots of crack surface with displacement vectors (0-400 um) and W (colour scale 0 to about 12 kJ/m^3). Grid 200 um. No time stamps, crack speed or load.
- Fig. 10 (p. 14), Eqs. 3-4: LVDT, force (0.104 N/pF, +/-0.2 N) and magnetic-force calibrations; noise s.d. 0.0003 pF.
- Fig. 11 (p. 15): particle images at 4x and 8x; PSF inset in panel (c) (the caption says (b)).
- Figs. 12-15 (pp. 18-20), Eq. 9: localization sweep. Final: 11950 particles, PL = 0.0786, 0.0670, 0.0509. Gaussian (3,5,5): about 0.046, 0.045, 0.062 (read from Fig. 12, +/-0.005). Particle counts: (5,5,5) unfiltered 23897; (5,7,7) 15576; (9,7,7) 11302.
- Fig. 16 (p. 21), Eqs. 10-12: particle motion correction.
- Fig. 17 (p. 23), Eqs. 13-15: surface motion correction. Sign of d in the text (p. 22: negative outside the gel) is opposite to the caption (positive outside).
- Eqs. 5-8 (pp. 16-17): Gaussian fit, displacement, local F by least squares, W = mu/2 [tr(F F^T) - 3] with mu = 20 kPa.

## 4. Methods

- Sample: polyacrylamide, 13.8 % w/v acrylamide, 2.67 % bis-acrylamide; rhodamine-B-labelled monomer; tracer particles; immersed in a refractive-index-matching solvent (p. 3). Preparation "follows the protocols" of a Bio-Rad bulletin [49].
- Sample lists: the abstract, methods and results name only this material. Fig. 6b: 11 tensile samples. Fig. 8: one fracture sequence (number of fracture samples not stated).
- Optics (pp. 5-7): openSPIM-type sheet, galvo 50 Hz, Photron Nova S12 at 4000 fps, Nikon AZ100 with 2x objective; 80 slices, 4 um step, 20 ms per volume.
- Processing (pp. 15-17): trackpy.locate (5,5,5), percentile 98, 3D Gaussian refinement, 50th-percentile mass filter; RAFT links (50 um search, 15 neighbours, 10 um outlier); reference-to-target linking within 20 um; neighbour filter (3 s.d. or 10 um); F from 15 neighbours; surface from blurred, thresholded slices.
- Not stated: sample dimensions; particle size and concentration; identity of the index-matching solvent; lateral pixel size and field of view; light-sheet thickness; how mu was measured; cross-section used for stress; how the "true" stage displacement was measured; crack speed; number of fracture experiments; time between the snapshots of Fig. 8.

## 5. Supplementary material

None supplied or referred to; no ancillary files on arXiv.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Id | Claim | Location | Tier |
|---|---|---|---|
| A-01 | Integrated light-sheet and loading platform presented | Abstract | 1 |
| A-02 | Volumetric rates beyond conventional 3D imaging demonstrated | Abstract | 2 |
| B-05 | Tensile benchmarks verify force and displacement measurement | Abstract | 2 |
| C-01 | Translation benchmarks validate particle tracking | Abstract | 2 |
| E-01 | Crack surface and 3D fields resolved during propagation | Abstract | 2 |
| E-03 | Direct access to fields and mechanical response during dynamic processes | Sec. 4 | 2 |

## 8. Open questions

- Q-1 (p. 9): how large are the departures from 1:1 in Fig. 5b, and are they consistent with the marker-size error bars?
- Q-2 (p. 9): how was mu = 20 kPa measured independently, when the gel recipe is a widely studied one?
- Q-3 (p. 8): where is the comparison of particle-tracked local stretch with the LVDT stretch?
- Q-4 (p. 11): is det(F)-1 free of spatial bias in Fig. 7a?
- Q-5 (p. 12): what are the crack speed and snapshot times in Fig. 8?
- Q-6 (p. 12): are force or gauge recorded during the dynamic phase?
- Q-7 (pp. 19-22): is the motion correction tested on a known motion?
- Q-8 (p. 17): what noise floor does Eq. 8 give for W when det(F) is not 1?
- Q-9 (p. 16): does the 10 um neighbour filter remove real particles where gradients are large?
- Q-10 (p. 3): reference [28], cited for volumetric crack measurement, has a contact-angle title; what does it report?
- Q-11 (p. 15): where is the number for the xy and z resolution?
- Q-12 (pp. 22-24): references [4] and [17] print "???" for the publisher location.
