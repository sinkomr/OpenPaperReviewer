# Reference [15]: Ye et al., Characterization of individual charge fluctuators in Si/SiGe quantum dots, Phys. Rev. B 110, 235305 (2024)

**Why it is on the reading list.** High priority in Phase 1: the source of every experimental input (lever arms, the 200 µV shift, α_P, the device) for claims A-01 to A-06, C-03, C-04 and E-02.

## 1. Record

Record check: matches (Crossref, doi:10.1103/physrevb.110.235305; first author, year, title agree; the same work is arXiv:2401.14541).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv:2401.14541v2, 12 Dec 2024, main text and supplement). Read at: https://arxiv.org/pdf/2401.14541v2. The Zenodo processed data (10.5281/zenodo.10568688) were not opened; the raw data are "available from the corresponding author upon reasonable request".

## 3. What the source reports

- System: Si/SiGe quadruple-dot device with RF-reflectometry sensor dots; 8 nm natural Si well, 2 nm Si cap, 15 nm ALD Al2O3, four layers of overlapping aluminum gates with a thin thermally formed oxide between layers.
- Method: Allan variance and factorial hidden Markov modelling of sensor time traces; a joint fit of ln(Γ10/Γ01) (167 points, 12 parameters, cost 153) with ε = λ·(V - V0) and a local temperature TTLF = (TMC^(1+β) + κ VDAQ)^(1/(1+β)), β = 3 fixed "in all fits".
- Conditions: 60 Hz sampling; the apparent TLF amplitude varies with sensor-peak slope, temperature and aliasing; one primary TLF.
- Main results: Table I: λ_P -5.6 [-6.0, -5.0], λ_S -0.03 [-0.46, 0.72], λ_SS 0.005 [-0.047, 0.053], λ_T1 0.24 [-0.36, 1.09], λ_T2 1.33 [1.15, 1.60] µeV/mV; P gate-referred shift about 200 µV; "a bistable charge dipole in close proximity to the P gate electrode" as a plausible model.
- Limitations its authors state: the full transition-rate model has a "relatively poor goodness of fit", heating lever arms vary across datasets, and "the local heating effect also calls into question the accuracy of sensor-dot proxy measurements"; the 95% intervals are computed by raising χ² (df = 12) to its 95% point.

Supporting quotation: "we infer an effective P gate-referred voltage dipole for the TLF of approximately 200 µV." (Supplement, TLF dipole section)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3: lever arms with "(95% confidence interval bounds)[15]" | five detuning lever arms and bounds | A-04 |
| p. 3: "experimentally determined ∆µ"; App. A "200 µV[15]" | gate-referred shift | A-05, E-02 |
| p. 2: "the exact device used in ... [15]" | device and stack | A-01, A-02 |
| p. 3: lever-arm extraction by detailed balance | detuning lever arm extraction | A-06 |

## 5. Alignment

- Same system: yes (same device and TLF).
- Same regime: yes; the 200 µV and the lever arms apply to the tuning of [15]'s datasets.
- Same quantity: lever arms yes; the 200 µV is an effective value from a proportionality argument without stated uncertainty; α_P = 0.053 eV/V is not stated in the text read; the dot labelling gives 0 electrons in dot 3 and 1 in dot 4 (A-02).
- Experiment or theory: experiment with a phenomenological thermal model; the paper treats the lever arms as measurements and does not carry the model dependence.
- Opposite result: none.

## 6. Citation verdict

Supports in part. The five lever arms and their bounds are reproduced exactly; the 200 µV is supported as an approximate value only, and α_P and the sensor-dot electron count are not found.

## 7. Consequence

A-03 stays Cannot Evaluate; A-05 and A-06 are Partially Supported with the sensor tolerance and the thermal-model dependence noted. No verdict changed after this reading beyond those set in Phase 3.

Citation id in the citations table: C-001
