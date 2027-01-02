# Methods deep-dive

## Topic 1: Molecule budget and dilution

**What the paper does.** Methods p. 16-17: 1:10 "steps" described as 1 mL into 10 mL; 2 mL incubation; SI Table 1.

**What standard practice requires.** Loading computed from the stated volumes, or measured.

**Assessment.** Gap. The table lacks a pM row and overstates fM-zM counts by 500-8000 times; the described dilution is 1:11; the zM beaker holds about one molecule.

**Claims affected.** D-01, D-02, D-03, D-05, D-06, D-08

**What would close it.** Corrected arithmetic, independent check of stock and dilution, measured uptake.

## Topic 2: Blanks and controls

**What the paper does.** A p-Ag reference at 1 µM only. No blank, solvent-only or unexposed-chip spectrum (Figs. 3-5, S2, S3).

**What standard practice requires.** Blanks through the same procedure; fluctuations are not proof of single molecules [C-001].

**Assessment.** Gap. This is the decisive missing measurement, given residual polymer, carbon and carry-over as possible sources.

**Claims affected.** D-01, D-05, D-06, D-08

**What would close it.** Water and ethanol blanks on each substrate type, same power and time, many spots.

## Topic 3: SERS acquisition and enhancement factors

**What the paper does.** 5x NA 0.12 objective; 514 nm 0.63 mW, 633 nm 2.08 mW. Captions differ: Fig. S2 gives 0.63 mW and 20 s for 633 nm; Fig. S3 gives 2.08 mW for all panels including 514 nm; "1s exposure and different number of accumulations, as specified in the text" is not followed by the numbers. EF = ICavity/Ip-Ag.

**What standard practice requires.** A named peak and stated basis for a relative EF [C-004].

**Assessment.** Comparisons at matched conditions within Fig. 3 are sound as relative measures; peak unnamed, Fig. 3b multiplier inconsistent with its EFs, caption conditions conflict.

**Claims affected.** C-01, C-02, C-04, C-05

**What would close it.** An acquisition table and per-peak areas.

## Topic 4: Replication, selection and processing

**What the paper does.** Single spectra or six spots; spectra look baseline-removed; Fig. 6 uses peak areas averaged over four peaks.

**What standard practice requires.** Number of chips and spots, selection rule, baseline and fit procedure, uncertainties.

**Assessment.** Gap: none is stated; no error bars anywhere. Fig. 6 caption names Figs. 3a, S2a, 4a,b as sources although its p-ATP data must come from Fig. 5.

**Claims affected.** C-02, D-04, E-01, E-03

**What would close it.** Replicates, maps, processing description, raw spectra.

## Topic 5: p-ATP photochemistry

**What the paper does.** Names DMAB bands and then quantifies three of them as p-ATP (Fig. 6).

**What standard practice requires.** Control of laser-driven conversion [C-002].

**Assessment.** Gap: no power series or defocused measurement.

**Claims affected.** D-06, D-09, D-10

**What would close it.** Low-power data and quantification on a stated, consistent species.

## Topic 6: Electromagnetic model and reflectance

**What the paper does.** COMSOL, extruded SEM mask, 250 nm cell; reflectance without ordinate values.

**What standard practice requires.** Materials data, dimensions, boundaries, convergence, comparison with measured reflectance (unverified judgement).

**Assessment.** Sound idea (real morphology as input; matched-wavelength spectra in Fig. 1f) with gaps: parameters unstated, no computed reflectance, |E| integrated rather than |E|^4, bare film on "glass" in Fig. 2 but on Si per Methods, PMMA spacer not described.

**Claims affected.** B-01 to B-06

**What would close it.** Parameter table, convergence test, simulated reflectance, |E|^4 integrals at pump and Stokes wavelengths.

## Topic 7: Availability

**What the paper does.** No data or code statement; SI is included.

**What standard practice requires.** Data for the main results, or a reason.

**Assessment.** Gap.

**Claims affected.** none

**What would close it.** Deposit raw spectra and model files.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 7 |
| P-2 | Uncertainties and calibration | departs | Topic 4 |
| P-3 | Blank or solvent control | departs | Topic 2; D-01 |
| P-4 | Ordinary alternatives tested | departs | Topic 2; D-01, D-07 |
| P-5 | Processing steps described | departs | Topic 4 |
| P-6 | Evidence for exceptional claims | departs | D-01, D-08 |
| P-7 | Values within molecular limits | departs | Topic 1; D-03 |
| P-8 | Consistency and recomputation | departs | Topics 1, 3; C-05 |
| P-9 | Replicates and spectrum selection | departs | Topic 4 |
| P-10 | Statistical single-molecule test | departs | D-08 |
| P-11 | Enhancement factor defined | departs | Topic 3; C-04 |
| P-12 | DMAB conversion handled | departs | Topic 5 |
| P-13 | FEM model specified | not enough detail to tell | Topic 6 |
| P-14 | Reflectance referenced and scaled | departs | A-02; Topic 6 |

## Effect on verdicts

No verdict changed in this phase (Phase 7 later re-judged D-03).
