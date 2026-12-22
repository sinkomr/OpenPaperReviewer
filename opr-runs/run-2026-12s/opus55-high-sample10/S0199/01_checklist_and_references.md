# Phase 1: Checklist and reference triage

## Part A: Checklist

### Core items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Are the data behind the main results (diffraction data, CIFs, EDS spectra, magnetometry and Cp data) available, with an identifier? | C-AVAILABILITY 1 | whole paper; no CIFs or deposition numbers; SI link "xxxxxxx" (p. 14) |
| P-2 | Is the analysis (Le Bail, refinement models, EDS line-profile extraction, CW and Debye fits, entropy integration) described well enough to repeat? | C-AVAILABILITY 2 | pp. 4–5, 10, 12 |
| P-3 | Does each reported quantity carry an uncertainty (bond lengths, angles, Δθ, occupancies in Fig. 2b, μeff, θCW, Mn–Mn distances, ΔSmag)? | C-UNCERTAINTY 1 | Tables 1–2, Figs. 2b, 3c, 4b, 4c, 5c |
| P-4 | Are uncertainties carried into derived quantities (Δθ, d ratios, ΔSmag, μeff)? | C-UNCERTAINTY 2 | Tables 1–2, Figs. 3c, 4b, 5c |
| P-5 | Is the calibration of each quantitative measurement described (EDS quantification, XPS energy referencing, magnetometer mass/background, AC phase)? | C-UNCERTAINTY 3 | pp. 4–5, 10 |
| P-6 | Is there a comparison in which the claimed effect should be absent (undoped parent measured identically; a non-magnetic lattice reference for Cp)? | C-CONTROLS 1 | Figs. 1–5 |
| P-7 | Were steps taken to protect against expectation (e.g. which EDS areas and Mn2 groups are shown and why)? | C-CONTROLS 2 | Fig. 2a, d; Fig. S1 |
| P-8 | Is each ordinary alternative to the headline interpretations tested by a measurement (random Cr distribution; Sb2 vacancies vs Mn on Sb2; Mn2 vacancy vs light substituent; Cr loss; glassy vs instrumental frequency dependence)? | C-CONTROLS 3 | pp. 6–13 |
| P-9 | Is each processing step between raw data and the plotted result described (EDS background/quantification and line-profile integration; susceptibility background; Debye subtraction)? | C-PROCESSING 1 | pp. 7–8, 10, 12 |
| P-10 | Are unprocessed data shown for the headline results (EDS spectra or count maps; raw Cp)? | C-PROCESSING 2 | Fig. 2, Fig. 5 |
| P-11 | Do the features survive reasonable changes in processing (CW fit range; Debye window; EDS integration width)? | C-PROCESSING 3 | Figs. 2a, 4b, 5b–c |
| P-12 | Does more than one independent kind of measurement support each headline claim (Cr on Mn3; Mn2 vacancies; Sb2 mixing; spin glass)? | C-EVIDENCE 2 | abstract; pp. 6–13 |
| P-13 | Does each conclusion in the abstract and the final section match a specific result, no more strongly? | C-EVIDENCE 3 | abstract; p. 13 |
| P-14 | Does any value lie beyond an established limit (e.g. μeff above the spin-only value for S = 2; bond-valence sums inconsistent with assigned valences) without comment? | C-EVIDENCE 4 | Fig. 4b; Tables 1, S2 |
| P-15 | Are samples and values the same everywhere (sample lists; Mn2 occupancy at x = 6.67 %; CW fit range; coordination numbers; site formula)? | C-CONSISTENCY 1 | pp. 2, 3, 5, 6, 8, 10; Table 2 vs S4; Fig. 4b caption |
| P-16 | Can derived numbers be recomputed from given values (bond lengths and angles from coordinates; CFSE; R²; ratios)? | C-CONSISTENCY 2 | Tables 1–2, S1–S2; Fig. 3 |
| P-17 | Does each figure show what the text says (Cr double peaks; Mn peak on Sb2; frequency independence at x = 10 %, 16.7 %; c upturn)? | C-CONSISTENCY 3 | Figs. 1b, 2a, 4e, S4 |
| P-18 | Do panels presented as separate measurements show different data (areas 1 and 2; AC panels)? | C-CONSISTENCY 4 | Fig. 2a; Figs. 4e, S4 |
| P-19 | Is the number of independent samples stated (crystals per composition; STEM areas; compositions with STEM)? | C-STATISTICS 1 | Tables S1–S4; Fig. 2 |
| P-20 | Are trends judged by effect size against uncertainty (Mn on Sb2 dip at 6.67 %; θCW spike; d(Mn3–Mn3) drop; ΔSmag extremes)? | C-STATISTICS 2 | Figs. 2b, 4b, 4c, 5c |
| P-21 | Are choices of what is shown disclosed (which Mn2 groups are "asymmetric"; selection of EDS areas)? | C-STATISTICS 3 | Fig. 2a |
| P-22 | Is the scatter consistent with the measurement (e.g. Fig. 3c points vs angle uncertainty; Fig. 5c guide line)? | C-STATISTICS 4 | Figs. 3c, 5c |

