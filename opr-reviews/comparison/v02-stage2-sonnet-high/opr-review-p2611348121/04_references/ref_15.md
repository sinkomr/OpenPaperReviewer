# Reference [15]: F. Ye, A. Ellaboudy, D. Albrecht, R. Vudatha, N. T. Jacobson, J. M. Nichol, Phys. Rev. B 110, 235305 (2024)

**Why it is on the reading list.** High priority in Phase 1: sole source of the device and of every experimental input (sensor shift, alpha_P, five lever arms) behind groups B and C.

## 1. Record

Record check: matches (doi:10.1103/PhysRevB.110.235305; Crossref title "Characterization of individual charge fluctuators in Si/SiGe quantum dots"; first author and year agree).
Notices on the source: none found.

## 2. Access

Level reached: full text, main paper and supplement, as arXiv:2401.14541v2 (12 Dec 2024). Read at https://arxiv.org/pdf/2401.14541v2. The published PRB version was not opened.

## 3. What the source reports

- System, material or population: Si/SiGe quadruple-dot Device 1 (8 nm natural Si well, 2 nm Si cap, 15 nm ALD Al2O3, four layers of overlapping Al gates with thermal oxide between layers) and Device 2.
- Method: sensor-dot reflectometry sampled at 60 Hz, flank-biased; Allan variance and factorial hidden Markov models; fit of ln(Gamma_10/Gamma_01) with detailed balance to extract gate lever arms, tunnel coupling and sensor-heating terms (12 parameters, 167 points).
- Conditions or regime: dilution refrigerator; TLF effective temperature raised by sensor current; switching times depend on gate voltages and temperature.
- Main results: Table I gives lambda_P -5.6 [-6.0, -5.0], lambda_S -0.03 [-0.46, 0.72], lambda_SS 0.005 [-0.047, 0.053], lambda_T1 0.24 [-0.36, 1.09], lambda_T2 1.33 [1.15, 1.60] µeV/mV (95 % bounds). "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV." Step heights "a few to about 10 µeV". The TLF is described as "a bistable charge dipole near the plunger gate electrode, heated by current through the sensor dot" with switching by "coupling to electrons", not pure phonon-assisted tunnelling.
- Limitations its authors state: local heating "complicates" gate-sensitivity measurements; other heating sources may contribute; "further improvements would be necessary to have a high confidence in model validity"; the measured dipole varies with gate voltage and temperature through aliasing and thermal broadening (Fig. S14 to S16); the full-rate fit in the main text fixes the lever arms at (-5.4, 1.2, 0, -0.8, 1.5) "to better control the optimization", values for S and T1 that lie outside the Table I intervals.

Supporting quotation: "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV" (supplement, TLF dipole section).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "We simulated the exact device used in recent experimental characterization of a single TLF [15]" (p. 2) | The device and its stack | A-01 |
| "(95% confidence interval bounds)[15]" (p. 3) | Five lever arms with 95 % bounds | B-02 |
| lever-arm extraction paragraph (p. 3) | Detailed balance and a linear fit of detuning | B-03 |
| "experimentally measured value of 200 µV[15]" (App. A) | The sensor shift | B-04, C-08 |
| "multiple high-confidence measurements of the same TLF" (p. 2) | Reliability of the inputs | B-05 |

## 5. Alignment

- Same system, material or population? Yes: same device and the same TLF.
- Same regime? Yes, except that the lever arms are model-fit parameters in a heating model and the shift is tuning-dependent.
- Same quantity? Lever arms: yes (Table I). Sensor shift: "approximately 200 µV", no interval. alpha_P: no value found in the text read.
- Experiment or theory, and does the paper treat it as the right one? Experiment with a phenomenological model; the paper treats the lever arms as direct measurements and omits the model dependence.
- Does the source report the opposite, or a null result? No. It does use fixed values for S and T1 outside the Table I intervals in its full-rate fit (called "consistent with" the detailed-balance fits), and says the TLF switches by electron-assisted tunnelling.

## 6. Citation verdict

Supports in part. The numbers cited match; the description of how they were obtained and the confidence attached ("high-confidence") are simpler than the source's.

## 7. Consequence

B-01 set to Cannot Evaluate (value not found in the text read); B-03, B-04, B-05 Partially Supported with the points above; B-02 Supported. These verdicts were written in group B after reading this source.

Citation id in the citations table: C-001
