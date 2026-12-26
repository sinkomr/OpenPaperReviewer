# Extraction

## 1. Bibliographic header

- Title: 200 GHz Band Heterodyne Mixer Based on a Series-Connected Array of SIS Junctions for Radio Telescope and Atmospheric Radiometer
- Authors as printed: Taku Nakajima, Chihaya Kato, Tomofumi Yamaguchi, Gemma Mizoguchi, Yumi Fujii, Naoki Akiyama, Kouta Zengyou, Ryusei Yoshimura, Kazuji Suzuki, Akira Mizuno, Yasunori Fujii, Shohei Ezaki, Akihira Miyachi, Takafumi Kojima, Wenlei Shan, Yoshinori Uzawa
- Venue: arXiv astro-ph.IM; the listing says accepted for publication in Publications of the Astronomical Society of Japan
- Identifier: arXiv:2612.13197, version v1 (8 Dec 2026), 9 pages; publicly available
- Notices: none found on the arXiv abstract page (https://arxiv.org/abs/2612.13197v1); no published version or DOI was available to check

## 2. Abstract (verbatim)

"A wideband and wide dynamic range heterodyne mixer receiver operating in the 200 GHz band was developed using a series-connected array of superconductor-insulator-superconductor (SIS) junctions, a multi-stage microstrip line (MSL), and a coplanar waveguide (CPW) impedance-matching circuit. The measured receiver noise temperature in the double-sideband mode, with an intermediate frequency range of 4–12 GHz, was below ∼50 K for the target local oscillator (LO) frequency range of 192—238 GHz, and below ∼100 K for the standard WR-4 waveguide range of 170–260 GHz. The minimum noise temperature was approximately 25 K at around 225 GHz, which is the most commonly used LO frequency for observing isotopologues carbon monoxide emission lines (12CO, 13CO, and C18O; J = 2–1). The saturation level of the four-array junction mixer, corresponding to the input signal power, was measured using a newly developed gain compression measurement system based on the variable-load temperature method. The gain compression for 298 K blackbody radiation at an LO frequency of 225 GHz was estimated to be 1.0±0.5%, which agrees with theoretical predictions. The newly developed SIS mixer was installed on a millimeter-wave atmospheric radiometer at Syowa Station, Antarctica, where it successfully detected multiple molecular emission lines in the 200 GHz band simultaneously."

The listing abstract has the same text (dashes aside).

## 3. Figures, tables and equations

- Fig. 1 (p. 2): chip layout; probe feed impedance on a Smith chart normalized to 90 Ω, 160–270 GHz.
- Fig. 2 (p. 3): micrograph, SEM of junction array (7.5 µm spacings), circuit model with TR0–TR4.
- Table 1 (p. 4): line lengths. TR1 14.98°/33.75 µm → 11.09°/24.98 µm; TR2 60.76°/88.95 µm unchanged; TR3 23.60°/53.16 µm → 18.40°/41.46 µm; TR4 11.85°/17.35 µm unchanged.
- Fig. 3 (p. 4): embedding impedances; simulated coupling. The 4J curve rises from ≈57 % at 160 GHz to ≈100 % above ≈210 GHz; PCTJ ≈15 % at 160 GHz, peak ≈94 % near 228 GHz, ≈63 % at 270 GHz (±3 %).
- Eqs. (1)–(2) (p. 4): load temperature T = 77 cos²Ψ + 298 sin²Ψ, Ψ = arctan[sin θ/(cos θ cos φ)], φ = 45°.
- Fig. 4 (p. 5): block diagram of the compression set-up.
- Fig. 5 (p. 5): ideal (77 to ≈296 K) and estimated real (91.1 to 283.3 K) load temperature against wire-grid angle.
- Fig. 6 (p. 5): photograph. Hot load below the grid, cold load on the straight axis.
- Fig. 7 (p. 6): DSB Trx against LO frequency, 160–270 GHz, for five 4J mixers (#02, #03, #06 of 1.6 µm; #04, #05 of 1.7 µm), a simulation, and the average and range of seven PCTJ mixers. Read at 350 dpi, ±3 K: #02 ≈72 K at 192 GHz, ≈55 K at 206 and 213 GHz, ≈66 K at 228 and 234 GHz, ≈61 K at 239 GHz, ≈124 K at 267 GHz; #05 ≈85 K at 180 GHz, ≈61 K at 190 GHz; #06 ≈50 K at 192 GHz, ≈29 K at 222 GHz; #04 ≈46 K at 192 GHz, minimum ≈22 K at 222 GHz; #03 33–46 K, 219–243 GHz only. Simulation ≈16–18 K from 200 to 260 GHz.
- Fig. 8 (p. 6): IF power against load temperature for a PCTJ mixer, one point at 298 K; caption quotes 1.8 % compression.
- Fig. 9 (p. 7): compression against conversion gain. Curves PCTJ (100 %), PCTJ (62 %), 4J (100 %), 4J (81 %). Points: PCTJ (−7.8 dB, 1.3 %), (−4.7, 2.5), (−3.9, 2.9); 4J (−8.5, 0.6 ± 1.3), (−7.2, 0.8 ± 0.5), (−5.0, 1.0 ± 0.5); other bars ±0.5 (read ±0.1 %, ±0.1 dB). Points were shifted horizontally to fit the curves (p. 7).
- Fig. 10 (p. 7): photographs of the radiometer, mixer block and cold stage.
- Fig. 11 (p. 8): spectrum of 3 Sept 2022, 6 h. Two O3 lines (≈22 K and ≈27 K peaks), NO hyperfine components in the inset (≈0.12–0.15 K), a CO spike; no visible feature at the HO2 and NO2 markers.

## 4. Methods

- Samples: "six individual mixers using the newly developed array junction devices (N = 4)... two different SIS junction sizes: 1.6 and 1.7 µm" (Fig. 7 caption, p. 6); the legend and alt text give five. "PCTJ devices were measured independently in seven mixers" (p. 6). Abstract: "the four-array junction mixer". Conclusions: "series-connected array of SIS junction devices". Application: "two mixers based on this design" (p. 7). Figures with data: Fig. 7 (five 4J, seven PCTJ pooled), Fig. 8 (one PCTJ), Fig. 9 (one or more 4J and PCTJ, not identified), Fig. 11 (not identified).
- Design tools: HFSS, Genesys, SISMA. Jc = 3.9 kA/cm², ωRC = 3.1 at 237.5 GHz, junction size 1.6 µm, Rn = 20.73 Ω, Cj = 0.132 pF (p. 3).
- Noise: Y-factor method with a power meter, 4–12 GHz IF (p. 5).
- Compression: 4.2 K mixer, ∼50 MHz IF band-pass filter, power meter, rotating wire grid; linear fit to low-temperature data ("e.g., < 150 K"), compression from the 298 K point taken with a hot load in front of the horn (p. 6–7).
- Conversion gain: system gain (Y factor) minus IF gain (shot noise), then shifted to fit the curves (p. 7).
- Error bars in Fig. 9: standard deviation of repeated measurements.

Left unstated: load temperatures and radiation-temperature convention for Trx; uncertainty of Trx; which devices, sizes and bias/LO settings were used for Fig. 9 and in Antarctica; number of repeats; the size of the horizontal shift and whether it is common to both mixers; the fit window actually used; the centre of the IF filter; uncertainty of the 91.1 and 283.3 K values; the compression equation used and how the 62 % and 81 % enter it.

## 5. Supplementary material

None supplied and none referred to. The listing shows no ancillary files.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Wideband mixer built from a series array with a multi-stage MSL/CPW circuit (abstract; tier 2).
2. Trx below ∼50 K over 192–238 GHz (abstract; tier 2).
3. Trx below ∼100 K over 170–260 GHz (abstract; tier 2).
4. Minimum ≈25 K near 225 GHz (abstract; tier 2).
5. Compression 1.0 ± 0.5 % at 298 K, 225 GHz (abstract; tier 2).
6. Agreement with theory (abstract; tier 2).
7. New variable-load compression system (abstract, conclusions; tier 1).
8. Trx within 3–5 times the quantum limit; below 50 K in 200–239 GHz and 75 K in 165–250 GHz (conclusions; tier 2).
9. Compression about 2.5 times lower than the PCTJ (results, conclusions; tier 2).
10. Multiple lines detected in Antarctica (abstract; tier 1).

## 8. Open questions

- Q-1 (p. 6): Which values does the "below 50 K" statement refer to, when some plotted mixers exceed it?
- Q-2 (p. 6): The caption says six mixers; where is the sixth?
- Q-3 (p. 6–7): Does the caption's 1.8 % follow from the fit window described in the text?
- Q-4 (p. 6): Do the wire-grid data themselves show curvature, or only the separately taken 298 K point?
- Q-5 (p. 7): How large is the horizontal shift in Fig. 9, and is it the same for both mixers?
- Q-6 (p. 2, 7): Is the PCTJ a two-junction series device, when earlier descriptions call it parallel-connected?
- Q-7 (p. 3–4): Do the TR3 corrections in Table 1 match the stated 4–5 µm per end?
- Q-8 (p. 7): How were 62 % and 81 % obtained, and do the dashed curves scale with them?
- Q-9 (p. 6): Can a downward frequency shift raise Trx at the high end where the simulation is flat?
- No text addressed to a reviewer or an AI system was found.
