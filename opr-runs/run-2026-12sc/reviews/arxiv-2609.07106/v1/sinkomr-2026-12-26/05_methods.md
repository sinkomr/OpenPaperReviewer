# Phase 5: Methods deep-dive

## Topic 1: High-pressure diffraction and structure models

**What the paper does.** Synchrotron powder XRD in He (Sec. II); lattice metrics from profile fits; constrained fits with DFT coordinates fixed (Figs. 2(g), 3(i)); Le Bail only for CuRh2Se4 (Fig. 3(j)); coordinates tabulated (Tables VI, VII) with CCDC numbers.

**What standard practice requires.** Rietveld guidelines ask for fit indicators, a stated treatment of constraints and caution in reading R values [C-006].

**Assessment.** Sound in how it limits its wording: fixed coordinates are declared, and CuRh2Se4 is not over-interpreted. Metal-metal distances recomputed from Tables VI and VII give a clear short-bond set (8 per cell). Gap: no alternative model is fitted, no goodness-of-fit is given, and the pressure or volume of the monoclinic DFT relaxation is not stated.

**Claims affected.** B-01, B-05, B-07, B-08.

**What would close it.** Fits with at least one other topology and an undistorted metal sublattice, with goodness-of-fit; the DFT target pressure; the Phase-IV bond list.

## Topic 2: Phase fractions and phase boundaries

**What the paper does.** wm from two-phase refinement (Ir, Rh sulfide) or from the cubic (111) intensity (Rh selenide, labelled semiquantitative); boundaries drawn as guide curves (Fig. 4).

**What standard practice requires.** Uncertainties on derived fractions and boundaries [C-010].

**Assessment.** Gap. wm is given only as a grey level, curves carry no uncertainty, and the CuRh2S4 boundaries below 100 K are drawn with a single point (near 10 K, 18 GPa). The curves do not support the statement that the Ir compound transforms over the narrowest interval (B-12).

**Claims affected.** B-12, E-01, E-03, E-04.

**What would close it.** wm(P) plots with error bars at a common temperature, and low-temperature diffraction of CuRh2S4.

## Topic 3: High-pressure transport and comparison with diffraction

**What the paper does.** Opposed-anvil cell, Pb manometer, SPS pellets; glycerin for CuIr2Se4, argon for CuRh2Se4, both in turn for CuRh2S4. Diffraction uses He and ruby.

**What standard practice requires.** Pressure media set the stress state, and their hydrostatic limits differ (helium and argon are compared in [C-011], read as abstract only; no source for glycerin was read).

**Assessment.** Gap for cross-technique comparison: two cells, media, manometers and sample forms, with no uncertainty on pressure. Geometry, current and contacts are not described, and the number of runs is not stated. Differences between this work and an earlier CuRh2S4 study are not discussed [C-001].

**Claims affected.** C-02, C-09, E-03; E-01 (caveat only).

**What would close it.** A statement of pressure uncertainty, one run per compound in a common medium, and a comparison with [38].

## Topic 4: Data selection and summary plots

**What the paper does.** Tc and T* are collected in Fig. 7(d) and Fig. 4.

**What standard practice requires.** All measured values, or stated exclusion rules.

**Assessment.** Gap. The CuRh2Se4 10.6 GPa transition (about 2 K, inset of Fig. 7(c)) is absent from Figs. 4(c) and 7(d); the CuRh2S4 11.6 GPa Tc is absent from Fig. 4(b). The first changes a stated conclusion (C-10).

**Claims affected.** C-10.

**What would close it.** Plot the points.

## Topic 5: Ambient superconductivity

**What the paper does.** Zero resistance, ac shielding against a Pb reference, dc magnetization for the Rh compounds.

**What standard practice requires.** Zero resistance with a large diamagnetic response is usual; specific heat is the stronger test of bulk character, as used for Pt-doped CuIr2Se4 [C-008].

**Assessment.** Sound for the level claimed. Sample and reference volumes, shapes and drive field are not given, so "close to 100 %" has no uncertainty. The CuIr2Se4 ac trace stops just below the transition.

**Claims affected.** D-02, D-03.

**What would close it.** Specific heat below 0.3 K, and the volumes and demagnetization treatment.

## Topic 6: DFT electronic structure

**What the paper does.** PBEsol, relaxed cubic cells, DOS and Fermi surfaces with spin-orbit coupling.

**What standard practice requires.** A stated normalization for N(EF) and bandwidths where they are argued from.

**Assessment.** Mostly sound. Normalization unstated; the Γ pocket in Fig. 6(d) contradicts the text; the bandwidth statement is not quantified.

**Claims affected.** D-06, D-07, E-05.

**What would close it.** Units per formula unit, band structures, bandwidths.

## Topic 7: Availability

**What the paper does.** CCDC deposition numbers for the two models; no data or code statement.

**What standard practice requires.** Access to the data behind the main results [C-012].

**Assessment.** Gap: resistivity, diffraction patterns and DFT inputs are not offered.

**Claims affected.** None changes verdict.

**What would close it.** A repository with ρ(T,P), XRD patterns and DFT inputs.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Analysis repeatable from description | departs | Topics 1, 3 |
| P-3 | Uncertainties on quantities | departs | Topics 2, 3, 5 |
| P-4 | Uncertainty carried into derived values | departs | Topic 2 |
| P-5 | Calibrations described | not enough detail to tell | Topic 3 |
| P-6 | Comparison where effect absent | not enough detail to tell | claim C-02; Topic 3 |
| P-7 | Alternatives tested | departs | claims B-05, E-01 |
| P-8 | Processing described and robust | not enough detail to tell | Topics 1, 2 |
| P-9 | Evidence proportionate to claims | departs | claims C-02, E-03 |
| P-10 | More than one measurement per headline | complies | claims D-03, E-01 |
| P-11 | Conclusions no stronger than results | departs | claims E-03, E-08 |
| P-12 | Values and samples agree throughout | departs | claims B-07, C-10, D-07 |
| P-13 | Derived numbers recomputable | complies | claims A-01, B-06, E-07 |
| P-14 | Figures show what text says | departs | claims B-12, D-07 |
| P-15 | Separate measurements, separate data | complies | Figs. 1, 3 show distinct patterns |
| P-16 | Specimens and runs stated | departs | Topic 3 |
| P-17 | Exclusions disclosed | departs | Topic 4 |
| P-18 | Refinement indicators and constraints | departs | Topic 1 |
| P-19 | Pressure media compatible | departs | Topic 3 |
| P-20 | Bulk test beyond shielding | departs | Topic 5 |

## Effect on verdicts

No verdict changed.
