# Phase 5: Methods deep-dive

## Topic 1: Sample and geometry

**What the paper does.** One (110)-oriented film with c in plane, Hall bridge (Sec. 3, Fig. 2, App. 1). Misorientation of up to 0.6 degrees is mentioned for "some" films.

**What standard practice requires.** Characterisation of the film measured: thickness, rocking curve, R(T) (judgement).

**Assessment.** Sound: the geometry is clearly drawn and consistent. Gap: film thickness, diffraction and R(T) are not given; lambda_ab = 25 nm and lambda_J = 100 um conflict with outside values [C-004], [C-005], [C-006].

**Claims affected.** A-04, A-05, D-01.

**What would close it.** Report the film's own characterisation and a sourced lambda_ab.

## Topic 2: Transport measurement

**What the paper does.** One trace per field and current sign, about 31 points at 0.0196 mA steps (Fig. 4b). Original, unaveraged data are shown (App. 1).

**What standard practice requires.** Repeated sweeps, a noise floor, fine current steps across a feature, and a null measurement (judgement).

**Assessment.** Sound: raw points are shown for 3, 3.5 and 4 T. Gap: no repeat, noise level, or control. The B+ data needed for Eq. (11) are not identified as such.

**Claims affected.** B-02, B-03, C-02, C-04.

**What would close it.** Repeat sweeps with 10 times finer current steps, both field signs, plus a sweep above Tc and one with B off-plane.

## Topic 3: Fourier processing

**What the paper does.** Spline through the points, subtraction of a hand-selected "monotonous part", FFT, IFFT (App. 2).

**What standard practice requires.** Stated window, range and resolution; a peak criterion against a noise null; robustness to the background (judgement).

**Assessment.** Gap. The records are about 0.5 mA long, so the frequency step is about 2 mA^-1. The five reported periods equal 0.51 mA / {4, 6, 8, 10, 12}, each 4% longer than a reciprocal frequency of the plotted 2.04 mA^-1 grid. Spline interpolation adds no information above the raw Nyquist frequency of 25.6 mA^-1. The IFFT check is an identity.

Review's test on the -3 T points of Fig. 4b (digitised at 350 dpi; j+ points at 0.078, 0.098, 0.156, 0.274, 0.372, 0.391 mA read by eye): polynomial background of degree 2, 3, 4; 0.078 or 0.098 to 0.587 mA; Fisher g-test against white noise. j-: p = 0.94-0.96 (from 0.078), 0.47-0.64 (from 0.098). j+: p = 0.08-0.58 (from 0.078), 0.12-0.80 (from 0.098). Strongest j+ component: 5.7-5.9 mA^-1 (period about 1.7e-4 A) in all six fits. The test assumes white, independent noise, looks for a single component (little power against several) and covers only -3 T.

**Claims affected.** B-03, B-04, B-05, B-07, D-03.

**What would close it.** Spectra for all twelve traces with a noise null, repeated sweeps, and code.

## Topic 4: Consistency between quantities

**What the paper does.** Converts current periods to volts with one Ryx, then to Neff with computed velocities.

**What standard practice requires.** The voltage axis should be the measured junction voltage.

**Assessment.** Gap. Ryx = 15 ohm does not fit the plotted voltages at 3 to 4 T; at 3 T the periods are as large as or larger than the voltage span; Eq. (12) gives 2.4e3, not 1e4. The arithmetic of c0, cN and Table 4 is correct.

**Claims affected.** C-03, C-04, D-01, D-05.

**What would close it.** Plot the structure against the measured Uy and test whether step voltages are the same at all fields.

## Topic 5: Availability

**What the paper does.** No data or code statement.

**What standard practice requires.** Data and analysis detail sufficient to repeat the analysis.

**Assessment.** Gap: background form, fit range and peak rule are unstated; [31] and [32] are not accessible to most readers.

**Claims affected.** B-04, C-02, C-04.

**What would close it.** Deposit the raw sweeps and the processing script.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data and code availability | departs | Topic 5 |
| P-2 | Uncertainties on quantities | departs (only lambda_J, Ryx) | Topics 1, 4 |
| P-3 | Controls and repeats | departs | Topic 2 |
| P-4 | Alternatives tested | departs | E-01, C-03 |
| P-5 | Processing described, robust | departs | Topic 3 |
| P-6 | Evidence proportionate | departs | E-01, E-03 |
| P-7 | Internal consistency | departs | B-06, D-05, F-05 |
| P-8 | Noise null for periodicity | departs | Topic 3 |
| P-9 | Resolution and sampling | departs | B-04 |
| P-10 | Step voltage fixed with B | departs | C-04, E-01 |
| P-11 | Amplitude modulation with B | not enough detail to tell | E-01 |
| P-12 | Expected voltage range of steps | departs | E-01, D-03 |
| P-13 | Material parameters | departs | A-04, A-05 |

## Effect on verdicts

No verdict changed in Phase 5. Phase 7 later changed B-07 (see 07_verification.md).
