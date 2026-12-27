# Extraction

## 1. Bibliographic header
- Title: Device contacts as spin-state selectors for silicon vacancies in 4H-SiC
- Authors as printed: Aurora Teien, Maria Mendes Martins, Andreas Gottscholl, Axel Erlebach, Piyush Kumar, Erlend Lemva Ousdal, Viktor Bobal, Augustinas Galeckas, Thomas Prokscha, Hannes Kraus, Corey J. Cochrane, Ulrike Grossner, Lasse Vines, Marianne Etzelmüller Bathen
- arXiv:2609.22845v2 (14 Oct 2026; v1 19 Sep 2026); public. Listing page read 2026-12-22: no withdrawal, correction or journal reference seen; no ancillary files listed.

## 2. Abstract
"Optically addressable defect spins in semiconductors are promising building blocks for scalable quantum technologies. Yet, the consequences of conventional contact schemes used in semiconductor device integration for the quantum spin environment remain largely unexplored. Using the silicon vacancy (VSi) in silicon carbide (SiC) as a model system, we show that a widely used contact metal, nickel (Ni), intrinsically perturbs the defect spin state and quenches the characteristic emission from the spin-quartet channel of VSi. Low-energy muon spin rotation further reveals that Ni contacts create a magnetically contaminated region extending at least ∼110 nm into the SiC, in stark contrast to non-magnetic contacts such as Ti and Al. Moreover, cross-sectional cathodoluminescence measurements on samples with high defect density demonstrate a suppressed quartet-state luminescence from the VSi up to 500 nm beneath the Ni contact. This drastic influence on the defect's magnetic environment is accompanied by the appearance of a signature consistent with photoluminescence from the spin-doublet state of VSi under the Ni layer, which was absent in other material stacks. These results establish that standard device configurations can drive quantum defects into unwanted charge and spin configurations, underscoring the necessity of precise design to preserve quantum-grade spin environments in semiconductor devices."

The listing abstract matches.

## 3. Figures and tables
- Fig. 1 (p. 3): ODMR, 100 nm Ti/Al/Pd/Ni, 1e16 box. A, B peaks 0.13 % at 70 MHz; C noise ±0.02 %; D noise ±0.1-0.2 %. E PL: Al 0.27, Ti 0.11, Pd 0.035, Ni ~0 mV (±0.005). G FWHM: Ti 18.3, Al 17.7 MHz.
- Table I (p. 3): linewidths; barriers 1.45, 0.72, 2.20, 1.88 eV.
- Fig. 2 (p. 4): A diamagnetic fraction vs mean depth; panel label says 0.5 mT, caption says 10 mT. At 106-120 nm: Ni 0.027, Pd 0.04, Ti 0.04 (±0.01). B FFT: Ni 20 keV 110 nm, Pd 20 keV 94 nm, Ti 16 keV 83 nm.
- Fig. 3 (p. 5): CL V1' depth profiles, 80 K. At 0.04 µm: Ti 1.54, Al 1.14, Pd 0.46, Ni 0.38, none 0.24. At 0.5: 1.26, 1.34, 0.59, 0.78, 0.30. At 1.0: 1.24, 1.39, 0.71, 0.93, 0.35 (±0.02).
- Fig. 4 (p. 6): A band bending; B bright-state occupation (half points: Al 65, Ti 460, Ni 650 nm; Pd 105-765 nm); C PL 1704-1714 nm, Off, Ni, Ti, normalised.
- Fig. S1 SRIM; S2 samples; S3 muon stopping; S4 CL processing; S5 geometry; S6 CV/IV; Table S1; S7 ODMR/PL for 16 samples (p. 17); S8 linewidths (p. 18); S9 muon FFTs (p. 19); S10 high-density simulation (p. 20); S11 divacancy PL (p. 21).
- Eqs. S1-S3: muon fit functions.

## 4. Methods
- Samples by set: PL/ODMR n-type epi 2.8e15 cm-3, He box ~600 nm, 1e14 (I) and 1e16 (II) cm-3, annealed 300 °C, Al/Ti/Ni/Pd at 20 and 100 nm (S1.A.1; S7 shows 16). LE-µSR: 1.8 MeV protons 1e14 cm-2, 20 nm Ni, Pd, Ti (no Al). CL and IR PL: epi 1e15, He box 1.3 µm, 5e15 (A) and 5e16 (B), 100 nm Au/Ti/Ni/Al/Pd stripes, unannealed; which of A or B is shown is given as 5e15 in the text. CV/IV: unimplanted companions.
- Abstract speaks of "samples with high defect density" for CL; main text gives 5e15.
- ODMR: 808 nm, backside, 850 nm long-pass, lock-in. CL: 80 K, 10 kV, ~1 nA. IR PL: 852 nm, 20 mW, 3.6 K, InGaAs. Simulation: in-house Poisson solver, 80 K, equilibrium.
- Not stated: number of devices per condition; uncertainties on CL and muon values; ODMR RF power and integration time; CL background definition beyond Fig. S4B; IR PL filters and integration time.

## 5. Supplementary material
Included in the PDF (pp. 12-21). Nothing referred to is missing.

## 6. Data and code availability
"All data needed to evaluate the conclusions in the paper are present in the paper and/or the Supplementary Materials. Source data are provided with this paper." No repository; no source-data files on the listing. CL script "can be shared upon request".

## 7. Headline claims
Ni quenches quartet emission and perturbs the spin state (abstract, tier 3); Ni ODMR/PL suppressed (p. 2, tier 2); ≥110 nm contaminated region (tier 2); contrast with Ti and Al (tier 2); CL suppression to 500 nm (tier 2); 1708 nm doublet line (tier 3); Ni drives VSi to doublet (tier 3); cause is Ni magnetisation (tier 3); devices drive unwanted charge and spin states (tier 3).

## 8. Open questions
- Q-1 (p. 3) Can a resonance of normal contrast be seen in the Ni noise?
- Q-2 (pp. 17-18) Why do Pd 20 nm show and Ti 20 nm lack ODMR?
- Q-3 (p. 4) Was Fig. 2A taken at 0.5 or 10 mT?
- Q-4 (p. 4) Is the fluence unit cm-3 in the Fig. 2 caption meant as cm-2?
- Q-5 (p. 6) Is the 1708 nm feature reproducible and distinct from laser-order structure?
- Q-6 (p. 5) How does "quenched" square with the uncontacted control being lower?
- Q-7 (pp. 3, 18) Which linewidths are right?
- Q-8 (p. 19) Muonium lines at 9.8/11 MHz at a nominal 0.5 mT: is the field as stated?
- Q-9 (p. 13) Al was not measured by LE-µSR; what supports the abstract's Al comparison?
No text addressed to reviewers or AI systems was found.
