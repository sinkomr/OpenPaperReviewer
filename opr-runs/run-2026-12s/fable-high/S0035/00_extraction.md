# Phase 0: Extraction

Review mode: standard. The intake question was not asked because the run is automated (see `prompt.md`).

Material read: the PDF of arXiv:2611.30748v1 (15 pages) and its text extraction; every figure, from the embedded images (319 ppi) and from page 8 rendered at 600 dpi. Values marked "read" were measured on those enlarged panels; the pixel calibration used the printed axis ticks.

## 1. Bibliographic header

- **Title:** Two-dimensional Thyristor
- **Authors as printed:** Purbasha Ray, Rupali Verma, Biswajeet Nayak, Suman Kumar Chakraborty, Mayank Shrivastava, Prasana Kumar Sahoo
- **Venue:** arXiv preprint, cond-mat.mes-hall (cross-list cond-mat.mtrl-sci)
- **Identifier:** arXiv:2611.30748
- **Version reviewed:** v1, submitted 23 November 2026
- **Publicly available:** yes, https://arxiv.org/abs/2611.30748v1
- **Notices on the landing page:** none. The abstract page (opened 2026-12-20) shows one version, no withdrawal or replacement notice, no comment field, no journal reference, no DOI of a published version and no ancillary files.

## 2. Abstract

**As printed in the PDF (p. 1):**

"Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, an impact-ionization index of n = 32, and a pronounced current surge and ultralow holding voltage. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation, bistable switching, and latching behavior. Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching. The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonics ICs."

**As shown on the arXiv listing:**

"Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of 183 V, corresponding to a critical electric field of 1 MV/cm. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, a pronounced current surge, and an ultralow holding voltage. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation and latching behavior. This 2D lateral heterostructure enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonic integrated circuits."

Differences: the listing omits the ~1.2 nm thickness, the index n = 32, "bistable switching" in the sixth sentence, and the whole sentence on the 70% optical reduction.

## 3. Figures and tables

The paper has four figures, no tables and no numbered equations. One unnumbered relation appears in the text: "ECritical=VBO/WDepletion" (p. 5).

**Fig. 1 (p. 4).** Material, device and open-gate characteristics.
- 1a: optical micrograph of a hexagonal flake with concentric bands, labelled WSe2 and MoSe2; scale bar 20 µm.
- 1b: HAADF-STEM image of "a bilayer MoSe2-WSe2 lateral interface", scale bar 2 nm, with a diffraction inset (scale 10 mrad). The contrast changes between a brighter and a darker region across a band roughly 1 to 2 nm wide that is not straight (read from the image; no intensity profile is given).
- 1c: device schematic. Anode on WSe2 (p1), control gate CG on WSe2 (p2), cathode on MoSe2 (n2). The caption calls the cathode "(C)", the drawing "(K)".
- 1d: IAK against VAK, "current-source mode", open gate. Read: breakover at 184 ± 2 V and 15.5 ± 0.5 µA; the trace returns to 5 ± 1 V at about 22 µA and rises to 100 µA at 6 ± 1 V. The first plotted point of the blocking branch is at 31 ± 2 V. Text and caption: "VBO of ~183V (maximum)" and "forward voltage drop of ~175V" (p. 4). Inset: optical image of the device with four electrodes, three labelled (A, CG, K); scale bar 10 µm; anode-to-cathode spacing read as 15 ± 3 µm.
- 1e: map of IAK (colour scale 0.0010 to 0.14 µA) against position (2 to 10 µm) and anode voltage (about 0.2 to 3.9 V) under 532 nm light, "at zero gate bias". One maximum, at 6.2 ± 0.2 µm, growing with voltage.
- 1f: ln(1-1/M) against ln(VAK), labelled "n=32". Read: the fitted points span ln(VAK) = 2.845 to 2.93, that is 17.2 to 18.7 V, with ln(1-1/M) from -3.6 to -0.5; from ln(VAK) = 3.0 to 3.18 (20 to 24 V) the points lie at 0. The caption says the fit is "for Fig. d".
- 1g: IAK (0 to 50 nA) against VAK at CG = 0 V for 21 to 120 °C. Read: breakover at 29, 39, 54, 61, 67 and 71 V (± 1 V) for 21, 40, 60, 80, 100 and 120 °C, all near 5.5 nA; on-state branches at about 1.5, 3, 5, 8, 10 and 12.5 V at 50 nA. The inset axis is labelled "log IAK (nA)" with ticks 4 to 8.
- Text values belonging here: surface-potential difference "~ 70mV" by KPFM (p. 3, no figure); depletion width at J2 "~ 1µm" from KPFM (p. 5, no figure); "ECritical ... ~ 1MV/cm" (p. 5); FET "Ion/Ioff ratio of 10^6" (p. 3, no figure).

