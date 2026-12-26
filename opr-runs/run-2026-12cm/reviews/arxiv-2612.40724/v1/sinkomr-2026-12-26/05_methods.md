# Phase 5: Methods deep-dive

## Topic 1: Polarized Raman measurement and sample

**What the paper does.** One Bridgman crystal, two polished surfaces, six T points, seven laser lines, linear and circular polarizations; impurity-rich regions avoided by EDX (pp. 8, Raman section).

**What standard practice requires.** Polarization sets that fix the symmetry channels [C-012]; sample and spot count.

**Assessment.** Sound in coverage: the polarization set, two surfaces and excitation-wavelength series are a real strength. Gap: number of spots not stated; MnTe2 precipitates are reported and Te-derived peaks are not discussed [C-008].

**Claims affected.** B-03, B-04.

**What would close it.** A Te reference spectrum and spot-to-spot comparison.

## Topic 2: Symmetry decomposition and the A2g residual

**What the paper does.** Eq. (1), with smoothing (four passes of five-point Savitzky-Golay).

**What standard practice requires.** Circular polarizations to isolate A2g [C-012], with the closure of the sum rule and noise propagated.

**Assessment.** Gap. Eq. (1) is correct, but Iaa + Iab* − Irr − Irl reaches 2-3 counts at 15 K (digitized Fig. 3), comparable to the A2g signal. The band at 525 cm⁻¹ survives all three equivalent combinations; the absolute level does not. The SM states a noise level below about 0.2 counts and Fig. S4 notes substantial uncertainty, but no error bars are plotted and the residual is not discussed.

**Claims affected.** D-01, D-02.

**What would close it.** All settings at one spot, a plotted sum-rule residual, error bars.

## Topic 3: Backgrounds, spectral weights and fit

**What the paper does.** Linear backgrounds for Fig. S6 weights and Fig. 4; simultaneous fit with shared prefactors (Tables IV, V).

**What standard practice requires.** Printed parameters that regenerate the plot; uncertainties on weights; stated normalization between geometries.

**Assessment.** Gap. Table V XX coefficients do not match Fig. 4(a). No uncertainty on any weight or fit parameter. One intensity prefactor is used across two surfaces measured at different powers. The paper does disclose that γ1 is not unique.

**Claims affected.** C-03, C-04, B-02.

**What would close it.** Corrected table, raw data and script.

## Topic 4: Two-magnon modelling

**What the paper does.** LSWT with neutron exchange constants; Fleury-Loudon vertex with one adjusted pathway coefficient; domain average.

**What standard practice requires.** Independent energy scale; disclosed adjustments.

**Assessment.** Sound for energies and assignment; limited for intensities.

**Claims affected.** C-02, C-03.

**What would close it.** Resonant or ab initio vertex.

## Topic 5: Phonon-magnon model

**What the paper does.** Force-constant phonons (rescaled, rescaling not described), geometric anisotropy tensor over Mn-Te bonds, hand-set ρ tensors and momentum form factors, free amplitude.

**What standard practice requires.** Parameters fixed independently and a prediction that could fail.

**Assessment.** Gap. Energy range follows from the joint density of states; width is 4.6 times the data; coupling strength is not computed. Polarization ratios agree with the data (E-06), which is a consistency check. The A2u energy used to anchor the phonons comes from a geometry that probes E1u [C-006].

**Claims affected.** E-05, E-06, E-07, B-04.

**What would close it.** Spin-orbit derivatives from electronic structure, with final-state interaction.

## Topic 6: Temperature as control, and availability

**What the paper does.** 15-330 K; only 330 K above TN. No data or code statement.

**What standard practice requires.** Points bracketing TN; deposited data.

**Assessment.** Gap for the onset claim; no deposit.

**Claims affected.** B-02, E-05.

**What would close it.** Spectra between 200 and 330 K; data and code in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code available | departs | Topic 6 |
| P-2 | Uncertainties stated | departs | Topics 2, 3 |
| P-3 | Control above TN | complies (330 K only) | B-02; Topic 6 |
| P-4 | Alternatives tested | departs | E-05, D-01 |
| P-5 | Processing reproducible | departs | C-04; Topic 3 |
| P-6 | Robust to processing | not enough detail to tell | Topic 3 |
| P-7 | Conclusions match results | departs | E-07, E-11, E-12 |
| P-8 | Internal consistency | departs | E-03, E-04, C-04, C-01 |
| P-9 | Number of samples or spots | departs | Topic 1 |
| P-10 | Polarization sum rule | departs | D-01; Topic 2 |
| P-11 | A2g above sum-rule violation | departs | D-01 |
| P-12 | Independent two-magnon energies | complies | C-02 |
| P-13 | Phonon symmetry from right geometry | departs | B-04 |
| P-14 | Falsifiable phonon-magnon prediction | departs | E-05, E-07 |

## Effect on verdicts

No verdict changed.
