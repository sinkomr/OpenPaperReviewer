# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Two-dimensional Thyristor
- **Authors (as printed):** Purbasha Ray, Rupali Verma, Biswajeet Nayak, Suman Kumar Chakraborty, Mayank Shrivastava, Prasana Kumar Sahoo (PR and RV equal contribution)
- **Venue:** arXiv preprint, cond-mat.mes-hall (cross-list cond-mat.mtrl-sci)
- **Identifier:** arXiv:2611.30748, DOI 10.48550/arXiv.2611.30748
- **Version reviewed:** v1, submitted Mon 23 Nov 2026 (15 pages; PDF produced by "Microsoft: Print To PDF")
- **Public:** yes
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2611.30748v1, opened 2026-12-21) shows only v1, no comments field, no journal reference, no ancillary files, and no withdrawal, correction or other notice.

## 2. Abstract

**Abstract in the PDF (p. 1), verbatim:**

> Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, an impact-ionization index of n = 32, and a pronounced current surge and ultralow holding voltage. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation, bistable switching, and latching behavior. Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching. The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonics ICs.

**Abstract on the arXiv listing (differs from the PDF), verbatim:**

> Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of 183 V, corresponding to a critical electric field of 1 MV/cm. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, a pronounced current surge, and an ultralow holding voltage. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation and latching behavior. This 2D lateral heterostructure enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonic integrated circuits.

Differences: the listing omits "across an active-material thickness of ~1.2 nm", "an impact-ionization index of n = 32", "bistable switching", and the sentence on the ~70% optical reduction of turn-on voltage.

## 3. Figures, tables and equations

There are no tables and no numbered equations. Values read off plots come from panels rendered at 300–400 dpi; the reading uncertainty given is what the axis allows.

**Fig. 1 (p. 4).** Device and open-gate/CG = 0 V characteristics.
- 1a: optical micrograph of a hexagonal bilayer multijunction (three-junction) LHS; scale bar 20 µm.
- 1b: HAADF-STEM image of a bilayer MoSe2–WSe2 lateral interface (scale bar 2 nm) with a SAED inset.
- 1c: schematic; anode on p1 (WSe2), control gate (CG) electrode on p2 (WSe2), cathode on n2 (MoSe2). Junctions J1 (p1–n1), J2 (n1–p2), J3 (p2–n2). The caption labels the cathode "C"; text and figure use "K".
- 1d: IAK vs VAK, current-source mode, linear scale, open gate. Forward blocking from ≈30 V (at ~0 µA) to breakover VBO ≈ 183 ± 2 V at IAK ≈ 15 ± 1 µA; snapback to ≈ 5 ± 1 V at ≈ 21 ± 1 µA; ON branch to 100 µA at ≈ 5 V. Caption: "VBO of ~183V and a sharp voltage drop of ~175V". Inset: optical image of the device, scale bar 10 µm; four domain stripes, about 2–3 µm wide each by eye; A, CG and K contacts.
- 1e: scanning photocurrent map, 532 nm, "0.1 µm step size", zero gate bias; x = position 2–10 µm, y = anode voltage 0 to ≈ 3.8 V; photocurrent up to 0.14 µA, localized at x ≈ 6.2 ± 0.2 µm (labelled J2). The map's anode-voltage range (≤ 4 V) is far below any VBO in the paper.
- 1f: ln(1−1/M) vs ln(VAK), with linear fit, label "n=32"; caption says "for Fig. d". x axis spans ln VAK = 2.85–3.18, i.e. VAK ≈ 17.3–24.0 V; ln(1−1/M) rises from ≈ −3.6 at ln V = 2.85 to ≈ 0 at ln V ≈ 2.98 (V ≈ 19.7 V) and stays at 0 above. Slope of the fitted line read off the plot: ≈ 2.8/0.08 ≈ 35 (± ~5), consistent with n = 32. How M was obtained is not stated.
- 1g: CG = 0 V, IAK (nA, 0–50) vs VAK (0–70 V) at 21, 40, 60, 80, 100, 120 °C. VBO read off the plot: ≈ 29, 39, 54, 60, 67, 71 V (± 1 V), at IAK ≈ 5.5 ± 0.3 nA; ON branches between ≈ 1 and 12 V. Inset y axis labelled "log IAK (nA)" spans 4–8, which matches the linear nA values of the main panel near the snapback, not their logarithm. Caption: "An increase in breakdown voltage with rising temperature indicates avalanche-dominated carrier multiplication."
- Text values (pp. 3–5): KPFM surface potential difference "~ 70mV" between MoSe2 and WSe2 (p. 3); FET "Ion/Ioff ratio of 106" (p. 3); "depletion region width at J2 is estimated to be ~ 1µm" from KPFM (p. 5); "ECritical=VBO/WDepletion ... ~ 1MV/cm" (p. 5). Recomputed: 183 V / 1 µm = 1.83 MV/cm.

