# Phase 1: Checklist and reference triage

Standard review: no user concerns, so no `user` items.

## Part A: Checklist

### Cards selected

Core (all): `references/checklists/core/availability.md`, `core/consistency.md`, `core/controls.md`, `core/evidence.md`, `core/processing.md`, `core/statistics.md`, `core/uncertainty.md`.

Technique and claim cards whose "applies when" line matches:

- `references/checklists/physics/condensed-matter/exotic-ground-states.md` (CL-EXOTIC-GROUND-STATES): the paper claims a time-reversal-breaking isospin order and constrains its symmetry.
- `references/checklists/physics/condensed-matter/superconductivity.md` (CL-SUPERCONDUCTIVITY): claims rest on critical currents and a non-zero zero-bias resistance; only items on zero resistance, field/current response and which phase carries the supercurrent apply (proximity effect, not intrinsic superconductivity).
- `references/checklists/physics/condensed-matter/quantum-transport.md` (T-QUANTUM-TRANSPORT): Josephson interference patterns and edge-channel claims.
- `references/checklists/physics/condensed-matter/transport.md` (T-TRANSPORT): two-terminal IV, dV/dI and RN.
- `references/checklists/physics/condensed-matter/van-der-waals-materials.md` (T-VAN-DER-WAALS): hBN-encapsulated, graphite-gated BLG device.
- `references/checklists/physics/condensed-matter/field-effect-devices.md` (T-FIELD-EFFECT-DEVICES): n and D from solid gates.
- `references/checklists/physics/methods/cryogenics-thermometry.md` (T-CRYOGENICS-THERMOMETRY): electron temperature at mK.
- `references/checklists/physics/methods/model-fitting.md` (T-MODEL-FITTING): AH fits and DF inversion.
- `references/checklists/physics/methods/low-noise-electronics.md` (T-LOW-NOISE-ELECTRONICS): lock-in dV/dI with small excitation.
- `references/checklists/physics/methods/reproducibility-across-samples.md` (T-REPRODUCIBILITY-ACROSS-SAMPLES): one device.

Techniques with no card: Josephson interferometry as a phase-sensitive probe of 0-π junctions; Dynes-Fulton current-density reconstruction; quasiclassical (Eilenberger) theory of SFS junctions; self-consistent Hartree-Fock for graphene (the first-principles card covers DFT-type calculations and was judged not to match). Ad hoc items P-38 to P-41 cover the first three.

### Items

