# Methods deep-dive

## Topic 1: Sample composition and homogeneity

**What the paper does.** EDS on selected areas (Table S1), STM dopant counting (Fig. S1).

**What standard practice requires.** Composition with uncertainty, measured on the crystals used, compared with dTc/dx.

**Assessment.** Gap: single areas deviate from their mean by up to 13.5 % (relative standard deviation at most 9.5 %); no EDS uncertainty; no statement that transport, heat capacity and STM crystals were mapped; dTc/dx is large between 0.06 and 0.07. Sound: atomic-scale dopant maps show no clustering.

**Claims affected.** A-03, A-04, B-04, B-05

**What would close it.** Microprobe maps on measured crystals.

## Topic 2: Transport, magnetization and torque

**What the paper does.** Resistivity, current dependence, susceptibility, torque (Figs. 1, 2, S5, S9).

**What standard practice requires.** Stated geometry and current density, heating check, controls outside phase II.

**Assessment.** Sound: several probes and repeated x = 0.09 crystals. Gap: current densities and dimensions not given; no phase I or III torque control.

**Claims affected.** B-02, B-03, C-08

**What would close it.** V-I at fixed temperature; torque control.

## Topic 3: Specific heat

**What the paper does.** Phonon and Schottky subtraction, residual gamma0 (Figs. 4a, S17, S18).

**What standard practice requires.** Show data to the lowest temperature; constrain Schottky term independently of gamma0; quote uncertainty.

**Assessment.** Sound: entropy balance check. Gap: Schottky fit over 0.2-0.4 K is where the plateau is read; data to 0.1 K are claimed but not shown; no uncertainty on gamma0/gamma_n in the text.

**Claims affected.** E-01, E-02, E-03

**What would close it.** In-field data to fix the Schottky term.

## Topic 4: Percolation and fluctuation modelling

**What the paper does.** Two-Gaussian EMT and AL/HN comparisons (Fig. 2, Notes 4, 5; Methods).

**What standard practice requires.** Exact equation, parameter definitions, uncertainties and code; compare with the benchmark method [C-009].

**Assessment.** Gap: the curves are not reproduced from Eqs. (1), (2) and the quoted values; R0 and weights are fixed by hand; no degeneracy analysis. Sound: the fluctuation comparison is adequate at the order-of-magnitude level.

**Claims affected.** C-01, C-04, C-05, C-06, C-07

**What would close it.** Release code and corrected equations.

## Topic 5: STM gap mapping

**What the paper does.** Spectral maps, coherence-peak gap extraction, Dynes fits (Figs. 3, S7, S8, S13).

**What standard practice requires.** Acquisition time and scan direction, set point dependence, fit uncertainties, matched controls.

**Assessment.** Sound: several fields of view, control compositions, cross-correlations with dopants and strain. Gap: monotonic gradients in small frames with drift not addressed; no covariance for Dynes fits; no x = 0.07 maps.

**Claims affected.** D-02 to D-09, B-05

**What would close it.** Rotated-scan repeat; x = 0.07 maps.

## Topic 6: QPI processing

**What the paper does.** Fourier maps, twofold symmetrization, window intensities (Figs. 4, S15, S16, S20, S21).

**What standard practice requires.** Stated normalization, absolute intensities, reference composition, uncertainties on window values.

**Assessment.** Gap: S21 normalization not stated; no error bars on S16 regions; no zero-energy reference composition. Sound: V-defect masking and dopant comparison test a scatterer origin.

**Claims affected.** E-05, F-03, F-04

**What would close it.** Publish absolute, identically normalized intensities.

## Topic 7: Availability and reporting

**What the paper does.** Data availability statement; supplementary notes.

**What standard practice requires.** Deposited data and analysis code.

**Assessment.** Not enough to reproduce the fits; the data deposit could not be opened from this environment (host blocked), so its contents are unchecked. Coherence length is quoted with several ranges.

**Claims affected.** C-04, D-07

**What would close it.** Code with the deposit; one xi value with uncertainty.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | not enough detail to tell | Topic 7 |
| P-2 | Uncertainties on headline numbers | departs | Topics 3, 6; A-06, E-02 |
| P-3 | Controls where effect absent | complies | Topics 2, 5; D-06 |
| P-4 | Processing stated and harmless | not enough detail to tell | Topics 3, 6 |
| P-5 | Evidence proportional, alternatives excluded | departs | B-04, F-01, F-04 |
| P-6 | Values and figures agree | departs | C-04, C-05, E-03 |
| P-7 | Sample numbers and scatter | departs | Topics 5, 6; B-01, F-03 |
| P-8 | Percolation fit reproducible | departs | Topic 4; C-04 |
| P-9 | Composition variation versus dTc/dx | departs | Topic 1; B-04 |
| P-10 | Subtractions independent of residual | not enough detail to tell | Topic 3; E-01 |
| P-11 | Gap maps free of drift and set point | not enough detail to tell | Topic 5; D-02 |
| P-12 | QPI compared with matched reference | departs | Topic 6; E-05 |
| P-13 | Phase statement backed | departs | F-01, F-07 |

## Effect on verdicts

No verdict changed.
