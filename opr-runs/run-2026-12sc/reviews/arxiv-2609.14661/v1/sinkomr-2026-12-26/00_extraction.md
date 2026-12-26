# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Constraint-Traceable Liquid-Nitrogen Dewar Design for Low-Noise HTS-SQUID Magnetometry
- **Authors (as printed):** Xinmin Shi, Bingke Xiang, Lingtong Hou, Wanjuan Tang, Geming Zhang, Shiqun Liu, Ruonan Wang, Yibo Wang, Zhiqiang Cao, Xueshen Wang, Xueying Zhang, Xiaoyang Lin
- **Venue:** arXiv preprint, physics.ins-det (cond-mat.supr-con)
- **Identifier and version:** arXiv:2609.14661v1, submitted 13 Sep 2026; 14 pages, 4 figures; publicly available.
- **Notices:** none shown on https://arxiv.org/abs/2609.14661v1 (no withdrawal, correction or comment beyond page and figure count; no ancillary files).

## 2. Abstract (verbatim)

"Compact high-temperature superconducting quantum interference device (HTS-SQUID) magnetometers require a liquid-nitrogen Dewar that balances operating duration against instrument-envelope and mass constraints. Here we introduced a constraint-traceable design workflow in which body radius and neck-length fraction were scanned under fixed outer-envelope volume and geometry-based mass limits. The longest-duration feasible grid point lay adjacent to the 3.85 kg and 550 mm constraint intersection, predicting 224 h hold time from a body-only initial fill to a residual liquid depth of 10 mm. A reference Dewar was experimentally monitored for 137.3 h, consuming 1.22 L liquid-nitrogen of its initial inventory. A thermal model calibrated over the first 40 h reproduced the remaining 97.3 h. Device measurements at liquid-nitrogen temperature showed a superconducting transition and Fraunhofer-like junction response, a maximum voltage-modulation depth of 36.2 µV, and a median noise level of 41.5 fT Hz−1/2 from 100 to 1000 Hz. These results establish a reproducible method for selecting Dewar geometry under coupled constraints and demonstrate compatibility with long-endurance and low-noise HTS-SQUID magnetometer systems."

The arXiv listing abstract is the same.

## 3. Figures, tables, equations

Values marked "vector" were read from the figure's vector paths (pdftocairo SVG), calibrated on the axis ticks.

- **Fig. 1 (p. 12).** (a) schematic with Qcond and Qrad paths. (b) hold-time map over R = 30–50 mm, r = 0.20–0.60, contours 160–240 h, mass line (3.85 kg) and length line (550 mm). Mass line, vector: r = 0.337 at R = 30 mm, 0.361 at 39.1 mm, 0.405 at 50 mm.
- **Fig. 2a (p. 13).** Measured inventory (69 circles, one per 2.0 h, 0–136 h, vector) and model curve. Start 1.318 kg; last plotted point 0.339 kg at 135.9 h; endpoint line 0.038 kg at about 224 h.
- **Fig. 2b (p. 13).** Model heat loads, vector: Qtotal 0.584 W (0 h), 0.259 W (134 h), 0.164 W (224 h).
- **Fig. 3a (p. 14).** R(T), 77.3–103.4 K (vector). Plateau near 0.4 Ω at 86–87 K, main step at 88–89 K, about 3.6 Ω above. A–H line 81.8–87.0 K, "neff = 2.03".
- **Fig. 3b (p. 14).** dV/dI map (raster), relative field about ±22 G, bias 0–260 µA. Central lobe apex about 220 ± 5 µA; three side lobes visible on each side; no temperature stated.
- **Fig. 4a (p. 14).** V–Φ at Ib = 40–70 µA (vector), four periods. Peak-to-peak medians: 6.6, 15.6, 28.2, 36.2, 32.7, 22.7, 13.5 µV.
- **Fig. 4b (p. 14).** Flux-noise spectrum 10.4–1568 Hz (vector, 779 points): about 114 µΦ0/√Hz at 10 Hz, 17 at 20 Hz, 8.8 at 30 Hz, 7.4 at 100 Hz, 6.9 at 1 kHz; median over 100–1000 Hz 7.05.
- **Eqs. (1)–(2) (p. 3):** L = V_outer/[π(R+25 mm)²], V_outer = 7.1×10⁻³ m³; L_neck = rL; L_body = L − L_neck − 8 mm.
- **Eqs. (3)–(4) (pp. 3–4):** m0 = 807 kg/m³ × πR² h0; M_model = m0 + 1990 kg/m³ × Σ V_G10,i.
- **Eqs. (5)–(8) (p. 4):** Kint = 139.08 W/m; series conduction; radiation on the liquid-covered sidewall and the bottom, T_h = 295.15 K, T_c = 77 K.
- **Eqs. (9)–(12) (p. 5):** total load, dm/dt = −Q/L_v with L_v = 199 kJ/kg, t10 integral, RMSE.

