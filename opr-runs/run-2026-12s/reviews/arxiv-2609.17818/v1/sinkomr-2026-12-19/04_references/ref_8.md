# Reference [8]: Child et al., A robust protocol for entropy measurement in mesoscopic circuits, Entropy 24, 417 (2022)

**Why it is on the reading list.** High priority in Phase 1: it is the basis of the heating scheme and of the finite-difference derivative that this paper uses; it is also the benchmark for the temperature step (ad hoc item P-23).

## 1. Record

Record check: matches (Crossref DOI 10.3390/e24030417; arXiv:2110.14172 v1).
Notices on the source: none found.

## 2. Access

Level reached: full text (arXiv v1 PDF, 7 pages; the main text was read for the protocol, heating and equilibration sections; the figure-heavy parts were skimmed). Read at: https://arxiv.org/abs/2110.14172

## 3. What the source reports

- System, material or population: a GaAs quantum dot with a charge sensor and heating through QPCs into a reservoir chamber.
- Method: the derivative ∂N/∂T is obtained as a discrete derivative ΔN/ΔT between two nearby temperatures.
- Conditions or regime: sample temperatures of 100 mK and above; T_e is quadratic in I_H only for small ΔT.
- Main results: a protocol that takes care to avoid a direct influence of the heating current on the reservoir potential; a requirement that the chemical-potential shift between the two temperatures be much smaller than k_B ΔT.
- Limitations its authors state: deviations from the quadratic heating law appear by ΔT ~ 20 mK at 100 mK; systems with closely spaced non-degenerate microstates make equilibration harder.

Supporting quotation: "For more complex systems, with microstates spaced closely together (but not degenerate) in energy, the challenge will be greater." (main text, last section)
Second quotation: "The measurement of ∂N/∂T … was carried out by evaluating the discrete derivative ∆N/∆T, using the CS to monitor the change in N between two nearby temperatures" (main text)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 4–5, "direct and indirect heating chambers8" | the heating geometry | A-03, A-04 |
| p. 5, quadratic heating dependence "8,37,38" | Joule heating P ∝ I² | A-03 |
| p. 5, "The entropy S of an SQD has been extracted via the Maxwell relation … 4,5,7,8" | the method | B-01 |
| Supplementary Notes 4, 5, 9 | heating, thermodynamic derivation | A-04, B-01 |

## 5. Alignment

- Same system? Yes (GaAs dot with a heated reservoir).
- Same regime? The source uses ΔT of tens of mK around 100 mK or more; this paper uses ΔT ≈ 250–300 mK from 200 mK (ΔT/T ≈ 1.3) and 800 mK at 20 nA.
- Same quantity? Yes.
- Experiment or theory? Experiment and protocol; the paper uses it as the method basis.
- Opposite or null? No. The source warns that the heating law is not quadratic beyond small ΔT, as the present Fig. 1(c) also shows above 10 nA, and that systems with closely spaced microstates are harder to equilibrate.

## 6. Citation verdict

Supports. The methods taken from it are used within the limits it describes, apart from the larger temperature step (taken up in claims D-03, F-01 as a temperature-averaging effect and in the Phase 5 notes).

## 7. Consequence

None beyond the points already written in D-03 (the extracted entropy is the average over the temperature interval) and A-04.

Citation id in the citations table: C-002