| Item | Question | Source | Where it applies |
|---|---|---|---|
| P-1 | Is the evidence for the π-junction and TRSB claims strong enough to exclude ordinary explanations? | C-EVIDENCE §1 | Fig. 2, 4a; p.4-5 |
| P-2 | Does more than one independent kind of measurement support each headline claim? | C-EVIDENCE §2 | headline claims |
| P-3 | Does each abstract and closing statement match a specific result, no stronger? | C-EVIDENCE §3 | abstract; p.6 |
| P-4 | Is there a control comparison where the effect should be absent (e.g. the symmetric phase as a 0-junction reference)? | C-CONTROLS §1 | Fig. 2c, S3, S5 |
| P-5 | Are ordinary alternatives tested by measurement, not only argued? | C-CONTROLS §3 | 0-π, edge transport, sharp transitions |
| P-6 | Does each quantity have one value throughout (temperatures, geometry, figure references)? | C-CONSISTENCY §1 | p.2; SI III, VI, VII |
| P-7 | Can derived numbers be recomputed from given values? | C-CONSISTENCY §2 | EJ vs kT; L/W; peak separation |
| P-8 | Does each figure show what the text says? | C-CONSISTENCY §3 | Fig. 4c; Fig. 2b |
| P-9 | Do panels presented as separate measurements show different data? | C-CONSISTENCY §4 | Figs. 2d-f, S3, S4, S6 |
| P-10 | Is each processing step described well enough to repeat? | C-PROCESSING §1 | AH extraction; Fig. 4a normalization; DF; µ0Hmin mask |
| P-11 | Is unprocessed data shown for the headline results? | C-PROCESSING §2 | Fig. 2c, 4d raw vs 4a processed |
| P-12 | Do features survive reasonable changes in processing? | C-PROCESSING §3 | DF sign placement (S7 caption) |
| P-13 | Is the number of independent samples stated? | C-STATISTICS §1 | one device |
| P-14 | Are choices of representative data disclosed? | C-STATISTICS §3 | Figs. 2d-f, S2 |
| P-15 | Is the scatter consistent with the measurement? | C-STATISTICS §4 | maps |
| P-16 | Does each reported quantity carry an uncertainty? | C-UNCERTAINTY §1 | Ic, Teff, J(y), n, D |
| P-17 | Are uncertainties carried into derived quantities (capacitance scale into n, D)? | C-UNCERTAINTY §2 | SI II |
| P-18 | Is calibration described (gates, field, flux)? | C-UNCERTAINTY §3 | SI II; DF |
| P-19 | Are the data available? | C-AVAILABILITY §1 | p.7 |
| P-20 | Is code available or the analysis described fully? | C-AVAILABILITY §2 | AH, DF, theory, SCHF |
| P-21 | Is the order shown to belong to the main phase and most of the sample (here: does supercurrent probe the polarized bulk)? | CL-EXOTIC §2 | B-04, D-02 |
| P-22 | Is disorder or inhomogeneity (domains at first-order transitions) excluded as the source of the features? | CL-EXOTIC §4 | C-03, E-01 |
| P-23 | Zero resistance: is the residual zero-bias resistance stated and explained? | CL-SUPERCONDUCTIVITY §1 | Fig. 1d, S2 |
| P-24 | Response to field and current: criterion for Ic stated? | CL-SUPERCONDUCTIVITY §5 | AH Ic |
| P-25 | Which phase carries the supercurrent? | CL-SUPERCONDUCTIVITY §6 | B-04 |
| P-26 | Does the interference period agree with the device area, stated with uncertainty? | T-QUANTUM-TRANSPORT §3 | Fig. 2, 4b |
| P-27 | Terminal configuration and contacts stated? | T-TRANSPORT §1 | two-terminal |
| P-28 | Is the current distribution uniform, or shown not to matter? | T-TRANSPORT §5 | Fig. 4b-c |
| P-29 | Excitation level and its effect stated? | T-TRANSPORT §6 | 400 pA ac vs Ic of 1-4 nA |
| P-30 | Homogeneity and clean region of the stack shown? | T-VAN-DER-WAALS §3-4 | Fig. S1 |
| P-31 | Contacts to the layer described (edge contacts, pn junctions)? | T-VAN-DER-WAALS §6 | SI I |
| P-32 | Dielectric environment stated and comparison with other work made for the same environment? | T-VAN-DER-WAALS §8 | comparison with [45] |
| P-33 | Gate sweep hysteresis: forward and backward sweeps shown? | T-FIELD-EFFECT §3 | sharp transitions |
| P-34 | Carrier density from capacitance: how obtained, uncertainties? | T-FIELD-EFFECT §5 | SI II |
| P-35 | Electron temperature measured in the same setup? | T-CRYOGENICS §3 | SI III |
| P-36 | Line filtering and RF heating addressed? | T-CRYOGENICS §5 | SI III |
| P-37 | Fit parameters correlated or poorly determined (Ic vs T in AH)? | T-MODEL-FITTING §2 | Fig. S2 |
| P-38 | Residuals and goodness of fit shown? | T-MODEL-FITTING §4 | Fig. S2 |
| P-39 | Fixed parameters and their effect stated (theory parameters of Fig. 2b)? | T-MODEL-FITTING §6 | SI VII |
| P-40 | Lock-in settings (time constant, sweep rate) stated? | T-LOW-NOISE §6 | SI III |
| P-41 | Yield: how many devices made, measured, showing the effect? | T-REPRODUCIBILITY §1 | whole paper |
| P-42 | Is the π state shown by a phase-sensitive test or by a temperature-induced 0-π cusp in Ic, as in established SFS work? Benchmark: Ryazanov et al. 2001 [C-006] (unverified until Phase 7). | ad hoc | C-03, C-04 |
| P-43 | Is the pair momentum Q estimated from Fermi-surface sizes and compared with the node condition QW ≈ π/2 used in established finite-momentum JJ work? Benchmark: Hart et al. 2017 [C-003]. | ad hoc | C-03, C-04, C-06 |
| P-44 | Is ballistic transport demonstrated in the device (Fabry-Pérot oscillations in RN or Ic, mean free path)? Benchmark: Calado et al. 2015 [C-007]; Borzenets et al. 2016 [C-008]. | ad hoc | G-01, G-02, C-01 |
| P-45 | Is the temperature dependence of the anomalous features reported? Benchmark: Ryazanov et al. 2001 [C-006]. | ad hoc | C-03 |
| P-46 | Does the DF inversion use the correct flux periodicity and effective area, and are its assumptions (real, symmetric J(y); sinusoidal CPR; sign alternation) tested? Benchmark: Dynes and Fulton 1971 [C-009]; Baxevanis et al. 2015 [C-004]. | ad hoc | E-05, E-06 |

Dropped card items: C-STATISTICS §2 (no significance testing in the paper); C-CONTROLS §2 (blinding not customary for such device measurements; noted only); C-EVIDENCE §4 (no value beyond an established limit); CL-EXOTIC §1, §3, §5-8 (no claims of static long-range order measured directly, spin liquid, ferroelectricity, dielectric signatures, density waves or nematicity); CL-SUPERCONDUCTIVITY §2-4 (no claim of intrinsic superconductivity); T-QUANTUM-TRANSPORT §1-2, §4-7 (no conductance plateaus, QHE, WL, nonlocal, Coulomb blockade or shot noise in this device); T-TRANSPORT §2-4 (no resistivity or Hall); T-VAN-DER-WAALS §1-2, §5, §7 (Bernal BLG, no twist; no strain or spectroscopy claims; processing history is given in SI I); T-FIELD-EFFECT §1-2, §4, §6-8 (no mobility, threshold, gate leakage claims, electrolytes or figures of merit); T-CRYOGENICS §1-2, §4, §6-7 (thermometer calibration and settling are not what any claim rests on); T-MODEL-FITTING §1, §3, §5, §7-8 (AH model choice is standard; no model comparison); T-LOW-NOISE §1-5, §7-8; T-REPRODUCIBILITY §2-7.

