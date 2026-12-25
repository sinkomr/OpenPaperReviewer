# Extraction

## 1. Bibliographic header

- Title: Highly uniform first-electron position in qubit arrays fabricated on dedicated QSOI® 300mm commercial platform
- Authors as printed: Johan Pelloux-Prayer, Elise Prin, Giselle A. Elbaz, Pierre-Louis Julliard, Amaryllis Comiti, Clément Nguyen, Sylvain Martin, Patrick Torresani, Renan Lethiecq, Carlos Augusto Suarez Segovia, Franck Arnaud, Etienne Nowak, Tristan Meunier, Bruna Cardoso Paz
- arXiv:2609.20043v1 [cond-mat.mes-hall], 17 Sep 2026. Public preprint, 5 pages.
- Notices: none found on https://arxiv.org/abs/2609.20043v1 (only v1 listed; no comments, journal reference or ancillary files).

## 2. Abstract (verbatim)

"We report progress toward the development of a quantum silicon-on-insulator (QSOI®) technology compatible with 300mm CMOS fabrication and adapted from the 28nm Fully-Depleted SOI (28nm FD-SOI) platform for scalable quantum computing. We compare quantum devices fabricated with standard 28nm FD-SOI and QSOI® technologies, and show striking improvements of room temperature electrostatic properties of the individual device. Moreover, the QSOI® technology has significantly reduced the device variability and the dispersion of device properties at the wafer level. Transistor metrics are reproduced by TCAD simulations showing that the electrostatics of the devices behave as expected for QSOI® technology. Wafer-scale measurements at sub-2K show reproducible quantum dots down to the few-electron regime with 69% yield for successful charge detection of the first electron and a dispersion of the first electron position of ±35mV over 377 quantum dots. These results establish QSOI® as a promising platform for CMOS-compatible quantum device co-integration."

The listing abstract is the same.

## 3. Figures

- Fig. 1 (p. 1): schematic of the array: access gates AG, plungers G, W-via barriers B, back gate. Stated not to scale.
- Fig. 2a (p. 3): Id-Vg, all plungers swept, VDS = 50 mV, BG = 0 V, 28 dies. QSOI curves cluster; turn-on about -0.3 to 0.3 V. FD-SOI curves (about 13 distinguishable, not 28) pass 1e-8 A between about -0.8 and -0.2 V (±0.05), at lower gate voltage than QSOI (about 0.0 to 0.3 V).
- Fig. 2b: VTH box plots vs back gate 0, 1, 2 V. Medians read ±0.05 V: FD-SOI +0.73, -0.72, -0.93 V; QSOI +0.02, -0.37, -0.67 V. FD-SOI box at BG = 2 V has its lower edge on its lower whisker (about -1.31 V). Fit labels -1012.6 and -347.0 mV/V.
- Fig. 2c: VTH vs barrier vias -2 to 2 V (FD-SOI only at 0, 1, 2 V). FD-SOI medians about +0.72, +0.14, -0.45 V; QSOI about +0.16 to -0.10 V. Fit labels -490.6 and -64.6 mV/V.
- Fig. 2d: subthreshold swing vs BG. FD-SOI medians about 193 (BG 0), 244 mV/dec (BG 1); no FD-SOI at BG 2. QSOI about 104, 93, 96 mV/dec. Fit slopes 88 and -3 mV/dec/V.
- Fig. 2e: swarm plot of QSOI VTH per gate (AG1, G1B-G3B, G1T-G3T, AG2). Plunger medians about -0.15 to -0.09 V; access gates about -0.4 V; tails up to 0.6 V (plungers), 0.71 V (AG1).
- Fig. 3 (p. 3): linear array with 3 plungers. Left: Id-Vg at 300 K, BG 0, 1, 2 V, TCAD lines vs symbols. Right: VTH vs BG, TCAD 300 K and 10 K vs measured boxes. Read ±0.02 V: 300 K TCAD 0.065, -0.30, -0.55 V vs measured medians 0.03, -0.34, -0.59 V; low T 0.59, 0.03, -0.23 V vs 0.60, 0.06, -0.23 V.
- Fig. 4 (p. 4): SET/QD configuration and one stability diagram, VQD from about -0.03 to 0.25 V, VSET 0.98-1.055 V. Dashed lines at about 0.037, 0.058, 0.080, 0.096 V (±0.002), occupations 0-3.
- Fig. 5 left (p. 4): wafer map of G3T-G3B diagrams. The PDF holds 77 tile images; 4 positions inside the measured area are blank; 81 positions in total. Caption: "Only 4 dies were not measured".
- Fig. 5 right: histogram of first-electron position, bin width about 23.6 mV from about -105 to 131 mV. Bar heights 2, 7, 19, 40, 71, 122, 85, 22, 5, 4 (sum 377). Recomputed from bins: mean 19.7 mV, standard deviation 34.9 mV.
- Fig. 6 (p. 4): DQD under G1B, G2B with SET under G2T, barriers 0 V. a, b: derivative maps, -0.025 to 0.15 V. d: current map 0 to 0.15 V with drawn transition lines: QD1 about 0.026, 0.052, 0.067, 0.079 V; QD2 about 0.016, 0.036, 0.056, 0.074 V (±0.002).
- No tables or numbered equations.

