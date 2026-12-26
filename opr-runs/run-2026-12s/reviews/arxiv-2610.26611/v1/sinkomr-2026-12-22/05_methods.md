# Methods deep-dive

## Topic 1: P–E and J–E measurements

**What the paper does.** Loops on calcined nanofibre powders, 1.25 or 1.5 Hz (Experimental; Fig. 6). No electrode, thickness, area or compaction details.

**What standard practice requires.** Current and polarization consistent with P = ∫J dt, known specimen geometry, and leakage separated by PUND or compensation (the paper itself says this is needed, Results, ferroelectric).

**Assessment.** Gap. The plotted J bounds the swing of P to 0.92, 0.72 and 0.19 µC/cm2 (BTO, heterostructure, HFO), 34, 51 and 46 times below what is plotted (C-01). Axis titles in panels a and b are cropped ("Electric Fi", "eld (kV/cm)"). The paper does state the leakage limitation.

**Claims affected.** C-01, C-05.

**What would close it.** Raw I(t) and V(t), specimen geometry, PUND on dense electroded specimens.

## Topic 2: Nanogenerator testing

**What the paper does.** One device per material, 4.7 MΩ, ~40 N, 14 Hz.

**What standard practice requires.** Separation of mechanisms with controlled poling [C-004], a load sweep, stated instrument impedance, replicates.

**Assessment.** Gap: no poling, no PDMS-only control, no polarity reversal, no load sweep, no V_L or current traces, no replicates. Sound: the power formula is stated and reproduces the quoted currents.

**Claims affected.** D-03, D-04, E-01, E-02, F-04.

**What would close it.** Poled/unpoled and reversed-connection tests with a PDMS blank on at least three devices each.

## Topic 3: Structure and microscopy

**What the paper does.** XRD with Rietveld fits, TEM/SAED/EDS.

**What standard practice requires.** Refined parameters with errors; size estimates that agree between diffraction and microscopy.

**Assessment.** Gap: no refined values; XRD widths imply domains of at least about 18 nm against 4–9 nm quoted; SAED shows spot lattices. Sound: phases identified, impurities disclosed, no reaction phases seen.

**Claims affected.** A-01, A-02, A-05, A-06.

**What would close it.** Refinement table, size analysis with an instrument standard, STEM-EDS across boundaries.

## Topic 4: Raman

**What the paper does.** 532 nm, 5 mW, deconvolution, Table 1.

**What standard practice requires.** Fit parameters with errors, table consistent with spectra, laser-heating check.

**Assessment.** Gap: Table 1 does not match Fig. 4 (B-03, B-04); no power series; the mapping mentioned in methods is not shown. Sound: hematite overlap is disclosed.

**Claims affected.** B-01, B-02, B-03, B-04.

**What would close it.** Raw spectra, fit table, low-power repeat.

## Topic 5: Calculations

**What the paper does.** Fig. 2 charge-density maps.

**What standard practice requires.** Code, functional, structural model, relaxation, convergence.

**Assessment.** Gap: none given; panels e, f labelled (010) though the plotted axes are a and b.

**Claims affected.** B-05, B-06.

**What would close it.** A computational methods section and structure files.

## Topic 6: Magnetometry

**What the paper does.** M–H at 300 and 5 K.

**What standard practice requires.** Units traceable to a mass or volume; values consistent with known moments.

**Assessment.** Gap: Curie law for free Ho3+ (µeff = 10.6 µB) gives χ ≈ 0.047 emu/mol/Oe at 300 K, about 97 emu/cm3 at 7 T using 33.8 cm3/mol [C-006]; Fig. 5 shows 13 "emu/cc", consistent with emu/g (12 expected). Ratios between samples are unaffected. ZFC/FC data are described and not shown.

**Claims affected.** B-07, B-08, B-09.

**What would close it.** Correct units, show M(T).

## Topic 7: Availability

**What the paper does.** Refers to Supplementary Information.

**What standard practice requires.** Supplement and data accessible to readers.

**Assessment.** Gap: none available.

**Claims affected.** A-08, F-06.

**What would close it.** Upload supplement and raw data.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and supplement | departs | Topic 7 |
| P-2 | Analysis repeatable | departs | Topics 3–5 |
| P-3 | Uncertainties on headline values | departs | C-01, D-03 |
| P-4 | Calibration and impedances | not enough detail to tell | D-01, D-03 |
| P-5 | Null control | departs | E-01 |
| P-6 | Alternatives measured | departs | C-03, B-09 |
| P-7 | Fits described | departs | Topic 4 |
| P-8 | Proportionate, independent evidence | departs | B-01, E-03 |
| P-9 | Conclusions match results | departs | D-02, F-05 |
| P-10 | Values agree | departs | B-03, B-04, D-06, F-02 |
| P-11 | Numbers recompute | departs | C-01 (power arithmetic agrees, D-03) |
| P-12 | Separate panels separate data | not enough detail to tell | Fig. 7b traces and SAED panels show no evident duplication by eye |
| P-13 | Sample number | departs | D-04 |
| P-14 | Leakage separated | departs | Topic 1 |
| P-15 | Piezo/tribo separated | departs | Topic 2 |
| P-16 | Size consistency | departs | A-05 |
| P-17 | Moment consistency | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
