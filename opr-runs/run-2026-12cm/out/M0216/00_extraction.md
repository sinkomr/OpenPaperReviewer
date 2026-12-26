# Phase 0: Extraction

## 1. Bibliographic header

- Title: Impact of gate stacks on 2D electron transport and electrostatic stability in Si/SiGe heterostructures
- Authors as printed: Alberto Mistroni, Yi-Xian Wu, Yuji Yamamoto, Henriette Tetzner, Oksana Fursenko, Costanza Lucia Manganelli, Marvin H. Zoellner, Giovanni Capellini, Michele Virgilio, Damiano Marian, Dominique Bougeard, Marco Lisker, Felix Reichmann
- Preprint: arXiv:2612.18344v1 (cond-mat.mes-hall), submitted 11 Dec 2026; 17 pages, 6 figures. Publicly available. Version reviewed: v1.
- Notices: none shown on the arXiv abstract page (opened in this run). No ancillary files listed. No published version found.

## 2. Abstract (verbatim)

"The gate stack is a critical component of semiconductor quantum devices, as its materials and interface properties directly affect electrostatic control, charge noise, and device stability that can ultimately influence qubit performance. Here, we investigate through magnetotransport measurements the impact of gate dielectric material, deposition process and Si cap terminations on Si/SiGe heterostructures fabricated using approaches compatible with scalable, industrial processing of quantum devices. We first show that the oxide deposition technique affects the consumption of the crystalline Si cap: high-density plasma (HDP) deposition promotes more complete cap removal, whereas atomic layer deposition (ALD) provides improved thickness control for the thin oxide layers required in quantum devices but results in substantially less cap consumption. Although the presence of a residual crystalline Si cap (2-5 nm) has no measurable effect on the mobility or percolation density of the buried 2DEG at 1.5 K, it promotes surface-channel formation and introduces pronounced gate voltage hysteresis. In contrast, the device with fully consumed Si cap exhibits no detectable parallel surface conduction even at substantially higher gate voltages and significantly reduced hysteresis, potentially offering improved device stability during gate voltage excursions. We compare HDP SiO2 , ALD SiO2 , and ALD Al2 O3 using low-temperature transport measurements. At both 1.5 K and 300 mK, ALD Al2 O3 exhibits lower carrier mobility and a stronger remote Coulomb scattering contribution than ALD SiO2 . The percolation density remains temperature independent for ALD SiO2 , whereas it decreases markedly for ALD Al2 O3 , from a higher value at 1.5 K to one comparable to ALD SiO2 at 300 mK. These results highlight the technological and device-performance trade-offs between oxide thickness control, Si cap thinning, electrostatic stability, and low-temperature transport properties in gate stack fabrication for Si/SiGe quantum devices."

The arXiv listing abstract matches apart from typography and omits the last sentence ("These results highlight ... quantum devices.").

## 3. Figures and tables

- Table 1 (p. 4): wafers. A1 0 nm, SiO2 HDP; A2 < 2 nm, SiO2 HDP; A3 < 5 nm, SiO2 HDP; B < 2 nm, SiO2 ALD; C < 2 nm, Al2O3 ALD. Cap values "determined from analysis of the STEM images".
- Fig. 1 (p. 4): (a) device schematic, layer labels include "12 nm" at the top of the stack; (b) STEM/EDX of A1-A3; (c) schematic interface composition with A1/A2/A3 interface positions.
- Fig. 2 (p. 7), 1.5 K, A1-A3: (a) n(VG - VG0): A1 saturates near 5.6e11 cm^-2; A2 collapses at about 0.50 V from 5.3 to 2.5e11; A3 collapses at about 0.21 V from 2.4 to about 1.2 then 0.8e11. (b) Schroedinger-Poisson band profiles (no gate voltages or onset values given). (c) mu(n): plateau about 4.2e5 cm^2/Vs for A1, A2; A3 data only from 0.95 to 2.3e11; at n = 1e11 A3 lies below A1 and A2. (d) percolation fits; vertical asymptotes read from the 450 dpi crop: np = 0.64 (A1), 0.62 (A2), 0.79 (A3) e11 cm^-2, each +/- 0.02. No np numbers are printed. The A1/A2 fit curves end near 1.5e11; the A3 curve runs to 2.2e11.
- Fig. 3 (p. 8), 1.5 K QHE: A1 at about 0.65 V and 3 V (a, b) nearly equal; A2 below and above collapse (c, d) and at 2 V (e), where rho_xy falls well below the reference.
- Fig. 4 (p. 9), 1.5 K: (a-c) sweep sequences, A1 and A2; (d, e) ladder test: Delta V_thr reaches 0.21 V (A1, at 0.53 V, still rising) and 0.37 V (A2, saturated by 0.40 V); at 0.32 V A1 is about 0.02 V and A2 about 0.33 V; (f) time traces.
- Fig. 5 (p. 11), 1.5 K, wafers A1, B, C: (a) relative oxide thickness, 21 points: A1 -0.5 to +0.7 nm, B and C about +/- 0.1 nm. (b) median mu(n) and IQR. (c) mu_max; (d) np. Dots in (d), read from a 450 dpi crop (+/- 0.005e11): A1 0.543, 0.587, 0.599, 0.600, 0.698 (five); B 0.666, 0.671, 0.685, 0.689, 0.705, 0.715, 0.756 (seven); C 0.617, 0.674, 0.716, 0.809, 0.827 (five). The caption states 4, 6 and 5 devices.
- Fig. 6 (p. 12): caption: "two devices fabricated with HDP SiO2 and ALD Al2O3" (legend: A1 and C). (a) mu(n) at 1.5 and 0.3 K. (b, c) Dingle plots and insets, n = 6e11, 0.3 K; printed tau_q = 2.61 ps (A1), 1.28 ps (C). Least-squares slope of the digitised markers: tau_q = 2.14 ps (b), 1.31 ps (c); extrapolated intercepts 3.6 and 6.6. The dashed envelope in the inset of (b) follows 4 chi exp(-pi/(omega_c tau_q)) with tau_q = 2.62-2.65 ps (intercept 1.36-1.39). (d, e) np(1/T): A1 about 5.5e10 at all five temperatures; C 6.14, 5.41, 5.15, 5.07, 5.00e10 (+/- 0.03) from 1.5 to 0.3 K.
- Eqs. 1, 2 (p. 5): SdH amplitude 4 rho0 chi_T exp(-pi/(omega_c tau_q)), m* = 0.19 me.
- Values in text: alpha = -0.1 (SiO2), 0.41 (Al2O3), 4.5-5.5e11 (p. 12); Dingle ratios 35.5 and 17 (p. 13); activation energy 184 ueV (p. 13).