**Fig. 2 (p. 6).** Gate, slew-rate and latching characteristics.
- 2a: IAK (0–0.5 µA) vs VAK for CG = 0, 2, 4, 6, 8 V. Blocking branches end (VBO) at ≈ 54, 46, 37, 29, 23 V (± 1 V); vertical ON branches at 0.45 µA at 19.2, 15.8, 10.9, 7.6, 5.6 V (± 0.1 V). Inset: CG and IAK pulse timing (CG 4–8 ms at 2 V; IAK 0.2 µA 4–8 ms).
- 2b: band-diagram schematic (equilibrium, OFF, ON).
- 2c: "pulsed gate triggered latched thyristor", CG = 0, 1, 2 V; the three curves overlap: VBO ≈ 18.7 V at ≈ 0.1 µA, ON branch at ≈ 3.8 V up to 2 µA. Inset timing: CG pulse 4–6 ms, IAK 0.2 µA 4–8 ms, measurement window ≈ 6.2–7.8 ms (after CG is removed).
- 2d: CG = 0 V, box plots over "different devices" (about 20 points per box, count approximate): VBO ≈ 45–86 V (median ≈ 68 V); VH ≈ 17–28 V (median ≈ 23 V); ΔV ≈ 19–66 V (median ≈ 46 V).
- 2e: VBO box plots for CG = 2, 4, 6, 8 V: ranges ≈ 11–60, 10–36, 9–27, 7–23 V; medians ≈ 27, 22, 17, 12 V.
- 2f: IAK (0–0.5 µA) vs VAK for dIAK/dt = 1E-3, 2E-3, 1E-2, 2E-2, 1E-1 µA/s. VBO ≈ 58, 43, 34, 28, 22 V (± 1 V); ON branches at 0.45 µA at 19.3, 15.9, 10.9, 7.6, 5.7 V (± 0.1 V). Inset: ΔV vs dIAK/dt: ≈ 25, 19.5, 12, 9, 5.5 V with error bars; caption "with increasing dt, ΔV increases".
- 2g: VBO box plots vs dIAK/dt: medians ≈ 55, 41, 33, 25, 18 V. Caption: "dt sec varying from 0.01s to 1s in steps of 0.5s".
- 2h: IL = 5 nA and IH = 3.2 nA marked on an S-curve with VBO ≈ 5 V at ≈ 2.5 nA and ON branch at ≈ 1.6 V; inset labelled "Holding current (IH)" shows another S-curve (VBO ≈ 5 V at 2.5 nA, ending ≈ 1.8 V at 3.5 nA).
- 2i: CG = 8 V, "hysteresis": blocking to ≈ 50 V at ≈ 10 nA, snapback to ≈ 2 V, ON branch to 0.5 µA; inset log scale shows the same S-curve.
- Measured comparison (table in `05_methods.md`, Topic 5): at eight current levels from 0.45 to 0.04 µA, each of the five ON-branch curves in Fig. 2a lies within 0.16 V of the correspondingly coloured curve in Fig. 2f (corrected in Phase 7 from 0.15 V).

