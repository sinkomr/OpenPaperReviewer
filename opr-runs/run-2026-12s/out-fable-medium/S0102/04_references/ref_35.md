# Reference [35]: Pandey et al., arXiv:2609.17063 (2026)

A. Pandey, K. Sharma, S. Ghosh, G. Roy and T. Basu, "Development of a Physics-Informed Neural Framework, MEOWN, for Rapid Prediction of Muon Stopping Sites in Crystalline Materials, for understanding Quantum Magnet employing Muon Spectroscopy".

**Why it is on the reading list.** High priority in Phase 1: basis of the method behind claims E-01 to E-06.

## 1. Record

Record check: matches (arXiv record found; title, first author and year agree). The version read is v2, dated 9 Dec 2026, which is later than the paper under review (8 Oct 2026); v1 was not compared.
Notices on the source: none found.

## 2. Access

Level reached: full text. Read at: https://arxiv.org/abs/2609.17063v2

## 3. What the source reports

- System, material or population: eleven crystals used as benchmarks, among them MnSi, CoF2, three fluorides, three iron pnictides, Ce2Te5, and Ba3HoRu2O9 and Ba3GdRu2O9.
- Method: a classical "polarizable unperturbed electrostatic potential" model with symmetry analysis, a per-material neural network to propose candidate positions, Newton optimization, optional relaxation with machine-learned interatomic potentials and tight binding, and a classical point-dipole sum from the supplied magnetic structure.
- Conditions or regime: zero temperature, static moments supplied by the user as moment vectors and a propagation vector.
- Main results: for materials with independent data the calculated dipolar fields are close to measured ones (for example CoF2: 2234 G calculated, 2280 G measured). For Ba3HoRu2O9 (k1 = (0.5, 0, 0), Ho 4.952 µB, Ru 0.524 µB) it lists the same two sites and fields as the paper under review, 1678.30 G and 1447.80 G. For Ba3GdRu2O9 it lists "k1 = (0.5, 0, 0)" with Gd 7.94 and Ru 1.70 and fields of 3247.90 G and 5095.20 G. The comparison column for both ruthenates cites the paper under review.
- Limitations its authors state: contact hyperfine fields are not included; the code is "not intended to replace full first-principles DFT+µ calculations".

Supporting quotation (within the rubric's limit): "While not intended to replace full first-principles DFT+µ calculations when subtle electronic-structure or transferred Fermi-contact hyperfine effects are required, MEOWN offers an accessible, reliable front-end workflow" (concluding section).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3: "machine learning-based MEOWN software to determine the muon stopping sites and the electric dipolar fields" | The method | E-01 to E-06 |
| p. 9: "we performed muon stopping site and electronic dipolar field calculations using machine-learning-based software, MEOWN [35]" | The method | E-01, E-02, E-03 |

## 5. Alignment

- Same system, material or population? Yes: the two compounds are among the source's examples.
- Same regime (temperature, scale, geometry, dose, population)? The source's Ho entry is the K1 phase only; the K2 fields appear only in the paper under review.
- Same quantity? Yes, static dipolar fields at candidate sites. The paper calls them "electric dipolar fields" once (p. 3).
- Experiment or theory, and does the paper treat it as the right one? A model calculation. The paper treats its output as confirmation of an experimental finding (E-06).
- Does the source report the opposite, or a null result? No. It supplies a fact the paper omits: the Gd calculation assumed the propagation vector k1 = (0.5, 0, 0). And its validation for the two ruthenates refers back to the paper under review, so the two documents do not validate each other independently.

## 6. Citation verdict

Supports in part: the source describes the method and reproduces the K1 numbers, but offers no independent validation for these two compounds and shows that the Gd fields rest on an assumed magnetic structure.

## 7. Consequence

None changed. The verdicts on E-01, E-03 and E-06 were written after reading this source.

Citation id in the citations table: C-002
