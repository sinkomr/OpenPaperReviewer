# Extraction

## 1. Bibliographic header

- Title: Neutron Spectroscopy Transformed: Deuterated ZIF-8 and Machine-Learned Potentials Catch Nitrogen Threading Its Gates
- Authors as printed: Jeff Armstrong, Hamish Cavaye, Pankaj Sharma, Matthew E. Potter
- Server and identifier: arXiv:2611.32739v1 [cond-mat.mtrl-sci], submitted 24 Nov 2026; 34 pages; publicly available
- Notices: none found on https://arxiv.org/abs/2611.32739v1 (opened 2026-12-26)

## 2. Abstract (verbatim)

"We report a step change in what inelastic neutron scattering (INS) can reveal, by combining machine-learned interatomic potentials (MLIPs) with deliberate deuteration of the sample. INS's prowess in charting framework and guest motions within porous materials during in situ dosing has historically had one caveat: costly density-functional-theory calculations are a major bottleneck in the speed and depth of analysis. We show that rapid frontier MLIPs remove this bottleneck on both counts, keeping pace with the experiment while bringing a new level of insight. Deuterating the linkers of ZIF-8 pries apart bands that overlap in the hydrogenous framework, and we test four MLIPs against eight stages of nitrogen dosing at 77 K. On loading, a previously unobserved band appears at 270 cm−1 and grows gradually through the dosing series. The simulations trace it to single N2 molecules threaded end-on through four-ring windows, each turning its ring of linkers and propping the window open, and unbiased dynamics catch molecules threading into the windows on their own, finding a free-energy trap that crowding stabilizes. This is the first vibrational signature of the threaded state and, crucially, its intensity directly counts the threading over the slow, macroscopic timescale of gas uptake, in situ. More broadly, the simulations explain how each framework band responds to its guests, establishing MLIP-assisted inelastic neutron scattering as a route to mechanism, not just assignment."

The listing abstract matches.

## 3. Figures and tables

- Fig. 1 (p. 3): (a) manifold pressure for six doses (fills 251, 256, 210, 150, 155, 180 mbar); doses 5 and 6 run to about 75 and 83 min and end at 7.8 and 27.6 mbar. (b) cumulative apparent uptake 10.7, 21.5, 30.4, 36.6, 43.0, 49.5 N2 per cell. (c) spectra, empty to about 700 mbar; at 700 mbar the component near 270 cm−1 is the strongest feature of the 238–300 cm−1 region and the 250 cm−1 band is a weak shoulder. (d) band shifts; 283 cm−1 band −3.3 cm−1 at 700 mbar, others +6.1, +7.6, +10.3 (Table S4).
- Fig. 2 (p. 5): four MLIPs and DFT (empty) against experiment; loaded models at 50 N2 against the 700 mbar state. In d the experimental doublet near 558 and 576 cm−1 (read from the panel, ±3) appears as one broad peak near 570 cm−1 in uMOF-MH and both r2SCAN models; UMA-D4rev has two peaks near 575 and 600 cm−1.
- Fig. 3 (p. 6): (a) eigenvectors and motion character; (b) shift split into dynamic, guest-contact and framework terms at 50 N2; (c) framework term of the 283 cm−1 band against Zn–N length.
- Fig. 4 (p. 7): (a) mean linker angle about 10° up to 30 N2, 14° at 43 (up to 20° in MD-framework cells), 17–26° at 50, 35° at 55. (b) per-linker share of the 270 cm−1 band. (c) 43 N2 spectra with and without a turned ring, with experiment at dose 5.
- Fig. 5 (p. 8): threading at 200 K (a–c); regional densities and MSD (d); umbrella-sampling free energy at 50 and 52 N2 (e).
- Fig. S4 (p. 22): ring means for 42 trajectories; gap 23.1–28.6°.
- Fig. S5 (p. 23): share = 0.091 + 0.408 f; 27 cells; 20 with no turned linker span about 0.06–0.14 (read, ±0.01), 7 with turned linkers.
- Fig. S6, S7 (p. 24): deuterated and hydrogenous spectra; measured hydrogenous data of ref 25.
- Fig. S8–S11 (pp. 25–27): threading/turning evidence. Fig. S9b (p. 26, read at 300 dpi): in three 55 N2 trajectories with six turned rings only 4 (one) or 5 (two) windows hold an N2.
- Fig. S12–S14 (pp. 28–29): window approach, aperture, mobility. Fig. S13f: 69 snapshots of turned but empty windows at 55 N2.
- Fig. S15–S19 (pp. 30–33): threading events, orientation, energy and entropy.
- Table S1: runs per state. Table S2: timings (total 3.3–5.2 h per cell; wall clock 3.7–6.4 h). Table S3: operations. Table S4: band shifts and their split.
- Eq. S1 (p. 15): apparent loading from the manifold pressure drop.

