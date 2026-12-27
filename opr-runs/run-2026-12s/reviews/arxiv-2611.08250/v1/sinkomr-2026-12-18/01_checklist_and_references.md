# Phase 1: Checklist and reference triage

Scope check passed in Phase 0: the paper reports new measurements (a grown crystal, an XRF composition profile along it, EBSD of a quenched sample), together with a model fitted to them, so it is reviewed.

## Part A: Checklist

Techniques the paper uses: sapphire-confined optical floating-zone growth; zone-melting segregation analysis (Scheil–Gulliver and Scheil–Pfann, effective partition coefficients); a transient FE phase-change heat-transfer model (COMSOL) coupled to a mass-balance ODE model; XRF line scan composition analysis; EBSD of a quenched interface. Ad hoc items were written for the segregation analysis, the FE model, the EBSD interface experiment and XRF (the techniques the headline claims rest on). Crystal growth itself has no ad hoc items; its standard practice is covered by the core cards and by the claims.

Dropped core items: C-CONTROLS 2 (randomization and blinding), which has no meaning for a materials growth experiment. Every other core item is kept.

### Core items

| Id | Question | Source | Applies at |
|---|---|---|---|
| P-1 | Are the data behind the main results (XRF profile, EBSD maps, model outputs) available, and where? | C-AVAILABILITY 1 | Data availability, p. 10; Refs. [47] |
| P-2 | Is the analysis code (COMSOL model, ODE bookkeeping) available, or is the model described precisely enough to rebuild it? | C-AVAILABILITY 2 | App. A, pp. 10 to 16 |
| P-3 | Does each headline quantity (K*_Mn, K*_Ga, R_exp, R_mod, h_w, v_s, composition) carry an uncertainty and a stated way of getting it? | C-UNCERTAINTY 1 | Sec. 3.3, 3.4, 3.5; Figs. 4, 6 |
| P-4 | Are uncertainties carried through into derived quantities (K* into the segregation profile; model assumptions into v_s and h_w)? | C-UNCERTAINTY 2 | Sec. 3.3 to 3.5 |
| P-5 | Is the calibration of the XRF (standards, matrix correction), and the EBSD (scale, step), described? | C-UNCERTAINTY 3 | Sec. 2.3 |
| P-6 | Is there a comparison where the claimed effect should be absent, and is it absent there (for example the model with a constant zone length, or a conventional OFZ growth)? | C-CONTROLS 1 | Sec. 3.1, 3.3; Abstract |
| P-7 | Is each ordinary alternative to the claimed interpretation tested, not only argued against? (Mn loss, imperfect mixing, parameter degeneracy, a different interface identity) | C-CONTROLS 3 | Sec. 3.3, 3.4; Abstract |
| P-8 | Is every processing step between raw data and the published profile or curve described (XRF line-scan handling; manual model fit; interface radius fit; extraction of h_w and v_s)? | C-PROCESSING 1 | Sec. 3.3, 3.4; App. A.7 |
| P-9 | Is the unprocessed data (raw XRF counts, EBSD raw maps) shown or available? | C-PROCESSING 2 | Figs. 4, 5, 9 |
| P-10 | Do the features claimed survive reasonable changes in the processing choices (fit parameters, mesh, ΔT_m)? | C-PROCESSING 3 | Sec. 3.3, 3.4; App. A.7 |
| P-11 | Is the evidence for each tier-3 or headline claim in proportion to it? | C-EVIDENCE 1 | Abstract; Sec. 5 |
| P-12 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE 2 | Abstract; Sec. 3.3, 3.4 |
| P-13 | Does each concluding statement correspond to a specific result, stated no more strongly than that result? | C-EVIDENCE 3 | Abstract; Sec. 4, 5 |
| P-14 | Does any plotted or quoted value lie beyond an established limit or far beyond others' best values, and is it accounted for? (K* values, Gaussian profile, ε) | C-EVIDENCE 4 | Table 1, 2; Sec. 3.3 |
| P-15 | Are the same samples, compositions and numbers used throughout (feed 28.5 / 28 / 29 at.% Mn; seed length 10 / 10.5 mm; which ingot is Fig. 5)? | C-CONSISTENCY 1 | Sec. 2, 3.1, 3.3, 3.4; Tables 1, 2; Figs. 2, 5, 9 |
| P-16 | Can the quoted statistics and derived numbers be recomputed (R from h, 1.3 %, h/a, K from the arrows, Gaussian FWHM, 65 W)? | C-CONSISTENCY 2 | Sec. 3.2, 3.3, 3.4 |
| P-17 | Does each figure show what the text says, with axes, units and scale bars? | C-CONSISTENCY 3 | Figs. 2, 3, 5, 6 |
| P-18 | Where figures show separate measurements, do they show different data? (Figs. 4, 9, 10 are the same data on purpose; check that the data points are identical, not re-plotted differently.) | C-CONSISTENCY 4 | Figs. 2b, 4, 9, 10 |
| P-19 | Is the number of independent samples behind each result stated (growths, XRF scans, quenched samples)? | C-STATISTICS 1 | Sec. 2.2, 3.4 |
| P-20 | Are conclusions based on effect sizes with uncertainties, and not on a visual match alone? | C-STATISTICS 2 | Sec. 3.3, 3.4 |
| P-21 | Are the analysis choices (which parameters were fitted, what was excluded, why this ingot is shown) disclosed? | C-STATISTICS 3 | App. A.7; Sec. 3.4 |
| P-22 | Is the scatter of the data what the measurement should give, and are model curves marked as such? | C-STATISTICS 4 | Figs. 2b, 4 |

