# Phase 5: Methods deep-dive

## Topic 1: Sample growth, characterisation and identification

**What the paper does.** Te-flux growth, characterisation by single-crystal XRD and synchrotron XRD (Methods, p. 8); a crystal image (Fig. 1c,d), SHG (Fig. 2), indentation (Figs. 3–5) and a ρ(T) curve (Fig. 1b). The abstract and text speak of "a EuTe4 single crystal", "the crystal".

**What standard practice requires.** The sample behind each figure named, with its dimensions, and the characterisation relevant to the claims (structure of the domains, Eu stoichiometry, which matters for carrier density and resistivity; [38] reports a few percent Eu deficiency and 10¹⁸–10¹⁹ cm⁻³ changes in n for 0.1 % in stoichiometry [C-001]).

**Assessment.** Gap. The growth is well described. But no XRD or composition data of the crystals studied are shown, the number of crystals is not given, and the paper does not say whether Fig. 1b's sample is any of the indented crystals; the matrix of Fig. 5 differs from panel to panel, suggesting more than one crystal.

**Claims affected.** A-01, A-07, B-04, C-04.

**What would close it.** A table of crystals, with the figures each appears in, and their XRD/composition.

## Topic 2: Optical domain imaging (polarised light and birefringence mapping)

**What the paper does.** Polarised microscopy (EVIDENT) and a 2D birefringence system (PA-micro) in reflection; φ is the "optical principal axis" orientation, shown in false colour (Figs. 1d, 4, 5). Fig. 1d (domains, φ differing by ≈ 80–90°) and Fig. 4c (line cuts) are quantitative.

**What standard practice requires.** The wavelength, objective NA and resolution; how φ is computed; the colour scale convention; and for quantities read from line cuts, the resolution relative to the feature width (P-8, P-26; no external benchmark: unverified judgement).

**Assessment.** Gap with a sound core. The domain map of Fig. 1d is clear and the angle differences read as stated. But the instrument's wavelength, NA, resolution and processing are not given, so the 0.4–0.5 µm feature of Fig. 4c cannot be placed relative to the resolution (my estimate of the Rayleigh limit 0.37–0.67 µm for λ = 0.55 µm, NA 0.9–0.5). The colour scale in Figs. 1, 4 and 5 wraps at 0°/180° with different orientation conventions in different figures (0° down in Fig. 4a, right in Fig. 5), which the captions state; the matrix colour changes between Fig. 5 panels.

**Claims affected.** A-03, B-06, B-07.

**What would close it.** Instrument wavelength, NA and a measured line-spread function, and a map of φ with uncertainty.

## Topic 3: SHG polarimetry

**What the paper does.** 800 nm, < 55 fs, 10 kHz, ≈ 20° incidence, CCD detection (Methods), cited to [49]. Fig. 2b (map) and Fig. 2c (polar plots for two boxes).

**What standard practice requires.** Tensor-consistent analysis of polarisation dependence, uncertainties, discussion of the sign of P (not given by intensity) and of surface vs bulk and non-polar contributions [C-010, C-011; not opened] (P-21, P-22).

**Assessment.** Gap. The measurement shows orthogonal axes in two regions and that is what the paper needs for A-07, but there are no fits, no error bars, and the arrows drawn on Fig. 2b carry a sense that SHG intensity cannot supply; the pulse energy, spot size and analysis geometry are not stated. The SHG evidence after indentation is entirely in the supplement.

**Claims affected.** A-06, A-07, B-08.

**What would close it.** Fitted polarisation scans with uncertainties in several domain interiors, an independent a/b assignment, and the post-indentation SHG map with its resolution.

## Topic 4: Indentation protocol and controls

**What the paper does.** Manual indentation or scanning with a needle of ≈ 1 µm apex radius, crystal on glass with CYTOP, or Cu plate or Kapton (SI), inclination 10–50°, thermal history 403 K and 81 K (SI), SEM check (SI). No force, displacement, speed or tip-condition data in the main text. The tip radius was chosen as the one that "was most suitable for inducing wedge-shaped birefringence contrast" (B-09).

**What standard practice requires.** Load/displacement recorded for each indentation (the practice of instrumented indentation [C-013; not opened]), tip shape verified after use, contact stress estimated, controls in which the effect is absent: a non-polar or non-CDW sample, an unloaded needle or a needle touching the surface without penetration, a CDW-free temperature (P-6, P-23, P-27).

**Assessment.** Gap. The substrate and thermal-history variations are useful tests of what the effect does not depend on (supplement, not available), and the paper says plainly that the experiments are manual. But there is no control that could show the effect absent, and the main-text figures show fragmented contact regions at every site. My Hertz estimate (B-07; E* assumed 10–100 GPa) puts the peak contact pressure at 0.6–2.7 GPa for a load of 10 µN, which is the regime where the paper itself says damage occurs (p. 6).

**Claims affected.** B-04, B-07, C-01–C-07, E-01.

**What would close it.** Force-calibrated indentation at several loads and radii, with a damage threshold, and the same procedure on a crystal without a CDW.

## Topic 5: Replication, statistics and example selection

**What the paper does.** One count (29 wedges, SI). Examples in Figs. 3–5 are single fields of view; no error bars; no statement of how the examples were chosen.

**What standard practice requires.** The number of independent crystals and indentation sites and the fraction showing the effect; how the shown examples were chosen (P-18, P-19).

**Assessment.** Gap. The qualitative claims (a feature appears) need little statistics; the claims about direction, inclination, scanning and erasing (C-04, B-04) do.