Dropped: C-EVIDENCE 1 (tier-3 claims): no claim in this paper is tier 3.

### Ad hoc items

Techniques that matter to the headline: single-crystal X-ray occupancy refinement; atomic-resolution STEM-EDS; crystal-chemical (valence and bond-length) reasoning; DC magnetometry with Curie–Weiss analysis; AC susceptibility for spin-glass identification; heat capacity with lattice subtraction; XPS for valence. Items were written for all seven; PXRD/Le Bail is routine and got none.

| Item | Question | Benchmark source | Where it applies |
|---|---|---|---|
| P-23 | Is the X-ray scattering contrast enough to distinguish the species whose location is claimed (Cr vs Mn, ΔZ = 1), and were vacancy and mixed-occupancy models compared where both give the same electron count? | Unverified judgement (crystallographic practice; no benchmark opened) | pp. 6–8; Tables S2, S4 |
| P-24 | Are the refined structures charge-balanced, and are bond-valence sums consistent with the valences assigned to each site? | Brese & O'Keeffe 1991 [C-005] (record only; unverified judgement) | pp. 2, 8–11; Table S2 |
| P-25 | For atomic-resolution EDS: is the spatial resolution adequate for the column spacing claimed, are signal-to-noise and quantification/background described, are line profiles shown with uncertainties, and is more than one composition examined? | Kothleitner et al. 2014 [C-008] (record only; unverified judgement) | Fig. 2a, d; Fig. S1 |
| P-26 | Is the Curie–Weiss fit made where T is well above |θCW|, is its robustness to fit range shown, and is μeff compared with the spin-only value? | Mugiraneza & Hallas 2022 [C-002] | p. 10; Fig. 4b |
| P-27 | For a spin-glass claim: is the frequency shift quantified (Mydosh parameter δTf = ΔTf/(Tf Δlog f)), fitted (power law/Vogel–Fulcher), and supported by χ″, ZFC/FC bifurcation or memory/aging? | Sharma, Yadav & Mukherjee 2017 [C-003]; Mydosh's monograph as cited there (not opened) | p. 12; Figs. 4e, S4 |
| P-28 | Is the lattice heat capacity subtracted using a validated reference (non-magnetic analogue or multi-mode fit), and is the entropy integrated to T well above |θCW| before comparison with R ln(2S+1)? | Unverified judgement (thermodynamic practice; no benchmark opened) | pp. 12–13; Fig. 5 |
| P-29 | For XPS valence: is the energy scale charge-referenced, and are Mn valence diagnostics beyond the 2p doublet (3s splitting, satellites, multiplet fits) and the Sb 3d3/2 line (free of O 1s) used? | Biesinger et al. 2011 [C-009] (record only; unverified judgement) | p. 11; Fig. S2 |
| P-30 | Is the actual composition of each sample (and of the crystals measured) determined, rather than assumed from the loading? | Unverified judgement (matter of practice) | pp. 3–5 |

