# Phase 0: Extraction

## 1. Bibliographic header

- Title: Limits on Sub-GeV Dark Matter–Nucleus Electromagnetic Interactions with the BULLKID detector operated on surface
- Authors as printed: A. Acevedo-Rentería, L. E. Ardila-Perez, L. Bandiera, C. Bonomo, J. Brunetti, G. Bruni, M. Calvo, M. Cappelli, R. Caravita, F. Carillo, F. Cescato, U. Chowdhury, D. A. Crovo, A. Cruciani, W. D'Ambrogio, A. D'Addabbo, M. De Lucia, G. Del Castello, M. del Gallo Roccagiovine, D. Delicato, F. Ferraro, M. Folcarelli, S. Fu, R. Gartmann, M. Grassi, V. Guidi, D. Helis, T. Lari, L. Malagutti, A. Mazzolari, A. Monfardini, T. Muscheid, D. Nicolò, F. Paolucci, D. Pasciuto, L. Pesce, C. Puglia, D. Quaranta, C. M. A. Roda, S. Roddaro, M. Romagnoni, G. Signorelli, F. Simon, G. Spina, A. Tartari, E. Vázquez-Jáuregui, M. Vignati, K. Zhao
- Venue: arXiv preprint (hep-ex), arXiv:2612.24765v1, dated 15 December 2026; public
- Notices: none shown on the arXiv abstract page, opened in this run (only v1; comment "7 pages, 3 figures").

## 2. Abstract

"Constraints on electromagnetic dark matter properties are derived using data collected with the BULLKID cryogenic silicon detector prototype operated on surface at the Sapienza University of Rome. The detector combines a highly segmented monolithic silicon target with phonon-mediated kinetic inductance detectors, reaching an energy threshold of 155 eV. From an exposure of (3.79 ± 0.04) g · days, upper limits at 90% confidence level are derived for anapole, magnetic dipole, electric dipole, millicharge, and charge-radius interactions within a non-relativistic effective field theory framework. To our knowledge, these are the first constraints on photon-mediated dark matter–nucleus interactions from a silicon target, from a detector operated above ground, and directly derived from acquired experimental data down to 0.55 GeV/c2 masses."

## 3. Figures, tables, equations

- Eq. 1-3 (pp. 2-3): operator sum; Lagrangian; coefficients c1, c4, c5, c6, c8, c9, c11.
- Fig. 1 (p. 3): photographs and resonator map; two main dice (47, 49), 15-die veto cluster.
- Filter equation (p. 4): multi-channel matched filter, M = 15.
- Fig. 2 (p. 4): data and simulation, 0.155-2 keV; 25 eV data bins. Read from the vector paths: 73 data points, each an integer count times about 1.06 x 10^4 DRU (= 1/(0.025 keV x 3.79e-3 kg d)); 819 events in all; first bin 120 counts (1.27 x 10^6 DRU); 0.6-2 keV mean (6.1 ± 0.3) x 10^4; 0.155-0.6 keV mean 2.9 x 10^5. Simulation mean about 8 x 10^4.
- Caption and text values: (6.8 ± 0.4 ± 0.1) x 10^4 DRU above 600 eV; first bin after noise subtraction (3.0 ± 0.8) x 10^6 and (-0.5 ± 0.6) x 10^6 DRU (p. 4).
- Eqs. 4-5 (p. 5): expected events, with E the exposure before efficiency corrections.
- Fig. 3 (p. 6): limits for five interactions. Read from the vector curves (uncertainty about 5%): at 1 GeV/c2 CA 4.5, mu 2.3e-5, d 1.2e-5, eps 1.3e-7, b 4.0e-3; at 0.55 GeV/c2 CA 1.4e2, mu 3.4e-4, d 2.2e-4, eps 1.3e-6, b 9.9e-2. DEAP-3600 ends near 14 GeV/c2, PandaX-4T near 5, PICO-60 near 2.7, DarkSide-50 recast near 0.6-0.72, CRESST-III recast (anapole) near 0.45.

## 4. Methods

- Sample: one BULLKID prototype, 60 dice of 0.34 g (p. 3). Data shown: the two main dice combined (0.68 g). The abstract and conclusions name "the BULLKID cryogenic silicon detector prototype"; the measurement section names the 15-die cluster and two main dice (p. 4).
- About 20 mK, dry dilution refrigerator, single feedline (pp. 3-4); lead shields inside and outside.
- 290 live hours (p. 4). Multi-channel matched filter; calibration from lead X and gamma lines (p. 4).
- Resolution (31.25 ± 0.05) and (30.95 ± 0.05) eV; threshold 155 eV (p. 4).
- Cut efficiency about 50% from LED pulses; noise from negative triggers subtracted; exposure (3.79 ± 0.04) g d (p. 4).
- Geant4 simulation of gamma, muon, neutron, 210Pb backgrounds (pp. 4-5).
- Halo: 0.3 GeV/cm3, vesc 544, vE 249, v0 238 km/s; WIMpy; 28Si; dmdd cross-check (pp. 2-3).
- Optimum interval, 90% CL, unbinned, all events as candidates (p. 5).

Left unstated: energy-scale uncertainty; trigger efficiency and efficiency versus energy; selection cuts under the new filter; number of events subtracted as noise and whether the limit uses them; event list; previous per-die resolution.

## 5. Supplementary material

None supplied; the text refers to none. No ancillary files are listed.

## 6. Data and code availability

No statement.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Limits at 90% CL on five interactions (values at 1 GeV/c2) | Abstract, Results | 2 |
| Limits extend to 0.55 GeV/c2 | Abstract, Results, Conclusions | 2 |
| Energy threshold 155 eV | Abstract | 2 |
| Exposure (3.79 ± 0.04) g d | Abstract | 1 |
| First silicon-target constraints | Abstract, Fig. 3 | 2 |
| First from a detector above ground | Abstract, Results | 2 |
| First directly from data down to 0.55 GeV/c2 | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 4): Is the trigger efficiency at 155 eV measured?
- Q-2 (p. 4): Why do the two dice differ in the first bin after noise subtraction?
- Q-3 (p. 4): What is the energy-scale uncertainty?
- Q-4 (p. 4): Does the spectrum of Fig. 2 have the quoted 6.8 x 10^4 level?
- Q-5 (pp. 4-5): Is the limit computed from subtracted or unsubtracted events?
- Q-6 (p. 5): Which exposure and efficiency enter Eq. 4?
- Q-7 (p. 1): Did earlier work bound these interactions with silicon data?
- Q-8 (p. 5): Does overburden or Earth shadowing matter at these couplings?
- Q-9 (ref. list): [40] has no volume; CRESST-III data behind the Fig. 3 recast carry no reference of their own.

No text addressed to a reviewer or an AI system was found.
