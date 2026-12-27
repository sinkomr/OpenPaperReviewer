# Phase 0: Extraction

## 1. Bibliographic header

- Title: Imaging an obstructed Wannier orbital
- Authors as printed: Yiting Huang, Benjamin H. November, Jonah Herzog-Arbeitman, Jiatong Yang, Jennifer E. Hoffman, Harris Pirie
- Server and identifier: arXiv:2609.28738v1 [cond-mat.str-el], submitted 23 Sep 2026 (PDF dated 25 September 2026). Public.
- Notices: none on the abstract page (https://arxiv.org/abs/2609.28738v1); v1 only; no ancillary files; no published version found.
- Length: 6 pages, 5 figures, Methods.

## 2. Abstract (verbatim)

"In conventional insulators, electronic charge is localized in Wannier orbitals centered on the atoms. In an obstructed atomic insulator (OAI), the Wannier orbitals sit instead in the empty voids between atoms. These displaced orbitals give rise to an analog of the topological bulk-boundary correspondence, in which a boundary mode occurs only where the lattice termination severs an orbital. However, experimentally identifying OAIs has remained challenging, because the Wannier orbital of a dispersive electronic band is not an energy eigenstate and cannot be measured directly. Here we engineer an acoustic metamaterial hosting an isolated flat band, in which the Wannier orbitals become energy eigenstates. By measuring the amplitude and phase of the acoustic pressure field, we map the orbital's f-like structure and locate its Wannier center in a void between lattice sites—providing the first phase-resolved image of an obstructed Wannier orbital. By altering the lattice termination, we observe the predicted boundary states. Such acoustic flat-band metamaterials offer a direct probe of single-particle ingredients such as quantum geometry, which govern correlated phenomena in electronic flat bands, including proposed routes to unconventional superconductivity."

## 3. Figures, tables and equations

Readings marked "measured" were taken from 600 dpi renders by colour-blob analysis; positions are good to about 1 px (about 1 Hz on Fig. 4d, 3 Hz on Fig. 3e) and marker diameters to about 0.3 pt.

- Eq. 1 (p. 1): Wannier function as a Brillouin-zone Fourier transform of Bloch states.
- Fig. 1 (p. 1): schematic of a 1D OAI (SSH).
- Fig. 2 (p. 2): SSH chains. (a) COMSOL eigenfrequencies; edge pair at 3.51 kHz, chain 2 only. (d,e) |p| at 3.51 kHz, marker area proportional to |p|. Measured marker diameters (pt), sites 1-10: chain 1: 8.4, 7.4, 8.8, 9.6, 11.5, 13.5, 8.7, 9.1, 12.1, 8.4; chain 2: 11.8, 7.3, 7.4, 7.2, 7.1, 7.4, 8.3, 7.7, 7.1, 13.8. Squared: chain 2 end sites are 139 and 191, interior mean 55 (ratio 2.5 and 3.5); chain 1 interior maximum 183. (f,g) at 3.30 kHz: squared diameters vary by 1.8 (chain 1) and 2.3 (chain 2).
- Fig. 3 (p. 3): extended kagome design; (c) COMSOL eigenstate at 5.780 kHz; (d) tight-binding bands; (e) COMSOL bands. Measured from (e): Γ points 3.736, 4.213, 4.684, 5.402, 5.456, 5.612, 5.664 kHz; K points 3.902, 4.009, 4.447, 4.845, 5.055, 5.345, 5.526, 5.705 kHz; highest dispersive point about 5.713 kHz; flat band 5.780 kHz.
- Fig. 4 (p. 4): (a) photograph, 18 mm spacing. (b) 3.900 kHz map. (c) 5.782 kHz map and enlargement; the driven cavity, one of the six inner-hexagon sites, is drawn as a star with no datum. Enlargement, marker diameters (pt): five inner sites about 10.0, 11.3, 11.9, 12.1, 12.3 (smallest next to the source, largest opposite it); sites outside the inner hexagon next to the source 7.9, 8.3, 7.4, 7.0. Phase colour scale -π/2 to π/2. (d) measured |p(k,f)| with white "COMSOL simulation"; flat line at 5.782 kHz; arrow labelled 83 Hz. Measured from (d), white points: Γ 3.864, 4.310, 4.759, 5.426, 5.475, 5.622, 5.670 kHz; K 4.020, 4.121, 4.531, 4.90, 5.100, 5.541, 5.709 kHz; highest dispersive point 5.716 kHz (68 Hz below the flat band). The lowest frequency tick is labelled 3.9 but sits at 3.97 kHz on the scale set by the 4.5, 5.0, 5.5 and 6.0 ticks. Heat-map maxima near the top: about 5.706 (K), 5.718 (M).
- Fig. 5 (p. 5): (a) trivial corner map at 5.782 kHz; (b) cut corner at 5.702 kHz; colour scale labelled -π to π in both, with neighbouring sites at the two saturated ends; (c,d) tight-binding eigenstates; (e) spectra averaged over 55 cavities: cut corner peak 5.70 kHz (height 3.0), trivial corner peaks 5.63 (2.0) and 5.78 (1.45). Width of the 5.70 kHz peak: half amplitude about 0.1 kHz above the maximum, about 0.12 kHz full width at 1/√2 amplitude (read ±0.03 kHz; the peak may contain more than one mode). Fig. 4d flat-band ridge, read above the band from the colour scale: about 60 Hz wide at half amplitude.
- Eqs. 2-6 (p. 6): tight-binding Hamiltonian (ε0 = 1 eV, εI = 0.26 eV, t = 0.35 eV, t′ = 0.007 eV), Floquet condition, lock-in pressure, sublattice Fourier transform.

## 4. Methods (pp. 3, 6)

- Printed resin resonators (Anycubic Photon Mono X 6K), mortise-and-tenon joints, 1 mm walls; pairs of cylindrical waveguides.
- 1D: 10 resonators, waveguide radii 1.5 and 3 mm, 36 mm spacing (Fig. 2b). Two chains.
- 2D: 266 resonators, waveguide radius 2.25 mm, 18 mm spacing. 14 sites per cell.
- Excitation: pair of CVS-1708 transducers (out of phase, p. 2); DPA 6060 microphone; SR830 lock-in.
- SSH: source and microphone moved together. 2D: fixed source, microphone moved.
- Band structure: per-sublattice Fourier transform, magnitudes averaged over 14 sublattices.
- Lists of samples: abstract "an acoustic metamaterial"; introduction "two acoustic metamaterials"; results: two SSH chains and one extended kagome lattice with a trivial and a cut corner. Data shown for all.
- Not stated: cavity length and radius; frequency step and range; drive level; source cavity for the corner runs; which cavities enter the 55-cavity average; how Δmeas = 83 Hz was extracted; air temperature; linewidth or Q; repeat measurements; how the finite lattice used for Fig. 5c,d was built; whether the trivial and cut corners are on the same printed part.

## 5. Supplementary material

The text says "(see supplementary information)" (p. 1) for the real-space invariants. No supplement is included in the PDF or as arXiv ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Engineered metamaterial hosts an isolated flat band whose Wannier orbitals are eigenstates (abstract; p. 3). Tier 2.
2. Measured amplitude and phase image the f-like orbital with its center in a void (abstract; pp. 2-4). Tier 2.
3. Imaged phase pattern gives C6 eigenvalue -1 about 1a (p. 4). Tier 2.
4. First phase-resolved image of an obstructed Wannier orbital (abstract). Tier 3.
5. SSH edge state only for the cutting termination (p. 2). Tier 1.
6. New in-gap corner mode at 5.702 kHz (p. 4). Tier 2.
7. Predicted boundary states observed on altering the termination (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1 (p. 4): Fig. 4c marks the source on an inner-hexagon site; what was measured there, given the text speaks of six inner cavities?
- Q-2 (p. 4): How do the marker sizes outside the inner hexagon square with "near zero"?
- Q-3 (p. 4): Do the white curves of Fig. 4d equal the simulation of Fig. 3e?
- Q-4 (p. 4): How was 83 Hz obtained, and how does it compare with the resonance width?
- Q-5 (p. 4): Is 5.702 kHz inside the gap, given 5.782 - 0.083 = 5.699 kHz and a simulated band top near 5.71 kHz?
- Q-6 (p. 5): Should the Fig. 5 phase scale read -π/2 to π/2?
- Q-7 (p. 2): Is the chain-2 interior response really absent in the gap?
- Q-8 (p. 3): Are the "same pz resonant cavities" used in both lattices (no dimensions given)?
- Q-9 (p. 1): Where is the supplementary information?
- Q-10 (p. 4): Is the corner mode's spread due to band hybridization, given that it is described as in-gap?

No text addressed to a reviewer or an AI system was found.