### Ad hoc items

| Id | Question | Technique | Benchmark | Applies at |
|---|---|---|---|---|
| P-23 | Is the measured profile compared with the Scheil–Pfann solution using the real initial condition (the seed's composition gradient, the melt-back transient, the actual zone length), so that the stated "deviation" is not just the initial transient? | zone-melting segregation | Ostrogorsky and Glicksman, Handbook of Crystal Growth ch. 25 (Ref. [42] of the paper; doi:10.1016/B978-0-444-63303-3.00025-0) | Fig. 2; Sec. 3.1 |
| P-24 | Is melt mixing treated by a boundary-layer analysis (effective k from the growth rate, a diffusion boundary layer and the melt convection) before the effective K* are interpreted as equilibrium-like partitioning? | zone-melting segregation | Burton, Prim and Slichter, J. Chem. Phys. 21, 1987 (1953), doi:10.1063/1.1698728 | Sec. 3.3 |
| P-25 | Is the solute budget closed: is loss of a volatile component (Mn) or gain from the container excluded, for example by the integrated composition of the grown rod against the feed? | zone-melting segregation | judgement (no benchmark; unverified) | Sec. 2.2, 3.3 |
| P-26 | Is the dependence of the result on the zone height shown by a counterfactual (the same model with a constant zone length), so that the geometry is the identified cause? | zone-melting segregation | judgement; Ostrogorsky and Glicksman (above) for the constant-length solution | Abstract; Sec. 3.3, 5 |
| P-27 | Is the numerical solution verified (mesh and time-step convergence, resolution of the quantity read out, here an interface sag of 0.2 mm) and is the mushy-zone smoothing shown not to set the interface position? | FE phase-change model | Voller and Prakash, Int. J. Heat Mass Transfer 30, 1709 (1987), doi:10.1016/0017-9310(87)90317-6; Oberkampf and Trucano, Prog. Aerosp. Sci. 38, 209 (2002), doi:10.1016/S0376-0421(02)00005-2 | App. A; Fig. 5 |
| P-28 | Are calibration data and validation data separate: how many adjustable parameters were tuned to the composition profile, and what independent observable (not used in tuning) tests the thermal field? | FE phase-change model | Oberkampf and Trucano (above) | Sec. 3.4; App. A.7 |
| P-29 | Are the boundary conditions that set the answer (absorbed power, emissivity of both phases, the crucible wall, the gap between rod and tube) justified or tested by a sensitivity study? | FE phase-change model | judgement (unverified) | Sec. 3.2; App. A.1 |
| P-30 | Does the EBSD identify the interface as the solid–liquid front (microstructure of the quenched melt, epitaxial regrowth during the quench, the position of the map relative to the zone), and is the curvature measured with a stated resolution and scale? | EBSD of the quenched interface | Humphreys, J. Mater. Sci. 36, 3833 (2001), doi:10.1023/A:1017973432592 (for what EBSD resolves); the quench-interface practice itself is judgement | Sec. 3.4; Fig. 5 |
| P-31 | Is the agreement between a model interface shape and the measured one quantified against what would be obtained by an unrelated model (a discriminating test)? | EBSD of the quenched interface | judgement (unverified) | Sec. 3.4 |
| P-32 | Is the XRF composition quantified against standards of similar composition, with counting-statistics and reproducibility error and a stated analysed volume and position (centre or surface)? | XRF | Beckhoff et al., Handbook of Practical X-Ray Fluorescence Analysis (Springer, 2006), doi:10.1007/978-3-540-36722-2 | Sec. 2.3; Figs. 2b, 4 |
| P-33 | Is an independent composition measurement (EDS, EPMA or ICP) made on some points of the line scan, and is the radial variation shown? | XRF | same | Sec. 2.3; Figs. 2b, 4 |

The benchmark sources for P-23 to P-33 have been checked for their record only (Phase 1 lookup, below); none has been opened in full text. Their use here is judgement of what standard practice would include, to be marked unverified in Phase 7 unless opened.

## Part B: Reference triage

Record check was made on the 43 references that carry a DOI (Crossref, using the method's lookup script, 2026-12-18): 42 match the reference text (first author, year, title), 1 not found ([32]). No notice (correction, expression of concern, retraction) was returned for any of them by the lookup. References without a DOI or arXiv id were not checked: [33] (book), [41] (thesis), [43] (web page), [47] (Zenodo record), [48] (manual).

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [29] Schlagel et al. 2000 | source of numbers (K_Ni = 1.04, K_Mn = 0.89, K_Ga = 1.06) and of the Scheil–Gulliver observation in Bridgman growth; compared with K* | Sec. 1, 3.1, 3.3 (p. 2, 4, 7) | matches | none returned | high |
| [30] Brillo et al. 2011 | source of the numbers (k(T), Cp(T), ρ, T_m, L) of the whole thermal model | Sec. 3.2; App. A.1 | matches | none returned | high |
| [42] Ostrogorsky & Glicksman 2015 | theoretical basis (Eqs. 1, 2) | Sec. 3.1 | matches | none returned | high |
| [39] Cejpek et al. 2019 | comparison: "previous BS study [39]" at 2 mm/h used to argue that K* transfer to 5 mm/h; also cited for instabilities at higher velocity | Sec. 3.3 | matches (the record is a rapid *floating zone* growth paper; the text calls it a BS study) | none returned | high |
| [22] Jin et al. 2002 | source of a number (about 28 K/at.% Mn) | Sec. 1 | matches | none returned | medium |
| [40] Van Eijk et al. 2023 | sole support for "crust remains stable even under a 5 % H2 reducing atmosphere" (motivation for the method) | Sec. 2.2 | matches | none returned | medium |
| [41] H. Li, PhD thesis 2008 | sole support for "disturbances can destabilise the molten zone and ultimately interrupt the growth" | Sec. 2.2 | not checked (thesis, no DOI) | not checked | medium |
| [44] Chen et al. 2003 | support for cellular or dendritic instabilities at higher rate | Sec. 3.3, 4 | matches | none returned | medium |
| [45] Kobayashi 1978 | support for "a slightly convex front is generally considered favourable" | Sec. 3.4 | matches | none returned | medium |
| [46] Hossain et al. 2014 | support for the dimensionless convexity h/a as a normalised measure | Sec. 3.4 | matches | none returned | medium |
| [43] Sönnerlind 2016 (web) | basis of a method (moving boundary condition in COMSOL) | Sec. 3.2; App. A.1 | not checked (web page) | not checked | low |
| [35] Okamoto et al. 2006 | one of three supports for "Zone-melting methods ... reducing these longitudinal composition gradients" (the record is an anisotropy and twinning-stress study) | Sec. 1 | matches | none returned | medium |
| [47] Zenodo data set | data and model template | Sec. 4; Data availability | not checked: zenodo.org was not reachable from this environment | not checked | low (no data content to compare) |
| [48] COMSOL manual | basis of the method | App. A.1 | not checked (manual) | not checked | low |

Background, low priority (record matches, no notice): [1] to [21], [23] to [28], [31], [33], [34], [36] to [38]. [32] (Fan et al., Rare Met. Mater. Eng. 2021, doi:10.12442/j.issn.1002-185X.20200921): the DOI is not in Crossref (it may be registered with another agency); not checked further, background for the statement that tight composition control is needed.

### Incomplete or placeholder citations

- The text names three identifiers for one Zenodo record (p. 10, p. 18); no placeholder text ("[ref]") found.
- "previous BS study [39]" (p. 7): [39] is a floating-zone paper by the record; [29] is the Bridgman study with the quoted K values.
- Fig. 2 caption labels "e." for the third panel, while the figure and text use "c."

### Relevant work not cited (named sources)

- Burton, Prim and Slichter (1953), the boundary-layer treatment of effective segregation in crystals grown from the melt, doi:10.1063/1.1698728 (record checked, matches): a reader would expect it when K* are described as "phenomenological parameters incorporating equilibrium partitioning together with deviations arising from finite liquid mixing".
- Voller and Prakash (1987), doi:10.1016/0017-9310(87)90317-6 (record checked, matches): the fixed-grid mushy-zone enthalpy method on which the apparent-heat-capacity formulation rests; the paper cites only the COMSOL manual [48].
