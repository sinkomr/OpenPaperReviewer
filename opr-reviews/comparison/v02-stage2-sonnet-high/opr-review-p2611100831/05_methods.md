# Phase 5: Methods deep-dive

## Topic 1: Design, replication and run grouping

**What the paper does.** One batch (about 12 g) is split into about 1.5 g portions, each pressed to one of seven pressures (174-1131 MPa), annealed twice with the same schedule, and measured (pp. 5-6). The second step re-presses the reground powder at the same pressure (p. 6). One specimen per pressure. A reproducibility figure for S5 and S7 is in the Supplement (p. 18).

**What standard practice requires.** To attribute differences to a processing variable, replicate specimens per level or an estimate of specimen-to-specimen scatter, and a statement of how runs were grouped (P-6, P-19). For the pressure effect to be isolated, other differences (furnace run, ampoule, position) have to be randomized or held fixed.

**Assessment.** Gap. The common batch and common schedule are sound design choices that remove composition and heat-treatment differences. But no replicate is shown, run grouping is not stated, and the paper's own earlier sample of the same nominal composition and schedule (pellet pressure about 0.02 GPa, 10-15 min mixing) has Tc onset 48.3 K (C-001), above every sample here (best 44.0 K). Neighbouring pressures differ by 1.3 K in Tc in a non-monotonic way (S3, S4). Green density is not given, so it is not known whether the density non-monotonicity arises on pressing or heating.

**Claims affected.** A-02, D-02, F-01, F-02, F-03, F-04.

**What would close it.** Replicate syntheses at several pressures including a lower-pressure baseline, a statement of furnace runs, and green densities.

## Topic 2: XRD and Rietveld lattice parameters

**What the paper does.** Cu Ka scans over 10-90 deg with 0.013 deg steps, about 63 min each; GSAS Rietveld refinement for a, c, V and phase fractions; error bars in Fig. 2c-e; details in Supp. B and Table ZT2 (pp. 7, 9-10).

**What standard practice requires.** Refinement guidelines (C-013, metadata only: unverified judgement) call for reporting the refined parameters, the profile and background models and residuals, and for treating changes comparable to the systematic error (sample displacement, zero) with caution. A trend of 0.002 A in a needs a common internal standard or demonstrated reproducibility.

**Assessment.** Gap in what can be seen. Statistical error bars of about 0.0003 A are shown; the changes in a from S1 to S5 and S6 are about 6 to 7 times these, but V and c are non-monotonic, and the paper says the changes "may be comparable to the uncertainties". The same group's [6] (C-001) shows about 0.002 A scatter in a between neighbouring nominal compositions. Fig. 2b's fit for S5 is good, but the other fits and Table ZT2 are not supplied.

**Claims affected.** B-01, B-02, B-03, B-04, C-02.

**What would close it.** Refinements with a common standard and the repeated-pattern scatter.

## Topic 3: EDX fluorine quantification

**What the paper does.** Zeiss Ultra Plus with Bruker Quantax EDX at 15 kV (also tried at 20 and 25 kV), polished pellets; x_act in Fig. 2f with error bars; used "primarily to compare compositional trends" (pp. 7, 10). Limitations (low-energy F K line, overlap, porosity, surface) are listed in the Discussion (p. 26).

**What standard practice requires.** F is a light element whose K line near 0.68 keV lies close to the Fe L lines near 0.70 keV in iron arsenides; a trend of 0.1 in x needs standards and an independent method such as WDS, which [7] used for every sample (C-002, full text), or comparison with a nominal-to-actual calibration (P-25, P-26). Whether the line overlap is a limiting factor here is from my own knowledge and is unverified.

**Assessment.** Gap. The numbers used are labelled "actual fluorine content" in the Abstract and in Fig. 2f, though they are limited to an indicator, as the text says. The EDX range (0.11-0.20) is about four times the F change that the lattice change implies (C-02). Area count, standards and error-bar origin are not stated.

**Claims affected.** C-01, C-02, D-04, F-06.

**What would close it.** WDS or XPS on the same polished sections, and spectra with the fit of F K against Fe L.

## Topic 4: Density and microstructure

**What the paper does.** Bulk density from mass and geometric volume after heat treatment; relative density against the main-phase theoretical density from Rietveld (p. 7); BSE-SEM of S1, S5, S7 in the main text and the rest in the Supplement (p. 12).

**What standard practice requires.** Density uncertainty from the dimension errors; theoretical density that accounts for secondary phases; green density; image-based porosity if images are used for ranking.

