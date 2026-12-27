# Reference [31]: Chen, Peng, Yu, IEEE Trans. CAD 37, 3067 (2018)

**Why it is on the reading list.** High priority in Phase 1: basis of the LTP/LTD fit method and the simulation.

## 1. Record

Record check: matches (doi:10.1109/tcad.2018.2789723)
Notices on the source: none found (the record lookup via Crossref reported none).

## 2. Access

Level reached: abstract. Read at: https://api.openalex.org/works/doi:10.1109/tcad.2018.2789723.

## 3. What the source reports

- System, material or population: NeuroSim circuit-level macro model for neuro-inspired architectures.
- Method: Device-to-circuit-to-algorithm framework; multilayer perceptron case study.
- Conditions or regime: Online learning and offline classification.
- Main results: Investigates the impact of non-ideal analog eNVM device properties on learning accuracy and circuit performance.
- Limitations its authors state: Not in the abstract.

Supporting quotation: "we investigated the impact of the “analog” emerging nonvolatile memory (eNVM)'s “nonideal” device properties" (abstract)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| Sec. 2.3, p. 12 and p. 22: fit of Eqs. (1), (2) and Ap→αp mapping "following the method followed by the NeuroSim simulator [31,32]" | Method precedent | D-06, E-01, E-04 |

## 5. Alignment

- Same system, material or population? Framework, not a device.
- Same regime (temperature, scale, geometry, dose, population)? Not applicable.
- Same quantity? Non-linearity of weight update is a modelled non-ideality; the Ap→αp table is not in the abstract.
- Experiment or theory, and does the paper treat it as the right one? Simulation tool; the paper treats it as the right tool for non-linearity-limited accuracy.
- Does the source report the opposite, or a null result? No.

## 6. Citation verdict

Supports in part: the framework models non-ideal device properties; the equations and the mapping table were not in what was read. The framework also covers variation, which this paper does not use.

## 7. Consequence

E-01 notes unused features.

Citation id in the citations table: C-010
