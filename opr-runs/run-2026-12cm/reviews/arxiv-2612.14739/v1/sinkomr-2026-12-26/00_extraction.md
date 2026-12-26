# Phase 0: Extraction

## 1. Bibliographic header

- Title: Dependence of characteristics of alloyed nanocrystalline Cu films on the choice of alloying metal (Zr, Ta, W)
- Authors as printed: J. Houska, M. Zhadko, R. Čerstvý, P. Zeman
- Server: arXiv (cond-mat.mtrl-sci), arXiv:2612.14739v1, submitted 9 Dec 2026. Publicly available.
- Notices: the arXiv abstract page (https://arxiv.org/abs/2612.14739v1) shows one version and no withdrawal, comment or ancillary files (read 2026-12-26). No journal version is stated.
- Scope check for this batch: the paper reports new measurements (sputtered films, WDS, XRD, TEM, indentation, four-point probe). In scope.

## 2. Abstract (verbatim; the arXiv listing gives the same text)

"We systematically investigate atomic-scale structures and functional properties of thin films of nanocrystalline Cu alloyed with a small amount of Zr, Ta or W. We focus on how the choice of the alloying metal affects the relationships between its content, location of its atoms, size of Cu grains, hardness and electrical resistivity. We find that while different metals lead to different structures and differently effective grain refinement, the hardness-grain size relationship is universal for all of them. Lowering the average grain size by an order of magnitude, from 221 to 22 nm, allowed us to increase the hardness from 2.5 GPa to 4.2 GPa (independently of the alloying metal) at a cost of increasing the electrical resistivity by a factor of 5-17 (depending on the alloying metal). The presented results are of more fundamental nature than isolated results for a single alloying metal, and as such they are important for a design of Cu-based functional materials with controlled trade-off between hardness, other mechanical properties such as fatigue resistance, electrical and thermal conductivity, fabricability and cost."

## 3. Figures, tables, equations, data

No tables, no numbered equations.

- Fig. 1 (p. 4): cross-section TEM. (a) Cu-Zr 1.3 %, (b) Cu-Ta 1.3 %, (c) Cu-Ta 5.0 %, (d) one Ta particle with FFT indexed as β-Ta in fcc Cu. No TEM of any Cu-W film.
- Fig. 2 (p. 5): MD growth snapshots, Cu-Zr/Ta/W at 5, 10, 20 % solute; 15 nm wide cutouts. Cu-Zr panels adapted from ref. [34].
- Fig. 3 (p. 6): XRD Scherrer size d against content. Pure Cu 221 nm; 1 %: Zr 57, Ta 109, W 117 nm; minimum: Zr 35 nm, Ta 22 nm, W 48 nm. Broken x axis; the points at [Ta] = 4.1 % and [W] = 3.9 % are not shown.
- Fig. 4 (p. 7): (a) stress-free lattice parameter against content, axis ends at 3.0 %; (b-d) ab-initio lines, volume-average and Vegard lines to 6.25 %.
- Fig. 5 (p. 9): (a) hardness against d, inset Hall-Petch; (b) resistivity against d, y axis ends at 4×10^-7 Ω·m. Quadratic fits.
- Text, pp. 8-10: H(GPa) = 4.6 - 0.021d + 5.5×10^-5 d² (r² = 0.90); Hall-Petch: Zr 2.19 + 11.3 d^-1/2, Ta 1.87 + 11.4 d^-1/2, W 1.65 + 13.4 d^-1/2; resistivity fits (10^-7 Ω·m): Zr 2.0 - 0.018d + 4.5×10^-5 d², Ta 4.1 - 0.026d + 4.1×10^-5 d², W 6.9 - 0.062d + 1.5×10^-4 d²; at d = 22 nm ρ = 1.7, 3.5, 5.6 against 0.32 for Cu (factors 5, 11, 17).

### Deposited source data

The data statement points to ref. [51], Zenodo doi:10.5281/zenodo.23665522 (concept DOI; record 23692408, v2, CC-BY 4.0). Downloaded in this run: CSV source data of Figs. 3, 4 and 5 (including hardness errors) and atom coordinates of the nine MD structures of Fig. 2. No XRD patterns, no TEM source beyond the figure image. These values are used below as "dataset".

Values from the dataset that a headline claim rests on ([content %]: d nm, H ± error GPa, ρ 10^-7 Ω·m, a Å ± error):

| Series | Points |
|---|---|
| Cu | 0: 221, 2.56±0.25, 0.32, 3.6152±0.0005 |
| Cu-Zr | 0.4: 117, 3.2, 0.693, 3.620; 0.83: 62, 3.6, 1.06, 3.624; 1.0: 57, 3.86, 1.12, 3.626; 1.3: 49, 3.75, 1.07, 3.624; 1.55: 35, 4.0, 1.326, 3.626; 1.7: 36, 4.1, 1.557, 3.628; 2.3: 37, 4.13±0.4, 1.77, 3.631±0.003 |
| Cu-Ta | 0.6: 129, 2.82, 1.09, 3.621; 1.0: 109, 3.23, 1.92, 3.625; 1.3: 91, 2.954, 2.16, 3.627; 1.6: 76, 3.026, 2.49, 3.629; 2.2: 53, 3.47, 2.62, 3.632; 3.0: 40, 3.68, 3.16, 3.635; 4.1: 26, 4.25, 3.52, 3.640±0.004; 5.0: 26, 4.17, 3.33, 3.640±0.005; 6.0: 22, 4.16±0.3, 3.6, 3.643±0.005 |
| Cu-W | 0.6: 146, 2.915, 1.2055, 3.620; 1.0: 117, 2.83, 1.7375, 3.623; 1.3: 105, 3.043, 1.8258, 3.624; 1.7: 93, 2.819, 2.3198, 3.627; 2.2: 78, 3.14, 2.7768, 3.629; 2.8: 66, 3.3, 3.4308, 3.633; 3.9: 50, 3.575, 4.304, 3.637±0.004; 4.9: 48, 3.645±0.104, 4.259, 3.641±0.004 |

## 4. Methods

- Preparation (pp. 2-3): dc magnetron co-sputtering of Cu and metal targets in Ar; glass; 150 mm; no bias, no external heating; base 2×10^-4 Pa, working 0.5 Pa; about 7 µm at about 1.2 nm/s.
- Sample lists: abstract "a small amount of Zr, Ta or W"; methods "8-10 different contents of each alloying metal ... (including zero value for pure Cu) ... [Zr] = 2.3%, [Ta] = 6.0% and [W] = 4.9%" (maxima); conclusions "a small amount of Zr, Ta or W". Dataset: 7 Cu-Zr, 9 Cu-Ta, 8 Cu-W films and one pure Cu film. Figs. 3 and 5 show these; Fig. 4a shows contents up to 3.0 % only.
- Composition: WDS, 15 kV (Zr, Ta) / 20 kV (W), 14 nm C coating, standards.
- XRD: PANalytical X'Pert PRO, Cu Kα; Scherrer on Cu(111) FWHM, LaB6 instrumental correction. Patterns not shown.
- TEM: JEOL JEM-2200FS, 200 kV; ion-slicer or FIB (Ta 5.0 %).
- Hardness: Fischerscope H100, Vickers, 10 mN, at least 20 indents; depth "well below 10%" of thickness.
- Resistivity: four-point probe, at least three positions.
- Ab initio: Quantum Espresso, 32-atom cells with 0, 1, 2 solutes, ultrasoft, PBE, 30/360 Ry, 8×8×8 k.
- MD: LAMMPS; 22×22 nm; 72 000-atom template; about 200 000 deposited; 144 atoms per 1.5 ps; 1 eV; potentials [41], [42], [43].

Left unstated: how the stress-free lattice parameter was obtained (geometry, reflections, stress analysis); how the Scherrer constant was chosen; uncertainty of d, of content and of ρ; what the hardness error is (not plotted or mentioned); number of independent films per composition; oxygen or argon content; whether the Cu-Zr and Cu-Ta data are those of refs. [10] and [31].

## 5. Supplementary material

None supplied or referred to in the text. The deposited dataset was read (section 3).

## 6. Data and code availability

"The data that support the findings of this article are openly available [51]."

## 7. Headline claims

1. The H-d relationship is the same for all three metals (abstract; p. 9; conclusions). Tier 2.
2. d falls from 221 to 22 nm and H rises from 2.5 to 4.2 GPa independently of the metal (abstract; p. 10; conclusions). Tier 2.
3. Resistivity cost factor 5, 11, 17 (abstract; p. 10; conclusions). Tier 2.
4. Zr: grain-boundary segregation and solid solution (conclusions). Tier 2.
5. Ta and W: nanoparticles (conclusions). Tier 2.
6. Refinement effectiveness Zr > Ta > W per unit content (abstract; conclusions). Tier 1.

## 8. Open questions

- Q-1: Does Cu-W reach d = 22 nm or H = 4.2 GPa (Figs. 3, 5a show 48 nm, about 3.6 GPa)? p. 10
- Q-2: Is the factor 17 measured or extrapolated from the fit? p. 10
- Q-3: Where are the two highest Cu-W resistivities (not visible in Fig. 5b)? p. 9
- Q-4: Do the lattice parameters above 3 % (not shown in Fig. 4a) follow the stated trend? p. 7
- Q-5: Is the Miedema ordering of Cu-Ta and Cu-W mixing enthalpy as stated? p. 2
- Q-6: What experiment shows Zr at grain boundaries? pp. 5-8
- Q-7: What experiment shows W nanoparticles? pp. 6, 10, 11
- Q-8: Is the Cu-W MD potential fitted to Cu-W? p. 4
- Q-9: Can Scherrer analysis resolve 221 nm? p. 6
- Q-10: p. 10, item (i) names W where Zr appears meant?
- Q-11: How was the stress-free lattice parameter obtained? p. 7
- Q-12: Does ref. [34] support segregation-driven refinement in Cu-Zr? pp. 6, 11
