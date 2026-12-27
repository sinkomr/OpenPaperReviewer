# Methods deep-dive

## Topic 1: Field-dependent reflection measurement (Fig. 3)

**What the paper does.** 532 nm, 5 mW laser; polarizer/analyzer; spectrometer with a mid-infrared photodiode; spectra plotted 4-12 µm (pp. 4, 6-7).

**What standard practice requires.** A source covering the plotted band, or a stated inelastic/emission measurement with its conversion, instrument and calibration.

**Assessment.** Gap. A 532 nm source cannot give reflected light at 4-12 µm, and the peak positions coincide with reciprocals of the Raman shifts.

**Claims affected.** C-02, C-03, C-04, C-07, E-06.

**What would close it.** Raw files, instrument and detector models, axis conversion.

## Topic 2: Raman spectroscopy in a field (Fig. 4)

**What the paper does.** Confocal Raman with field; two spectra at 0 and 5 kOe; excitation wavelength, power and calibration not stated.

**What standard practice requires.** Stated excitation and power, calibration, temperature check, repeats; NiO two-magnon scattering moves with temperature [C-004].

**Assessment.** Gap. The spectra are clear and the phonon overlap is a useful internal check, but one pair without repeat or control cannot attribute the change to the field. Band positions sit about 100 cm^-1 below bulk values [C-004].

**Claims affected.** D-01, D-05, D-09, E-05.

**What would close it.** Si and bulk NiO calibration spectra; reversible, randomized field cycling with thermometry.

## Topic 3: Sample preparation and characterization (Fig. 1)

**What the paper does.** Sputtered Py(20)/NiO(200) with XRD, EDS and MOKE.

**What standard practice requires.** Phase, composition and magnetic checks; texture quantification [C-007 for EDS].

**Assessment.** Sound for phase and exchange bias: all expected NiO reflections and a loop shift of about 50 Oe against a centred Py reference. Gaps: texture is moderate; EDS sensitivity statement is wrong; thickness is not verified.

**Claims affected.** A-04, A-06.

**What would close it.** Texture coefficient; thickness by reflectivity.

## Topic 4: Controls and replication

**What the paper does.** One stack; no NiO-only, Py-only or non-magnetic reference under field; no repeat, reversal or down-sweep.

**What standard practice requires.** A condition in which the effect should be absent, and replication.

**Assessment.** Gap, and it matters most for the headline claims because the reported effect has no known counterpart.

**Claims affected.** D-05, E-04, E-05, E-08.

**What would close it.** NiO on SiO2 and Py on SiO2 under the same protocol.

## Topic 5: Quantitative analysis

**What the paper does.** Energy formulas on pp. 5 and 7; Raman-to-wavelength conversion on p. 9.

**What standard practice requires.** Consistent units and a derivation.

**Assessment.** Gap. Energies of 10^7 eV, two different values from one expression, γ in MHz/kOe for GHz/kOe, and a reciprocal-wavenumber difference used as a wavelength shift.

**Claims affected.** B-04, C-04, D-07, E-01, E-02, E-03, E-10.

**What would close it.** Recalculation in meV from the measured Raman shift.

## Topic 6: Availability

**What the paper does.** "Data will be made available on reasonable request."

**What standard practice requires.** A repository with raw spectra.

**Assessment.** Gap: the open questions on Figs. 3 and 4 can only be settled with raw files.

**Claims affected.** C-02, C-03, D-05.

**What would close it.** Deposit raw spectra and analysis script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Null or control comparison | departs | Topic 4 |
| P-2 | Alternatives tested by measurement | departs | D-05, E-04 |
| P-3 | Order-of-magnitude plausibility | departs | D-05, E-03 |
| P-4 | Position uncertainties and procedure | departs | C-03, D-06 |
| P-5 | Repeat, reversal, field order | departs | D-05 |
| P-6 | Temperature control | departs | C-05 |
| P-7 | Recomputable numbers and units | departs | Topic 5 |
| P-8 | Separate data and scatter | not enough detail to tell | C-02, C-03 |
| P-9 | Laser power dependence | departs | C-01 |
| P-10 | Source and detector compatibility | departs | Topic 1 |
| P-11 | Raman calibration | departs | D-01 |
| P-12 | Texture quantified | departs | A-06 |
| P-13 | EDS conditions and limits | departs | A-04 |
| P-14 | Data availability | departs | Topic 6 |

## Effect on verdicts

No verdict changed.
