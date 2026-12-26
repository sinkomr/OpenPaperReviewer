# Phase 0: Extraction

## 1. Bibliographic header

- Title: Structural and electronic transport investigation of in situ grown InAs-ZnTe core-shell nanowires
- Authors (as printed): Danylo Mosiiets, Chung Wa Shum, Spencer Freeman, Martien Den Hertog, Susheng Tan, Joël Cibert, Edith Bellet-Amalric, Sergey Frolov, Moïra Hocevar
- Preprint: arXiv:2611.36679v1 [cond-mat.mtrl-sci], dated 26 Nov 2026; 16 pages; publicly available; CC BY 4.0
- Notices: none found on https://arxiv.org/abs/2611.36679v1 (single version, no withdrawal or comment, no ancillary files)
- Scope check: the paper reports new growth, electron-microscopy and transport measurements, so it is in scope.

## 2. Abstract

As printed in the PDF:

> We present a study of ZnTe shells grown in situ around InAs nanowires using molecular beam epitaxy. High-resolution electron microscopy demonstrates epitaxial interfaces, shell thicknesses tunable in the range from 1 to 15 nm, and shells homogeneous along the nanowire axis, thanks to the nearly matching lattice parameters of the shell and the core. The ZnTe shell is insulating, consistent with earlier density functional theory predictions for InAs-ZnTe band edge alignment, and we fabricate electrically contacted field-effect devices by etching through it. Low-temperature transport shows that the field-effect mobility is comparable in core-shell and reference core-only samples, and that the gate hysteresis is reduced in the matched core-shell samples. Ex situ shells show residual oxygen at the interface, despite protective As capping before air exposure, while their mobility and hysteresis remain comparable to those of in situ shells. These results show that ZnTe shells are compatible with field-effect transistor devices, with in situ growth providing the cleanest interfaces, and open the way to hybrid superconductor-semiconductor devices with tunable tunnel barriers, for instance for topological superconductivity.

The arXiv listing differs only in wording: "despite protective capping with As prior to air exposure" and "for instance, for topological superconductivity".

## 3. Figures and tables

- **Table I (p. 5):** samples, shell S and model thickness h at total radius 35 nm: CS1 (in situ, 3, 1.7), CS2x (ex situ, 21, 6.9), CS3 (in situ, 21, 6.9), CS4 (in situ, 41, 10.9), CS5 (in situ, 0.6, 0.4), CS6 (in situ, 5, 2.5), CS7x (ex situ, 3, 1.7), C1, C6 (bare).
- **Fig. 1 (p. 6):** (a, b) SEM of CS1; (c) BF-STEM and In, As, Zn, Te EDS maps of one CS2x (ex situ) wire. Text: CS2x shell 8±2 nm, r_core = 14 nm, model 5.9 nm.
- **Fig. 2 (p. 7):** CS3 cross-section: (a) HAADF, (b) SAED, (c) As/Te EDS, (d, e) zooms, (f) GPA map, (g) e_xx profile. Text (p. 7): shell 8 nm at m facets, 14 nm at corners, core diameter 74 nm. (g): e_xx ≈ 0.8 % over the first ≈ 4 nm, then fluctuating between about −0.4 and +0.35 %; profile axis runs to ≈ 39 nm. Measured from the panel at 600 dpi, the arrow in (f) is 2.67 scale bars long, ≈ 27 ± 1 nm.
- **Fig. 3 (p. 10):** EDS maps and normalized As, Te, O profiles of CS4 (15±2 nm shell, core 119±2 nm) and CS5 (2±2 nm, core 102±3 nm). Inside the cores the Te signal is ≈ 0.4–0.7 and the O signal ≈ 0.2–0.4 of the maximum; O peaks at the outer edges.
- **Eq. 1 (p. 9):** I = Vsd / (L²/(µC(V_BG − V_th)) + R_C), L = 480 nm, Vsd = 10 mV. C from ANSYS Maxwell (values not given in the main text).
- **Fig. 4 (p. 11):** (a) device; (b) pinch-off traces CS1 (top) and C1 (bottom) with one fit each; CS1 sweeps end at +15 or +18 V (start −15 or −7.5 V), C1 sweeps run from −8 to +30 V (±1 V, from the vector paths); (c–f) per-device hysteresis, R_C, V_th, µ.

Values of Fig. 4c–f, extracted from the vector marker coordinates in the PDF (uncertainty about 1 in the last digit; mean ± population SD, which reproduces the plotted error bars):

| Sample | n plotted (µ / hysteresis) | n stated | hysteresis (V) | R_C (kΩ) | V_th (V) | µ (10³ cm²/Vs) |
|---|---|---|---|---|---|---|
| CS1 | 14 / 13 | 14 | 0.13±0.06 | 6.8±0.6 | +0.8±0.7 | 8.6±1.8 |
| C1 | 23 / 23 | 23 | 0.71±0.27 | 8.3±3.7 | −1.6±2.3 | 11.8±3.4 |
| CS3 | 5 / 5 | 5 | 2.0±1.4 | 13.0±1.8 | +4.8±2.4 | 8.8±4.6 |
| CS6 chip 1 | 8 / 8 | 8 | 0.45±0.14 | 10.1±1.4 | −4.1±2.2 | 4.5±0.8 |
| CS6 chip 2 | 9 / 8 | 12 | 0.60±0.95 | 33±7 | +5.1±0.7 | 3.7±1.6 |
| C6 | 8 / 8 | 9 | 4.91±0.12 | 9.4±1.9 | −2.4±2.4 | 5.1±1.6 |
| CS7x | 7 / 7 | 8 | 0.79±0.18 | 7.3±0.8 | −4.4±1.0 | 7.7±1.7 |

