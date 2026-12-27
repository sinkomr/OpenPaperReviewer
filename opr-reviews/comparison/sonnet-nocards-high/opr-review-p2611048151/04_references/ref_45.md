# Reference [45]: P. Choubey, A. Kreisel, T. Berlijn, B. M. Andersen and P. J. Hirschfeld, Universality of scanning tunneling microscopy in cuprate superconductors, Phys. Rev. B 96, 174523 (2017)

**Why it is on the reading list.** High priority in Phase 1: source of the Wannier functions that carry the tunneling matrix elements (D-02).

## 1. Record

Record check: matches (Crossref DOI 10.1103/PhysRevB.96.174523).
Notices on the source: none found.

## 2. Access

Level reached: full text of arXiv:1706.10007 (v1, June 2017); read the abstract, introduction, Sec. IV.A (electronic structure and Wannier functions) and the appendix on the DFT and Wannier procedure. Read at: https://arxiv.org/abs/1706.10007.

## 3. What the source reports

- System, material or population: BSCCO and Ca2−xNaxCuO2Cl2 surfaces, from DFT (VASP, Wannier90) on slab cells with about 20 Å vacuum (for BSCCO one Bi2Sr2CaCu2O8 unit, which holds the two CuO2 planes); 15% doping by rigid-band shift. The source builds a two-band Wannier Hamiltonian for BSCCO and reduces it to one band "to reduce the two band Wannier function based Hamiltonian of Bi2Sr2CaCu2O8 to a single band Hamiltonian we simply cut the (relatively weak) hopping elements that couple two Cu planes".
- Method: Wannier-function based calculation of STM topographs, spectra and conductance maps near impurities.
- Conditions or regime: normal and d-wave superconducting states in a one-band downfolded model; the Wannier function evaluated about 5 Å above the surface.
- Main results: the local planar Cu d_{x²−y²} Wannier function, with weight maxima above nearest-neighbour Cu sites (apical O p_z in BSCCO) and vanishing weight directly above the central Cu, controls the form of tunneling spectra and the patterns near perturbations.
- Limitations its authors state: results are qualitative and rest on the downfolding procedure.

Supporting quotation: "We find that it is the local planar Cu dx2 −y2 Wannier function, qualitatively similar for many systems, that controls the form of the tunneling spectrum and the spatial patterns near perturbations." (Abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 4 | spatial tunneling amplitudes are constructed from the Cu d_{x²−y²} Wannier functions of Choubey et al. [45], with the tip coupled coherently to both layers | D-02 |

## 5. Alignment

- Same system? Yes, BSCCO. The source's simulations use the one-band (top-plane) reduction. Because it constructs a two-band Wannier Hamiltonian first, Wannier functions for both planes exist in that work; the paper does not say how the lower-plane function (farther from the tip) enters its sum.
- Same regime? Yes (about 5 Å above the surface, as in Fig. 4).
- Same quantity? The Wannier function, yes.
- Experiment or theory? Theory, used as such.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Supports. The Wannier functions are those of [45], which also constructed a two-band (two-plane) Wannier Hamiltonian for BSCCO; the way the lower-plane function enters the paper's sum is the paper's own and is not described.

## 7. Consequence

D-02 is Supported (Medium); the undocumented lower-plane weighting is a note under D-02 and Methods Topic 5. In an earlier draft this review had read [45] as single-plane only and rated D-02 Partially Supported; reading the Wannier section again corrected that.

Citation id in the citations table: C-004