## 4. Methods

- Growth: RPCVD, 200 mm Si(100); graded buffer to x = 0.33; 2.7 um Si0.67Ge0.33; CMP; 100 nm bottom barrier; 8 nm Si QW; 38 nm top barrier; 6 nm epitaxial Si cap (p. 3).
- Devices: Hall bars, P-implanted contacts, 700 C RTA; gate dielectric nominal 10 nm: HDP SiO2 (SiH4/O2, below 300 C) for A1-A3; PE-ALD SiO2 (BDEAS, H2O, 300 C) for B; ALD Al2O3 (TMA, H2O, 300 C) for C; TiN gate (p. 3).
- Simulation: Schroedinger-Poisson with STEM-derived Ge profiles; "see supporting information" (p. 3, 5).
- Transport: TeslatronPT (1.5 K) and Kiutra (300 mK) cryostats; 17 Hz lock-in through 1 Mohm; Hall sweeps to 300 mT; gate ladder with 120 s holds, 25 nA threshold; SdH background from envelope mean; ellipsometry (p. 5).
- Sample lists: Table 1 and p. 5-6 give wafers A1, A2, A3, B, C. Figs. 2-4 show one device per wafer (A1-A3; A1, A2). Fig. 5 shows A1, B, C. Fig. 6 shows one A1 and one C device. The abstract names "HDP SiO2, ALD SiO2, and ALD Al2O3" at "1.5 K and 300 mK"; the conclusions say "SiO2" and "ALD devices".
- Not stated: what differed between the A1, A2 and A3 cap treatments; percolation exponent, fit form details and density window; uncertainties on np, mu, alpha, tau_q, activation energy; how devices were chosen for Figs. 2-4 and 6 ("randomly selected" for Fig. 5); gate-voltage history and cooldown order for the temperature series; electron-temperature check at 300 mK; excitation amplitude; Schroedinger-Poisson boundary conditions and onset voltages.

## 5. Supplementary material

Referred to as "Supporting.pdf" (p. 14): interface profile extraction, STEM/EDX of the ALD samples, extended gate-ladder results. Not supplied; no arXiv ancillary files; no published version to fetch it from. Not available.

## 6. Data and code availability

Data "available from the corresponding author upon request"; no code statement.

## 7. Headline claims

1. HDP consumes more Si cap than ALD (abstract; conclusions). Tier 2.
2. ALD/HDP thickness control (abstract). Tier 1.
3. A residual cap of 2-5 nm has no measurable effect on mobility or percolation density at 1.5 K (abstract; conclusions). Tier 2.
4. The residual cap promotes surface-channel formation and gate hysteresis (abstract). Tier 2.
5. The fully consumed cap gives no detectable surface conduction and much less hysteresis (abstract). Tier 2.
6. Al2O3 has lower mobility and more remote Coulomb scattering than ALD SiO2 at 1.5 K and 300 mK (abstract). Tier 2.
7. np is temperature independent for ALD SiO2 (abstract). Tier 2.
8. np of ALD Al2O3 falls on cooling to a value comparable to SiO2 (abstract; conclusions). Tier 2.

## 8. Open questions

- Q-1 (p. 6, Fig. 2d): Is the A3 percolation density comparable with A1 and A2?
- Q-2 (p. 1, 12-13, Fig. 6): Where are the ALD SiO2 data at 300 mK?
- Q-3 (p. 11-13): Is the C device of Fig. 6 representative of wafer C (6.14e10 at 1.5 K against 6.2-8.3e10 in Fig. 5d)?
- Q-4 (Fig. 5): Do the device counts match the caption?
- Q-5 (Fig. 6b): Does the marker slope give the printed tau_q?
- Q-6 (p. 3, 10): What set the different cap thicknesses of A1-A3, all HDP?
- Q-7 (p. 8): Where are the simulated onset voltages?
- Q-8 (p. 8): What "observed mobility enhancement" after the density collapse is meant?
- Q-9 (p. 10-11): Text cites Fig. 4(a), 4(b-d) for what are Fig. 5 panels, and Fig. 2(c), 2(d) for Fig. 2(b) (p. 6).
- Q-10 (p. 12): Fig. 6 caption reads "1.5 K <= T <= 0.3 K".
- Q-11 (p. 3, Fig. 1a): Is the oxide 10 nm or 12 nm?

No text addressed to a reviewer or an AI system was found.
