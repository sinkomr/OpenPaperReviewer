# Methods deep-dive

## Topic 1: Broadband reflectivity and absolute calibration

**What the paper does.** Three or four ranges (main text and SI differ), R = I_samp/I_ref against gold flake or aluminum foil at each temperature, overlap merging, cut at 26,000 cm⁻¹ (SI B).

**What standard practice requires.** A reference of known reflectance matched to the sample surface, for instance in-situ evaporation [C-008]; correction for the reference metal's own spectrum, which for aluminum includes a 1.5 eV absorption [C-009].

**Assessment.** Referencing at every temperature is sound and limits drift. Gap: no reference-reflectance correction, surface preparation, aperture, spot size or overlap scaling is given; FIR wavelengths reach twice the crystal size.

**Claims affected.** A-01, A-02, A-06.

**What would close it.** In-situ evaporation or a corrected reference, aperture sizes, repeatability curves.

## Topic 2: Sample stability and reproducibility

**What the paper does.** N2 flow, to 723 K; states reproducibility over cycles (p.2).

**What standard practice requires.** Show before/after and heating/cooling spectra, unverified judgement.

**Assessment.** Gap: nothing shown; crystal and cycle counts absent.

**Claims affected.** A-03, B-01, B-05.

**What would close it.** Cycle overlay and a post-anneal Raman or oxygen-content check.

## Topic 3: Kramers-Kronig analysis and spectral weight

**What the paper does.** Extrapolates with the fit to 0 and 10⁶ cm⁻¹, integrates σ1 (SI C).

**What standard practice requires.** State extrapolations and show their effect on the integrals, unverified judgement.

**Assessment.** The windowed analysis (Figs. 2(b), S3) is a sound, model-light result. Gap: extrapolation sensitivity is not tested; error bars are not defined. The gain/loss balance leaves 39 meV unaccounted in range.

**Claims affected.** B-01 to B-07.

**What would close it.** Vary extrapolations; UV ellipsometry.

## Topic 4: Drude-Lorentz decomposition

**What the paper does.** One Drude plus six Lorentzians, ε∞ = 3.5, no phonon terms reported (SI C, Figs. 3, S4-S6).

**What standard practice requires.** Fits that reproduce the data in the region interpreted, parameter uncertainties including correlations, and a test of alternative models; fitting method as in [C-011] (its passages on Drude-Lorentz fitting read).

**Assessment.** Gap: fit misses the low-temperature minimum; L2 and L3 become identical, so their split is undetermined; component weights in Fig. S6 do not follow from Fig. 3 for L2 at low T (and the Drude value differs by about 30 % at high T: ωp 4400 gives 8.4 meV against 6.0 plotted); Γ_D lies below the lowest measured frequency.

**Claims affected.** C-01, C-02, D-04.

**What would close it.** Parameter table, residuals, 5-oscillator comparison, phonon terms.

## Topic 5: Band assignment

**What the paper does.** Places arrows on a DFT+U band structure of the Amam cell (Fig. 4).

**What standard practice requires.** Matrix elements and polarization selection rules [C-002].

**Assessment.** Gap: no calculated σ1; bonding-antibonding transitions are dipole forbidden in plane by the bilayer mirror; tilt-free cells have one band of each.

**Claims affected.** D-01 to D-05, E-01.

**What would close it.** In-plane σ1 calculation for both structures.

## Topic 6: Raman

**What the paper does.** 532 nm, heating stage, 299-573 K, spectra offset (Fig. 1(c)).

**What standard practice requires.** Fitted positions, widths and intensities, unverified judgement.

**Assessment.** Sound as an in-situ marker that the tilted-phase modes vanish near 540 K. Gap: no fits, no laser power.

**Claims affected.** A-09 to A-11.

**What would close it.** Fits with q(T).

## Topic 7: Availability

**What the paper does.** No data or code statement; supplement link is a placeholder.

**What standard practice requires.** Deposit spectra and fit parameters.

**Assessment.** Gap.

**Claims affected.** C-02 (recomputation).

**What would close it.** R(ω,T) and parameter tables in a repository.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis available | departs | Topic 7 |
| P-2 | Consistency across text and SI | departs | C-02, F-07, Topic 1 |
| P-3 | Derived weights recomputable | departs | C-02 |
| P-4 | Thermal-evolution control | departs | B-05 |
| P-5 | Degradation and fit alternatives tested | departs | A-03, C-01 |
| P-6 | Conclusions match results | departs | B-05, D-04, E-01, E-02 |
| P-7 | Processing described and robust | departs | Topics 1, 3 |
| P-8 | Crystals, cycles, scatter | not enough detail to tell | Topic 2 |
| P-9 | Reference calibration described | departs | A-02 |
| P-10 | Uncertainties including model | departs | B-03, C-01 |
| P-11 | Diffraction at low frequency | not enough detail to tell | A-01 |
| P-12 | Agreement with independent optics | departs | A-06 |
| P-13 | Fit reproduces data; uniqueness | departs | C-01 |
| P-14 | Selection rules and unit cell | departs | D-01 to D-03 |
| P-15 | Raman fits | departs | A-10, A-11 |

## Effect on verdicts

No verdict changed.
