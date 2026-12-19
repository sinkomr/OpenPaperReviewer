# Phase 5: Methods deep-dive

The paper has no Methods section and no supplementary material in the file (00_extraction.md, sections 4-5). The assessment is of what is stated in the text and captions.

## Topic 1: STM/STS measurement and energy resolution

**What the paper does.** Low-temperature STM/STS; lock-in modulation 0.1 mV; set points of 200 pA to 1 nA at 10 mV; T = 1.6 K for topography (Fig. 1D) and 0.4 K for the 1.0 T vortex (p. 4); resolution "~0.37 meV at 0.4 K" (p. 5). Temperature for Figs. 1H-I, 3 and 4 is not stated.

**What standard practice requires.** Calibration of the resolution and effective electron temperature on a reference superconductor, as in Zhu et al. (effective temperature 377 mK calibrated on aluminium) [C-006], and a stated tip preparation.

**Assessment.** Gap. A thermal width of 3.5 k_B T at 0.4 K is 0.12 meV; adding 0.1 mV modulation gives about 0.2 meV, so 0.37 meV is a plausible conservative figure, but no calibration is shown. The comparison of a 0.8-1.0 meV level spacing against it is therefore meaningful but untested.

**Claims affected.** C-01, C-03, C-04, B-04.

**What would close it.** A calibration spectrum on a known gap and a statement of the tip and temperature for each figure.

## Topic 2: Sample preparation and characterisation

**What the paper does.** MBE growth of a 20 UC FeTe layer and a 1QL Bi2Te3 layer (p. 3); topography with a moiré (Fig. 1D-E); step-flow islands (Fig. S3A, unseen); HR-STEM is thanked in the acknowledgements and not shown.

**What standard practice requires.** Composition and thickness verified, the interstitial-Fe content of FeTe known, because it controls the magnetism and superconductivity of FeTe [C-003].

**Assessment.** Gap. "Stoichiometric" and "1QL" are stated and not shown. The paper's own FeTe is "as-grown Fe1+yTe" in the topology section.

**Claims affected.** A-01, A-07, E-03, E-05, F-01, D-03.

**What would close it.** Cross-sectional STEM, an interstitial-Fe count by STM, and the growth recipe.

## Topic 3: Fitting and data processing

**What the paper does.** Multigap Dynes fit (Fig. S3B, unseen); sine fit of gap size (Fig. 1I); multi-peak (and multi-Lorentzian) fits of vortex spectra (Fig. 3F-I); a BdG fit near the vortex edge (Fig. S8A/S10, unseen); model curves for the ZBCP profile (Fig. 3H-I) with xi_1 fitted and Delta, E_F "given by experimental results".

**What standard practice requires.** Fit function, windows, starting values, the way the error bars on the levels are obtained, and the dependence on these choices. (Checklist items P-3, P-9, P-11.)

**Assessment.** Gap. None of these are stated. Reading Fig. 3G against the text shows a 0.25-0.3 meV discrepancy for L-2 (C-03), which a described procedure would help explain. The paper's use of Delta = 4.4 meV (the dip energy) in the profile model is unexplained.

**Claims affected.** C-03, C-04, B-05, A-04.

**What would close it.** The fitting code or a description, fits overlaid on raw spectra for all levels, and a sensitivity check on the fit window.

## Topic 4: Replication, vortex selection and statistics

**What the paper does.** Spectra of the zero mode are shown for one vortex (Fig. 2I, Fig. 3; whether they are one vortex is not said); the vortex was measured "in a defect-free region" (p. 4); Fig. 4B-D show maps with no spectra. The number of vortices, islands and tips is not stated.

**What standard practice requires.** The number of vortices examined and the fraction with a zero mode; Kong et al. [C-001] count seven vortices, and Machida et al. [C-002] report the fraction against field.

**Assessment.** Gap, and the most consequential one for the headline "all measured vortices" and for the number-control claim.

**Claims affected.** C-08, D-01, D-02, D-03, C-05.

**What would close it.** A table of every vortex measured with its field, island, tip condition and core spectrum.

## Topic 5: Controls and alternatives for the Majorana assignment

**What the paper does.** A bare-FeTe spectrum (Fig. S3D, unseen); the zero-field spectrum (Fig. 2I, red); two line cuts through one vortex; a level sequence against integer quantisation. No barrier, temperature or field series; no comparison with a trivial reference.

**What standard practice requires.** For the zero mode: dependence on tunnel coupling (a plateau near 2e^2/h) [C-006], and field and temperature dependence and the half-odd contrast [C-001].

**Assessment.** Gap. The alternatives of Group C (C-05) are argued, not tested.

**Claims affected.** C-05, C-02, C-03, E-03.

**What would close it.** A coupling series on the zero-bias peak and on a finite-energy level in the same vortex, and temperature and field series.

## Topic 6: Consistency between parameters and techniques