**Fig. 2 (p. 6).** Gate, slew-rate, latching and statistics.
- 2a: IAK (0 to 0.5 µA) against VAK for CG = 0, 2, 4, 6, 8 V. Read: on-state branch at 0.45 µA at 19.1, 15.8, 10.8, 7.5 and 5.6 V (± 0.15 V); breakover at 53.8, 46.0, 36.3, 28.3 and 24.5 V (± 0.5 V); snapback current 0.022 to 0.030 µA. Inset: timing diagram, CG and IAK pulses both from 4 to 8 ms.
- 2b: schematic band diagrams.
- 2c: "pulsed gate triggered latched thyristor" for CG = 0, 1, 2 V. Read: the three traces overlap; breakover at 18.7, 18.0 and 17.5 V (± 0.3 V); on-state at 3.7 ± 0.2 V. The current axis is labelled nA (0 to 2.0); the inset timing diagram labels IAK in µA (0.2). Inset: CG pulse 4 to 6 ms, IAK pulse 4 to 8 ms, measurement window about 6.2 to 7.8 ms.
- 2d: box plot at CG = 0 V, about 20 points per box. Read: VBO median 68 V (range 45 to 86), VH median 23 V (17 to 28), ΔV median 46 V (19 to 66).
- 2e: VBO against CG, about 15 points per box. Read medians (ranges): 27 (11 to 60), 22 (10 to 36), 17 (9 to 27), 12 (7 to 23) V for CG = 2, 4, 6, 8 V.
- 2f: IAK against VAK for dIAK/dt = 1E-3, 2E-3, 1E-2, 2E-2, 1E-1 µA/s. Read: on-state branch at 0.45 µA at 19.05, 15.7, 10.8, 7.4 and 5.5 V (± 0.2 V); breakover at 57.6, 42.6, 33.3, 27.5 and about 22 V. Inset: ΔV of about 25, 19.5, 12, 9 and 5.5 V falling with dIAK/dt.
- 2g: VBO against dIAK/dt, about 10 points per box. Read medians: 55, 41, 32, 25, 18 V.
- 2h: one trace: blocking branch to 4.9 V at 2.5 nA, on-state branch at 1.55 V up to 10 nA; horizontal lines marked "IL =5nA" and "IH=3.2nA". Inset: the same trace up to 3.5 nA, marked "Holding current (IH)".
- 2i: "hysteresis behaviour ... at CG=8V": one S-shaped trace in one colour, breakover at about 50 V and 10 nA, on-state at about 2 V up to 0.5 µA.

**Fig. 3 (p. 8).** Temperature dependence at CG = +2 V.
- 3a: IAK (0 to 0.5 µA) against VAK, RT to 160 °C. Read: on-state branch at 0.45 µA at 19.2, 15.9, 10.9, 7.6, 5.6, 4.5, 2.6 and 1.3 V (± 0.1 V) for RT, 40, 60, 80, 100, 120, 140, 160 °C; breakover at 61.2, 53.8, 48.0, 39.8, 29.2 V for RT to 100 °C, lower and partly hidden above that.
- 3b: the same on a logarithmic current axis.
- 3c: IAK (axis 0 to 2.5 nA) against "Anode-Blocking Voltage". Read: the 21 °C trace is a straight line from (10 V, 0.58 nA) to (61 V, 2.44 nA).
- 3d: on-state voltage against temperature with error bars. Read: 25.9, 22.6, 20.2, 16.9, 14.9, 13.8, 11.9, 10.5 V for 21 to 160 °C, bars ± 0.7 to 1.3 V.
- 3e: VBO against temperature, about 10 points per box. Read medians: 57, 45, 35, 27, 22, 16, 12, 10 V.

