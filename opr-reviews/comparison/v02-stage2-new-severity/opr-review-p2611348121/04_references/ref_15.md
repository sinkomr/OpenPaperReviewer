# Reference [15]: F. Ye, A. Ellaboudy, D. Albrecht, R. Vudatha, N. T. Jacobson, J. M. Nichol, Phys. Rev. B 110, 235305 (2024)

**Why it is on the reading list.** High priority in Phase 1: it supplies all six experimental inputs (shift and five lever arms), the device, and the method behind the lever arms.

## 1. Record

Record check: matches (doi:10.1103/PhysRevB.110.235305; arXiv:2401.14541v2, same title, authors, year, volume, article number).
Notices on the source: none found.

## 2. Access

Level reached: full text, including the Supplemental Material appended to the arXiv PDF. Read at https://arxiv.org/pdf/2401.14541v2.

## 3. What the source reports

- System: Si/SiGe quantum dot devices with overlapping aluminium gates; 2 nm Si cap, 15 nm ALD Al2O3 dielectric; a sensor dot read by RF reflectometry; one primary TLF on the third transport peak of the right sensor in Device 1.
- Method: Allan variance and factorial hidden Markov modelling of the sensor signal, 60 Hz sampling; detailed-balance fits of ln(Gamma10/Gamma01) with a TLF temperature that follows the mixing-chamber temperature plus a sensor-heating term; global fits across datasets with bias offsets for "few to tens of mV differences in device tuning voltages" and drift.
- Conditions: mixing chamber 200 mK and above; sensor current heats the TLF.
- Main results: lever arms in Table I (SI): lambda_P -5.6 [-6.0, -5.0], lambda_S -0.03 [-0.46, 0.72], lambda_SS 0.005 [-0.047, 0.053], lambda_T1 0.24 [-0.36, 1.09], lambda_T2 1.33 [1.15, 1.60] ueV/mV (95% bounds from chi-squared with df = 12). "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 uV" (SI). Electrochemical-potential amplitudes "of a few to about 10 ueV".
- Limitations its authors state: the full rate model fits with "relatively poor goodness of fit"; heating lever arms "vary significantly across experiments"; the TLF may be "a bistable charge dipole" ("plausible evidence"); other heating sources could elevate T_TLF; the measured TLF dipole varies with measurement settings through aliasing and thermal broadening; future work on measuring TLF temperature "may enable a more accurate measurement of gate voltage sensitivities and the possibility of triangulating TLF locations". The value of alpha_P is not reported in the text I read; the SI describes its measurement (fit of the Coulomb blockade lineshape at T_MC = 500 mK assuming T_e = T_MC).

Supporting quotation: "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV." (Supplemental Material, TLF dipole section)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 2 to 3, "previously reported measurements" | Gate-referred shift and five detuning lever arms with 95% bounds | B-02, B-03, C-01 |
| p. 3 | alpha_P = 0.053 eV/V | B-01 |
| p. 3 | epsilon from detailed balance, linear fit gives lambda | B-04 |
| App. A | "experimentally measured value of 200 µV" | B-02, F-01 |

## 5. Alignment

- Same system? Yes: same device, same TLF.
- Same regime? The lever arms and shift were obtained at gate tunings that differ between datasets by few to tens of mV (SI); the paper simulates one tuning.
- Same quantity? Lever arms and 95% bounds as printed match Table I exactly (P: -5.6 +0.6 -0.4 is [-6.0, -5.0]; T2 1.33 +0.27 -0.18 is [1.15, 1.60]; T1 0.24 +0.85 -0.60 is [-0.36, 1.09]; S -0.03 +0.75 -0.43 is [-0.46, 0.72]; SS2 0.005 +0.048 -0.052 is [-0.047, 0.053]). The shift is stated by [15] as "approximately 200 uV" without an interval.
- Experiment or theory? Experiment with a phenomenological model fit. The paper treats the lever arms as measurements.
- Opposite or null result? No. [15] itself says that triangulation needs a more accurate TLF temperature.

## 6. Citation verdict

Supports in part: the numbers are reproduced exactly; the source describes the lever arms as model-dependent fit parameters with caveats and gives the shift only as approximate, and I did not find alpha_P = 0.053 eV/V in it.

## 7. Consequence

B-01 and B-02 lose confidence (value not found, no uncertainty); B-04 is narrowed; B-03 is Supported. See 03_scrutiny/group_B.md.

Citation id in the citations table: C-001
