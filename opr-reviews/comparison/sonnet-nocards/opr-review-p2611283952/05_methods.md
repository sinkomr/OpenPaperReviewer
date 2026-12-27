# Phase 5: Methods deep-dive

## Topic 1: Resonant diffraction and critical scaling of the magnetic order parameter

**What the paper does.** Integrated intensities of (1 2 0) and (3 2 -4) from rocking scans, 100-243 K on about 17 and about 10 temperatures (Fig. 2a); a seven-parameter two-power-law fit (Eq. 3) over 100-250 K; exponents and transition temperatures in Table I; rocking widths and correlation lengths (Fig. 2b).

**What standard practice requires.** A critical exponent is extracted from a window of small reduced temperature, with the transition temperature either fixed from an independent measurement or its covariance with the exponent shown, and compared with the established value for the same material (here beta = 0.195(4) from the same material, [C-001]).

**Assessment.** Gap. The data cover reduced temperatures up to about 0.55; the fit has seven free parameters; the uncertainties (for example T3D = 225 +/- 0.03 K) are not credible for that fit; beta1 = 0.25 +/- 0.06 cannot discriminate neighbouring classes. The measurement itself (resonant magnetic Bragg intensity versus temperature with scans at 5 K or finer spacing, an absorption-edge scan in the SM) is sound practice; the raw rocking curves are provided in SM Fig. 4.

**Claims affected.** B-03, B-04, B-05, B-06, B-08, B-09, C-09.

**What would close it.** A fit restricted to t < 0.1, TN fixed or shown with covariance, a single-exponent comparison, a second crystal.

## Topic 2: Separation of two rocking components

**What the paper does.** The (1 2 0) rocking curve is described by two peaks 0.09 degrees apart (Fig. 1g, SM Fig. 4a); one narrow, temperature-independent in width (Pk1), the other broader and vanishing at 225 K (Pk2). They are assigned to quasi-2D and 3D correlations.

**What standard practice requires.** Distinguishing intrinsic critical components from crystal blocks needs spatially resolved scans, several crystals or a reference reflection.

**Assessment.** Gap. The authors state that a similar narrow component was attributed to extrinsic defects in [25]. The assignment of a universality class and later of dynamical channels depends on the separation, yet the alternative of two blocks is not tested.

**Claims affected.** B-02, B-04, B-08, D-03.

**What would close it.** Microbeam rocking scans over the sample surface and a second crystal.

## Topic 3: Powder diffraction, Rietveld refinement and the structural scaling

**What the paper does.** 75 keV powder data on ground crystals at 5 K steps from 15 to 375 K; Rietveld refinement; octahedral rotation, bond lengths, lattice parameters (Figs. 2c-d, 3). SM Table I gives refinement figures at five temperatures.

**What standard practice requires.** Refined oxygen positions from X-ray data next to Ir (Z = 77) are weakly determined; sub-0.01 A changes need stated uncertainties, physically sensible thermal parameters and an independent check, such as neutron data (P-27, P-28).

**Assessment.** Gap with a sound core. Lattice parameters (Fig. 2c-d) come with small error bars and agree with SM Table I; they are likely reliable. The oxygen-dependent quantities have GOF 61-66 and Rwp about 15 percent, O1 Uiso falls from 0.0101 to 0.0023 between 100 and 200 K, one Sr Uiso is negative, no uncertainties are given, and the absolute rotation (8-9 degrees) is about 25 percent below 11.8(1) degrees [C-005]. The powder was ground, which can add strain. The statement that a total-scattering measurement was made is not matched by an analysis of it.

**Claims affected.** A-01, C-01, C-02, C-03, C-06, C-07, C-08, C-09.

**What would close it.** Refinement uncertainties, constrained Uiso, a PDF analysis (the stated method) and neutron data on the same batch.

## Topic 4: Landau and strain analysis

**What the paper does.** A Landau free energy with lambda epsilon M^2 coupling (Eqs. 1-2, SM Sec. II). The rotation and the c-axis anomaly are fitted with (TN - T)^(2 beta).

