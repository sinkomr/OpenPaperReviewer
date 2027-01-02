# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Nonlocal Transport in Cr-doped (Bi,Sb)2Te3: Absence of Nonchiral Edge States
- **Authors (as printed):** Valery Ortiz Jimenez, Paul M. Haney, Farzad Mahfouzi, Ngoc Thanh Mai Tran, Albert F. Rigosi, Curt A. Richter
- **Server / identifier:** arXiv cond-mat.mes-hall, arXiv:2511.15930v1, 19 Nov 2025. Publicly available.
- **Notices:** arXiv listing (https://arxiv.org/abs/2511.15930v1) shows only v1, no withdrawal, no journal reference, no comments field. The listing spells one author "Ngoch"; the PDF prints "Ngoc".

## 2. Abstract (verbatim)

"The quantum anomalous Hall effect shows great promise for realization of the ohm without the need for an external magnetic field. The most mature material platform is magnetically doped topological insulators. In these materials, precise quantization is limited to low temperatures, with the activation energy for dissipative transport typically in the range of 1 K. One potential source of dissipative transport is non-chiral edge states. These states are expected to be present in sufficiently thick samples. In this work, we perform extensive Hall and non-local resistance measurements in a Hall bar geometry at 2 K. By comparing 15 independent transport measurements to different transport models, we find that the system behavior is well-described by a simple continuum Ohm's law model. The addition of non-chiral edge states into the model does not significantly improve the fitting, and we conclude that there is not strong evidence for these states. We discuss the implications of our results for the prospect of high-temperature quantized anomalous Hall effect in these materials."

The listing abstract is the same apart from "high temperature" without a hyphen.

## 3. Figures, tables, equations

- **Fig. 1 (p.1):** (a) schematic of a 3D Chern insulator; (b) photograph of the Hall bar, leads 1-8, two gate pads, 50 um scale bar.
- **Fig. 2 (p.3):** R/RK against B (-0.5 to 0.5 T), nine configurations, up and down sweeps; red stars mark self-equivalent pairs in (d), (h), (i). Saturated values (mean of the plotted points at |B| >= 0.3 T of both sweeps, taken from the vector coordinates in the PDF; reading error below the marker scatter):

| Configuration | +B (+M) | -B (-M) |
|---|---|---|
| (a) (4,5;2,1) | 0.00309 | 0.00545 |
| (b) (4,5;8,5) | 0.12892 | 1.01433 |
| (c) (8,1;2,1) | 0.07611 | 0.92861 |
| (d) (8,1;5,4) | 0.00412 | 0.00392 |
| (e) (8,1;4,2) | 0.05307 | 0.08206 |
| (f) (8,5;2,4) | 0.26927 | 0.24036 |
| (g) (8,5;1,2) | 0.05520 | 0.08646 |
| (h) (1,5;2,8) | 0.87876 | -0.88124 |
| (i) (1,5;2,4) | 0.32526 | 0.32663 |

- **Fig. 3 (p.5):** log10 of the "Hall" deviation from RK against k (N = 8, 16, 24) and against N (k = 0.05, 0.25, 0.5). At N = 8, k = 0.1 about -3.9.
- **Fig. 4 (p.5):** finite-element mesh and potential for sigma_xy/sigma_xx = 3.1.
- **Fig. 5 (p.6):** chiral+non-chiral potentials for source 8, drain 1, k = 0.3; schematic with lead potentials k^6 ... 1.
- **Fig. 6 (p.7):** best fits of three models, log scale.
- **Table I (p.7):** Ohm: sigma_xx 0.302 +- 0.002, sigma_xy 0.937 +- 0.005, error 64.8 ohm. Ohm + non-chiral: 0.302 +- 0.003, 0.937 +- 0.008, k = (1.6 +- 1.7)e-3, 64.5 ohm. Chiral + non-chiral: k = 0.141 +- 0.011, 613.4 ohm.
- **Equations:** (1) R_ij,kl defined as I_ij/(V_k - V_l); (2)-(4) symmetry maps; (5)-(7) Landauer-Buttiker; (8) general potential solution; (9) central Hall resistance; (10)-(11) Ohm's law; (12) weighted RMS error; (13) F statistic; (A1) symmetrisation of T.

## 4. Methods

- **Sample (every listing):** Sec. II (p.2): "heterostructure of four QLs of Cr0.12(Bi0.26Sb62)2Te3 grown between a top and bottom QL of Cr0.24(Bi0.22Sb54)2Te3", MBE on GaAs(111)B. Sec. IV (p.5): "our Cr0.12(Bi0.26Sb62)2Te3 samples" (plural). Abstract and conclusion name no composition. All data are from one device.
- **Device:** optical lithography, Ar ion milling, Ti 5 nm / Au 90 nm contacts, top gate (1 nm Al oxidised + 40 nm "AlO2" by ALD). Gate -0.7 V.
- **Measurement:** 4He cryostat, T about 2 K; DC, I = 50 nA, current and voltage on 8.5-digit multimeters, two current directions averaged, 50 power line cycles.
- **Uncertainty:** dR = 0.003 R + 1.7 ohm from calibrated resistors (100, 1000, 25001 ohm).
- **Models:** LB with k on nearest neighbours (k/1.8 for the longer spacing); FEM of Ohm's law; combined = sum of conductance matrices. Weighted least squares, weights 1/dR^2; parameter covariance (J^T J)^-1 times sigma^2; F test, N = 15.
- **Not stated:** device dimensions; contact geometry used in the FEM; how the gate voltage was determined; field-sweep rate; whether V was checked linear in I; number of cooldowns; how the saturated value was extracted from each sweep; units of sigma-tilde; fitting code.

## 5. Supplementary material

None supplied and none referred to. Appendix A is in the paper. The listing shows no ancillary files.

## 6. Data and code availability

"The data presented in this work are not publicly available, but may be shared upon reasonable request." No code statement.

## 7. Headline claims

1. "By comparing 15 independent transport measurements to different transport models" (abstract). Tier 1.
2. The system is well described by a continuum Ohm's law model (abstract; Sec. IV). Tier 2.
3. Adding non-chiral edge states does not significantly improve the fit; no strong evidence for them (abstract; Sec. IV). Tier 2.
4. Title: absence of non-chiral edge states. Tier 2.
5. This materials class is unlikely to reach metrological Hall quantization at 2 K (Sec. V). Tier 2.

## 8. Open questions

- Q-1 (p.3): Are the 15 measurements linearly independent, given linearity and symmetry?
- Q-2 (p.3): Is the count of 17 consistent with current conservation?
- Q-3 (p.3-4): Does C2 map (2,8;1,3) onto (1,3;2,8)?
- Q-4 (p.4): Does Eq. 8 give potentials between 0 and 1?
- Q-5 (p.4-5): Do Eq. 9 and Fig. 3 agree with each other and with an exact solution?
- Q-6 (p.6): Is R(-M) = (1-k)RK for (1,8;1,2)?
- Q-7 (p.6): Is the -0.077 departure consistent with Fig. 2(c)?
- Q-8 (p.7): How large are the residuals of the Ohm fit compared with dR?
- Q-9 (p.6-7): Are the parameter uncertainties and the F-test degrees of freedom right?
- Q-10 (p.1): Eq. 1 is printed as current over voltage; is that intended?
- Q-11 (p.2): "Sb62", "Sb54", "AlO2": typographical?
- Q-12 (p.7): Sec. IV refers to "Fig. 3b and c" for the fits; is Fig. 6 meant?

Text addressed to a reviewer or an AI system: none found.
