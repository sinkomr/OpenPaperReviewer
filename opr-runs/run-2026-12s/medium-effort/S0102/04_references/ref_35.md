# Reference [35]: Pandey et al., MEOWN, arXiv:2609.17063 (2026)

**Why it is on the reading list.** High priority in Phase 1: the sole basis of the muon-site method (headline claim E-05).

## 1. Record

Record check: matches (arXiv API: Pandey and 4 more, 2026, "Development of a Physics-Informed Neural Framework, MEOWN, for Rapid Prediction of Muon Stopping Sites in Crystalline Materials, for understanding Quantum Magnet employing Muon Spectroscopy").
Notices on the source: none found on the arXiv listing.

## 2. Access

Level reached: full text (arXiv PDF, read in part: abstract, benchmark section, Table II, the Ba3HoRu2O9 / Ba3GdRu2O9 subsection, reference list). Read at: https://arxiv.org/abs/2609.17063.

## 3. What the source reports

- System: a Python framework (electrostatic potential model, 3D-CNN, relaxation with machine-learned potentials) that predicts muon stopping sites and dipolar fields from magnetic CIF input.
- Method: benchmark on eleven compounds against "published DFT + µ and experimental µSR studies" (Table II).
- Main results: Table II lists, for Ba3HoRu2O9, sites (0.269, 0.356, 0.275) 24l, 1678.30 G and (0.368, 0.272, 0.250) 12j, 1447.80 G, with the comparison entry "~1300–1700 G distribution [58]"; for Ba3GdRu2O9, (0.250, 0.375, 0.260) and (0.322, 0.300, 0.362), both 24l, 3247.90 and 5095.20 G, with the comparison entry "Strong static Gd3+ dipolar field [58]". Reference [58] of the source is the paper under review (arXiv:2610.12726). In the other rows the comparison entries differ from the predicted values by up to a factor of about 4.6 (not all rows are like for like: some entries compare a predicted total with an experimental total, others with its dipolar part): BaFe2As2 site 1, 1489 vs "2130 G total"; LaFeAsO site 1, 799 vs "1700 G total", site 2, 1011 vs "220 G total"; MnSi, 1261 G vs "920–2070 G".
- The Gd calculation uses the propagation vector k1 = (0.5, 0, 0) of the Ho structure (Table II); the source gives no Gd neutron structure.
- Limitations its authors state: the field values exclude the Lorentz cavity term for non-ferromagnets; site energies are not tabulated in Table II.

Supporting quotation: "naturally explain the strongly damped field distribution (~ 1300-1700 G) observed in zero-field µSR spectra below TN1 = 46 K and TN2 = 10 K [58]" (Sec. D of the source).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| p. 3 "machine learning-based MEOWN software … complement our experimental findings [35]" | a validated method for sites and dipolar fields | E-02, E-05, F-05 |
| p. 9–11 "novel and cutting-edge approach" | the method is novel and effective | F-05, E-05 |

## 5. Alignment

- Same system: the source includes Ba3HoRu2O9 and Ba3GdRu2O9 as two of its eleven benchmark compounds, with the paper under review as the "experimental" reference, so for these two compounds the source's benchmark is not independent of the paper's claim, and the two documents cannot be used to support each other.
- Same regime and quantity: for the other nine compounds the source compares to published DFT+µ and µSR values; these were not opened here.
- Several rows of the source's own Table II differ from their comparison entries by tens of percent, and one (LaFeAsO site 2, 1011 vs 220 G) by about a factor of 4.6, so an agreement within a few tens of percent for a field range cannot be taken as a precise test (E-04).
- The source reports nothing that contradicts the paper's use.

## 6. Citation verdict

Supports in part: the method exists and produced the quoted sites and fields (the numbers are identical in both documents); the source does not independently validate them for these two compounds, and for other compounds its own benchmark table shows large deviations.

## 7. Consequence

Informs E-02 to E-05 and F-05 (see scrutiny). Citation id in the citations table: C-001
