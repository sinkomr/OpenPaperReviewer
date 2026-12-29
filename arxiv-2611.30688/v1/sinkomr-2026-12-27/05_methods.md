# Phase 5: Methods deep-dive

## Topic 1: Raman measurement and wavenumber scale

**What the paper does.** 633 nm at 300 K, 785 nm at 10 K, back-scattering, about 1 µm spot, 1 mW or less (Sec. IV.B). Natural and enriched spectra are shown together.

**What standard practice requires.** A stated resolution and calibration when lines 2 cm^-1 apart and shifts of a few cm^-1 are compared; [14] names its spectrometer and grating [C-001].

**Assessment.** Sound for the main contrast: the natural components are resolved and the enriched line is narrow (0.8 cm^-1) in the same setup, and modes without Ge motion coincide between samples to within about 0.3 cm^-1, a built-in control. Gap: grating, resolution, calibration and polarization are not stated.

**Claims affected.** C-05, D-05, D-06 (verdicts unchanged).

**What would close it.** Spectrometer settings, instrument width and calibration line.

## Topic 2: Samples and isotopic composition

**What the paper does.** One natural and one 70Ge-enriched self-flux crystal.

**What standard practice requires.** Stated isotopic purity, preferably measured (unverified judgement).

**Assessment.** Gap: no purity figure and no composition or structural data. The spectra imply high enrichment (B-02). One crystal of each kind, and no statement of how many spots.

**Claims affected.** B-02, B-03.

**What would close it.** Source-material certificate, mass spectrometry, spectra from several spots.

## Topic 3: Peak extraction and quoted numbers

**What the paper does.** Quotes positions and widths and mentions de-convolution, without functions, parameters or uncertainties.

**What standard practice requires.** Fit description and uncertainties.

**Assessment.** Gap. Fits made in this review to the figures' vector traces reproduce most values; the 300 K enriched A5g (299.5, not 300.1) and natural Eg5 (233.9, not 233) do not match (C-04). The weighted means of Table I do not recompute (E-02). The raw traces are shown, which made these checks possible.

**Claims affected.** C-04, E-02, D-03.

**What would close it.** A table of fitted values with errors; data deposit.

## Topic 4: DFT and the isotope model

**What the paper does.** PBE+D3 direct-method phonons, frequencies for 15 Ge pairs for three modes, weighted by natural abundance.

**What standard practice requires.** Comparison with mass scaling and acknowledgement of functional error [C-006]; a stated magnetic state and mass assignment.

**Assessment.** Sound as a consistency check: pair spacings agree with experiment to about 10% and the offset is stated. The A5g result is close to simple mass scaling, so it is not independent evidence. Gap: magnetic state, mass assignment, and the other modes' values are not given.

**Claims affected.** B-04, E-06, E-09.

**What would close it.** The two missing settings and a full mode table.

## Topic 5: Alternative explanations

**What the paper does.** Argues for isotopes by substitution. It does not mention that [13] reads the same multiplet as a phonon frequency comb [C-002].

**What standard practice requires.** Name the competing account and say what the experiment does to it.

**Assessment.** The experiment is a strong control: an anharmonic comb does not depend on the isotope mixture, yet the lines vanish with enrichment. The gap is in the discussion, and in the attribution for the Si compounds (F-02).

**Claims affected.** E-05 (unchanged), F-02.

**What would close it.** A paragraph on the comb reading, and corrected attributions.

## Topic 6: Availability

**What the paper does.** A placeholder data statement; no code statement.

**What standard practice requires.** Data and analysis that can be located.

**Assessment.** Gap.

**Claims affected.** B-05.

**What would close it.** A repository with raw spectra and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs | B-05; Topic 6 |
| P-2 | Uncertainties on positions, widths | departs | C-04, C-05; Topic 3 |
| P-3 | Calibration and resolution stated | departs | Topic 1 |
| P-4 | Modes without Ge motion | complies | C-01, D-01; Topic 1 |
| P-5 | Alternative origins tested | complies by experiment, not discussed | E-05; Topic 5 |
| P-6 | Fitting steps and raw spectra | departs on fitting; raw shown | C-02, D-03; Topic 3 |
| P-7 | Conclusions match results | departs for two statements | E-09, F-02 |
| P-8 | Internal consistency and arithmetic | departs | C-04, E-02 |
| P-9 | Number of crystals and spots | not enough detail to tell | Topic 2 |
| P-10 | Isotopic composition | departs | B-02 |
| P-11 | Resolution sufficient and stated | sufficient; not stated | D-05; Topic 1 |
| P-12 | Comparison with mass scaling | complies | A-03, E-03 |
| P-13 | DFT offset acknowledged | complies | E-06 |

## Effect on verdicts

No verdict changed.
