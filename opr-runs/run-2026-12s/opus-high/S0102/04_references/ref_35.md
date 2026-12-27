# Reference [35]: Pandey et al., MEOWN, arXiv:2609.17063 (2026)

**Why it is on the reading list.** High priority in Phase 1: the basis of the muon-site and dipolar-field method behind headline claim E-10 and claims E-03 to E-08, E-11.

## 1. Record

Record check: matches (arXiv:2609.17063; v2 dated 9 Dec 2026 was read; the paper does not cite a version)
Notices on the source: none found

## 2. Access

Level reached: full text (v2). Read at: https://arxiv.org/abs/2609.17063.

## 3. What the source reports

- System: eleven benchmark crystals (MnSi, CoF2, CaF2, LiF, NaF, BaFe2As2, LaFeAsO, PrFeAsO, Ba3HoRu2O9, Ba3GdRu2O9, Ce2Te5).
- Method: a polarizable unperturbed electrostatic-potential model with symmetry analysis, a per-material 3D CNN for seeding, trust-region Newton optimization, and machine-learned interatomic potential / tight-binding relaxation; classical point-dipole sums for the electronic dipolar field from magnetic input (moments and k vector). Transferred Fermi-contact hyperfine fields are not included; a Lorentz cavity term is included only for ferro- and ferrimagnets.
- Main results: claims to reproduce DFT+µ and experimental sites and fields across the benchmark set.
- For Ba3HoRu2O9 and Ba3GdRu2O9: the same sites and fields as the paper under review. The benchmark's "Lit. DFT + µ / Exp." column for both compounds cites the paper under review (its Ref. [58], arXiv:2610.12726), not an independent DFT+µ calculation or measurement. The magnetic input for Gd is "Gd = 7.94, Ru = 1.70, k1 = (0.5, 0, 0)", i.e. the Ho K1 propagation vector.
- Limitations stated: contact hyperfine fields require spin-polarized electronic-structure calculations and are not included.

Supporting quotation: "Today, density functional theory (DFT + µ) ... serves as the goldstandard first-principles approach" (Introduction); and for the 6H ruthenates the comparison entry reads "∼ 1300-1700 G distribution [58]" (benchmark table).

## 4. How the paper uses it

| Passage in the paper (location) | What the paper says the source shows | Claim ids |
|---|---|---|
| "We have used machine learning-based MEOWN software to determine the muon stopping sites" (p. 3) | method | A-04, E-03, E-05 |
| "To rigorously explore this geometric possibility ... we performed muon stopping site and electronic dipolar field calculations using ... MEOWN [35]" (pp. 8–9) | method suitable to distinguish site effects from inhomogeneity | E-07, E-10 |
| "represents a novel and cutting-edge approach" (p. 11) | novelty | E-11 |

## 5. Alignment

- Same system: yes, but circularly: the source's benchmark for these two compounds is this paper's own result. No independent validation of MEOWN for 6H Ba3LnRu2O9 (for example against DFT+µ) is reported in either work.
- Same quantity: the source computes static dipolar fields of an ordered magnetic structure. The paper compares them with a Redfield fluctuating-field amplitude (E-08), which the source does not compute.
- The source's own text says the Ho fields "naturally explain the strongly damped field distribution (∼ 1300-1700 G) observed in zero-field µSR spectra", which the paper under review does not show: its ZF data have no measured field distribution; the 1400–1500 G values are Redfield Hloc.
- The Gd input uses the Ho K1 propagation vector; no Gd magnetic structure is cited in either work, and [22] (C-005) says the Gd and Ru ordering is "speculated".

## 6. Citation verdict

Supports in part: the source describes the method and gives the same numbers, but it provides no independent validation for this structure type and computes static dipolar fields only.

## 7. Consequence

E-03 to E-05 are judged on the paper's own presentation with Medium confidence; E-06, E-08 and E-10 are affected (Phase 3, group E). E-11 novelty is supported only as "a new method", not as validated.

Citation id in the citations table: C-004
