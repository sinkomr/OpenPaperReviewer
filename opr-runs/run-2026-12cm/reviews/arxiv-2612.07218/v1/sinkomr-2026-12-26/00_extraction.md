# Phase 0: Extraction

Scope check: the paper reports new MFM and NV-magnetometry measurements, so it is in scope.

## 1. Bibliographic header

- Title: Probing three-dimensional magnetic configurations in a chiral nanostructure with scanning probe microscopy
- Authors as printed: Pamela Morales-Fernández, Hayden Jeffrey Binger, Sandra Ruiz-Gómez, Jorge Marqués-Marchán, Iason Konstantinos-Douveas, Robert Kraft, Markus König, Nubia Caroca-Canales, Dieter Suess, Uri Vool, Claas Abert, Amalio Fernández-Pacheco, Claire Donnelly
- Server and version: arXiv:2612.07218v1 (submitted 4 December 2026), CC BY 4.0, 18 pages. Publicly available.
- Notices: none on the arXiv abstract page (one version, no withdrawal). No ancillary files.

## 2. Abstract (verbatim)

"The patterning of three-dimensional (3D) magnetic nanostructures offers an alternative approach to stabilising topological spin textures and controlling emergent phenomena. In helical nanostructures, the geometric chirality can lead to the emergence of chiral spin textures and non-reciprocal dynamics, phenomena that are commonly associated with intrinsically chiral materials. However, their investigation has mainly been performed with large-scale facility techniques such as synchrotron X-ray and transmission electron microscopy. Here, we harness lab-based scanning probe microscopy to explore the structure and stability of textures within double helix nanostructures. By mapping the stray field with magnetic force microscopy and nitrogen vacancy magnetometry, we observe helical surface charges that allow for the identification of the single domain states. Moreover, such helices can stabilise “locked domain walls”, a magnetostatically bound state in the 3D nanostructure which leads to topological stray fields. We harness the rotational symmetry of the helix to probe the three-dimensional stray field surrounding this bound state, identifying its dipole-like structure. By applying magnetic fields in 3D, we confirm the coupled nature of the domain walls and reveal a highly anisotropic susceptibility in three dimensions. These results not only shed light into a fully 3D magnetic state, but also demonstrate that scanning probe microscopy offers a feasible, lab-based approach for the exploration of free-standing magnetic nanostructures."

## 3. Figures, tables, equations

- Fig. 1 (p. 4): FEBID schematic, SEM of the double helix with Pt leg, probe images, three topography scans (f conventional tip, g Co nanotip, h NV). Caption lettering (c–f) does not match the panel lettering (c–h).
- Fig. 2 (p. 7): a schematics; b–d MFM topography and tip-differential phase, parallel-up and -down (scale ±0.8°); e–f NV topography and field (scale ±3 mT), parallel-down only; g MFM profiles over about 2.05 µm, amplitude about +0.34/−0.22°; h NV profile, maximum ≈ 2.0 ± 0.1 mT, minimum ≈ −0.4 ± 0.1 mT; i–k simulated surface charge (±0.02 Ms) for straight wires and two helices.
- NV map (Fig. 2f), pixel values inverted through its colour bar: 1st percentile ≈ −1.6 mT, about 4% of pixels below −1 mT (re-read in Phase 7), maximum ≈ +3 mT (reading uncertainty about ±0.3 mT).
- Eq. (unnumbered, p. 8): Δφ = −(Q/k) ∂²/∂z² (m_tip · B_sample).
- Fig. 3 (p. 9): a–e schematics; f header "Antiparallel", H_ini toward the tip, wall cores drawn opposite to the tip moment, bright contrast; g header "Parallel", cores along the tip moment, dark contrast; h "Perpendicular", bright/dark pair. Phase scale ±1.0°.
- Fig. 4 (p. 11): a field perpendicular to cores: 0, −4.7, −10.1 (locked), −11.9 mT (change); b aligned: 0, −4.8, −9.8 (locked), −12.3 (change); c antialigned: 0, +3.5 (locked), +5.5, +9.8 ("Decoupled"), +12.0 (change). d state against field; green points 1.7, 3.5, 5.5, 9.8, 12.0 mT; red 2.9, 4.7, 8.3, 10.1, 11.9; blue 4.8, 7.3, 9.8, 12.3. e critical fields 11.05 (aligned), 11.0 (perpendicular, drawn at ±x), 4.5 mT (antialigned).
- Fig. 4c phase, inverted through the colour bar (±0.1°): central feature ≥ +1.0° (saturated) at 0 and +3.5 mT; minimum ≈ −0.3° at +5.5 and +9.8 mT (re-read in Phase 7); whole-tile 98th percentile ≈ +0.35 to +0.43° at 5.5–12 mT.
- Fig. 5 (p. 12): b longitudinal field 0, +4.2, +5.2, +7.2 (locked), +9.2 mT (change); at 9.2 mT a weak dark feature (≈ −0.2°) remains where the bright one was. c schematic: single-domain at 9.2 mT. d critical-field plot: 8.65 mT ("Decoupling", drawn at ±z), 11.05, 11.0 (±x), 4.5 mT.