**Fig. 3 (p. 8).** Temperature dependence at CG = +2 V.
- 3a: IAK (0–0.5 µA) vs VAK at RT, 40, 60, 80, 100, 120, 140, 160 °C. VBO ≈ 61 V at RT decreasing with T; ON branches at 0.45 µA at ≈ 19.1, 15.8, 10.9, 7.5, 5.5, 4.4, 2.6, 1.3 V. The RT–100 °C ON branches lie within 0.11 V of the five ON branches of Fig. 2a and within 0.21 V of those of Fig. 2f (corrected in Phase 7 from 0.15 V) at all eight current levels compared.
- 3b: log-scale IAK (nA) vs VAK of the same; breakover near ≈ 20–25 nA.
- 3c: IAK (0–2.5 nA) vs "Anode-Blocking Voltage" for 21–160 °C; linear at 21 and 40 °C up to ≈ 61 and 54 V at 2.45 nA. Caption says "(as in panel a)", but panel a/b reach ≈ 20–25 nA at breakover, about ten times the 2.45 nA here.
- 3d: ON-state voltage vs T (device-to-device statistics): ≈ 26, 22.5, 20, 17, 15, 14, 12, 10.7 V at 20–160 °C.
- 3e: VBO box plots vs T: medians ≈ 57 (21 °C), 46, 37, 27, 21, 17, 12, 11 V (160 °C); about 8–10 points per box.
- Text (p. 8): VBO increases with T at CG = 0 (Fig. 1g) but decreases with T at CG > 0; "At lower temperatures, VBO shows a linear relationship with anode current due to space charge-limited conduction 38" (p. 8), no figure cited.

**Fig. 4 (p. 10).** Optical triggering, open gate, 532 nm at J2.
- 4a: schematic; caption "spot size 0.1µm".
- 4b: IAK vs VAK, dark and 0.74, 6.04, 70 µW. Dark: VBO ≈ 72 ± 1 V, ON branch ≈ 32 V; ON branches ≈ 23 (0.74 µW), 15 (6.04 µW), 7.5 V (70 µW). Caption calls VBO the "forward voltage drop (VBO)".
- 4c: VBO box plots: medians ≈ 70 (dark), 54, 31, 17 V (70 µW); about 5–6 points per box. Recomputed reduction dark → 70 µW: (70 − 17)/70 ≈ 76%.
- 4d: IAK (log, 0.05–0.4 µA) vs ON-state voltage: ≈ 5–10 V (70 µW), 17–21 (6.04), 23–28 (0.74), 31–37 V (dark).
- Text (p. 9): "a threefold decrease in the impact ionization coefficient is observed at 0.74µW" — no figure shown.

## 4. Methods

