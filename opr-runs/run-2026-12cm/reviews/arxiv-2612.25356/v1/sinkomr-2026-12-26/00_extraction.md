# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Electronic Noise Inhibition in Charge-Density-Wave Nanowires
- **Authors (as printed):** Jonas O. Brown, Maedeh Taheri, Subhajit Ghosh, Nicholas R. Sesing, Temitayo Oluwadara, Tina T. Salguero, Roger K. Lake, Alexander A. Balandin
- **Server:** arXiv:2612.25356v1 (listing dated 2026-12-15; 29 pages, 5 figures). Publicly available.
- **Notices:** none found on the arXiv abstract page. No ancillary files.
- Data figures were read from the embedded figure bitmaps (about 1420 px wide, 220 ppi), extracted at native resolution. Marker positions were located by a script; reading uncertainty is about ±2 px (about ±0.02 decade in noise, ±0.01 decade in V/VT).

## 2. Abstract (verbatim)

"We investigate low-frequency electronic noise in nanowire conductors made of four quasi-one-dimensional charge-density-wave materials: NbS3, o-TaS3, NbSe3, and K0.3MoO3. These materials exhibit substantially different charge-density-wave transition temperatures and electronic band structures. We find that the normalized current noise spectral density, SI/I2, decreases strongly as collective transport by the sliding electron–phonon condensate becomes well established (I is the current). In all materials, the noise decreases below its level in the low-bias regime, where electrical transport is due to normal charge carriers. The noise suppression persists with increasing bias over the investigated range, without evidence of saturation. The observation of this effect in all studied materials indicates that noise inhibition is a general characteristic of the established sliding condensate regime rather than a consequence of a particular electronic band structure. We interpret the noise inhibition within a two-channel transport model, in which the increasing collective current reduces the relative contribution of normal-carrier fluctuations, while the spatially correlated dynamics of the sliding electron–phonon condensate suppress intrinsic collective-current noise. These findings suggest that a strongly correlated electron-phonon condensate in charge-density-wave nanowires can be used for low-noise signal transmission in next-generation nanoscale interconnects."

The arXiv listing abstract has the same content (it omits the material names and "(I is the current)").

## 3. Figures, tables and equations

- **Table I (p. 6):** literature CDW parameters. NbS3-II TP0 ≈ 470, TP1 ≈ 360, TP2 = 150 K, 2Δ ~172 meV; o-TaS3 202 K; NbSe3 138/57 K; K0.3MoO3 179 K, qb = 0.748 (100 K), m* ~10^4; (TaSe4)2I 248 K.
- **Fig. 1 (p. 7):** crystal structures, device schematic, AFM image.
- **Fig. 2 (p. 9), NbS3, 300 K, VT = 86 mV:** (a) ρ(T), TP ≈ 354 K, I = 40 µA; (b) I/IN rises to 2.46 at V/VT = 11.5; (c) spectra at 160, 1430, 9050 V/cm; (d) SI/I² vs V/VT: normal band ≈ 1.5e-9 Hz⁻¹; points below it from V/VT ≈ 4.6: 1.1e-9, 5.0e-10, 4.4e-10, 6.9e-10, 3.2e-10, 2.8e-10 at V/VT = 4.6, 6.9, 8.1, 9.2, 10.4, 11.5.
- **Fig. 3 (p. 11), o-TaS3, 150 K, VT = 14.4 mV:** (a) TP ≈ 202 K, I = 1.0 µA; (b) I/IN to 7.82; (d) normal level 2.2e-8; last five points (V/VT ≈ 7.9, 8.5, 9.1, 9.9, 10.6): 5.5, 4.6, 4.3, 4.6, 4.5 e-9 Hz⁻¹.
- **Fig. 4 (p. 12), NbSe3, 100 K, VT = 54 mV:** (b) I/IN maximum 1.20 near V/VT = 7, 1.17 at 14.5; yellow "heating" band from V/VT ≈ 11.4; (d) normal level 2.11e-11; 1.3e-11, 7.9e-12, 6.4e-12, 3.8e-12, 2.8e-12, 2.1e-12 at V/VT = 6.8, 8.2, 9.1, 11.3, 12.9, 14.4.
- **Fig. 5 (p. 14), K0.3MoO3, 120 K, VT = 38 mV:** (b) I/IN to 5.35; (c) spectra at 101, 292, 4630 V/cm; (d) normal level 5.02e-10; low-bias points scatter 3e-10 to 9e-10; band lower edge ≈ 2.6e-10; high-bias points 9.6e-10, 4.5e-10, 3.8e-10, 2.0e-10, 9.3e-11 at V/VT ≈ 10.3, 11.5, 13.1, 16, 18.5; blue shading begins near V/VT ≈ 6.7.
- **Eq. (1) (p. 15):** SI/I² = (IN/I)² SIN/IN² + (IC/I)² SIC/IC².
- **Eq. (2) (p. 16):** IC = ΓC[(V² − VT²)^a + (V − VT)^(2a)] θ(V − VT). No value of a or ΓC is reported.
- **Eq. (3) (p. 17):** normal, ΓC and VT fluctuation terms.
- **Eqs. (4)–(6) (p. 18):** ℱ ≤ (I/IN)².
- **Table II (p. 19):** T, m, crossing V/VT, I/IN at Vmax, ℱ: NbS3 300 K, −0.94±0.27, 4.1, 2.46, 5.3; o-TaS3 150 K, −1.00±0.09, 3.6, 7.82, 5.0; NbSe3 100 K, −2.39±0.02, 5.3, 1.20, 3.3*; K0.3MoO3 120 K, −2.10±0.09, 13, 5.35, 4.8; (TaSe4)2I 180 K, −1.01±0.04, 8.8, 9.90, 4.2 (ref. 30); NbS3-II 300 K, −0.82±0.11, 6.8, 3.40, 4.3 (ref. 30).

