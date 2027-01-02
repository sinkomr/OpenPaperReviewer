# Phase 5: Methods deep-dive

## Topic 1: Device and film

**What the paper does.** One 13.7 nm film patterned into a sunbeam of 16 identical Hall bars (p. 5; Figs. 1b, 2b).

**What standard practice requires.** Geometry that lets current direction be varied on one film, with the zero-field anisotropy reported [C-011].

**Assessment.** Sound: the sunbeam device and the α-dependent zero-field data (Fig. 1d) are a strong design. Gap: one film; no number of cooldowns or devices per α is stated.

**Claims affected.** A-01, A-02, A-05.

**What would close it.** A second film or repeat bars at the same α.

## Topic 2: Separating the sources of negative MR

**What the paper does.** Compares φ = 0° and 90° and noncrystalline AMR curves (Figs. 3, 4a).

**What standard practice requires.** Isotropic spin-disorder MR, orbital MR and AMR separated before an (E·B)² part is assigned; current jetting tested with probes at several positions [C-012], [C-006].

**Assessment.** Gap: negative MR persists at H ⊥ I and is not subtracted; the jetting test is in unsupplied Note 1.

**Claims affected.** C-02, E-01, E-04, E-09.

**What would close it.** An isotropic/anisotropic decomposition of ρ(H,T) and the jetting data.

## Topic 3: Transport model for the anomaly

**What the paper does.** σ = β(µ0H)² with τinter from a node at 2.66 meV (p. 4).

**What standard practice requires.** The semiclassical condition µ ≫ ħωc [C-001], [C-002].

**Assessment.** Gap: the quantum limit is reached at about 0.3 T for the stated µ and υ; the υ used belongs to a surface-orbit analysis with µ = 15.4 meV [C-003].

**Claims affected.** B-02, E-03, E-04.

**What would close it.** A model valid in the actual regime, with uncertainty on the node energy.

## Topic 4: AMR parametrization and fitting

**What the paper does.** Fits twofold plus fourfold terms (p. 3; Fig. 4b,c).

**What standard practice requires.** Crystalline terms in crystal-frame angles, offsets, uncertainties and residuals [C-013].

**Assessment.** Gap: cos4φ is not referenced to the crystal, no offset, arbitrary units, no uncertainties, five temperatures, no parameters for α = 22.5° and 90°. Tracing Fig. 3 reproduces the C2 amplitudes and phases (sound), but not C4φ at α = 0° (factor about 1.7).

**Claims affected.** C-03, C-04, C-05, C-07.

**What would close it.** The fit code, fitted curves on the data and a parameter table.

## Topic 5: Direction of the magnetization

**What the paper does.** Assumes M ∥ H for µ0H ≥ 10 T (p. 3).

**What standard practice requires.** M measured or shown saturated along each field direction [C-008].

**Assessment.** Gap: a uniaxial estimate with 10 T leaves M up to about 25° from H at 12 T.

**Claims affected.** C-06, D-01, E-05.

**What would close it.** Torque, vector magnetometry or AHE-based M(φ).

## Topic 6: Band-structure calculation

**What the paper does.** VASP, GGA+U, SOC, constrained moments, Wannier functions, WannierTools (p. 5).

**What standard practice requires.** Stated structure and a check of node energies against U and structure (unverified judgement).

**Assessment.** Sound in setup description; gap: bulk monoclinic structure without lattice parameters, no U or strain test; the Code availability statement names WIEN2k while the methods name VASP.

**Claims affected.** D-02, D-03, E-03.

**What would close it.** Input files, lattice parameters, a U scan of node energies.

## Topic 7: Data processing and availability

**What the paper does.** Full-loop field sweeps; raw data on request (p. 4–5).

**What standard practice requires.** Stated symmetrization and accessible data.

**Assessment.** Sound: hysteretic loops are shown unsymmetrized in Fig. 2(c). Gap: processing of ρxx, ρyx not described; no repository; supplementary link is a placeholder.

**Claims affected.** E-01, D-01, C-07.

**What would close it.** Deposit raw sweeps and supplementary notes.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7 |
| P-2 | Code and fit detail | departs | Topic 4, 6 |
| P-3 | Same samples and values | complies | A-01 |
| P-4 | Derived numbers recompute | departs | C-05; E-03 value recomputes |
| P-5 | Figures match text | departs | B-05, C-02, C-03 |
| P-6 | Separate measurements, separate data | complies | Figs. 1–3 show distinct curves |
| P-7 | Control without the effect | departs | Topic 2 |
| P-8 | Analysis choices disclosed | not enough detail to tell | Topic 4 |
| P-9 | Alternatives tested | departs | E-04, F-02 |
| P-10 | Independent lines of evidence | departs | E-05 |
| P-11 | Conclusions matched to results | departs | F-03 |
| P-12 | Values beyond limits | departs | E-03 |
| P-13 | Processing described | not enough detail to tell | Topic 7 |
| P-14 | Number of samples | departs | Topic 1 |
| P-15 | Uncertainties | departs | A-02, Topic 4 |
| P-16 | Angle and instrument calibration | not enough detail to tell | Methods give none |
| P-17 | Semiclassical condition | departs | E-03 |
| P-18 | Current-jetting test | not enough detail to tell | E-01 |
| P-19 | NLMR separated from other MR | departs | Topic 2 |
| P-20 | Crystalline AMR in crystal frame | departs | C-07, F-02 |
| P-21 | M direction known | departs | Topic 5 |
| P-22 | DFT sensitivity tests | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