**What standard practice requires.** A magnetoelastic relation epsilon proportional to M^2 is tested by plotting strain against M^2 measured on the same temperature grid, with the extrapolated baseline's uncertainty (P-32).

**Assessment.** Gap. The SM derives beta = 1/2 (mean field), but the exponents applied are 0.19-0.36; the fit form builds in the relation to be tested; Fig. 3c plots a quantity with the wrong units for the text (Delta(dc/dT) in A/K, values 0.9-1.3). The Landau derivation itself is standard and correctly carried out in the SM.

**Claims affected.** C-04, C-07, C-08, C-09.

**What would close it.** A direct strain-versus-intensity plot and a dimensionally consistent Fig. 3c.

## Topic 5: XPCS acquisition, normalization and contrast

**What the paper does.** 30 min at 1 Hz per temperature after 1 h equilibration, 50 micrometre beam, 75 micrometre pixels, 150 cm. Background from a high-pass-filtered time-average, ROIs from intensity percentiles, multi-tau g2.

**What standard practice requires.** Report contrast and compare it with the expected value; ensure the acquisition exceeds the slowest relaxation several times; measure a static reference under the same conditions; document temperature and beam stability.

**Assessment.** Gap. Speckle contrast is 0.2-1.2 percent (SM Fig. 9). For a 50 micrometre beam at 11.2 keV and 150 cm the speckle size is about 3 micrometres (lambda L / beam size = 1.1 x 10^-10 m x 1.5 m / 50 x 10^-6 m), far below the 75 micrometre pixel, so a low contrast is expected and is a poorly conditioned regime. Baselines g2(inf) up to 1.085 indicate intensity variance beyond the speckle. The slowest times (900-2900 s) are as long as or longer than the 1800 s acquisition. No static reference reflection, no temperature-stability record and no repeat measurement are given. The paper does disclose the g_inf = 1 convention and the reduced reliability above 200 K, and gives raw g2 curves in the SM; that candour is a strength.

**Claims affected.** A-03, A-04, D-01, D-02, D-03, D-04, D-07, D-08.

**What would close it.** Static-reference XPCS, temperature logs, free-baseline fits and repeat runs.

## Topic 6: ISF fitting and consistency of the analysis description

**What the paper does.** Double stretched exponential for (1 2 0) at 100 K; single for (3 2 -4); gamma, tau, amplitudes.

**What standard practice requires.** The same fit procedure described the same way in all places, with parameter covariances.

**Assessment.** Gap. The main text describes a double-stretched form with g_inf = 1; SM Fig. 11 shows a single stretched exponential with the ISF baseline fixed at 0 and a measured plateau; the contrast beta values in SM Fig. 9 (0.003-0.012) and SM Fig. 11 (0.98-0.99) refer to different normalizations; SM Fig. 9 carries a broken cross-reference.

**Claims affected.** A-03, D-04.

**What would close it.** A single stated procedure and a table of all fit parameters with uncertainties.

## Topic 7: Controls and alternative explanations

**What the paper does.** No control measurement is described for the dynamics. The authors acknowledge that the dual-channel assignment is "highly suggestive rather than definitive" and that low intensity reduces reliability above 200 K.

**What standard practice requires.** A comparison where the effect should be absent (a static structural reflection, off-resonance data, a temperature where nothing should move), an independent probe of the lattice, and a test of the alternatives for each interpretation (P-6, P-8).

**Assessment.** Gap. Instrumental drift, temperature instability, beam effects, crystal-block effects and a purely magnetic stress-release mechanism are not excluded by measurement. The structural interpretation of the dynamics has no lattice dynamics measurement behind it.

**Claims affected.** D-03, D-07, D-08, E-05, E-06, E-07.

**What would close it.** XPCS on a structural reflection under the same conditions and a static reference.

## Topic 8: Statistics, uncertainty and availability

**What the paper does.** One crystal and one powder batch; no replication; no data or code statement; uncertainties given for fitted exponents and for some table values but not for refined positions, bond lengths, xi or nu; fits with free transition temperatures.

