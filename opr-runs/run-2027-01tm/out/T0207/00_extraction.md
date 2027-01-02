# Phase 0: Extraction

## 1. Bibliographic header

- Title: Proximitized Topological Insulator Charge Island Fabricated via In Situ Multi-Angle Stencil Lithography
- Authors as printed: Benedikt Frohn, Tobias Schmitt, Vanessa Serrano, Anne Schmidt, Michael Schleenvoigt, Albert Hertel, Benjamin Bennemann, Abdur Rehman Jalil, Detlev Grützmacher, Peter Schüffelgen
- Identifier: arXiv:2604.18736v2 (7 Oct 2026). Publicly available. 12 pages: main text p. 1-5, references p. 5-7, Supporting Information p. 8-12.
- Published version: Nano Letters, doi:10.1021/acs.nanolett.6c02350 (5 Oct 2026); open copy PMC13674338.
- Notices: none found on the arXiv abstract page, in the Crossref record or on the PMC page.
- Scope check: experimental paper with new transport measurements. In scope.

## 2. Abstract (verbatim)

"Hybrid superconductor–topological insulator (TI) nanostructures constitute a promising material platform for exploring proximity-induced superconductivity in systems with topologically protected surface states. A key obstacle has been the realization of clean and well-controlled superconductor–TI interfaces, as TI surfaces rapidly degrade under ambient conditions. Here, we introduce a fully in situ, multi-angle stencil lithography technique that enables the fabrication of proximitized charge islands in TIs. The approach combines selective area growth of (Bi,Sb)2Te3 nanoribbons with angle-controlled deposition of diffusion barriers, superconducting Al, and ultrathin oxide tunnel barriers, allowing scalable fabrication of hybrid nanostructures without post-growth processing. Low-temperature transport measurements reveal robust Coulomb blockade and a pronounced suppression of low-energy conductance, which vanishes with a magnetic field, consistent with proximity-induced superconductivity in the island. These results establish a versatile nanofabrication platform that enables access to previously unexplored TI-based hybrid quantum devices and opens new routes for investigating superconductivity in topological nanostructures."

The arXiv listing abstract has the same wording.

## 3. Figures, tables and equations

- Fig. 1 (p. 1): schematic TI-wire band structure against axial flux; schematic parity-periodicity of Coulomb peaks. No data.
- Fig. 2 (p. 2): SEM of a representative device; mask and five-step growth schematic.
- Fig. 3 (p. 3): (a) circuit; (b) g(V_G) at zero bias, -5 to 5 V, about 32 tall peaks (period about 0.31 ± 0.02 V, read by counting), heights 4-6 x 10^-3 e²/h; (c) line cuts at V_G = -0.28, 0.48 V; (d) Coulomb diamonds, -5 to 5 V.
- Fig. 4 (p. 4): (a) diamonds at B_in = 0, apex about ±0.10 ± 0.01 mV; (b) at B_in = 0.6 T, apex about ±0.07 ± 0.01 mV; diamond period about 0.33 V in both; (c) line cuts 0-0.5 T; (d) zero-bias g(V_G, B_in), period about 0.27 V; (e, f) histograms of even and odd peak spacings at "B_perp = 0 T" and "0.1 T", means about 0.165 and 0.177 ± 0.005 V.
- Text values (p. 4-5): E_C = 95 µeV; lever arm about 4x10^-4; simulation about 360 µeV; suppressed conductance -0.05 < V_B < 0.08 mV; B_c,in about 0.4 T; 108 consecutive peaks.
- Fig. S1 (p. 9): TEM/EDS of a nominally similar device. Table S1 (p. 8): COMSOL parameters. Eq. 1 (p. 8): |m1 - m2| = 1/α_G.
- Fig. S2 (p. 10): diamonds at B_in 0-0.5 T, -1 to -0.4 V. Fig. S3 (p. 11): out-of-plane 0-30 mT maps and line cuts. Fig. S4 (p. 12): tunnel spectroscopy of a longer ribbon; Δ* about 200 µeV.

## 4. Methods

- Samples: p. 2 "representative device"; p. 3 one charge island measured ("the proximitized charge island"); p. 4 and SI p. 10 "a longer proximitized TI nanoribbon fabricated on the same chip"; SI p. 9 lamella from "a nominally similar device"; SI p. 10 "the same chip as the charge-island devices". Data shown: one island (Figs. 3, 4, S2, S3), one ribbon (S4). No sample identifiers are given.
- Stack (p. 2-3): SiO2 5 nm/Si3N4 20 nm growth mask (SI: 25-30 nm total); SiO2 300 nm/Si3N4 100 nm stencil; Bi2-xSbxTe3, x = 1.68 ± 0.04, 18 nm x 200 nm x 1 µm; Pt 3 nm; Al 20 nm; Al2O3 nominal 5 nm, effective about 1 nm; Pt 40 nm leads; Al2O3 cap.
- Measurement (p. 3): dilution refrigerator 10 mK base, electron temperature about 50 mK; lock-in, excitation 7 µV (Figs. 3, 4a,b), 10 µV elsewhere; global back gate through the high-resistivity Si.
- Simulation (SI p. 8): 3D COMSOL electrostatics; mask omitted.
- Unstated: number of devices made and measured; peak-finding algorithm and thresholds; bias offsets applied in plotting; definition of E_C; uncertainties on E_C, lever arm, mean spacings; orientation of the out-of-plane axis; whether all data come from one cooldown and one gate configuration.

## 5. Supplementary material

Included in the v2 PDF (p. 8-12). Nothing referred to is missing.

## 6. Data and code

Zenodo, doi:10.5281/zenodo.23214639: data and plotting notebooks for Figs. 3, 4, S2-S4. Opened in this run.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | In situ multi-angle stencil technique produces a proximitized TI charge island | title, abstract, conclusion | 2 |
| 2 | The approach allows scalable fabrication without post-growth processing | abstract | 2 |
| 3 | Robust Coulomb blockade | abstract, conclusion | 1 |
| 4 | Low-energy suppression that vanishes with field | abstract | 2 |
| 5 | Consistent with proximity-induced superconductivity in the island | abstract | 2 |
| 6 | Clear proximity-induced superconducting gap | conclusion | 2 |
| 7 | No charge-parity preservation | conclusion | 2 |
| 8 | Versatile platform giving access to unexplored hybrid devices | abstract | 2 |

## 8. Open questions

- Q-1: Why is the peak period in Fig. 4e,f (about 0.17 V) different from that in Figs. 3 and 4a-d (about 0.3 V)? (p. 3, 4)
- Q-2: Which out-of-plane field was used for Fig. 4f? (p. 4)
- Q-3: How is E_C = 95 µeV defined, and why do the diamonds differ between 0 and 0.6 T? (p. 4)
- Q-4: Do E_C, the lever arm and the period agree with one another? (p. 4)
- Q-5: What evidence shows that the barriers are reproducible across devices? (p. 3, 5)
- Q-6: What "experimental uncertainty" is meant for the e/o comparison? (p. 5)
- Q-7: Is a global even/odd average sensitive to alternation when peaks are missed or charge jumps occur? (p. 5)
- Q-8: Does a suppression outside the diamonds with no gap edge amount to a "clear" gap? (p. 5)
- Q-9: Does ref. [35] concern normal-metal leads? (p. 5)