Text values (p. 2): σVTH 385 mV (FD-SOI), 41.1 mV (QSOI); tuning factors -347, -64.6, -1013, -491 mV/V; StS 193 ± 155 vs 104 ± 10 mV/dec; largest difference in internal-plunger median VTH 68.5 mV; matched-pair σ(ΔVTH)/√2 101 mV "over two wafers" (59 mV quoted for [7]). (p. 3-4): 91 dies; 546 stability diagrams "per wafer"; 377/546 = 69%; first-electron position 21 ± 35 mV; VQD -250 to 250 mV; VSET window Vfirst-peak + 75 to + 150 mV.

## 4. Methods

- Samples: linear and bilinear QSOI arrays on 300 mm wafers; 28nm FD-SOI arrays of the same design for comparison. Lists of samples: abstract "over 377 quantum dots"; methods "We probed 7098 and 2615 devices at room and cryogenic temperatures" (p. 2); results: 28 dies per lot (RT MOS, 2x3 bilinear), "two wafers" (matched pair, p. 2), 3-plunger linear array (Fig. 3), 91 dies and 546 diagrams (QD, p. 3-4), 4 dies rejected (Fig. 5); conclusions: no numbers.
- RT: automated probing at 300 K; VDS = 50 mV.
- Cryo: semi-automatic wafer prober; chuck about 900 mK; wafer "estimated to be closer to 2K by the tool supplier". QD regime VDS = 1 mV, "best-performing process split".
- Charge sensing: facing plunger operated as SET; SET window tuned around the first Coulomb peak; second stage DQD maps with SET at maximum dI/dVSET.
- Analysis: "custom algorithms"; TCAD calibrated on micrometre-scale transistors.
- Unstated: process splits and what changed between FD-SOI and QSOI in detail; number of wafers and lots behind each result; VTH and StS extraction criteria; definition of the ± values; first-electron detection criterion (algorithm or by eye); back-gate, barrier and access-gate voltages during the single-QD maps; voltage steps; integration time; lever arms and charging energies; rule for excluding data.

## 5. Supplementary material

None referred to; none supplied.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. QSOI greatly improves transfer characteristics and reduces device-to-device and wafer-level variability relative to 28nm FD-SOI (abstract, IV-A). Tier 2.
2. Reproducible quantum dots down to the few-electron regime (abstract). Tier 2.
3. 69% yield (377/546) of first-electron charge detection (abstract, IV-B). Tier 2.
4. The observed last transition is the first electron (IV-B, Fig. 4). Tier 2.
5. First-electron dispersion ±35 mV over 377 dots (abstract, IV-B). Tier 2.
6. Highly uniform first-electron position; lowest variability observed at wafer scale (title, IV-B). Tier 3.
7. Low disorder and a uniform electrostatic landscape that scalable devices require (conclusions). Tier 3.
8. QSOI is a promising platform (abstract). Tier 1.

## 8. Open questions

- Q-1: Why does Fig. 2b/2c put FD-SOI VTH at +0.7 V at zero bias when Fig. 2a shows FD-SOI conducting at lower voltage than QSOI (p. 3)?
- Q-2: Why does the Fig. 5 map hold 77 diagrams plus 4 blanks when the text says 91 dies (p. 3-4)?
- Q-3: What back-gate and barrier voltages were used for the single-dot maps (p. 3)?
- Q-4: How was the first electron identified and validated (p. 3-4)?
- Q-5: How does 35 mV compare with the addition voltage (about 20 mV in Figs. 4, 6d)?
- Q-6: What does "± 155 mV/dec" denote (p. 2)?
- Q-7: Is the 101 mV matched-pair value consistent with being better than earlier work (p. 2)?
- Q-8: Why does Fig. 2a show fewer FD-SOI curves than 28 dies (p. 3)?