**What standard practice requires.** Stated number of independent samples; availability of data; uncertainties propagated into derived quantities.

**Assessment.** Gap. No repeat on an independent crystal is described, no data availability statement is given, and several fit uncertainties are implausibly small. The supplementary file provides useful derivations, raw g2 curves, and refinement tables; that disclosure allowed several of the checks in this review.

**Claims affected.** B-03, B-04, B-09, C-02, C-08, D-01.

**What would close it.** Deposition of rocking scans, speckle series and refinement files, and measurements on a second crystal.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | no statement in the paper; Topic 8 |
| P-2 | Code or analysis detail | departs | A-03, A-02; Topics 5, 6 |
| P-3 | Uncertainty on each quantity | departs | B-03, B-09, C-02; Topic 8 |
| P-4 | Uncertainty propagated | departs | B-10, C-02, C-03 |
| P-5 | Calibration described | not enough detail to tell | L3 energy values differ (SM Figs. 2-3); temperature calibration absent; A-04; Topic 5 |
| P-6 | Control where effect absent | departs | D-01, D-07; Topic 7 |
| P-7 | Protection against expectation | not enough detail to tell | fit ranges and ROI choices not stated as pre-set; Topic 1 |
| P-8 | Alternatives tested by measurement | departs | B-08, D-03, D-08, E-05; Topic 7 |
| P-9 | Every processing step described | departs | A-02, A-03; SM Sec. I describes most steps |
| P-10 | Unprocessed data shown | complies in part | SM Figs. 4, 7-9 show raw rocking curves and g2 |
| P-11 | Robustness to processing | departs | A-03, D-02; no range or baseline tests |
| P-12 | Evidence matches tier-3 claims | departs | D-03, D-07, D-08, E-05, E-06 |
| P-13 | Independent lines of evidence | departs | C-07, C-09, D-08, E-06 |
| P-14 | Conclusions traceable | departs | Abstract and Conclusions: C-09, E-05, E-06 |
| P-15 | Values beyond limits | departs | rotation 8-9 degrees vs 11.8 degrees; C-02 |
| P-16 | Same quantity, same value | departs | B-07, C-03, D-04; TN and T3D values vary |
| P-17 | Numbers recomputable | complies in part | exponent comparisons recomputed in 07; Fig. 3c units mismatch (C-08) |
| P-18 | Figures show what text says | departs | C-08, B-02, C-03 |
| P-19 | Separate measurements, separate data | complies | panels examined; no duplicated data seen; Pk1/Pk2 distinct |
| P-20 | Independent samples stated | departs | one crystal and one powder, no replication; Topic 8 |
| P-21 | Effect sizes with uncertainty | complies in part | exponents with errors; but conclusions overstate (B-05) |
| P-22 | Analysis choices disclosed | departs | B-03, D-02, A-02 |
| P-23 | Scatter fits measurement | departs | Fig. 3b-c scatter vs claims; C-03, C-08 |
| P-24 | Compare with prior exponent in material | departs | Vale 0.195(4) not compared; B-04, C-06 |
| P-25 | Fit in critical region, stable | departs | B-03, B-06 |
| P-26 | Uncertainty discriminates classes | departs | B-04, B-05, C-09 |
| P-27 | Oxygen positions with uncertainties vs established | departs | C-02; Topic 3 |
| P-28 | Refinement quality | departs | GOF 61-66; Topic 3 |
| P-29 | Contrast, baseline, acquisition adequate | departs | A-03, A-04; Topic 5 |
| P-30 | Non-dynamical decay excluded | departs | D-01, D-04, D-08 |
| P-31 | Temperature dependence before calling critical | departs | D-03, D-07 |
| P-32 | epsilon vs M^2 tested directly | departs | C-07, C-08 |
| P-33 | Linear response yields claimed decay | departs | E-02, E-03 |

## Effect on verdicts

No verdict changed in this phase; the methods topics confirm the verdicts reached claim by claim.
