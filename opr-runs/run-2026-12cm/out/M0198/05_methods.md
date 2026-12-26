# Phase 5: Methods deep-dive

## Topic 1: Polarizer calibration

**What the paper does.** Divides the spectra by the angle response of the film heated to 80 °C (S.3–S.5, Fig. S2).
**What standard practice requires.** A response measured with a source of known polarization, repeated, with its scatter (reviewer judgement; unverified).
**Assessment.** Gap. The recipe of S.2 reproduces Fig. 2a exactly from [C-007]. Applied to the unpumped film, where it should give zero, it gives an anisotropy (B = −436 µV/Hz summed) larger than that of the pumped film (+305). Drift and a polarized non-film background cannot be told apart.
**Claims affected.** B-04, B-05, B-06, C-04, C-05.
**What would close it.** Interleaved repeats at each angle; a blackbody calibration.

## Topic 2: Polarizer angle convention and pump control

**What the paper does.** Gives angles relative to the pump field; never rotates the pump.
**What standard practice requires.** A documented zero and a rotated-pump or circular-pump control (reviewer judgement; unverified).
**Assessment.** Gap. Figs. 1 and 2a carry labels reversed with respect to Fig. S2 and the data file.
**Claims affected.** B-02, B-06, E-07.
**What would close it.** The control and a corrected record.

## Topic 3: Decomposition into thermal and interband parts

**What the paper does.** Eqs. S.6–S.14.
**What standard practice requires.** A justified angular model, fit uncertainties, physical bounds (0 to 1) checked.
**Assessment.** Gap. The cos²β weighting doubles the fraction for axial dipoles [C-001]; the plotted fraction exceeds 1; Eq. S.14 applied to Fig. 2a gives less than Fig. 2b. The algebra of S.7–S.14 itself checks out.
**Claims affected.** C-02, C-04, C-05.
**What would close it.** Code, per-bin errors, justified model.

## Topic 4: Absolute power and efficiency

**What the paper does.** Scales by Planck's law with A = 30 % (Fig. 2c).
**What standard practice requires.** Stated geometry and absorptivity, or a measured power calibration.
**Assessment.** Gap. Fig. 2c is a computed hemispherical blackbody difference; the absorptivity spectrum is absent; η does not follow from the figure.
**Claims affected.** C-07, C-08, C-09, C-10.
**What would close it.** State g and A(ν); calibrate with a blackbody.

## Topic 5: Heat balance

**What the paper does.** Radial steady-state model (S.3).
**What standard practice requires.** Stated assumptions and sensitivity.
**Assessment.** Sound: equations, numerical check and ranges are given. The emissivity upper value (1) is above what a very thin sheet can reach (0.5), without effect on the conclusion.
**Claims affected.** D-01, D-02.
**What would close it.** Nothing needed for the conclusion; a measured film temperature would test k.

## Topic 6: Data availability, statistics and axes

**What the paper does.** Deposits processed spectra (no-polarizer and seven angles, three states).
**What standard practice requires.** Raw data, code, repeats and uncertainties.
**Assessment.** The deposit is a real strength and made this check possible. No repeats, noise level or errors are given. Fig. 2a, Fig. 2b and the data use different frequency grids (1.625–7.75, 1.56–7.44, 1.60–7.63 THz).
**Claims affected.** A-04, C-04, C-06.
**What would close it.** Repeats, errors, one frequency axis, the script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and analysis availability | departs (no code, no A(ν)) | A-04, C-07; Topic 6 |
| P-2 | Uncertainties propagated | departs | C-04, C-06, C-08 |
| P-3 | Null control | departs | B-01, B-06 |
| P-4 | Alternatives measured | departs | C-03, C-05, E-07 |
| P-5 | Processing described and robust | departs | B-04, C-02, C-04 |
| P-6 | Evidence matches tier 3 | departs | C-05, E-06 |
| P-7 | Physical limits | departs (fraction above 1) | C-04; Topic 3 |
| P-8 | Internal consistency | departs | B-02, C-10, C-06; Topic 6 |
| P-9 | Numbers recomputable | departs for η; complies for S.2, S.3 | C-09, C-11, D-02 |
| P-10 | Repeats and noise | departs | B-05; Topic 6 |
| P-11 | Polarization calibration | departs | B-04; Topic 1 |
| P-12 | Pump rotation | departs | B-06; Topic 2 |
| P-13 | Thermal and non-thermal separation | departs | C-03, C-05 |

## Effect on verdicts

No verdict changed. In Phase 7 the severity of C-08 was lowered from Major to Minor.