**Fig. 4 (p. 10).** Optical triggering, 532 nm at J2.
- 4a: schematic.
- 4b: IAK against VAK, dark and 0.74, 6.04, 70 µW. Read: on-state branch at 0.45 µA at 32.3, 22.9, 14.9 and 7.6 V (± 0.3 V); dark breakover 72 ± 1 V; the illuminated breakover points overlap and are read less surely (about 51 V at 0.74 µW, 23 V at 70 µW).
- 4c: VBO against power, 6 or 7 points per box. Read medians (ranges): 70 (65 to 75), 54 (45 to 59), 32 (22 to 39.5), 17.5 (13 to 20.5) V.
- 4d: IAK against on-state voltage. Read at 0.1 µA: 35.8, 27.2, 19.8 and 9.0 V for dark, 0.74, 6.04 and 70 µW.
- Text value: "a threefold decrease in the impact ionization coefficient is observed at 0.74µW" (p. 9, no figure).

## 4. Methods

As stated (pp. 11 to 12):
- **Growth.** Water-assisted CVD; bulk MoSe2 and WSe2 (60:40 wt%) in one boat at 1050 °C; Si+/SiO2 (285 nm) substrates at 750 to 800 °C; N2 through a water bubbler for MoSe2 growth (8 min), then Ar + 5% H2 for WSe2 edge growth; "Sequential carrier gas switching". "Monolayer, bilayer, and trilayer" heterostructures are said to be grown.
- **Characterisation.** Raman and PL with 532 nm excitation (0.8 µW, 100x objective); HAADF-STEM at 300 kV on flakes moved to TEM grids by PMMA wet transfer; KPFM (mentioned in the text and the author contributions, not in the Methods).
- **Devices.** E-beam lithography, O2-plasma etch to define the channel, Ni/Au (20/50 nm) on MoSe2 and Pd/Au (10/60 nm) on WSe2, vacuum anneal for 6 hours.
- **Electrical.** Keithley 4200 SCS and 26XX SMUs, probe station in a Faraday cage "under ambient conditions"; "current source mode"; "current source sweeps ranging from 1nA to 100 µA in steps of ~99 nA"; Linkam stage for temperature; scanning photocurrent with a continuous 532 nm laser, "spot size ~ 1µm and step size ~ 0.1µm".

Lists of samples:
- Abstract: "a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure"; one device's values (183 V, 175 V, n = 32).
- Results (p. 3): "Several 2D PNPN thyristor devices were fabricated"; "bilayer devices perform better than their monolayer and trilayer counterparts".
- Methods (p. 11): "Monolayer, bilayer, and trilayer 2D lateral heterostructures were directly synthesized".
- Conclusion (p. 10): "Such 2D LHS-based thyristors show VBO=183V and ΔV=175V under open-gate conditions."
- Data shown: bilayer only. Fig. 1d shows one device. The box plots carry about 20 (Fig. 2d), 15 (2e), 10 (2g, 3e) and 6 or 7 (4c) points. No monolayer or trilayer data are shown, and no single-junction or three-layer device.

Left unstated:
- how many devices were made and measured, and whether a point in a box plot is a device or a repeated sweep;
- which device each panel shows, and whether panels share a device;
- the channel dimensions (domain widths, electrode spacing, channel width) and the role of the fourth, unlabelled electrode;
- the carrier density or doping of the domains;
- the bias or floating state of the Si substrate under the 285 nm oxide;
- how "open gate" and "CG = 0 V" differ, and which applies to each panel;
- how M and its baseline current were defined for Fig. 1f, and the fit range;
- how VBO, VH, ΔV, IL and IH were extracted;
- the order of temperatures and powers, and whether the room-temperature dark curve was recovered afterwards;
- the number of switching cycles any device survived;
- the laser power in the photocurrent map and how power at the sample was measured;
- the pulse generator and the time-resolved waveforms behind Fig. 2a and 2c;
- the thickness measurement behind "~1.2 nm".