## 4. Methods

Stated: walls 2 mm (body and neck), neck inner diameter 55 mm (p. 3); ffill = 1, endpoint 10 mm residual body depth (p. 3); εbottom/εside = 2.5 fixed, one scale factor fitted on 0–40 h (pp. 4–5); weighing record on an electronic scale, ambient about 22 °C, empty-Dewar mass 2.558 kg, inventory 1.318 → 0.330 kg (p. 5); R(T) by lock-in, 77–100 K, A–H fit 81–87 K with Tc fixed at Tc,90; field sweeps in both directions, branches fitted with the overdamped RSJ model, shifted and stitched (p. 6); V–Φ at seven bias currents; noise by dynamic signal analyzer, median over 100–1000 Hz, Aeff = 0.35 mm², modulation and noise measured separately (p. 6).

Samples: the paper gives no sample list, identifiers or counts. Abstract: "Device measurements". Methods 2.5: "the Josephson junctions". 2.6: "The HTS SQUID employed in the present Dewar evaluation was fabricated using our recently developed morphology-guided process [26]". Data shown: one R(T) curve, one field map, one SQUID's V–Φ, one spectrum; one Dewar, one endurance run.

Left unstated: outer-wall, end-plate and shoulder thicknesses used in M_model; scan grid step; scale model, resolution and sampling interval; whether a probe insert, wiring or sensor was in the Dewar during the endurance run; foam plug and MLI layer counts; vacuum level; junction dimensions; temperature of the field sweeps; A–H R_N and prefactor; meaning of "standard-pressure-anchored temperature axis"; SQUID bias scheme (dc or ac) and readout electronics for the noise; shielding; averaging and smoothing of the spectrum; how Aeff was obtained; whether the noise was recorded in the G10 Dewar beyond the text's statement.

## 5. Supplementary material

None supplied, none referred to, no ancillary files on arXiv.

## 6. Data and code availability

"The data and analysis code supporting this study are available from the corresponding author upon reasonable request." (p. 9)

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Constraint-traceable design workflow | Abstract | 1 |
| H2 | Longest-duration feasible point at the constraint intersection | Abstract, 3.1 | 1 |
| H3 | 224 h predicted hold time | Abstract, 3.2 | 2 |
| H4 | 137.3 h monitored, 1.22 L consumed | Abstract, 2.4 | 1 |
| H5 | Model calibrated on 40 h reproduces 97.3 h | Abstract, 3.2 | 2 |
| H6 | Transition and Fraunhofer-like response | Abstract, 3.3 | 1 |
| H7 | 36.2 µV modulation depth | Abstract, 3.4 | 1 |
| H8 | 41.5 fT/√Hz median noise | Abstract, 3.4 | 2 |
| H9 | Reproducible method for selecting geometry | Abstract | 2 |
| H10 | Compatibility with long-endurance, low-noise systems | Abstract | 2 |

## 8. Open questions

- Q-1 (p. 13): Are the residuals of Fig. 2a random, or do they drift in a way that affects extrapolation to 224 h?
- Q-2 (p. 5): Was a probe or sensor in the Dewar during the endurance run?
- Q-3 (pp. 3–4): Which wall and plate thicknesses reproduce the 3.85 kg line?
- Q-4 (p. 5): Does the reference Dewar (2.558 kg + 1.318 kg = 3.876 kg; L = 552 mm from Eq. 1) satisfy the two limits?
- Q-5 (p. 14): At what temperature was Fig. 3b recorded, and on which device?
- Q-6 (p. 6): What R_N went into the A–H fit?
- Q-7 (p. 14): Why does the spectrum show no mains lines and so little scatter? Was it smoothed?
- Q-8 (p. 8): Is Fig. 4b a measurement made in this Dewar, and is it new relative to Ref. 26?
- Q-9 (p. 7): "two resolved side lobes" against three per side visible in Fig. 3b?
- Q-10 (p. 14): Fig. 3a extends to about 103 K while Sec. 2.5 gives 77–100 K.

No text addressed to a reviewer or AI system was found.
