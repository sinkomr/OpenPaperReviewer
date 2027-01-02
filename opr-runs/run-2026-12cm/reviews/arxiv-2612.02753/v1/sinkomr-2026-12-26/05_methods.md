# Phase 5: methods deep-dive

## Topic 1: BCDI strain maps as measurements
**What the paper does.** Reconstructs with PyNX (best 50 of 300, partial coherence, refraction correction) and plots ε111 at amplitudes of ±1.5e-4 to ±2.5e-4 (Figs. 5a, 7a, 8a, 10a,b).
**What standard practice requires.** Resolution, isosurface value and an estimate of strain artefacts; surface-voxel strain is the most affected [C-001].
**Assessment.** Gap. The reconstruction recipe is stated, which is sound. No resolution, isosurface or strain uncertainty is given here; the earlier study of the same particles quotes 10.5 nm resolution for NP300 [C-002]. Carnis et al. find that gaps, dynamic range and isosurface choice can produce surface-strain errors comparable to or above 1e-4 in their test case [C-001]; how large they are for these data is not known. Reproducibility of the low facets across gas cycles in [C-002] argues that the main patterns are not noise (not re-checked here).
**Claims affected.** C-01, C-05, E-10.
**What would close it.** Scatter between independent reconstructions or repeated scans, mapped on the surface; isosurface sensitivity.

## Topic 2: Molecular statics model
**What the paper does.** EAM potentials, 0 K conjugate-gradient relaxation of Wulff/Winterbottom shapes, an imposed in-plane strain at the base.
**What standard practice requires.** Potential checked for the properties that set the answer (elastic constants, surface stress) (checklist P-10); convergence criterion stated.
**Assessment.** Gap. Generating the geometry and computing the diffraction pattern from atoms, then passing it through the same inversion (Fig. 3), is sound. No force tolerance, surface-stress or elastic values, or interface-condition details (which layers are constrained, how) are given.
**Claims affected.** C-09 to C-13, C-17.
**What would close it.** Input files; a table of potential properties.

## Topic 3: Comparison of experiment with simulation
**What the paper does.** Side-by-side renderings on different colour ranges; the imposed strain is chosen per size.
**What standard practice requires.** A stated scaling, a difference metric and uncertainties (checklist P-5).
**Assessment.** Gap. Sound element: voxel/size ratios are kept of the same order as experiment, and amplitudes agree to within about 1.6 (Fig. 5) and 1.1 (Fig. 8) after the 1/size rescaling. Missing: metric and per-facet table. Sampled from Fig. 5 (patches shown in figures/fig5_facets.png; value = hue-matched position on the panel's own colour bar, -1 to +1, rendering shade and patch choice give about ±0.2):

| Facet | Experiment (5a) | 32 nm model (5b) | 160 nm model (5d) |
|---|---|---|---|
| (001) | +0.42 | -0.24 | -0.24 |
| (1̄13) | +0.48 | -0.26 | -0.21 |
| (11̄3) | +0.65 | -0.18 | -0.12 |
| (1̄1̄3) | +0.87 | +0.81 | +0.73 |
| (1̄1̄1) | -0.65 | +0.18 | +0.04 |
| (1̄01) | +0.05 | +0.13 | -0.04 |
| (01̄1) | -0.01 | +0.02 | -0.15 |

These are centre patches, not facet means. By facet area, (001) and (11̄3) are about 80 % red in the data and mostly blue in the models; (1̄13) is mixed in the data.
**Claims affected.** C-01 to C-07, C-10.
**What would close it.** Per-facet means ± standard error from data and each model, and ε_exp − (L_sim/L_exp) ε_sim maps.

## Topic 4: Size and voxel scaling
**What the paper does.** Varies size and voxel; extrapolates an imposed strain to real size.
**What standard practice requires.** The elasticity scaling stated: surface-stress strain ~ 4σ/(dE) [C-002], so a fixed-pattern match needs ε_int ∝ 1/L.
**Assessment.** Sound in substance: the listed imposed strains follow 1/L to about ±15 %. Gap in wording ("scales with") and in that size, voxel and imposed strain change together in Fig. 5. Linearity over 0.1-0.5 % strain is assumed, not shown.
**Claims affected.** B-03, B-04, B-09, C-07, C-08.
**What would close it.** One-factor-at-a-time runs.

## Topic 5: Controls on potential, boundary condition and shape
**What the paper does.** Figs. 7, 8, 10.
**What standard practice requires.** Vary one factor with the others fixed.
**Assessment.** Gap. Fig. 7b,c is a clean potential test and Fig. 8c-f a clean strain series. The boundary-condition conclusions otherwise use the rejected potential (Fig. 7d,e), or mix potentials (Fig. 8b against c-f); Fig. 10c,d give two shapes at equal size, but no parameters are stated and no cross-comparison is made.
**Claims affected.** C-06, C-13, C-15, C-16.
**What would close it.** A Foiles strain series including zero, tensile and free; a cross-comparison of both measured maps with both models under stated conditions.

## Topic 6: Samples and reporting consistency
**What the paper does.** Names THH, Au twinned, NC300, NC650; SI also mentions Ni.
**Assessment.** Gap. No experimental THH data are shown although THH acquisition is described; Au film is written "Pt film"; the scan settings quoted do not fit NC650 [C-002]; Fig. 5 caption labels panel d as "c"; the THH is "24 facets" on p.2 and "18 {2 1 0} facets" plus an interface on p.8 (consistent for a truncated particle, not explained); Methods omit temperature and gas cell; the Fig. 9f strain disagrees with p.12; "dataset" text on p.4 (2,000-15,000 patterns) is used by no result. NC650/NC300 data and comparison appeared in [C-002].
**Claims affected.** A-06, A-07, C-08, E-01, E-11.
**What would close it.** A sample table with data source, scan and conditions.

## Topic 7: Availability
**What the paper does.** Data on reasonable request; no code or input files; supplement exists at the publisher but was not accessible to this review.
**Assessment.** Gap for reproducibility (checklist P-1).
**Claims affected.** none directly.
**What would close it.** Deposit reconstructions, atomistic inputs and plotting scripts.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainty and resolution | departs | Topic 1 |
| P-3 | One-factor controls | departs | Topic 5; C-06, C-13 |
| P-4 | Processing steps stated | not enough detail to tell | Topics 1, 2; A-03 |
| P-5 | Metric for agreement | departs | Topic 3; C-01 |
| P-6 | Internal consistency | departs | Topic 6 |
| P-7 | Number of particles | complies (stated by name); generalisation from two Pt particles and one Au | E-03, C-15 |
| P-8 | Sign convention | departs | A-01 |
| P-9 | Signal against artefacts | not enough detail to tell | Topic 1 |
| P-10 | Potential validation | departs | Topic 2; C-11 |
| P-11 | Size scaling justified | complies in substance | Topic 4 |

## Effect on verdicts

No verdict changed.