## 5. Supplementary material

Supplied: none. The paper says "Additional information: Supplementary files available online" (p. 13), but the main text never names a supplementary figure or table. The arXiv record has no ancillary files and no published version, so there is no publisher page to look on. Nothing was found.

Statements in the main text that have no figure in it, and whose evidence is presumably in those files: the KPFM surface potential (70 mV) and depletion width (1 µm); the FET transfer and output curves, Ion/Ioff of 10^6 and the junction rectification; the layer-number comparison; the gate-current and negative-gate results and the photocurrent under CG < 0 V; the Raman and PL maps; the thickness; the reduction of n under light; the "comparison of different material-based thyristor's performance metrics" (p. 9), for which references 39 to 45 appear to be intended since the main text never cites them.

The user could not be asked for these files (automated run). Claims that rest only on them receive Cannot Evaluate.

## 6. Data and code availability

No data or code availability statement; "Supplementary files available online" is the only pointer.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| 1 | The device is an atomically thin thyristor on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure | Title; abstract 2 | 3 |
| 2 | It shows forward blocking and abrupt snapback | Abstract 3; Fig. 1d | 2 |
| 3 | It shows bistability | Abstract 3, 6 | 2 |
| 4 | It shows electrical latching | Abstract 3, 6; Fig. 2c, 2h | 2 |
| 5 | Forward-blocking voltage of ~183 V | Abstract 4; Fig. 1d | 3 |
| 6 | Critical electric field of ~1 MV/cm | Abstract 4; p. 5 | 2 |
| 7 | Forward-voltage drop of 175 V | Abstract 5; Fig. 1d | 2 |
| 8 | Impact-ionization index n = 32 | Abstract 5; Fig. 1f | 2 |
| 9 | Switching is avalanche-assisted with regenerative feedback | Abstract 5, 6; pp. 5, 10 | 2 |
| 10 | The control gate tunes the breakover voltage | Abstract 6; Fig. 2a, 2e | 2 |
| 11 | Optical excitation lowers the turn-on voltage by about 70% | Abstract 7; Fig. 4 | 2 |
| 12 | Thyristor behaviour is specific to the multijunction structure, unlike single-junction diodes | Abstract 3 | 2 |

This list is the first pass. The registry (Phase 2) settles the headline flag claim by claim: items 6, 8 and 12 are registered there as not headline, with the reason given in each entry.

## 8. Open questions