**Assessment.** Sound in design for the comparison within the series (the same method on all seven); gap in uncertainty. Values of 38-54% are low for sintered Pr1111, so differences of 3-5 points matter but cannot be judged without error estimates. Density does not follow absolute resistivity (D-08).

**Claims affected.** B-05, B-06, B-07, D-08, F-08.

**What would close it.** Dimension uncertainties, green density and mass loss, and an image-based porosity measure.

## Topic 5: Resistive transitions, Hc2/Hirr and TAFF

**What the paper does.** Four-probe rho(T) to 280-290 K, Tc onset/offset, RRR as rho(280 K)/rho(50 K); magnetotransport to 9 T for S5 and S6 only; Hc2 and Hirr at 90% and 10% of rho55K; Arrhenius fits for U0, with power laws in field (pp. 8-9, 14-20).

**What standard practice requires.** Stated onset and offset criteria; Hc2 and Hirr criteria applied as stated and compared with other work only under the same criteria; TAFF U0 from the low-dissipation part of ln rho against 1/T with the fit window and its error given (P-9, P-11, P-28, P-29). The Arrhenius source [28] (C-007) is listed under a title that belongs to a different paper.

**Assessment.** Mixed. The same measurement and analysis are used for S5 and S6, and the paper states that U0 is not an intrinsic pinning measure. Gaps: the onset definition is in a missing supplement; the plotted Hc2 points do not sit at the stated 90% level (D-10); the fit window (rho/rho55K about 0.2-0.6) is the upper transition (D-12); the high-field exponent rests on three points (D-13); only two samples; no uncertainties.

**Claims affected.** D-01, D-05, D-06, D-10, D-11, D-12, D-13.

**What would close it.** The criteria and fit windows stated with uncertainties, and the same analysis on more samples.

## Topic 6: Magnetization and Bean Jc

**What the paper does.** VSM ZFC and FC at 20 Oe; M-H loops at 5 K to 9 T (Fig. 8b stops at 8 T), 50 Oe/s; the 60 K loop subtracted; Jc = 20 DeltaM/[V a(1 - a/3b)] (Bean, C-011) from the loop width; treated as "effective" values because of porosity; no volume fraction determined (pp. 8, 23).

**What standard practice requires.** Bean's formula holds for a fully penetrated critical state in the stated geometry; for a granular sample the loop width mixes intragranular and intergranular parts (standard reasoning; unverified judgement, no source opened for it); the field sweep, sample volume, and the raw loops should be shown (P-27, P-10). ZFC/FC curves normalized to the 5 K value hide the shielding magnitude.

**Assessment.** Mixed. The paper is explicit about what the values are. Gaps: raw loops for S5 and S6 only (Supp. Z12); no uncertainty or replicate; Jc at 6-8 T is about 50-100 A/cm^2 and nearly field-independent, where a residual hysteresis not due to the superconductor would matter; ZFC/FC are normalized, and S7 carries a positive moment of +0.18 above Tc and a large FC fraction (0.57) while S3-S6 show about none (Q-19).

**Claims affected.** E-01, E-02, E-03, E-04, E-05, E-07, E-08.

**What would close it.** Raw loops for all samples, an uncertainty on volume and Jc, and the ZFC magnitude in emu per cm^3.

## Topic 7: Raman

**What the paper does.** 632.8 nm, about 140 uW, 300 s, at least five locations per sample, Lorentzian fits; positions in Fig. 4b with error bars (pp. 7-8, 13-14).

**What standard practice requires.** A shift of 1 cm^-1 has to be shown to exceed the spectrometer calibration and the point-to-point scatter.

**Assessment.** Sound in acquisition (multiple locations, low power), and the paper's own conclusion ("only modest variations") fits the data; the further reading as evidence of chemical change is not supported (C-05).

**Claims affected.** C-03, C-04, C-05, C-06.

**What would close it.** The point-to-point scatter per sample and the calibration.

## Topic 8: Consistency across techniques and with the group's earlier paper

**What the paper does.** Compares its x_act, a and Tc with [6] and [7] in the Supplement (Z3, Z4, Z10, Z13, Z14) and states that trends are "broadly consistent" (p. 27).

**What standard practice requires.** A direct comparison of the same quantities. From the full text of [6] (C-001): for nominal x = 0.3, a is about 3.9705 A and c about 8.592 A, Tc onset 48.3 K, Hc2 slope -6.3 T/K, Hirr slope -1.3 T/K, Jc about 10^3 A/cm^2 at low field. Here: a 3.9742-3.9770 A, c 8.590-8.603 A, Tc onset 37.7-44.0 K, Hc2 slopes -14 to -15 T/K, Jc peak 220-1600 A/cm^2. All seven present samples have a larger a and a lower Tc than the earlier sample, and the Hc2 slope differs by a factor of 2.3.