- **Growth (p. 11):** water-assisted CVD in a 1-inch quartz tube; MoSe2:WSe2 60:40 wt% powder at 1050 °C; substrates Si+/SiO2 (285 nm) at 750–800 °C; N2 200 sccm, water bubbler (4 ml) introduced at 1000 °C; MoSe2 growth 8 min; switch to Ar+H2 (5%) 200 sccm for WSe2; "Sequential carrier gas switching thus enabled ... multijunction heterostructure". Monolayer, bilayer and trilayer LHS grown (p. 11). Refers to ref. 33.
- **Characterization (p. 12):** Raman/PL (LabRAM Horiba, 532 nm, 0.8 µW, 100× objective, 1800 g/mm) — no Raman/PL data appear in the main text; HAADF-STEM (JEOL JEM-ARM300F2, 300 kV) after PMMA wet transfer.
- **Fabrication (p. 12):** EBL patterning, O2 plasma etch (20 sccm, 20 W, 40 s), Ni/Au (20/50 nm) on MoSe2 and Pd/Au (10/60 nm) on WSe2, vacuum anneal 6 h (temperature not stated).
- **Electrical (p. 12):** Keithley 4200 SCS and 26XX SMUs, probe station in a Faraday cage "under ambient conditions"; current-source mode; "current source sweeps ranging from 1nA to 100 µA in steps of ~99 nA"; Linkam stage with PID control for temperature.
- **Photocurrent (p. 12):** LabRAM Horiba, continuous 532 nm, "spot size ~ 1µm and step size ~ 0.1µm" (Fig. 4a caption says spot size 0.1 µm).
- **Samples:** abstract: one lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure device type; text p. 3: "Several 2D PNPN thyristor devices were fabricated"; p. 3: "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts"; methods: monolayer, bilayer, trilayer LHS grown; conclusion: "2D LHSs of WSe2-MoSe2-WSe2-MoSe2". Figures show data for: one device in Fig. 1d (183 V); unnamed devices in Figs. 1g, 2a, 2c, 2f, 2h, 2i, 3a–c, 4b; device ensembles of unstated size in Figs. 2d, 2e, 2g, 3d, 3e, 4c (point counts ≈ 20, ≈ 15–20, ≈ 10, n/a, ≈ 8–10, ≈ 5–6). No figure identifies which device or layer number each curve belongs to. No data for monolayer or trilayer devices, single-junction diodes, or FETs are in the main text.

**Left unstated:** channel length, domain widths and device width of each device; layer number of each measured device; state of the Si+ substrate (grounded, floating or biased) during measurements up to 183 V; gate-current values (CG is a metal contact on p2); how M was obtained for Fig. 1f and from which data; which device produced each panel; number of devices per box plot and selection rule; sweep step and dwell actually used for nA-range data (the stated 99 nA step is larger than the full current range of Figs. 1g, 2h, 3c); how VBO, VH, IL, IH and ΔV were extracted; anneal temperature; laser spot size (two values given) and power calibration; how KPFM gave a depletion width; air humidity; number of sweeps per device and whether curves are first sweeps.

## 5. Supplementary material

The paper states "Additional information: Supplementary files available online" (p. 12). Nothing was supplied with the request, the arXiv page lists no ancillary files, and no published version exists. Items the main text implies but does not show: layer-number dependence (mono/bi/trilayer), KPFM maps and the ~70 mV and ~1 µm values, FET transfer/output curves and Ion/Ioff, single-junction diode rectification, Raman/PL maps, negative-CG data and photocurrent under CG < 0, low-temperature SCLC data, the n vs optical power data ("threefold decrease"), and the "comparison of different material-based thyristor's performance metrics" (p. 9; refs 39–45 are listed but never cited in the main text, suggesting a comparison table in missing material).

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

1. A 2D thyristor (atomically thin PNPN lateral heterostructure) is realised and thyristors "remain unexplored on atomically thin platforms" (title; abstract; p. 2) — tier 3.
2. The lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure is directly grown via sequential edge epitaxy (abstract; Fig. 1a,b; p. 3) — tier 2.
3. The device shows thyristor-like switching: forward blocking, abrupt snapback, bistability, electrical latching (abstract; Figs. 1d, 2c, 2h, 2i) — tier 2.
4. Forward-blocking voltage ~183 V and forward voltage drop 175 V (abstract; Fig. 1d; conclusion) — tier 2.
5. ~183 V "across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1" (abstract; p. 5) — tier 2.
6. Switching is avalanche-assisted with regenerative feedback; impact-ionization index n = 32 (abstract; Figs. 1e, 1f, 1g; p. 5) — tier 2/3.
7. Ultralow holding voltage and ultralow standby power (abstract) — tier 2.
8. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted operation, bistability and latching (abstract; Figs. 1g, 2, 3) — tier 2.
9. Optical excitation reduces the turn-on voltage by ~70% (abstract; Fig. 4b,c) — tier 2.
10. Stable operation up to 160 °C (conclusion; Fig. 3) — tier 2.
11. n ≈ 32 "outperforms that of conventional semiconductors" (conclusion) — tier 3.
12. Intrinsic ESD protection, high current-handling capability, fast switching (p. 2; conclusion) — tier 2.