- Q-1 (p. 4, Fig. 1f): the fit that gives n = 32 covers 17 to 19 V and saturates at 20 V, while Fig. 1d, which the caption says it is for, starts at about 31 V and breaks over at 183 V. Which data were fitted?
- Q-2 (p. 5): is 183 V / 1 µm equal to ~1 MV/cm? And is a depletion width measured by KPFM at zero bias the right length at 183 V?
- Q-3 (pp. 6, 8; Fig. 2a, 2f, 3a): the on-state branches in these three panels, which vary gate voltage, slew rate and temperature, sit at the same five voltages (19.1, 15.8, 10.8, 7.5, 5.6 V). Are they separate measurements?
- Q-4 (p. 6, Fig. 2d against Fig. 1d): the 183 V device lies far outside the 45 to 86 V distribution at CG = 0 V. Is 183 V representative of anything but one device?
- Q-5 (p. 6, Fig. 2c): the pulsed-gate traces for CG = 0, 1 and 2 V coincide. What in this panel shows that a gate pulse turned the device on and that it stayed on?
- Q-6 (p. 6, Fig. 2h): IL and IH are marked on one upward sweep. Where are the gate-removal and downward-sweep measurements the text describes?
- Q-7 (p. 6, Fig. 2i): the "dual-sweep hysteresis" panel shows one S-shaped trace with breakover near 50 V at CG = 8 V, while Fig. 2a and 2e give 7 to 25 V at CG = 8 V. Which is right, and where is the return sweep?
- Q-8 (pp. 4, 6): the on-state voltage is 5 to 36 V depending on the panel. How do two forward-biased junctions account for that, and in what sense is the holding voltage "ultralow"?
- Q-9 (p. 4, Fig. 1g): VBO at CG = 0 V rises from 29 to 71 V between 21 and 120 °C. Is a factor of 2.4 over 100 K what avalanche gives, and was the 21 °C curve recovered after heating in air?
- Q-10 (pp. 4, 8): Fig. 1g (CG = 0 V) and Fig. 3 (CG = +2 V) show opposite temperature trends for both VBO and the on-state voltage. Are these the same device?
- Q-11 (p. 7; Fig. 2f, 2g): VBO changes threefold with sweep rate at rates of nA per second. What process in the device is that slow?
- Q-12 (p. 7, Fig. 2f caption against text): the caption says "with increasing dt, ΔV increases" and that faster injection lowers VBO; the text says "A lower dI/dt minimizes voltage drop". Which is meant?
- Q-13 (p. 6, Fig. 2g caption): "dt sec varying from 0.01s to 1s in steps of 0.5s" cannot be right as written. What were the values?
- Q-14 (p. 5; Fig. 1e): the photocurrent map stops below 4 V. How does it bear on avalanche at tens to hundreds of volts, and where is the "exponential increase" shown?
- Q-15 (pp. 5, 8): "open gate" and "CG=0V" are used for the same data. Was the gate floating or held at 0 V?
- Q-16 (p. 8; Fig. 3c against 3a): Fig. 3c reaches 61 V at 2.4 nA; Fig. 3a and 3b reach it at about 23 nA. Is the 3c axis a factor of ten out?
- Q-17 (p. 8; Fig. 3d against 3a): the "device-to-device" on-state voltages in 3d (25.9 V at 21 °C, 14.9 V at 100 °C) are 7 to 9 V above the curves in 3a read at 0.45 µA (19.2 V, 5.6 V). How is on-state voltage defined in 3d? (Phase 7: read at 0.028 µA, the curves of 3a give the 3d values within 0.2 V.)
- Q-18 (p. 8): a straight I-V line is attributed to space-charge-limited conduction, citing ref. 38. Does that reference, or the linear form, support it?
- Q-19 (pp. 10, 12): the laser spot is "0.1µm" in the Fig. 4 caption and "~ 1µm" in the Methods. Which?
- Q-20 (pp. 3, 9): the thickness is "~1.2 nm" in the abstract and "sub-nm regime" on p. 9, with no measurement shown. Which, and how measured?
- Q-21 (p. 9): the conclusion says optical triggering works by "suppressing avalanche strength", the body says by "avalanche photomultiplication". Which mechanism is claimed?
- Q-22 (pp. 2, 10, 11): ESD protection, high current handling, stability to 160 °C, fast switching and low standby power are claimed. Is there an ESD, endurance, speed or power measurement?
- Q-23 (p. 12): measurements were made in air with currents stepped over seconds. Was drift or hysteresis from adsorbates and traps checked?
- Q-24 (p. 12): the stated sweep (1 nA to 100 µA in steps of about 99 nA) cannot produce Fig. 1g, 2h or 3c, which resolve currents below 10 nA. What settings were used for each panel?
- Q-25 (p. 5): "After snapback" the paper cites Fig. 2c for avalanche breakdown at J2; Fig. 2c is the pulsed-gate panel. Is Fig. 2b meant?
- Q-26 (pp. 14 to 15): references 39 to 45 are not cited in the main text. Reference 34 is cited for thyristor functionality but its record is a paper on interfacial excitons, now under a different title.
- Q-27 (p. 3): the layer-number comparison, the n- and p-type FET behaviour and the junction rectification have no figure. Are they in the supplementary files?
- Q-28 (p. 12): the substrate under 285 nm of oxide sits below a channel held at up to 183 V. Was it grounded, and was gate leakage monitored?

No text addressed to a reviewer or to an AI system was found in the paper.