## 4. Methods

- Samples, as given: "Magnetic cobalt nano double helices were fabricated" (p. 3); Methods (p. 13): "nanowire diameter of 110 nm, a helical pitch of 1820 nm, and a helical radius of 170 nm"; p. 5: "helical nanowires, with a radius of 100 ± 10 nm in the SEM image"; Conclusions: "a free standing three-dimensional magnetic nanostructure". How many structures were measured, and whether Figs. 2–5 show the same one, is not stated.
- FEBID: Co2(CO)8, 6 kV, 60 pA; Pt legs; anneal in Ar, 250 °C, 3 h. Composition after annealing not reported.
- Co nanotip: FEBID on PPP-FMR cantilever, length 1820 ± 20 nm, diameter 161 ± 22 nm, apex 25 ± 13 nm; switching field 20 mT (SI 6, not supplied).
- MFM: Bruker Dimension Icon, two-pass, lift 120 nm, 66.3 kHz, in-situ field.
- NV: Qnami ProteusQ, Quantilever MX+, bias "~1 mT" out of plane, lift 100 nm.
- Initialisation: ex situ ~400 mT from a permanent magnet (parallel states along the axis; multidomain states perpendicular to it).
- Simulations: jaxFMM; wire diameter 25 nm, helix radius 30 nm, pitch 500 and 600 nm; A = 1.3×10⁻¹¹ J/m, Ms = 8×10⁵ A/m; relaxation after an axial field (parallel states only).
- Spline: MATLAB cscvn through four points per plane.
- Not stated: number of samples and repeats; field step protocol and calibration; history between field series; tip-differential field and whether the sample was exposed to it; MFM drive amplitude; NV axis angle and how the field is computed from the resonances; any MFM or stray-field simulation; any simulation of the locked state or of the measured geometry.

## 5. Supplementary material

"Provided as complementary document" (p. 18); not on arXiv. Missing: SI 1 (scan optimisation), 2 (probe resolution), 3 (tip-differential), 4 (volume charges), 5 (contrast interpretation), 6 (tip switching field).

## 6. Data and code

Data "will be made available ... following publication"; code on request.

## 7. Headline claims

1. Helical surface charges, seen by MFM and NV, identify the single-domain states (abstract, Fig. 2). Tier 2.
2. The contrast arises from curvature and torsion (p. 5–7, Conclusions). Tier 2.
3. Locked domain walls are observed (abstract, Fig. 3). Tier 2.
4. The stray field around the bound state is dipole-like (abstract, Fig. 3). Tier 2.
5. Fields confirm the coupled nature of the walls (abstract, Figs. 4–5). Tier 2.
6. Stability is highly anisotropic, lowest for a field opposing the cores (abstract, Figs. 4–5). Tier 2.
7. Antiparallel fields reverse the wall direction, giving an unlocked state (Fig. 4c, Conclusions). Tier 2.
8. Scanning probe microscopy is a feasible lab-based approach (abstract, Conclusions). Tier 1.

## 8. Open questions

- Q-1: Does the Fig. 3f/g caption agree with the panels and the text on tip and core directions? (p. 9)
- Q-2: Is the NV stray field smaller than the ~1 mT bias, as the Methods say? (pp. 7, 14)
- Q-3: Is the wire radius 100 nm (p. 5) or 55 nm (diameter 110 nm, p. 13)?
- Q-4: Does the measured geometry favour locked walls? (pp. 8, 13)
- Q-5: Does a net head-to-head charge, absent from Fig. 3e, set the MFM sign? (pp. 8–9)
- Q-6: Why is the "unlocked" contrast much weaker than the locked one? (Fig. 4c)
- Q-7: Is the unlocked window 4.5–8.7 mT (p. 10) or does it extend to 9.8 mT (Fig. 4)?
- Q-8: Were the mirrored points in Figs. 4e and 5d measured?
- Q-9: Where is the data for "reversible switching"? (p. 13)
- Q-10: Are the field-direction icons in Fig. 4b,c consistent with the core direction drawn?
- Q-11: Is the 9.2 mT longitudinal state single-domain? (Fig. 5)
- Q-12: Are the simulated structures a scaled version of the measured one? (p. 14)

No text addressed to a reviewer or an AI system was found.