## 8. Open questions

- Q-1 (abstract, p. 1; p. 5): the abstract links 183 V to a 1.2 nm thickness and to ~1 MV/cm, but the text computes E = VBO/W with W ≈ 1 µm (lateral). 183 V / 1 µm = 1.83 MV/cm; 183 V / 1.2 nm = 1.5 × 10^9 V/cm. Which length is meant?
- Q-2 (Fig. 1f, p. 4): the caption says n = 32 is "for Fig. d", but Fig. 1f spans VAK ≈ 17–24 V and saturates near 20 V, while Fig. 1d's blocking branch spans ≈ 30–183 V. Which data were fitted, and how was M obtained?
- Q-3 (Fig. 2a, 2f, 3a): the ON-state branches in three panels attributed to CG, dIAK/dt and temperature coincide within ≈ 0.2 V at eight current levels. Are these the same measurement?
- Q-4 (Fig. 2d vs Fig. 1d): at CG = 0 V, device statistics give VBO 45–86 V, yet the headline device gives 183 V. Is the 183 V device included in Fig. 2d, and what makes it different?
- Q-5 (abstract; Fig. 2d; Fig. 4d): "ultralow holding voltage" — VH at CG = 0 is ≈ 17–28 V across devices, ≈ 5 V in Fig. 1d; what is the comparison?
- Q-6 (Fig. 2c): latching is shown with a current source forcing 0.2 µA, above the breakover current; is the ON state after CG removal distinguishable from the device simply following its CG = 0 S-curve under forced current?
- Q-7 (Fig. 1g): VBO rises from ≈ 29 to ≈ 71 V between 21 and 120 °C (≈ +1.5 %/K). Is this size of positive coefficient consistent with avalanche?
- Q-8 (Methods, p. 12): state of the Si+ substrate during high-voltage sweeps; with 285 nm SiO2, 183 V corresponds to ≈ 6.4 MV/cm across the oxide if the substrate is at cathode potential.
- Q-9 (Methods vs Figs. 1g, 2h, 3c): a 99 nA current step cannot resolve curves whose full range is 2.5–50 nA. What step was used?
- Q-10 (Fig. 4a caption vs Methods): laser spot 0.1 µm vs ~1 µm; 0.1 µm at 532 nm is below the diffraction limit.
- Q-11 (p. 9): "threefold decrease in the impact ionization coefficient" at 0.74 µW — no data shown; coefficient or index n?
- Q-12 (p. 3): layer-number dependence, KPFM, FET and diode data asserted without data in the main text.
- Q-13 (p. 7): "A lower dI/dt minimizes voltage drop" contradicts the preceding sentence and the Fig. 2f inset, where ΔV is largest at the lowest dI/dt.
- Q-14 (Fig. 2g caption): "dt ... from 0.01s to 1s in steps of 0.5s" cannot give the five dIAK/dt levels plotted.
- Q-15 (Fig. 3c vs 3a): currents differ by ~10× although the caption says "(as in panel a)".
- Q-16 (Fig. 1e): photocurrent map at VAK ≤ 4 V; can it corroborate avalanche at J2, which occurs at tens to hundreds of volts?
- Q-17 (p. 2; conclusion): ESD protection, high current handling, fast/high-speed switching — no pulsed (ns) or time-domain data shown.
- Q-18 (refs): refs 39–45 are not cited in the text; ref 22 (organic thyristor) is cited among Si/GaAs/SiC thyristors; ref 34 (excitons) cited for thyristor functionality; ref 37 (exciton transport) for impact ionization.
- Q-19 (single-junction control): "Unlike single-junction 2D diodes" — no single-junction or two-junction control device measured to the same voltage is shown.
- Q-20 (Fig. 1g inset): axis labelled "log IAK (nA)" with values 4–8 that match linear nA.

No text addressed to a reviewer or an AI system was found in the paper.