## 4. Methods

- **Samples (p. 1, 6, 23):** abstract: nanowires of NbS3, o-TaS3, NbSe3, K0.3MoO3. Methods: channel length × width: NbS3 1 µm × 50 nm, o-TaS3 15 µm × 100 nm, NbSe3 15.2 µm × 264 nm, K0.3MoO3 1.5 µm × 3.73 µm; thicknesses "~10 to 100 nm" (not per device). h-BN capped, Ti/Au (10/80 nm), 300 nm SiO2 on Si. Conclusion: the same four. Figures 2–5 show one device per material. (TaSe4)2I data are from ref. 30.
- **Transport (p. 23):** probe station, ~1e-5 torr; two- and four-probe; differential resistance by numerical differentiation.
- **Noise (p. 23):** load resistor and DC battery divider, low-noise preamplifier, Photon+ analyser; SI = (SV/g²)[(RL + rd)/(RL rd)]²; geometric mean over 4–25 Hz.
- **Threshold (p. 8):** VT where d ln I/d ln V exceeds its low-bias value by more than 3 times its scatter.
- **Left unstated:** absolute currents, resistances and dissipated power of every device; RL; system noise floor and whether it was subtracted; whether the noise measurement was two- or four-terminal; contact resistance values; acquisition time and number of averages; number of devices measured per material and how the shown one was chosen; bias sweep order and repeatability; values of a and ΓC; fit ranges for m; which points define each normal-carrier band.

## 5. Supplementary material

The text refers to "Supporting Information" for crystal preparation, characterization and measurement procedures (pp. 6, 23). It is not in the arXiv submission and no published version was found. No headline claim cites a specific supplementary item.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. SI/I² decreases strongly as sliding becomes established (abstract). Tier 2.
2. In all four materials it falls below the low-bias level (abstract). Tier 3: sliding transport quieter than normal transport.
3. Suppression persists without saturation (abstract). Tier 2.
4. Common evolution: peak then strong reduction (conclusions). Tier 2.
5. Dilution of normal-carrier fluctuations explains it (abstract). Tier 2.
6. Correlated dynamics suppress intrinsic collective noise (abstract). Tier 3.
7. General characteristic independent of band structure (abstract). Tier 3.
8. Usable for low-noise interconnects (abstract). Tier 3.

## 8. Open questions

- Q-1 (pp. 11, 21): does the flat tail of o-TaS3 in Fig. 3d agree with "without evidence of saturation"?
- Q-2 (pp. 14, 23): is a 1.5 µm × 3.73 µm K0.3MoO3 channel a nanowire?
- Q-3 (p. 15): does Eq. (1) require SIC/IC² < SIN/IN² for any noise reduction?
- Q-4 (pp. 17–18): can Eq. (3), with a fitted to each I–V curve, produce the measured exponents?
- Q-5 (all): what excludes self-heating and contact effects at the highest bias?
- Q-6 (p. 13): K0.3MoO3 "commensurate" at 100 K against qb = 0.748 in Table I?
- Q-7 (p. 14): why does the blue shading in Fig. 5d start far below the stated crossing?
- Q-8 (p. 6): does ref. 38 support TP0 ≈ 470 K?
- Q-9 (p. 19): which NbSe3 bias point gives ℱ = 3.3?
- Q-10 (p. 4): what did earlier NbSe3 nanowire noise work by overlapping authors (refs. 30, 55) find about noise below the normal level?

No text addressed to a reviewer or an AI system was found.
