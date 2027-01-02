# Phase 0: Extraction

## 1. Bibliographic header

- Title: From single junctions to networks: margination of rigid particles in blood flow in a low-cost biomimetic microvascular network-on-a-chip
- Authors as printed: Mehdi Abbasi, Marc Leonetti
- Server: arXiv (cond-mat.soft), arXiv:2612.18283v1, submitted 11 Dec 2026. 13 pages.
- Publicly available: yes. Landing page https://arxiv.org/abs/2612.18283v1 fetched 2026-12-26: one version (v1), no withdrawal or comment notice and no ancillary files seen.

## 2. Abstract (verbatim)

"Margination—the lateral migration of particles toward vessel walls—governs the transport of circulating cells and drug carriers in the microcirculation, yet most microfluidic studies remain limited to single straight channels with rectangular cross section that lack the geometry and the connected topology of real vascular networks. Here, we present a low-cost biomimetic microfluidic platform with rounded cross-sections that combines a diverging arteriolar network and a converging venular network with physiological junction spacing. We integrated tunable multispectral illumination with a YOLO-based deep learning model for automated particle tracking, enabling us to quantify rigid particle margination in red blood cell suspensions across reservoir hematocrits from 5 % to 40 %. We find that margination develops non-uniformly across the network: the margination index increases monotonically along successive arteriolar bifurcations but drops at each venular confluence, where streamline mixing resets the cell-free layer. Velocity analysis reveals that near-wall and centreline particle speeds respond differently to hematocrit depending on local branch geometry, with the velocity ratio Vc/Vw decreasing from ∼4 to ∼1.5 as hematocrit rises. Optimal margination occurs at an intermediate hematocrit of approximately 20 %, reflecting a competition between steric expulsion from the red blood cell core and viscous damping at high cell concentrations. These results demonstrate that network topology modulates margination in ways that single-channel models cannot capture, with implications for the design of particulate drug carriers and the interpretation of cell transport in vivo."

The listing abstract matches apart from typography.

## 3. Figures, tables, equations

- Fig. 1 (p. 2): (a) setup, (b) network layout with AB1–AB3, VB1–VB3, 250 µm bar, (c) fluorescence image, (d) confocal YZ cross-section with an unlabelled scale bar.
- Table 1 (p. 3): LED settings (UV, B, GR %) per Ht: 5: 23,0,2; 10: 26,0,2; 15: 30,0,3; 20: 70,0,3; 30: 20,0,4; 40: 0,0,6.
- Fig. 2 (p. 4): images at Ht 5, 20, 40 %. Fig. 3 (p. 5): images at three other LED settings.
- Table 2 (p. 5): validation precision 0.909, recall 0.905, mAP@0.5 0.957, mAP@0.5:0.95 0.609 (67 images, 369 instances). No test-split values.
- Fig. 4 (p. 6): (a) VB1 confluence with four regions and tracks; (b–d) particle velocity against distance to wall. Ht and ΔP not stated. Read from the panels (±0.15 mm/s): near-wall 1.0–1.4 mm/s out to 13–14 µm (lower inlet: to about 10 µm); plateaus main outlet 5.3, junction 3.3, inlets 4.1–4.4 mm/s. Widths from panel (a) and its 100 µm bar (±10 µm): inlets about 50–65 µm, outlet about 85 µm, junction wider (about 95–100 µm; data reach d_wall ≈ 47 µm).
- Fig. 5 (p. 7): Vw against Ht for four ΔP, four regions of VB1.
- Fig. 6 (p. 8): Vc against Ht for four ΔP, four regions of VB1.
- Eq. 1 (p. 8): MI = N_wall / N_total, wall band d_wall ≤ 12 µm.
- Fig. 7 (p. 9): MI heat maps, printed values, ΔP 5–20 mbar, Ht 5, 10, 15, 20, 30 %.
- Fig. 8 (p. 10): colour maps of MI over the network, arteriolar (a–c) and venular (d–f), Ht 10, 20, 40 %. No ΔP, no numbers, no uncertainties.

### Values read from Figs. 5 and 6

Marker centres located by colour in the native 3600×2700 bitmaps and calibrated on the axis ticks (reading uncertainty about ±0.03 mm/s; points hidden by a legend read by eye). Columns: Ht = 5, 10, 15, 20, 30 %.

| Vw (mm/s) | 5 mbar | 10 mbar | 15 mbar | 20 mbar |
|---|---|---|---|---|
| Upper inlet | .85 .98 1.02 1.22 1.29 | 1.46 1.66 1.99 2.01 2.12 | 2.47 2.21 2.69 2.76 2.90 | 2.93 3.10 3.12 3.24 3.43 |
| Lower inlet | .85 .98 1.01 1.22 1.76 | 1.65 1.87 2.13 2.23 2.36 | 2.02 2.54 2.76 2.98 3.02 | 2.69 2.90 3.03 3.23 3.57 |
| Junction | .86 .99 1.13 1.02 .85 | 1.55 1.75 1.54 1.46 1.12 | 2.00 2.02 2.12 2.01 1.90 | 2.85 2.77 2.53 2.33 2.13 |
| Main outlet | 1.25 1.17 2.34 2.48 2.18 | 2.27 3.48 3.08 3.24 3.46 | 4.35 4.47 4.56 4.77 4.55 | 4.86 4.98 5.32 5.19 4.99 |