## 4. Methods

- Sample: one, 1.517 g fully deuterated ZIF-8 (0.532 mmol conventional cells), dried at about 120 °C. The abstract says "eight stages"; the text "six steps"; Table S1 lists no nitrogen, doses 1–6 and about 700 mbar (eight). Deuteration level and characterization of the powder are not given.
- INS: TOSCA, dosed at 77 K, measured at 15 ± 2 K; Mantid 6.11; can background subtracted; loaded spectra scaled to the empty one over 200–900 cm−1. A second, longer empty measurement is used for the model comparison.
- Fitting: non-negative Gaussians of shared width on a linear baseline, fitted in dose order from the previous fit; central share A2/(A1+A2+A3) of the 238–300 cm−1 family; bootstrap 0.013–0.023; share 0.068 empty, 0.143 at dose 2.
- Simulations: conventional cell (276 framework atoms), Γ point; uMOF-MH and three UMA models; packing, 30 ps NVT MD at 77 K, full relaxation, finite-difference force constants, AbINS spectra; each model scaled once at the 380 cm−1 band; broadening matched to measured widths.
- Threading: eight unbiased runs at 43/50 N2 and 200/250 K; two events in one 200 K run; umbrella sampling, 27 windows per loading, 50–150 ps.
- Not stated: counting time per state; sample deuteration fraction; uncertainties of the dosing gauge, volume and temperature (stated as not established); any repeat of the dose series.

## 5. Supplementary material

SI (S1–S7, Figs. S1–S19, Tables S1–S4) is in the PDF. Movie S1 is an ancillary file (downloaded, not used as evidence). Nothing referred to is missing.

## 6. Data and code availability

INS data through the ISIS catalogue (RB2610641); structures, force constants, spectra and scripts "available from the authors on reasonable request"; SI S7 says records are not yet publicly deposited.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Step change in what INS reveals | Abstract | 3 |
| MLIPs remove the DFT bottleneck and keep pace | Abstract | 2 |
| Four MLIPs reproduce the spectrum band for band | Intro, p. 2 | 2 |
| New 270 cm−1 band grows with dosing | Abstract | 2 |
| Band traced to threaded N2 that turns its ring | Abstract | 3 |
| Unbiased dynamics show threading | Abstract | 2 |
| Free-energy trap stabilized by crowding | Abstract | 2 |
| First signature of the threaded state | Abstract | 3 |
| Intensity directly counts threading in situ | Abstract | 3 |
| Simulations explain each band's response | Abstract | 2 |

## 8. Open questions

- Q-1: Why does the measured 270 cm−1 share exceed the empty level at dose 2 (21.5 N2) when no simulated ring turns below 41 N2? (pp. 4, 15, 21)
- Q-2: Does the band count threaded molecules where turned rings are not all occupied (55 N2)? (pp. 6, 26)
- Q-3: Does the SI support "extrapolated to 77 K, the balance tips towards the threaded state" at 50 N2? (pp. 9, 32)
- Q-4: Are barriers of 0.13–0.16 eV compatible with rings staying turned on the experimental timescale? (p. 9)
- Q-5: Do doses 5 and 6 show the fastest band growth? (pp. 9, 23)
- Q-6: Does "the framework decides the direction of each shift" agree with Table S4? (pp. 4, 19)
- Q-7: Does "snaps back in all three potentials" hold for UMA-D4rev, with 28.7/29.9° after deletion against a 28.6° threshold? (p. 23)
- Q-8: Is the full pipeline "about an hour"? (pp. 4, 16)
- Q-9: Is the 550/566 cm−1 doublet reproduced in the loaded state? (p. 5)
