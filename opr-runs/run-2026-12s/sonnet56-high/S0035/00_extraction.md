# Phase 0: Extraction

## 1. Bibliographic header

- Title: Two-dimensional Thyristor
- Authors as printed: Purbasha Ray, Rupali Verma, Biswajeet Nayak, Suman Kumar Chakraborty, Mayank Shrivastava, Prasana Kumar Sahoo
- Preprint server: arXiv (cond-mat.mes-hall; cond-mat.mtrl-sci)
- Identifier: arXiv:2611.30748, version v1, submitted 23 Nov 2026. 15 pages.
- Publicly available: yes.
- Notices: the abstract page (https://arxiv.org/abs/2611.30748v1, opened 2026-12-22) shows one version, no withdrawal, no comment field, no journal reference, no ancillary files.

## 2. Abstract

In the paper (p. 1):

> Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of ~183 V across an active-material thickness of ~1.2 nm, corresponding to a critical electric field of ~1 MV cm-1. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, an impact- ionization index of n = 32, and a pronounced current surge and ultralow holding voltage. Gate- pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation, bistable switching, and latching behavior. Notably, optical excitation reduces the turn-on voltage by approximately 70%, demonstrating optical modulation of electrical switching. The 2D lateral heterostructure, beyond diode or transistor functionality, enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonics ICs.

Keywords: 2D Thyristor, Opto-thyristor, 2D Semiconductor, Lateral heterostructure, 2D Bistable Switching, Regenerative feedback

The abstract on the arXiv listing differs from the one in the paper:

> Two-dimensional (2D) semiconductors offer a viable platform for next-generation electronics beyond sub-3 nm nodes, yet essential nonlinear circuit elements, such as thyristors, remain unexplored on atomically thin platforms. Here, we report an atomically thin reconfigurable electro-optical thyristor based on a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure, directly grown via sequential edge epitaxy. Unlike single-junction 2D diodes, this multijunction architecture exhibits thyristor-like nonlinear switching, including forward blocking, abrupt snapback, bistability, and electrical latching. The device exhibits a forward-blocking voltage of 183 V, corresponding to a critical electric field of 1 MV/cm. Under open-gate conditions, avalanche-assisted carrier multiplication and regenerative feedback are associated with a sharp forward-voltage drop of 175 V, a pronounced current surge, and an ultralow holding voltage. Gate-pulse modulation and temperature-dependent measurements indicate avalanche-assisted thyristor operation and latching behavior. This 2D lateral heterostructure enables a new route to nonlinear and bistable switching, latching, ultralow standby power, and adaptive logic, opening the way for reconfigurable 2D electronics and photonic integrated circuits.

Differences: the listing has no "~1.2 nm" thickness, no "n = 32", no "~70%" optical reduction and no opto-thyristor wording; it gives "183 V" and "1 MV/cm" without "~".

## 3. Figures and tables

Reading uncertainties are those of the plot axes. There are no tables and no numbered equations.

- **Fig. 1 (p. 4).**
  - a: optical image of a bilayer MoSe2/WSe2 concentric hexagonal crystal (scale 20 um).
  - b: HAADF-STEM of one lateral interface (scale 2 nm), inset diffraction pattern.
  - c: schematic p1-n1-p2-n2; contacts on p1 (A), p2 (CG), n2 (K); none on n1.
  - d: IAK-VAK, current-source, CG open: VBO = 183 +/- 3 V at IAK = 15 +/- 1 uA; on-state voltage about 5 V at IAK of about 21 uA, rising to about 6.5 V at 100 uA; the forward trace starts at about 31 V at zero current; axis to 100 uA. Inset optical image shows four parallel metal lines (A, one unlabelled, CG, K); scale bar 10 um; outer lines A and K about 19 +/- 2 um apart (measured on the inset).
  - e: scanning photocurrent map (532 nm), position 2-10 um, anode voltage 0.2-3.9 V, maximum 0.14 uA at about 6.3 um.
  - f: ln(1-1/M) vs ln(VAK), "n=32". Points span ln V = 2.845 to 3.18 (V = 17.2 to 24.0 V). Fit line covers ln V = 2.845 to 2.935 (17.2 to 18.8 V). ln(1-1/M) reaches 0 (M diverges) near ln V = 3.0 (20 V).
  - g: IAK (0-50 nA) vs VAK at CG = 0 V, 21 to 120 C: VBO about 29, 39, 54, 62, 67, 71 V (+/- 2 V) at IAK about 5.5 nA. Inset axis "log IAK (nA)", 4 to 8.
- **Fig. 2 (p. 6).**
  - a: CG = 0, 2, 4, 6, 8 V (current source). VBO about 53.5, 46, 36.5, 28.5, 23.5 V at IAK about 25 nA; on-state voltage at 0.5 uA 19.1, 15.8, 10.8, 7.5, 5.5 V. Inset: CG and IAK pulses, 4-8 ms.
  - b: band-diagram schematic (equilibrium; forward bias CG = 0, OFF; forward bias CG > 0, ON).
  - c: "pulsed gate triggered latched" I-V for CG = 0, 1, 2 V, 0-2 nA: the curves nearly overlap; VBO about 18.9, 18.2, 17.4 V for CG = 0, 1, 2 V at about 0.1 nA; on-state about 3.7 V. Inset: CG pulse 4-6 ms, IAK pulse 4-8 ms (0.2 uA, 100 times the largest current plotted).
  - d: box plot at CG = 0 V, about 20 points each: VBO median 68 V (range 45-86), VH median 23 V (17-28), delta-V median 46 V (19-66).
  - e: VBO vs CG: medians about 27, 22, 17, 12 V at CG = 2, 4, 6, 8 V; ranges 11-60, 10-36, 9-27, 7-23 V.
  - f: I-V at dIAK/dt = 1e-3, 2e-3, 1e-2, 2e-2, 1e-1 uA/s: VBO about 57.5, 43, 33.5, 27.5, 21.5 V; on-state voltage at 0.5 uA 19.1, 15.8, 10.8, 7.5, 5.5 V. Inset delta-V: about 25.5, 19.5, 12, 9, 5.5 V (decreasing with dI/dt).
  - g: VBO box plot vs dIAK/dt: medians about 55, 41, 33, 25, 18.5 V. CG not stated.
  - h: single I-V to 10 nA: VBO 4.9 V at 2.5 nA; lines marked IL = 5 nA and IH = 3.2 nA; on-state 1.6 V. Inset to 3.5 nA labelled "Holding current (IH)".
  - i: CG = 8 V forward and reverse sweep, voltage to 50 V at about 10 nA, peak 0.5 uA near 2 V; inset log scale.
- **Fig. 3 (p. 8), CG = +2 V per the caption.**
  - a: I-V, 0-0.5 uA, RT to 160 C: VBO about 61, 53.5, 47.5, 39.5, 29, 20, 16, 17 V (+/- 1.5 V) at about 23 nA; on-state voltage at 0.45 uA 19.1, 15.8, 10.8, 7.5, 5.5, 4.4, 2.5, 1.2 V.
  - b: the same on a log scale, 3-30 nA.
  - c: IAK (0-2.5 nA) vs "anode-blocking voltage": end points about 61 V (21 C) and 53.5 V (40 C) at 2.4 nA; straight lines for 21 and 40 C.
  - d: "ON-state voltage" vs T: 26, 22.7, 20.2, 16.9, 14.9, 13.8, 11.9, 10.6 V (+/- about 1 V); the current at which it is read is not stated.
  - e: VBO box plot vs T, about 10 points each: medians about 57, 45, 35, 27, 22, 16.5, 12, 10.5 V.
- **Fig. 4 (p. 10).**
  - a: schematic of illumination at J2.
  - b: I-V dark, 0.74, 6.04, 70 uW: VBO about 71.5, 51, 37, 22 V at about 23 nA; on-state voltage at 0.5 uA about 32.5, 23, 15, 7.5 V.
  - c: VBO box plot, 6 points each: medians about 70, 54, 31.5, 17.5 V.
  - d: IAK (log) vs on-state voltage at the four powers: at 0.4 uA about 30, 25, 18, 6 V; at 0.03 uA about 37, 28.5, 21.5, 10 V.

No figure or table compares this device with other thyristor materials, although p. 9 refers to "A comparison of different material-based thyristor's performance metrics".

## 4. Methods

Stated (pp. 11-12):

- Growth: water-assisted CVD, mixed MoSe2:WSe2 powder (60:40 wt%) at 1050 C, Si+/SiO2 (285 nm) at 750-800 C, N2 200 sccm purge, water bubbler 4 ml from 1000 C, MoSe2 growth 8 min, switch to Ar+H2 (5%) 200 sccm for WSe2. Monolayer, bilayer and trilayer grown.
- Characterisation: Raman and PL (532 nm, 0.8 uW, 100x, 1800 gr/mm); HAADF-STEM JEOL ARM300F2, 300 kV, PMMA wet transfer.
- Fabrication: e-beam lithography, O2 plasma etch (20 sccm, 20 W, 40 s), Ni/Au 20/50 nm on MoSe2, Pd/Au 10/60 nm on WSe2, vacuum anneal 6 h.
- Electrical: Keithley 4200 SCS and 26XX SMUs, probe station in Faraday cage, ambient; current-source mode; "DC I-V characteristics were measured with current source sweeps ranging from 1nA to 100 uA in steps of ~99 nA." Linkam stage with PID for temperature.
- Photocurrent: LABRam Horiba, 532 nm continuous, "spot size ~ 1um and step size ~ 0.1um". The Fig. 4 caption gives "spot size 0.1um".
- Pulsed scheme (p. 7): "CG: 2ms, IAK: 4ms".

Sample statements:

- Abstract (p. 1): "a lateral WSe2-MoSe2-WSe2-MoSe2 PNPN heterostructure"; "active-material thickness of ~1.2 nm".
- Introduction (p. 2): "2D MoSe2-WSe2 multi-junction LHS".
- Results (p. 3): "bilayer multijunction LHSs"; "Several 2D PNPN thyristor devices were fabricated"; "Layer number-dependent thyristor characteristics reveal that bilayer devices perform better than their monolayer and trilayer counterparts." (no data shown).
- Conclusion (p. 10): "2D LHSs of WSe2-MoSe2-WSe2-MoSe2".
- Figures show data for: an example device (Fig. 1d, g; Fig. 2a, c, f, h, i; Fig. 3a-c; Fig. 4b, d; which physical device each is, is not said) and device-to-device statistics (Fig. 2d, e, g; Fig. 3d, e; Fig. 4c).

Left unstated: number of devices and their identifiers; which device each curve is from; junction and channel widths, electrode spacing; sweep direction, delay and integration time for the DC sweeps; gate current; SMU compliance voltage; how VBO, VH, IH, IL, delta-V and ON-state voltage are defined; how M (and the reference current) is computed for Fig. 1f; how the depletion width of 1 um was obtained from KPFM; optical power measurement point and beam numerical aperture; CG value for Fig. 2g; repeatability over cycles; error-bar definitions for Fig. 2f inset and Fig. 3d.

## 5. Supplementary material

None supplied. The arXiv record lists no ancillary files. P. 12 states "Additional information: Supplementary files available online", with no link; the body text cites no supplementary item by number. Data the text describes but does not show: KPFM, transfer and output curves of the FETs, p-n junction rectification, layer-number dependence, the material comparison, the change in ionization index with optical power.

## 6. Data and code availability

No data or code availability statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Thyristors are unexplored on atomically thin platforms (first 2D thyristor) | abstract p. 1; intro p. 2 | 2 |
| H2 | Atomically thin reconfigurable electro-optical thyristor from a lateral PNPN heterostructure with forward blocking, snapback, bistability, latching | abstract; conclusion | 3 |
| H3 | Forward-blocking voltage of ~183 V across ~1.2 nm | abstract; p. 4; conclusion | 3 |
| H4 | Critical field ~1 MV/cm | abstract; p. 5 | 2 |
| H5 | Forward-voltage drop of 175 V, current surge, ultralow holding voltage | abstract; conclusion | 3 |
| H6 | Impact-ionization index n = 32, outperforming conventional semiconductors | abstract; p. 5; conclusion p. 10 | 3 |
| H7 | Avalanche-assisted regenerative (thyristor) switching mechanism at J2 | abstract; pp. 5, 7; conclusion | 2 |
| H8 | Gate modulation and gate-pulse latching | abstract; p. 7; Fig. 2 | 2 |
| H9 | Thermal behaviour and stable operation to 160 C | p. 8; conclusion | 2 |
| H10 | Optical excitation reduces turn-on voltage by ~70% | abstract; p. 9 | 2 |
| H11 | Platform for ESD protection, ultralow standby power, adaptive logic, photonic ICs | abstract; p. 2; conclusion | 2 |

## 8. Open questions

- Q-1: Why are the on-state branches of Fig. 2a (CG sweep), Fig. 2f (current slew-rate sweep) and Fig. 3a (temperature sweep, CG = +2 V) at the same five voltages (19.1, 15.8, 10.8, 7.5, 5.5 V)? (pp. 6, 8)
- Q-2: How does VBO = 183 V of Fig. 1d sit with Fig. 2d, where the CG = 0 V maximum is 86 V and the median 68 V? (pp. 4, 6)
- Q-3: How can n = 32 in Fig. 1f belong to Fig. 1d when its voltages are 17-24 V? (p. 4)
- Q-4: Does 183 V / 1 um give ~1 MV/cm? (p. 5)
- Q-5: Where are the KPFM data behind the 70 mV step and the 1 um depletion width? (pp. 3, 5)
- Q-6: Why does the breakover current differ between panels (0.1 nA to 15 uA)? (pp. 4, 6, 8)
- Q-7: How were curves with breakover at a few nA recorded with ~99 nA current steps? (p. 12)
- Q-8: If the CG = 0, 1, 2 V curves of Fig. 2c nearly coincide, what does the gate pulse do? (p. 6)
- Q-9: Is Fig. 2f's inset delta-V consistent with VBO minus on-state voltage of the main panel, and with the sentence "With the decreasing dt, the VBO decreases"? (p. 6)
- Q-10: Why is the median VBO at CG = +2 V and room temperature 27 V in Fig. 2e and 57 V in Fig. 3e? (pp. 6, 8)
- Q-11: Why is VBO 50 V at CG = 8 V in Fig. 2i but 7-23 V in Fig. 2e? (p. 6)
- Q-12: Fig. 3b and Fig. 3c give breakover currents about ten times apart (about 25 nA and 2.4 nA); which is right? (p. 8)
- Q-13: How is a 0.1 um laser spot obtained at 532 nm? (pp. 10, 12)
- Q-14: Where are the data for the threefold decrease of the ionization index at 0.74 uW? (p. 9)
- Q-15: Where is the material comparison, and where are references 39-45 cited? (pp. 9, 14-15)
- Q-16: How does a rise of VBO from 29 to 71 V between 21 and 120 C compare with known avalanche temperature coefficients? (p. 4)
- Q-17: Were leakage through the oxide, the substrate, surface conduction, contact barriers, trapping, heating or irreversible breakdown excluded? (throughout)
- Q-18: Are IH and IL in Fig. 2h measured or marked on a single current-sourced curve? (pp. 6-7)

No text addressed to a reviewer or an AI system was found.