## Part B: Reference triage

Record checks were done with `scripts/verify_citations.py` on 24 references for which a DOI was identified (all 24 returned `matches`; the script compares first author and year, titles were compared by hand). Main-text references carry no DOIs in the paper, so the DOIs were supplied by the reviewer and confirmed by the script's lookup.

| Ref | Role | Where cited | Record check | Notices | Priority |
|---|---|---|---|---|---|
| [45] Zhou et al., Science 375, 774 (2022) | Source of the BLG phase diagram, phase names (IF, PIP1, PIP2), the one-majority/one-minority FS of PIP1, and spin polarization of PIP2 | p.2, p.4, SI V | matches (doi:10.1126/science.abm8386) | none | high |
| [55] Koh et al., PRB 110, 245118 (2024) | Sole support for "predicted candidate order in PIP1 is a spin-polarized IVC"; also SI SCHF method | p.2; SI ref [13] | matches (doi:10.1103/PhysRevB.110.245118); title concerns spin-orbit-coupled BLG | none | high |
| [36] Hart et al., Nat. Phys. 13, 87 (2017) | Basis of the ballistic finite-momentum interference calculation ("as was done ... in Ref. 36") | p.3-4 | matches (doi:10.1038/nphys3877) | none | high |
| [64] Baxevanis et al., PRB 91, 041409 (2015) | Support for missing odd lobes implying edge transport; DF method | p.6 | matches (doi:10.1103/PhysRevB.91.041409) | none | high |
| [37] Hart et al., Nat. Phys. 10, 638 (2014) | Edge supercurrent via interferometry; DF | p.3, p.6 | matches | none | medium |
| [65] Dynes & Fulton, PRB 3, 3015 (1971) | Basis of DF inversion | p.6 | matches | none | medium |
| [56] Ambegaokar & Halperin, PRL 22, 1364 (1969) | Basis of IV fits, Ic and temperature extraction | p.2; SI [5] | matches | none | medium |
| [28, 30-33, 35, 62] Buzdin; Buzdin et al.; Ryazanov; Kontos (x2); Frolov 2004; Golubov | Established SFS 0-π physics | p.4 | [28], [31], [32], [35], [62] match; [30], [33] not checked (no identifier) | none | medium |
| [46] de la Barrera et al., Nat. Phys. 18, 771 (2022) | Second source of the BLG phase diagram | p.2 | matches | none | medium |
| [63] Zhang et al., Nature 613, 268 (2023) | Prior observation of subtle transitions; SOC proximity | p.6 | matches | none | medium |
| [72] Xie et al., PRL 131, 146601 (2023) | Topological JJ proposal | p.6 | matches | none | medium |
| [73] Thomson et al., PRB 105, L081405 (2022) | Valley degeneracy removal; title concerns twisted bilayer graphene | p.6 | matches | none | low |
| [66] Allen et al., Nat. Phys. 12, 128 (2016) | DF/edge currents in graphene | p.6; SI [3] | matches | none | low |
| SI [1] Borzenets 2016, SI [2] Calado 2015 | pn junctions in graphene JJs | SI I | match | none | low |
| SI [14] Koh et al., PRB 109, 035113 (2024) | SCHF parameters; title concerns rhombohedral trilayer graphene | SI VIII | matches | none | low |

Background, low priority: [1]-[27], [29], [34], [38]-[44], [47]-[54], [57]-[61], [67]-[71], SI [4], [6] (= [45]), [8]-[12], [13] (= [55]). Records checked: [41] Pientka et al. (matches), [47] Zhou et al. Nature 598, 429 (matches), [49] Zhou et al. Nature 598, 434 (matches; **carries a correction notice**, doi:10.1038/s41586-021-04181-z; cited only as background for intrinsic superconductivity, so no claim leans on it), [57] Frolov et al. 2006 (matches). The rest have no identifier in the paper and were not checked.

### Incomplete or placeholder citations

- SI Ref. 7: "(unpublished), arXiv:XXX.XXXX" — placeholder; the theory behind Fig. 2b and the TRSB argument is said to be "fully developed" there.
- SI VI text and Fig. S7 caption cite "Fig. 3c of the main text" for J(y); the figure is Fig. 4c.

### Relevant work not cited

None identified with enough confidence to list. A search of arXiv for Josephson junctions in isospin-polarized Bernal or rhombohedral graphene found no earlier experimental work of this kind.

### Reading list for Phase 4 (provisional; fixed in Phase 2)

[45], [55], [36], [64].
