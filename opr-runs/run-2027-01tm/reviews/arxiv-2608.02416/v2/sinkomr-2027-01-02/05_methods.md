# Phase 5: Methods

## Topic 1: DFT, Wannier model and magnetic tuning

**What the paper does.** DFT with U = 4 eV, Wannierization, extraction of a "nonmagnetic Hamiltonian" and reintroduction of moments, canting and SOC (p. 2; details in the Supplementary Materials and code [74]).

**What standard practice requires.** Code, functional, k-mesh, lattice constants, and a band-by-band check of the model against DFT [C-001 gives a DFT-Wannier calculation for the same material].

**Assessment.** Gap: none of these is in the main text; the supplement was not supplied. Building symmetry into the model by construction (p. 2) is a sound aim.

**Claims affected.** C-01, C-07, C-08, A-06.

**What would close it.** Supplement, code with a persistent URL, and model-against-DFT bands at θ = 0.

## Topic 2: Anomalous Hall calculation

**What the paper does.** Figs. 3 and 4b give σxy against energy and canting.

**What standard practice requires.** The intrinsic σxy is a sum over occupied states in which couplings between two occupied bands cancel [C-007]; dense adaptive k-meshes, stated broadening, and comparison with measurement at the experimental carrier density [C-001].

**Assessment.** Gap. No mesh, broadening or convergence test. Figs. 3 and 4b disagree at θ = 0 (about −1470 against −1680 Ω⁻¹cm⁻¹ at −0.1 eV). Values are more than 10⁴ times the measured ones [C-001]. Order of magnitude (calculation): e²/h divided by c = 6.7 Å is about 580 Ω⁻¹cm⁻¹, so 1500–2600 Ω⁻¹cm⁻¹ corresponds to 2.5–4.5 conductance quanta per c-axis lattice period, which for a lightly hole-doped compensated magnet calls for a demonstration.

**Claims affected.** C-01, C-03, C-05, C-07, C-09, E-01, E-02.

**What would close it.** k-resolved Ω(k) at the evaluation energy, convergence against mesh and broadening, and σxy at the measured hole density.

## Topic 3: Symmetry analysis

**What the paper does.** Assigns NL1 to a glide and NL2 to a mirror (abstract, p. 3); calls them symmetry-enforced.

**What standard practice requires.** Operations with an origin, and eigenvalues of the crossing bands [C-005].

**Assessment.** Gap: one mirror {Mz|0,0,c/2} acts on both kz planes; crossings protected by it are not enforced. Sound: that only Sz survives on those planes follows from that mirror.

**Claims affected.** A-01, A-02.

**What would close it.** Eigenvalue analysis at both planes.

## Topic 4: Dichroic ARPES and its processing

**What the paper does.** hν = 94.5 eV, p-polarized light, constant-energy "LD" maps with ±0.02 eV windows, dotted overlay on one (Fig. 5).

**What standard practice requires.** A stated LD definition, raw maps, a colour scale, resolution and sample temperature, kz determination from photon-energy dependence, and calculations of the matrix element [C-004].

**Assessment.** Gap. The maps are antisymmetric in kx by construction (as with LD = I(kx) − I(−kx) [C-004]); the definition is only in the missing supplement. No raw maps, colour bar, resolution, temperature, sample count or photon-energy series. The overlay is at about half the calculated momentum (D-02). Sound: the geometry is drawn, energy cuts are shown beside the maps, and the multidomain state and the resolution limit are stated.

**Claims affected.** D-01 to D-05.

**What would close it.** Raw and processed maps with a noise estimate, a kz series, and one-step photoemission calculations.

## Topic 5: Energy calibration

**What the paper does.** Revises EF using a surface-derived state "a few hundred meV" above the earlier level (p. 4).

**What standard practice requires.** EF from a metallic reference in electrical contact, with the offset to theory stated.

**Assessment.** Not enough detail: the offset between the calculated loops (−1.5 to −1.72 eV) and the overlay cut (−2.25 eV) is not given.

**Claims affected.** D-06, D-02.

**What would close it.** The calibration procedure and the numerical shift.

## Topic 6: Consistency between theory, text and figures

**What the paper does.** Compares text, Figs. 2–5.

**What standard practice requires.** One set of energies, momenta and angles.

**Assessment.** Gap: the text's 1.6 eV and 0.9 eV peaks are outside Fig. 3; NL1 gap-out angle and AHC collapse differ by about 10³; Fig. 5d positions differ from Fig. 2b; Figs. 3 and 4b differ at θ = 0.

**Claims affected.** C-02, C-09, D-02, C-01.

**What would close it.** Regenerated figures from one stated model, with the text matched to them.

## Topic 7: Availability

**What the paper does.** No data statement; code cited without URL; supplement referred to but not posted.

**What standard practice requires.** Data and code with identifiers.

**Assessment.** Gap.

**Claims affected.** A-06, C-08, D-06.

**What would close it.** Post the supplement, code and ARPES data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and model detail | departs | Topics 1, 7; C-08 |
| P-3 | Uncertainties on quantities | departs | B-01, D-06 |
| P-4 | Energy, momentum, kz calibration | not enough detail to tell | Topic 5 |
| P-5 | Null comparison for LD | departs | D-03; Topic 4 |
| P-6 | Alternatives for LD features | departs | D-02, D-05 |
| P-7 | Overlay fixed independently | not enough detail to tell | D-02, D-06 |
| P-8 | LD processing stated | not enough detail to tell | Topic 4 |
| P-9 | Unprocessed maps shown | departs | Topic 4 |
| P-10 | Signal above noise | departs | D-02 |
| P-11 | Number of samples | departs | Topic 4; D-04 |
| P-12 | Evidence for AHC mechanism | departs | C-03 |
| P-13 | Conclusions matched to results | departs | A-01, D-03, E-02 |
| P-14 | Values against measurements | departs | C-03, C-04 |
| P-15 | Consistency of numbers | departs | Topic 6 |
| P-16 | Figures show what text says | departs | A-04, A-05, C-02 |
| P-17 | Symmetry justification | departs | A-01, A-02; Topic 3 |
| P-18 | Occupied-state cancellation | departs | C-03, E-01 |
| P-19 | Convergence and comparison | departs | Topic 2 |
| P-20 | Symmetry built into LD | departs | D-01; Topic 4 |

## Effect on verdicts

No verdict changed.