**What the paper does.** Two parameter sets: k_F about 0.3 nm^-1 and E_F about 300 meV for the dispersive branch; E_F = 20 meV and Delta = 4.4 meV for the zero-mode profile (Fig. 3H-I). The measured gaps are 1.85 and 2.92 meV, with a dip at 4.4 meV.

**What standard practice requires.** Parameters that agree with independent measurements and with each other, or an explanation of why they differ [C-009 for the band; C-008 for Delta^2/E_F].

**Assessment.** Gap with a possible resolution. The printed k_F implies v_F = 1.5 x 10^6 m/s, 3.3 times the ARPES velocity of the 1 QL film (4.6 x 10^5 m/s, Fig. 4 of [C-009]), and is ten times smaller than the QPI ring of Fig. 2F; a unit misprint (Angstrom^-1) would reconcile both. The level spacing Delta^2/E_F = 0.97 meV with Delta = 4.4 meV and E_F = 20 meV agrees with the observed spacing (about 0.86 meV mean for |L+-1|), but with Delta = 2.92 or 1.85 meV it would be 0.43 or 0.17 meV. The agreement therefore depends on identifying Delta with the dip energy.

**Claims affected.** B-05, C-03, C-04.

**What would close it.** The BdG fit with its parameters and units, and an independent determination of E_F for the FeTe-derived band.

## Topic 7: Quasiparticle-interference analysis

**What the paper does.** FFT maps and a line profile versus energy over -3 to +3 meV (Fig. 2D-G) and a comparison with the pristine QPI in Fig. S8 (unseen).

**What standard practice requires.** A dispersion over an energy range wide enough to show the scattering vector changing, with a reference measurement.

**Assessment.** Gap. A 6 meV window with a non-dispersing ring does not discriminate between origins; the reference is unseen.

**Claims affected.** B-03, B-02.

**What would close it.** QPI to tens of meV at the same field and the pristine reference.

## Topic 8: Availability of data, code and supplementary material

**What the paper does.** "Source data will be provided with this paper. More data supporting of this study are available from the corresponding author upon reasonable request." STM analysis code on request (p. 19). Supplementary Figs. S2-S11 are cited but absent from the arXiv file and source.

**What standard practice requires.** A repository for the data behind the main results. (Checklist items P-1, P-2.)

**Assessment.** Gap.

**Claims affected.** A-03, A-04, B-05, E-02, D-04, and by extension C-05.

**What would close it.** A deposited data set and the supplementary information.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data available | departs | Topic 8 |
| P-2 | Code or enough analysis detail | departs | Topics 3, 8 |
| P-3 | Uncertainty on each quantity | departs | A-04, C-04; Topic 3 |
| P-4 | Uncertainty carried through | departs | C-03; Topic 3 |
| P-5 | Calibration described | not enough detail to tell | Topic 1 |
| P-6 | Control comparison | not enough detail to tell | A-02, A-03; Topic 5 |
| P-7 | Protection against selection bias | departs | C-08; Topic 4 |
| P-8 | Alternatives tested by measurement | departs | C-05, C-07; Topic 5 |
| P-9 | Every processing step described | departs | Topic 3 |
| P-10 | Unprocessed data shown | complies for the spectra (colour plots and waterfalls, Fig. 3B-E); departs for fits | C-02, C-03 |
| P-11 | Robustness to processing choices | departs | C-03; Topic 3 |
| P-12 | Evidence in proportion to claim | departs | C-05, E-03 |
| P-13 | Independent lines of evidence | departs | C-05, E-02 |
| P-14 | Conclusions match results | departs | C-05, D-03, F-01 |
| P-15 | Values beyond limits | not enough detail to tell (conductance in arbitrary units) | C-01, C-05 |
| P-16 | Same values everywhere | departs | A-04, C-01, C-03 |
| P-17 | Recomputable numbers | departs | B-05, C-03 |
| P-18 | Figures show what text says | departs | B-01, C-01, C-03, D-01 |
| P-19 | Separate measurements, separate data | not enough detail to tell | B-01; Topic 4 |
| P-20 | Number of independent samples | departs | C-08, D-01 |
| P-21 | Effect sizes with uncertainties | departs | C-03, C-04 |
| P-22 | Analysis choices disclosed | departs | Topic 4 |
| P-23 | Scatter fits the measurement | not enough detail to tell | A-05 |
| P-24 | ZBCP vs tunnel coupling, T, B | departs | C-05; Topic 5 |
| P-25 | Integer vs half-odd levels with uncertainties | departs | C-03 |
| P-26 | Number of vortices examined | departs | C-08 |
| P-27 | Layer origin shown by measurement | departs | C-06, C-07, B-06 |
| P-28 | BdG/profile parameters tied to measurements | departs | B-05, C-04; Topic 6 |
| P-29 | Topology of FeTe shown on the heterostructure | departs | E-02, E-03, A-07 |
| P-30 | Moiré modulation: several cuts, set-point control | departs | A-05, A-06 |

## Effect on verdicts

No verdict changed.