| Vc (mm/s) | 5 mbar | 10 mbar | 15 mbar | 20 mbar |
|---|---|---|---|---|
| Upper inlet | 2.91 3.63 2.97 2.30 1.88 | 4.23 4.35 3.73 3.54 3.12 | 5.69 5.82 4.86 4.76 3.65 | 7.27 7.48 7.14 6.86 6.06 |
| Lower inlet | 2.73 3.24 2.55 2.13 1.94 | 4.42 4.55 3.45 3.23 2.76 | 5.85 5.55 4.99 4.85 3.36 | 7.13 7.65 7.34 6.55 6.24 |
| Junction | 3.99 3.78 2.33 2.65 2.26 | 4.76 4.35 3.73 3.54 3.12 | 5.70 5.81 4.87 4.76 3.65 | 7.26 7.48 7.14 6.87 6.06 |
| Main outlet | 5.70 5.99 5.46 5.04 4.01 | 8.24 7.68 7.44 6.78 6.12 | 10.85 10.98 10.17 9.80 8.76 | 14.6 15.0 14.0 13.3 11.9 |

## 4. Methods (as stated)

- Chip: SU-8/PDMS soft lithography, height 80 ± 2 µm, design adapted from cat mesentery [26]; channel widths only "as shown in (Fig. 1b)" (p. 3). Rounded by PDMS:heptane 1:4 coating and N2 purge; checked by confocal z-stacks (p. 3).
- Punches "OD = 0.2 mm" with 0.51 × 1.52 mm tubing (p. 3).
- Blood: EFS donor samples, washed twice in PBS; 10 µm polystyrene beads; particle concentration "fixed" but not given in Methods; Fig. 8 caption says 1 % (p. 3, p. 10). Number of donors not stated.
- Ht values: methods "from 5% to 40 %"; Table 1 lists 5, 10, 15, 20, 30, 40; Figs. 5–7 use 5–30; Fig. 8 uses 10, 20, 40. Conclusion: "under varying hematocrit and driving pressure conditions".
- Imaging: IX73, 20×/0.85 oil, Photron MiniUX 100, 2000 fps at 5 mbar; pressure controller accuracy 0.1725 mbar (p. 4).
- Detection: YOLO11m, 451 images (338/67/46), confidence threshold 0.20. Linking: Trackpy, search range 30 px, adaptive stop 10 px, memory zero, links rejected on wall crossing, branch switching, back-flow, ambiguity; fragments of at least five detections used for velocity; "frame-skipping interval" mentioned but not given (p. 4–5).
- Vw: text p. 5 says within 12 µm; p. 6 says d_wall ≤ 10 µm. Vc: d/R ≥ 0.85 (p. 7).
- Error bars of Fig. 4: bootstrap 95 % CI of bin medians over fragments. Error bars of Figs. 5 and 6: not defined.

Left unstated: particle concentration in Methods, number of donors, chips and repeats, number of trajectories per condition, pixel size, frame skipping, channel widths, how junction-region wall distance is defined, outlet height or hydrostatic head, conditions of Fig. 4 and Fig. 8 (ΔP).

## 5. Supplementary material

None supplied; none referred to; no ancillary files on arXiv.

## 6. Data and code availability

"available from the corresponding author upon reasonable request" (p. 11); no code statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | Connected diverging and converging network platform | Abstract; Sec. 2.1 | 1 |
| 2 | MI increases monotonically along arteriolar bifurcations | Abstract; Sec. 3; Fig. 8a–c | 2 |
| 3 | Margination drops at each venular confluence | Abstract; Fig. 8d–f | 2 |
| 4 | Vw and Vc respond differently to Ht depending on branch geometry | Abstract; Figs. 5, 6 | 2 |
| 5 | Vc/Vw falls from ~4 to ~1.5 with Ht | Abstract; p. 8 | 2 |
| 6 | Margination optimal at Ht ≈ 20 % | Abstract; Figs. 7, 8 | 2 |
| 7 | Network topology modulates margination beyond single-channel models | Abstract; Conclusion | 2 |

## 8. Open questions

- Q-1: Are the junction and upper-inlet Vc series independent measurements? (p. 8, Fig. 6)
- Q-2: Are the 5 mbar Vw series of the two inlets independent? (p. 7, Fig. 5)
- Q-3: How does MI vary with channel width for uniformly placed particles, given a fixed 12 µm band? (p. 8, p. 10)
- Q-4: Can a main-outlet Vc twice that of each inlet be reconciled with the channel widths? (p. 7)
- Q-5: Does one particle give one trajectory when memory is zero and recall is 0.905? (p. 4, p. 9)
- Q-6: Does the outlying LED setting at Ht = 20 % affect detection there? (Table 1)
- Q-7: Which Ht and ΔP do Fig. 4 and Fig. 8 show? (p. 6, p. 10)
- Q-8: Why is the particle velocity flat from 5 to 13 µm from the wall? (Fig. 4)
- Q-9: Are the text's references to Figs. 5 and 6 swapped? (p. 6–8)
- Q-10: Does reference [20] report a margination reversal at bifurcations? (p. 11)
- Q-11: Is Vw defined with 10 µm or 12 µm? (p. 5, p. 6)
- No text addressed to a reviewer or an AI system was found.