## Part B: Reference triage

Record checks were made with `verify_citations.py` on a list of references for which an identifier could be assigned (the paper's list gives a DOI only for [64]); the remaining references were not checked.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [40] Chen et al., Adv. Mater. 37, 2417906 (2025) | Basis of the structural model and of most comparisons with the parent: Mn3+ on three sublattices, Sb2 Mn/Sb disorder, no Mn2 vacancy in parent, 45 K spike, short-range order, exchange hierarchy; probable source of all x = 0 structural values | pp. 2–3, 5, 8, 9, 10–12 | matches (doi:10.1002/adma.202417906) | none found | high |
| [65] Shannon & Prewitt, Acta Cryst. B 26, 1046 (1970) | Source of the ionic radii 0.615 Å and 0.645 Å | p. 8 | matches (doi:10.1107/S0567740870003576) | none found | medium |
| [66] Lenaz et al., Phys. Chem. Minerals 31, 633 (2004) | One of three sources for "Cr3+–O2− … 1.98 – 2.09 Å" | p. 9 | not checked (no identifier) | not checked | medium |
| [67] Kemei et al., J. Phys.: Condens. Matter 25, 326001 (2013) | As [66] | p. 9 | matches (doi:10.1088/0953-8984/25/32/326001) | none found | medium |
| [68] Kochur et al., J. Electron Spectrosc. 195, 208 (2014) | As [66] | p. 9 | not checked (no identifier) | not checked | medium |
| [53] Sheldrick, Acta Cryst. C 71, 3 (2015) | Basis of refinement method | p. 4 | matches | none found | low |
| [54] Walker & Stuart, Acta Cryst. A 39, 158 (1983) | Basis of method (absorption correction) | p. 4 | matches | none found | low |
| [55] Le Bail et al., Mater. Res. Bull. 23, 447 (1988) | Basis of method (Le Bail fit) | p. 5 | matches | none found | low |
| [69] Bastien et al., PRB 99, 214410 (2019) | Comparison: Cr-doping-induced spin glass | p. 12 | matches | none found | low |
| [70] Shang et al., JMMM 590, 171622 (2024) | Comparison: spin/cluster glass | p. 12 | matches (record found as doi:10.1016/j.jmmm.2023.171622, volume 590, article 171622) | none found | low |
| [71] Wakimoto et al., PRB 62, 3547 (2000) | Comparison: spin glass | p. 12 | matches | none found | low |

Background, low priority: [1]–[39], [41]–[52], [56]–[64]. Records checked and matching: [2], [7], [30], [34], [38], [47], [64]. The rest were not checked (no identifier in the paper). Duplicate entries in the list: [7] = [31], [15] = [33], [25] = [32]. Reference [26] (an optical-lattice quantum-simulation paper, judging by its record as printed) is cited for cation disorder in frustrated magnets; its relevance was not examined.

### Incomplete or placeholder citations

- "Supplementary data to this article can be found online at xxxxxxx." (p. 14): placeholder.
- The x = 0 structural values (Table 1 row 0; Table 2 row 0; Fig. 1b SCXRD x = 0; Fig. 2b x = 0) carry no citation; the parent structure is in [40].

### Relevant work not cited

- Octahedral-site-preference energy of Cr3+ and other ions: Dunitz & Orgel 1957 [C-006] and McClure 1957 [C-007] are the standard sources for crystal-field-driven site selectivity between octahedral and tetrahedral sites, the argument the paper makes on p. 9.
- Bond-valence analysis (Brese & O'Keeffe 1991 [C-005]) is the standard check of the valences assigned to sites from refined bond lengths; the paper assigns Sb3+/Mn3+ without one.

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[40] (high).