Text (p. 12): "For the CS6/C6 pair the values are 4100±1400 cm² V⁻¹ s⁻¹ (average over both chips) and 5400±1700 cm² V⁻¹ s⁻¹."

## 4. Methods

- Growth (p. 4): Au-catalysed VLS InAs cores (catalyst 40–80 nm); ZnTe shells at 320–340 °C, in situ by UHV transfer or ex situ with an amorphous As cap.
- Samples as listed: Table I names CS1, CS2x, CS3, CS4, CS5, CS6, CS7x, C1, C6. In situ: CS1, CS3–CS6; ex situ: CS2x, CS7x (p. 5). Matched pairs grown the same day: C1/CS1 and C6/CS6 (p. 5). Devices: CS1, CS3, CS6, CS7x, C1, C6 (p. 9). TEM data shown: CS2x, CS3, CS4, CS5. No TEM of CS1, CS6 or CS7x is shown.
- Microscopy: SEM, HR-TEM, BF-STEM, HAADF-STEM, EDS, SAED, GPA (mask 0.48 |g|).
- Devices: L = 480 nm, back gate, dry etch in contact areas; radii aimed at 30–40 nm; only devices that showed pinch-off are analysed; two-terminal fits to Eq. 1; hysteresis = V_BG difference between fitted up and down sweeps at a current chosen per sample.
- Statistics: mean and SD per sample (per chip for CS6); no significance test.
- Left unstated in the main text: gate sweep rate and range per sample, temperature of the transport measurement, gate dielectric, capacitance values, radii of the measured devices, number of devices made and number not pinching off, chips per sample, EDS resolution and quantification, microscope settings, the current used for hysteresis.

## 5. Supplementary material

None supplied and none in arXiv ancillary files. No published version found. The main text refers to the SI for: model radius and device radii, growth parameters, HR-TEM wurtzite data, CS2x oxygen profile, ex situ ZnTe branches, shell-thickness method and Eq. S1, fabrication, more pinch-off traces and fits, Eq. S2, capacitance model, current levels for hysteresis. The run is automated, so the items could not be requested.

## 6. Data and code availability

"Raw data of the samples discussed in the present manuscript will be available on Zenodo (SEM images, TEM characterization and pinch-off traces)." No identifier; nothing about code.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Epitaxial InAs–ZnTe interfaces | Abstract, p. 2 | 2 |
| Shell thickness tunable from 1 to 15 nm | Abstract | 2 |
| Shells homogeneous along the axis | Abstract | 2 |
| ZnTe shell insulating; devices made by etching through it | Abstract | 1 |
| Hysteresis reduced in matched core-shell samples | Abstract, p. 2; p. 13 | 2 |
| Mobility comparable in core-shell and core-only samples | Abstract, p. 2; p. 13 | 2 |
| Ex situ mobility and hysteresis comparable to in situ | Abstract, p. 2; p. 12 | 2 |
| ZnTe shells compatible with FETs | Abstract | 1 |
| In situ growth gives the cleanest interfaces | Abstract, p. 2; p. 13 | 2 |
| Opens the way to tunable tunnel barriers | Abstract, p. 2; p. 13 | 2 |

## 8. Open questions

- Q-1: Do CS1 and C1 (and CS6 and C6) share gate sweep range and rate, given the different ranges in Fig. 4b (p. 11)?
- Q-2: Is the 28 % mobility difference between CS1 and C1 resolved by the number of devices (p. 11–12)?
- Q-3: Why do the bare cores C1 and C6 differ sevenfold in hysteresis and about twofold in mobility (Fig. 4)?
- Q-4: Why does Fig. 4 plot fewer devices than the caption counts for CS6 chip 2, C6 and CS7x (p. 11)?
- Q-5: Why does the text give 5400±1700 for C6 when Fig. 4f shows about 5100±1600 (p. 12)?
- Q-6: Does the profile axis of Fig. 2g (39 nm) match the arrow length in Fig. 2f (27 nm) (p. 7)?
- Q-7: Is a 2±2 nm shell distinguishable from zero (p. 8)?
- Q-8: What thickness do the shells on the measured CS1, CS6 and CS7x wires have after surface oxidation (p. 8–9)?
- Q-9: Where are the data for open circuits on unetched shells (p. 12)?
- Q-10: Does reference 15 measure an InAs–ZnTe band offset (p. 4)?
- Q-11: Oxygen was looked for on CS2x but transport measured on CS7x; does the oxygen result transfer (p. 12)?
- No text addressed to a reviewer or an AI system was found.
