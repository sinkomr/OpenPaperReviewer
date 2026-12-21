# Reference [35]: Pandey et al., arXiv:2609.17063 (MEOWN)

**Why it is on the reading list.** High priority in Phase 1; the method behind claims E-01, E-03, E-07 and E-09; the Major severity on E-07 rests partly on it.

## 1. Record

Record check: matches (arXiv:2609.17063; A. Pandey, K. Sharma, S. Ghosh, G. Roy, T. Basu, "Development of a Physics-Informed Neural Framework, MEOWN, for Rapid Prediction of Muon Stopping Sites in Crystalline Materials, for understanding Quantum Magnet employing Muon Spectroscopy"). Two versions exist: v1 of 15 September 2026 and v2 of 9 December 2026. The paper under review was posted on 8 October 2026, so it cites v1.
Notices on the source: none found. Not peer-reviewed (preprint).

## 2. Access

Level reached: full text of both versions. Read at: https://arxiv.org/abs/2609.17063v1 and https://arxiv.org/abs/2609.17063v2.

## 3. What the source reports

- System, material or population: v1 benchmarks MnSi, CoF2, CaF2, LiF and NaF. v2 adds BaFe2As2, LaFeAsO, PrFeAsO, Ce2Te5 and the two compounds of the paper under review.
- Method: a "Polarizable Unperturbed Electrostatic Potential (P-UEP)" model on a grid, a small convolutional network trained per material to reproduce that potential and propose starting points, L-BFGS-B and Newton minimization with symmetry analysis, then classical point-dipole sums for the electronic and nuclear fields. v2 adds a relaxation stage with machine-learned interatomic potentials.
- Conditions or regime: static lattice in v1; magnetic input is a moment vector and propagation vector per magnetic atom.
- Main results: v1, for CoF2, a dipolar field of 0.277 T against 0.265 T from an earlier first-principles calculation and 0.228 T measured. v2 Table II lists for Ba3HoRu2O9 the K1 input (Ho = 4.952, Ru = 0.524) with the same sites and fields as the paper, and for Ba3GdRu2O9 the input Gd = 7.94, Ru = 1.70 with "k1 = (0.5, 0, 0)". The experimental reference given in that table for both ruthenates is the paper under review. The same table lists, among other entries, LaFeAsO site 2 at 1011.27 G calculated against "220 G total" measured, and PrFeAsO site 1 at 315.96 G against "1400-1680 G total".
- Limitations its authors state: v1 says the tool is not intended to replace self-consistent first-principles calculations and is for "identifying candidate muon stopping sites prior to detailed DFT refinement", and lists "explicit host-lattice relaxation" and "uncertainty quantification" as future developments. v2 says transferred contact hyperfine fields are not included. Code is "available from the corresponding authors"; no repository.

Supporting quotation (within the rubric's limit): "The deviation from the experimental value is approximately 20%" (v1, Sec. on CoF2)

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3 "machine learning-based MEOWN software to determine the muon stopping sites and the electric dipolar fields" | That the software determines the sites and fields | E-01, E-03 |
| p. 9 "To rigorously explore this geometric possibility ... we performed muon stopping site and electronic dipolar field calculations" | A rigorous test of the multi-site explanation | E-05, E-07 |
| p. 11 "a novel and cutting-edge approach in modern µSR spectroscopy" | Novelty of the approach | E-09 |

## 5. Alignment

- Same system, material or population? Not in v1: no oxide and neither ruthenate was among its benchmarks. In v2 the ruthenates appear, with the paper under review as their only experimental reference, so that entry is not an independent validation.
- Same regime (temperature, scale, geometry, dose, population)? The v1 method has no lattice relaxation around the muon; oxides are the class in which the muon's bonding to oxygen and the accompanying distortion matter (C-002).
- Same quantity? The source computes static dipolar fields. The paper compares them with a fluctuating-field amplitude (E-06) and with a Gaussian relaxation rate (E-04).
- Experiment or theory, and does the paper treat it as the right one? A computational method; the paper treats its output as established sites ("confirm", "rigorously").
- Does the source report the opposite, or a null result? No. Its own benchmarks show field errors from 20 % (CoF2, v1) to factors of four to five for individual sites (v2 Table II).

## 6. Citation verdict

Supports in part: the source describes a method that produces candidate sites and dipolar fields, and v2 lists the same numbers; it does not validate those sites or fields for these compounds independently of the paper under review, and its stated accuracy and scope do not carry the word "confirm".

## 7. Consequence

E-01 Partially Supported (Minor); E-03 Unsupported (Minor), using the v2 statement of the assumed Gd structure; E-07 Partially Supported (Major). Written with the source open; no change after this file.

Citation id in the citations table: C-005
