# Methods deep-dive

## Topic 1: Sample composition and structure
**What the paper does.** Co-sputtering with rates adjusted for Fe:Co (§2.1); one XRD pattern (Fig. S5).
**What standard practice requires.** Measured composition and structural characterisation of each alloy (unverified judgement; compare the diffraction and XRR study in [C-001]).
**Assessment.** Sound: UHV growth, rotation, off-axis geometry and AlZr spacers are described. Gap: no composition measurement; XRD for one sample, uninterpreted; one sample per composition; magnetic-layer thickness varies 27–43 Å for one intended value.
**Claims affected.** A-02, D-02, D-03, D-05, E-01.
**What would close it.** RBS/XPS/ICP and GIXRD or TEM on all four.

## Topic 2: Reflectometry model and interfaces
**What the paper does.** refnx slab model, shared roughness, interface slabs with the magnetic layer's nSLD, nested sampling (§2.3, Tables S1, S2).
**What standard practice requires.** Test alternative parameterisations; keep roughness small against slab thickness; report posteriors (unverified judgement).
**Assessment.** Sound: simultaneous spin-up/down fit, priors tabulated, Bayesian intervals; a reconstruction from Table S2 reproduces the Fig. 2 Fe80 peak heights. Gap: no model comparison; roughness (≈5 Å) exceeds internal slabs (2.5–5.5 Å) for most samples; alumina nSLD at its bound; XRR not co-refined and its GenX fit not shown; asymmetric intervals.
**Claims affected.** B-02, B-03, C-04, C-05, C-07.
**What would close it.** Evidence comparison with free interface nSLD; XRR co-refinement; corner plots.

**Reviewer's forward calculation (how to repeat).** Stack from the top: air | alumina | outer slab (outer ML nSLD, mSLD×outer fraction) | top ML | internal slab | [AlZr | internal slab | ML | internal slab] × 9 | AlZr | SiO2 (20 Å, 3.6) | Si (2.07). Abelès recursion, Névot–Croce factor exp(−2 k_j k_j+1 σ²) with the fitted σ (0.5 Å at Si/SiO2), Gaussian Q smearing with FWHM 2.5% of Q, background 3e-6. Table S2 medians; no refit. The tenth AlZr layer is inferred from the substrate position in Fig. 2. Peak heights are maxima within ±0.006 Å⁻¹ of each Bragg position. Fe80 spin-down Q2: best fit 2.8e-4; fraction 1: 5.9e-5; fraction 0.68: 1.0e-4. Full-moment scan over interface nSLD 2–10e-6 Å⁻² and thickness 1–10 Å: the closest curves give Q2 = 1.3–1.9e-4.

## Topic 3: Polarised-neutron instrument treatment
**What the paper does.** Monochromatic PNR at Super-ADAM, fixed resolution, scale and background (§2.3, Table S1).
**What standard practice requires.** State polarisation efficiencies and whether data were corrected (unverified judgement).
**Assessment.** Gap: not stated. The absent spin-down Q1 next to a spin-up peak near 0.15 suggests leakage is small, so no verdict depends on it.
**Claims affected.** none.
**What would close it.** Report polariser/flipper efficiencies.

## Topic 4: Magnetic state
**What the paper does.** 500 mT in plane at room temperature (§2.3).
**What standard practice requires.** Magnetometry showing saturation (unverified judgement).
**Assessment.** Gap.
**Claims affected.** B-01, D-05, D-09.
**What would close it.** M(H) loops.

## Topic 5: Data availability
**What the paper does.** Zenodo DOI and ILL proposal (Data Availability).
**What standard practice requires.** A repository with data and code.
**Assessment.** Stated as expected; contents not checked (host unreachable).
**Claims affected.** E-03.
**What would close it.** Opening the record.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data in repository | not enough detail to tell | E-03 |
| P-2 | Analysis code | not enough detail to tell | E-03; Topic 2 |
| P-3 | Uncertainties and origin | departs | B-02, C-07 |
| P-4 | Uncertainty propagation | departs | D-02; Topic 1 |
| P-5 | Calibrations described | departs | B-01; Topics 1, 3 |
| P-6 | Null comparison | departs | C-09 |
| P-7 | Choices fixed in advance | not enough detail to tell | B-03 |
| P-8 | Alternatives tested | departs | C-04, D-05 |
| P-9 | Processing steps described | departs | A-03 |
| P-10 | Raw data available | not enough detail to tell | E-03 |
| P-11 | Robust to model choice | departs | B-03 |
| P-12 | Evidence in proportion | departs | C-07, D-08 |
| P-13 | Independent methods | departs | A-02, A-04 |
| P-14 | Conclusions match results | departs | D-04, D-08, E-01 |
| P-15 | Values beyond limits | complies | D-02 (no limit exceeded) |
| P-16 | Same samples and values | departs | D-04 |
| P-17 | Recomputable numbers | complies | C-01, C-03 |
| P-18 | Figures match text | departs | A-06, C-02 |
| P-19 | Separate data in panels | complies | Fig. 2, S4 show distinct data |
| P-20 | Sample numbers | complies | A-01 (one per composition) |
| P-21 | Effect sizes with intervals | departs | C-07 |
| P-22 | Exclusions disclosed | complies | D-04, D-05 (Fe70 marked) |
| P-23 | Scatter fits noise | complies | Fig. 2 counting scatter grows at low R |
| P-24 | Polarisation efficiency | departs | Topic 3 |
| P-25 | Non-uniqueness | departs | B-02, B-03, C-04 |
| P-26 | Roughness vs thickness | departs | C-05; Topic 2 |
| P-27 | Composition measured | departs | D-02 |
| P-28 | Amorphous shown | departs | A-02 |

## Effect on verdicts

No verdict changed.
