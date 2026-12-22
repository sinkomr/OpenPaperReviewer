# Phase 5: Methods deep-dive

## Topic 1: Samples and characterization

**What the paper does.** Sputtered Py 20 nm / NiO 200 nm on Si; XRD, EDS, Kerr loops, with a Py-only loop as reference (p. 3, Fig. 1).

**What standard practice requires.** Deposition parameters, thickness calibration, number of samples.

**Assessment.** Sound in part: the XRD phase identification and the Py reference for exchange bias are good. Gap: parameters, sample count, readable EDS, substrate oxide.

**Claims affected.** A-02, A-03, A-05.

**What would close it.** Full growth parameters and a readable EDS panel.

## Topic 2: Optical reflection measurement

**What the paper does.** 532 nm laser, spectrometer, "mid-infrared photodiode"; spectra at 4-12 um and a field sweep of peak position (pp. 4-7).

**What standard practice requires.** A source and detection chain covering the plotted range, wavelength calibration, repeats, a reference sample (unverified judgement, P-13).

**Assessment.** Gap. No light source in the plotted range is described; no peak-finding, uncertainties or sweep protocol; Fig. 3b scatter is under one image pixel.

**Claims affected.** B-01 to B-04, F-01.

**What would close it.** Raw detector data, instrument description, up-down sweep.

## Topic 3: Raman spectroscopy

**What the paper does.** Confocal Raman with field, one spectrum at 0 and one at 5 kOe (p. 8, Fig. 4).

**What standard practice requires.** Excitation wavelength and power, calibration against a reference line, temperature check, repeats; comparison with published NiO positions [C-001, C-002].

**Assessment.** Gap. None of excitation wavelength, power at sample, calibration or temperature is given. Band positions sit about 90-100 cm-1 below published ones. Sound: full spectra are shown, so the reader can see that the lower bands overlap.

**Claims affected.** E-01, E-03, E-06, E-07.

**What would close it.** Field on-off cycles at low power with a reference crystal and calibration line.

## Topic 4: Consistency between the two techniques

**What the paper does.** Presents Fig. 3 (wavelength) and Fig. 4 (wavenumber) as agreeing (p. 8).

**What standard practice requires.** Independent data and correct conversion.

**Assessment.** Gap. Fig. 3 positions are the reciprocals of the Fig. 4 Raman shifts (7.143 and 7.541 um). Fig. 3a is not a plain replot, since the 10 um band is absent, so the relation between the two data sets is not stated or recoverable.

**Claims affected.** B-02, B-03, E-05, F-01, F-02.

**What would close it.** A statement of how each figure was produced, with raw files.

## Topic 5: Quantitative analysis and units

**What the paper does.** Energy expression and values (pp. 5-7).

**What standard practice requires.** Derivation, correct constants, dimensional check.

**Assessment.** Gap. Printed energies differ from recomputed ones by many orders of magnitude; γ is 1000 times low; no derivation.

**Claims affected.** C-01 to C-05.

**What would close it.** A derived model and recomputed values with uncertainties.

## Topic 6: Controls and availability

**What the paper does.** No field-dependent control; data "on reasonable request" (p. 10).

**What standard practice requires.** A sample where the effect should be absent; accessible data.

**Assessment.** Gap.

**Claims affected.** D-04, E-03, F-02.

**What would close it.** NiO-free, Py-free and bare-substrate measurements; deposited raw spectra.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data availability | departs | Topic 6 |
| P-2 | Uncertainties and calibration | departs | Topics 2, 3 |
| P-3 | Null control under field | departs | Topic 6; D-04 |
| P-4 | Drift, hysteresis, apparatus response | departs | B-04; E-03 |
| P-5 | Processing and peak finding described | departs | B-04; Topic 2 |
| P-6 | Evidence proportionate to claims | departs | F-01, F-02 |
| P-7 | Values agree and recompute | departs | Topic 5; E-02 |
| P-8 | Separate measurements, separate data | not enough detail to tell | Topic 4; E-05 |
| P-9 | Values beyond established limits | departs | C-04; B-03 |
| P-10 | Sample count and scatter | departs | B-04 |
| P-11 | Raman positions against literature | departs | E-01 |
| P-12 | Size of field shift against earlier reports | departs | E-03 |
| P-13 | Source and detector cover range | departs | B-01 |
| P-14 | Excitation, power, temperature stated | departs | E-03, E-06 |

## Effect on verdicts

No verdict changed.
