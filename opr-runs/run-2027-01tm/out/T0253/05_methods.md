# Phase 5: Methods deep-dive

## Topic 1: Growth series and substrate comparison

**What the paper does.** One PLD recipe on four differently prepared substrates at 10, 25, 50 pulses (1 pulse on two), Sec. 2.

**What standard practice requires.** To attribute an outcome to one substrate property, vary it while the others are held, and replicate.

**Assessment.** Sound: identical plume conditions and a pulse series on four substrates, with a full table of thickness, coverage and roughness (SI Table 2). Gap: substrate roughness, chemistry, symmetry and lattice mismatch change together; no replicates are reported; substrate surface temperature (pyrometer) may differ between materials and is not discussed.

**Claims affected.** B-10, C-07, F-02, F-03.

**What would close it.** Bare-substrate AFM and a roughness series on one material.

## Topic 2: AFM morphology and nucleation counting

**What the paper does.** 500 nm scans, level-threshold marking in Gwyddion, Eq. 2 normalisation (Secs. 2, 3.2).

**What standard practice requires.** Tip size considered for islands a few tip radii wide; counting below coalescence; comparison within a material class [C-003].

**Assessment.** Sound: the raw images are shown, and mica's terraces with quintuple-layer steps are clear. Gap: 2 nm tip radius against 5-10 nm islands, no threshold stated, no bare-substrate one-pulse reference, coverage 56 % on SrTiO3, benchmark from dichalcogenides, and a mica N30 that does not follow from Table 1.

**Claims affected.** C-01, C-02, C-04, C-05, C-06.

**What would close it.** Areal density by RBS or ICP; island statistics against coverage.

## Topic 3: XRD and XRR

**What the paper does.** Wide θ-2θ scans; XRR thickness by simplex fit (Figs. 2, SI 1).

**What standard practice requires.** Fit curves, parameters and uncertainties shown for reflectivity.

**Assessment.** Sound for 50-pulse orientation and for the thicker films' fringes. Gap: no fit curves; 1-3 nm mica thicknesses come from featureless curves; 10-pulse films show no film peaks, so phase purity is not shown for them.

**Claims affected.** A-08, B-02.

**What would close it.** Published fits with uncertainties, step-height AFM, grazing-incidence XRD.

## Topic 4: Raman as a composition probe

**What the paper does.** 532 nm spectra, mode positions and ratios (Fig. 1, SI Table 1).

**What standard practice requires.** A bare-substrate spectrum when the substrate scatters strongly, as SrTiO3 does [C-010]; composition measured directly.

**Assessment.** Sound for identifying the Bi2Te3 phase. Gap: no substrate reference, no composition, and mode positions in the text do not match the figure.

**Claims affected.** A-01, A-02, A-06, F-01.

**What would close it.** Substrate reference spectra and XPS, RBS or EDS.

## Topic 5: Hall and resistivity

**What the paper does.** Van der Pauw Hall at 10 µA with current reversal; Table 2.

**What standard practice requires.** Uncertainties including thickness and contact geometry; replicate films for ranking.

**Assessment.** Sound: Table 2 is self-consistent, mu = sigma/(n e) reproducing all four mobilities. Gap: no uncertainties, one film per substrate, porous films, and several numbers misquoted in the text.

**Claims affected.** D-06 to D-11.

**What would close it.** Replicates and error bars.

## Topic 6: HLN analysis

**What the paper does.** Converts ρ(B) to sheet conductance and fits α and lφ (Eqs. 3-6, Fig. 6).

**What standard practice requires.** Correct sign convention [C-004], stated fit window, fits plotted over the data, α checked against the window.

**Assessment.** Sound: smooth, dense MR data on two films over nine temperatures; lφ reproduces in an independent refit (within about 3 % mostly). Gap: Eq. 3 has the wrong sign, no window is given, no fit is plotted, and α from a ±1 T fit is -0.63 to -0.70 (mica) and -0.55 to -0.82 (SrTiO3), smaller in magnitude than Fig. 6b.

Refit details (mica, Fig. 6a vector paths; G = 4.73e-4 S; least squares over field range, α linear, lφ scanned):

| T (K) | paper α (read, ±0.02) | α, ±1 T | α, ±0.25 T | lφ, ±1 T (nm) |
|---|---|---|---|---|
| 5 | -0.89 | -0.67 | -0.77 | 88 |
| 10 | -0.96 | -0.63 | -0.80 | 67 |
| 20 | -1.04 | -0.67 | -0.97 | 47 |
| 30 | -1.08 | -0.70 | -1.13 | 37 |
| 50 | -1.05 | -0.64 | -0.40 | 30 |

The refit uses the 5 K resistivity at every temperature, because no other value is given.

**Claims affected.** E-03, E-04, E-05, E-06, E-07.

**What would close it.** State the window and zero-field sheet resistances; publish R(B) data.

## Topic 7: Data availability

**What the paper does.** States that all data are in the article and supplement.

**What standard practice requires.** Numerical data in a repository.

**Assessment.** Gap: only plots and summary tables are given; the referenced bare-substrate AFM is absent.

**Claims affected.** B-11.

**What would close it.** Deposit raw AFM, XRR, Raman and transport files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 7; B-11 |
| P-2 | Agreement across text, tables, figures | departs | A-02, C-11, D-06, D-07 |
| P-3 | Derived numbers from inputs | departs | C-04, D-08, E-08 |
| P-4 | Controls where effect absent | departs | A-06, B-10; Topic 1 |
| P-5 | Alternatives excluded | departs | A-06, B-10, D-03, E-07 |
| P-6 | Conclusions within results | departs | E-07, F-03 |
| P-7 | Processing and fit ranges | departs | Topics 3, 6 |
| P-8 | Number of samples | not enough detail to tell | B-09, D-09, D-11 |
| P-9 | Uncertainties | departs | D-02, Topic 5 |
| P-10 | Coalescence and benchmark class | departs | C-05, C-06 |
| P-11 | Tip convolution | departs | C-01, C-02 |
| P-12 | Bare-substrate Raman | departs | A-06; Topic 4 |
| P-13 | HLN form and window | departs | E-03, E-04; Topic 6 |
| P-14 | Carrier type and defect chemistry | departs | D-03 |

## Effect on verdicts

No verdict changed.