**Assessment.** Gap. The paper compares with [6] only where the comparison supports the trend. [7] (C-002) has no a(x) data, so the lattice comparison rests on [6] alone.

**Claims affected.** A-06, C-02, D-10, D-11, E-06, F-04, F-06.

**What would close it.** A table comparing the present series with the earlier sample.

## Topic 9: Statistics and uncertainty

**What the paper does.** Error bars on a, c, V, x_act and Raman positions; none on Tc, Delta T, RRR, density, Jc, U0, slopes or exponents; no replicate; correlations described in words.

**What standard practice requires.** Uncertainties on the headline quantities (P-3, P-4), effect sizes against scatter (P-20), disclosure of how samples were selected for each measurement (P-21).

**Assessment.** Gap. With one specimen per pressure the unit of replication is unclear. Rank correlations computed here from the plotted values (Tc with a 0.96, density 0.71, x_act 0.04 over seven samples) show how much the claims depend on which quantity is chosen; the paper does not compute any.

**Claims affected.** B-03, D-02, D-04, F-01 to F-06.

**What would close it.** Replicates and a table of values with uncertainties (Tables ZT1-ZT3 may give some).

## Topic 10: Availability of data and supplementary material

**What the paper does.** "Data are available upon request"; the analysis is described in the text and in a supplement not supplied here (p. 30).

**Assessment.** Gap. No repository; the Supplement holds the refinement tables, phase fractions, SEM images for four samples, the Tc definitions, the reproducibility figure, the M-H loops and the comparisons with [6] and [7], so several claims could not be fully checked (B-02, D-14, and parts of B-03, D-01, D-05, E-07). The arXiv page lists no ancillary files; the published version could not be opened.

**Claims affected.** B-02, D-14, E-07, B-03, D-01, D-05.

**What would close it.** The Supplement and a repository with the raw patterns, loops and spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 10 |
| P-2 | Analysis described well enough | not enough detail to tell | Topics 2, 3, 5, 6 |
| P-3 | Uncertainty on headline quantities | departs | Topic 9; B-03, D-01, E-07 |
| P-4 | Uncertainty carried through | departs | Topics 4, 6, 9; E-04 |
| P-5 | Calibration | not enough detail to tell | Topic 3; C-01 |
| P-6 | Control or replicate | departs | Topic 1; F-02, F-04 |
| P-7 | Randomization or blinding | not enough detail to tell | Topic 1 |
| P-8 | Alternatives tested | departs | Topics 1, 3; F-02, F-06, F-08 |
| P-9 | Processing steps described | departs | Topics 5, 6; D-01, E-01 |
| P-10 | Unprocessed data available | departs | Topic 6; E-07 |
| P-11 | Robustness to criteria and windows | departs | Topic 5; D-10, D-12 |
| P-12 | Independent lines of evidence | departs | C-02, F-06 |
| P-13 | Conclusions matched to results | departs | F-04, F-05, C-05 |
| P-14 | Values against limits and earlier values | departs | Topic 8; D-10, E-06 |
| P-15 | Same quantity, same value | departs | D-01, E-02, E-05, B-03 |
| P-16 | Recomputable numbers | departs | D-06, E-04 |
| P-17 | Figures show what the text says | departs | B-04, E-03, F-03 |
| P-18 | Separate panels, separate data | complies | Fig. 2c-e against 9a; 5c-e against 9b are replots of the same data and are said to be |
| P-19 | Samples per condition | departs | Topic 1; F-01, F-02 |
| P-20 | Effect sizes against uncertainty | departs | Topic 9; D-04, F-02 |
| P-21 | Analysis choices disclosed | departs | D-09; B-06 |
| P-22 | Scatter fits the measurement | departs | D-02, C-04 |
| P-23 | Rietveld uncertainty and resolvability | departs | Topic 2; B-03 |
| P-24 | Lattice change matches the F change | departs | C-02 |
| P-25 | Second method for F | departs | Topic 3; C-01 |
| P-26 | F trend independent of porosity | not enough detail to tell | Topic 3; C-01 |
| P-27 | Jc basis and background | departs | Topic 6; E-07 |
| P-28 | TAFF window and error | departs | Topic 5; D-12 |
| P-29 | Hc2 criterion applied as stated | departs | Topic 5; D-10 |
| P-30 | Relative density definition and uncertainty | departs | Topic 4; B-05 |

## Effect on verdicts

No verdict changed.