**Claims affected.** B-04, C-04.

**What would close it.** Counts and histograms by condition, with the number of crystals.

## Topic 6: First-principles calculation

**What the paper does.** VASP, PBE, PAW, 500 eV, k-meshes, Eu f in the core, enthalpy under a/b stress (Methods; Table 1).

**What standard practice requires.** Convergence tests, a stated accuracy for meV energy differences, both domain variants and barriers computed under the relevant strain (P-25; [C-014] on DFT reproducibility, not opened).

**Assessment.** Sound for what it computes (CDW versus non-CDW stability, a clean, reproducible-in-principle protocol; internal numbers agree with the text) and a gap for what the argument needs (variants, barrier, the strain amplitude of the experiment). The paper states that the calculation does not give the switching barrier (p. 5).

**Claims affected.** D-01, D-02, D-03.

**What would close it.** Variant-resolved energies and barrier under the indentation strain tensor; ΔH(σ) over 0–5 GPa.

## Topic 7: Consistency across sections and techniques

**What the paper does.** Resistivity "on the order of 10 mΩcm" (abstract, p. 2) against Fig. 1b; cell conventions (CDW cell "tripled along the b axis" p. 2, "pseudo-tetragonal" p. 3, "3a < b" p. 5); optical φ change ≈ 60° (Fig. 4c) against domain boundaries of ≈ 80–90° (Fig. 1d).

**Assessment.** Gap. (a) ρ(300 K) read from Fig. 1b is 5–20 times the quoted value, and the cited source also gives a larger minimum (A-01). (b) The cell convention (CDW cell tripled along b, "3a < b", sub-cell "pseudo-tetragonal") is used without stating that the sub-cell is meant and without values; the values in [38] (b/3 only 1.7 % above a) make the statement correct (A-09, Supported after Phase 7). (c) The φ change in the wedge is not the 90° of a domain boundary; as B-06 explains, the resolution can account for that, so this is a point to explain, not a contradiction. The stated overlap of sample identity between figures is not given (Topic 1).

**Claims affected.** A-01, B-07.

**What would close it.** One table of crystals and values, and one cell convention.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "all the data … are available within the paper and Supplementary Information … Source data are provided with this paper" (p. 8). No repository or code.

**What standard practice requires.** A repository or archive identifier for data behind the main results, and a description sufficient for repeating the analysis (P-1, P-2, the core card C-AVAILABILITY; its benchmarks were not opened).

**Assessment.** Gap. Ten of the paper's twelve supplementary figures (S3–S12 and Note 4) carry evidence for claims in this review, and none could be read here (the publisher's supplementary host was blocked). This limits this review: nine claims received Cannot Evaluate because of it.

**Claims affected.** B-02, B-05, B-08, B-09, C-01, C-02, C-03, C-06, D-03.

**What would close it.** Supplying the supplementary file.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available with identifier | departs | Topic 8 |
| P-2 | Analysis repeatable | departs | Topics 2, 3, 6 |
| P-3 | Uncertainty on each quantity | departs | A-06, B-06; Topics 2, 3 |
| P-4 | Uncertainty carried through | departs | D-03; Topic 6 |
| P-5 | Calibration described | departs | Topics 2, 3, 4 |
| P-6 | Control in which effect is absent | departs | B-04, C-03, C-07; Topic 4 |
| P-7 | Alternatives excluded by measurement | departs | B-07, C-02, A-04; Topic 4 |
| P-8 | Processing steps described | departs | Topic 2 |
| P-9 | Robustness to processing choices | not enough detail to tell | B-06; Topic 2 |
| P-10 | Evidence strength for tier-3 claim | departs | E-01 |
| P-11 | Independent lines of evidence | not enough detail to tell | B-04, B-08 (SHG after indentation is in the supplement) |
| P-12 | Conclusions matched to results | departs | E-01, B-04 |
| P-13 | Values beyond established limits | complies | no value beyond a limit; resistivity mismatch under P-14 |
| P-14 | Same values and samples throughout | departs | A-01; Topics 1, 7 |
| P-15 | Numbers recomputable | departs | D-01 (complies), D-03 (not shown); Topic 6 |
| P-16 | Figures show what text says | departs | B-06, A-06; Topic 2 (labels, colour conventions) |
| P-17 | Separate measurements, separate data | complies | B-03, C-01 (no repeated panel found; Fig. 3d and 4a are the same field by different methods) |
| P-18 | Number of independent samples | departs | B-04, C-04; Topic 5 |
| P-19 | Analysis choices disclosed | departs | B-09, C-04; Topic 5 |
| P-20 | Scatter fits the measurement | not enough detail to tell | A-06, C-04 (no error bars) |
| P-21 | SHG: full polarisation analysis, sign of P | departs | A-06; Topic 3 |
| P-22 | SHG: sources and resolution | not enough detail to tell | B-08 (supplement) |
| P-23 | Indentation: load, geometry, tip, stress | departs | B-04, B-07; Topic 4 |
| P-24 | Strain gradient quantified or modelled | departs | C-05, D-04 |
| P-25 | DFT: both variants, convergence, accuracy | departs | D-02; Topic 6 |
| P-26 | Birefringence resolution stated | departs | B-06; Topic 2 |
| P-27 | Damage vs domain change by independent probe | not enough detail to tell | C-01, C-02 (SEM in the supplement), B-07 |

## Effect on verdicts

No verdict changed.
