# Phase 0: Extraction

## 1. Bibliographic header

- Title: Overcoming Stochastic Flux Trapping in Superconducting Circuits
- Authors as printed: Brenna Petrelli, Joshua Bedard, Anthony D'Addario, Ryan Laing, Jonah Britton, Jacob Franklin, Kyle Jackman, Lieze Schindler, Johannes Delport, Tessa Hall, Paul Rossouw, Joel Howard, Coenrad Fourie, Daniel Yohannes, Ilya Sochnikov, Oleg Mukhanov
- Venue: arXiv preprint. Identifier: arXiv:2612.38283. Version reviewed: v1 (PDF, 51 pages: main text pp. 1-31, supplementary material pp. 32-51). Public: yes.
- Notices: landing page https://arxiv.org/abs/2612.38283v1 opened in this run; it lists v1 only and no withdrawal notice. No published version or publisher notice was found or looked for beyond the landing page.

## 2. Abstract (verbatim)

"Magnetic flux trapped as quantized vortices can severely compromise reliability and scalability of superconducting circuits. Here, we demonstrate deterministic control of Abrikosov vortices enabled by a dual-transition-temperature architecture. This architecture introduces a unique vortex dynamics regime circumventing strong vortex pinning by relying on an auxiliary superconducting layer with both a higher transition temperature and enhanced vortex mobility, allowing vortices nucleated during cooling to be actively transported into trapping sites using integrated current lines. Scanning SQUID microscopy directly reveals vortex transport and complete clearing of protected regions across a broad range of magnetic fields. Calculations of the free-energy landscape elucidate the physical mechanisms governing vortex transport. We demonstrate this approach in complex multilayer circuits, restoring the operating margins of superconducting digital electronics even without magnetic shielding. By enabling deterministic redistribution of stochastically trapped vortices, our results establish a pathway toward reliable, scalable superconducting technologies for quantum information processing and energy-efficient computing."

The listing abstract (citation_abstract on the landing page) reads the same.

## 3. Figures, tables, equations

- Fig. 1 (p. 18): (a) device and pulse schematic; (b) SQUID images of vortices and antivortices before, after and after reversed pulsing. The caption refers to a panel (c) that the figure does not label.
- Fig. 2 (p. 19): finite-element model of the NbN film: mesh, current density, Gibbs-energy profiles (c-e), forces (f, g), force against temperature with weak-pinning force (h). Stated model inputs (p. 6): lambda0 = 500 nm, xi0 = 4 nm, T = 11.23 K, Tc = 12.75 K, lambda(T) = 868 nm, Pearl length 37.7 um; 1 mA per line. Smallest retention barrier ~160 kBTc (p. 7); peak J ~1.4e9 A/m2 = 0.12 J_GL for 21 flux quanta, 20 uT (p. 7).
- Unnumbered equations (pp. 6, 10): Gibbs energy, vortex force F = q Phi0 K x z, pinning force F_p = max dU_p/dr, threshold F_gap = F_p.
- Fig. 3 (p. 20), Sample A, 4.51 mA, 2.3 uT: (a) images; (b) counts before/after against T_p, 12.24-12.60 K. Before: 5-8. After: zero at 12.41-12.47 K (four points), nonzero elsewhere. Caption: drivelines "15-um-wide ... separated by 10 um", ~55 um clearing range.
- Fig. 4 (p. 21), Sample B Area 1, "1.1 uT": (a) images at 4.51 mA, 10.31-11.51 K; (b) residual counts at 6.3, 4.5, 2.7 mA. Zero windows ~9.4-9.8 K (6.3 mA, all open symbols), ~10.85-11.25 K (4.5 mA, one point at 1), ~11.9 K (2.7 mA, one point). Caption: 10-um lines, 10-um spacing, 80 um range.
- Fig. 5 (p. 21): map of residual count against I (1-7 mA) and T_p (9-13 K) from eight sweeps at 0.011 G, with simulated depinning thresholds.
- Fig. 6 (p. 22), Sample B Area 2, 4.51 mA, 11.23 K: (a) images; (b) counts against field, -21 to +24 uT, read from the panel at 300 dpi (+-0.5 uT, +-1 count). Before: 0 at 0 uT, 1-2 at +-1.1 uT, up to 36 at -18 uT and 34 at +24 uT. After: 0 from about -10 to +8 uT; 1 at about -12.4, -11.3, +9.0, +10.1, +11.2 uT; up to 11 at the range ends. Text (p. 11): clearing "approximately -0.12 to +0.10 G"; "reducing initial populations approaching 25 vortices to fewer than approximately eight".
- Fig. 7 (p. 22), Sample C, ~2 uT: before/after images; pulses 2.5 mA, 50 ms, 25 ms overlap, 9.2 K.
- Fig. 8 (p. 23), Sample D, unshielded (~0.5 G): (b) paired sweep, 0.75 mA, 50 ms, 200 ms gaps; (c) margins shielded / before / after, one representative run. Read from the panel (+-0.05 mA): I_main 1.5-2.8 / 2.2-2.6 / 1.6-2.7 mA; I_out 3.85-5.3 / 4.8-5.0 / 3.8-5.25 mA; input 0.1-5 / 1.9-5 / 0.1-5 V. Pulse temperature 8.8 K (p. 13); measured Nb Tc ~8.9 K.
- Table S1 (p. 33): samples per figure. Table S2 (p. 49): layers; MN2 NbN Tc ~14 K; MN1 NbN Tc ~11 K; Nb ~8.9 K.
- Fig. S1 (p. 34): micrographs; caption gives Sample A as 10-um width, 5-um spacing; Sample B 10/10 um.
- Fig. S2 (p. 35), Sample B Area 1, 0.011 G: images at 4.51 mA (10.71-11.51 K); counts before (7-15) and after for 2.71-6.32 mA, 8.45-13.1 K. Pulses in the inset: 5 ms each.
- Figs. S3-S10 (pp. 36-41): image series for 0.91, 1.81, 2.71, 3.61, 4.51, 5.42, 6.32, 7.22 mA. Printed temperatures: S5 (2.71 mA) 9.21-11.87 K; S6 (3.61) 8.66-10.89 K; S7 (4.51) 8.10-10.89 K; S8 (5.42) 7.54-9.91 K; S9 (6.32) 6.98-9.17 K. Images look cleared near 10.5-10.9 K (S5), 10.05-10.5 K (S6), 9.4-9.9 K (S7), 8.7-9.4 K (S8), 8.0-8.4 K (S9).
- Figs. S11-S13 (pp. 42-44), Sample A, 4.96 mA, 12.53 K, +-4.3 uT, 5 ms pulses: zero after pulsing from about -1.8 to +2.3 uT; up to 8 (negative) and 12 (positive) at the ends.
- Figs. S14-S16 (pp. 45-47): Sample B Area 2 field series, processed and raw.
- Fig. S17 (p. 48): layer cross-section.
- Fig. S18 (p. 50), Sample D, unshielded: four measurement series. I_main after the full paired sweep (Ch1+Ch2, Ch2+Ch3, Ch3+Ch4): series 1 1.6-2.7 mA; series 2 0.65-0.92 mA (before: 2.2-2.7); series 4 1.55-2.25 mA (after a reversed first pair that gave no operation). Series 3: Ch1+Ch2, Ch2+Ch3 gave no operation, then Ch3+Ch4 1.9-2.7 mA (before: 0.82-0.98).
- Fig. S19 (p. 51), shielded, 12 thermal resets: I_main window low (~0.55-1.0 mA) in resets 2, 3, 4, 6, 7, 8, 9, 12; high (~1.5-2.8 mA) in resets 1, 5, 10, 11.

## 4. Methods

- Fabrication (pp. 23-24): 150 mm Si; MN2 NbN 40 nm; SiN; MN1 NbN 40 nm; Nb layers M0-M4; 8 metal layers.
- SQUID microscopy (p. 24): Bluefors LD250; pickup-loop radius 2.5 um (Samples A, B), 1 um (C); height 0.5-1 um; images taken at 4 K (Fig. 3 caption).
- Modelling (pp. 6-7, 10): 2D finite-element London-Pearl; weak-pinning potential from local suppression of condensation energy.
- Electrical testing (pp. 12-13): ICE-T cryocooler; double mu-metal shield ~1e5; margins of I_main, I_out, input amplitude.
- Sample lists: Table S1 gives Sample A (Figs. 1, 3, S11-S13; 2 SC layers), B Area 1 (Figs. 4, 5, S2-S10), B Area 2 (Figs. 6, S14-S16), C (Fig. 7; 5 SC layers), D (Fig. 8, S17-S19; 7 SC layers). Methods (p. 24): "All four samples (Sample A, B, C, and D)". The conclusion (p. 17) names a "five-superconducting-layer" circuit and an eight-metal-layer SFQ circuit. S5.2 also mentions "another chip with no visible defects", with no data shown.
- Left unstated: how vortices are counted and by whom; what defines a region of interest and a pinned site; number of repeats per point; thermometry and its uncertainty; pulse duration for Figs. 3, 4, 6 in the main text; field calibration and remanent field; how a margin is defined and its step size; driveline geometry of Sample D; warm-up/cool-down rates.

## 5. Supplementary material

Supplied in the PDF (pp. 32-51). No referenced item is missing. The arXiv source download returned the PDF itself, with no ancillary files.

## 6. Data and code availability

"The data supporting this study are available on request from the corresponding author." No code statement.

## 7. Headline claims

1. Deterministic control of vortices in a dual-Tc architecture (abstract). Tier 2.
2. The architecture circumvents strong pinning through a higher-Tc, higher-mobility layer (abstract, pp. 3-4). Tier 2.
3. SQUID microscopy shows transport with direction set by pulse order and polarity (abstract, Fig. 1). Tier 2.
4. Complete clearing across a broad field range (abstract, Fig. 6). Tier 2.
5. A current-temperature operating window (pp. 9-10, Figs. 4-5). Tier 2.
6. The method is applied in complex multilayer circuits (abstract, Figs. 7-8). Tier 2.
7. Margins of superconducting digital electronics are restored without shielding (abstract, Fig. 8). Tier 2.
8. Restoration is repeatable and deterministic (p. 5, p. 17). Tier 2.
9. Free-energy calculations explain the transport (abstract, Fig. 2). Tier 2.

## 8. Open questions

- Q-1 (pp. 35-41): why do the temperatures printed on Figs. S3-S10 differ from those plotted in Figs. 4 and S2?
- Q-2 (pp. 21, 35): are 7-15 vortices in the region of interest possible at 1.1 uT?
- Q-3 (p. 50): does the full paired sweep restore I_main in every series?
- Q-4 (p. 51): is the shielded state flux-free and repeatable when I_main takes two regimes?
- Q-5 (pp. 13, 49): which layers are superconducting at the 8.8 K pulse temperature?
- Q-6 (pp. 13, 21): can 0.75 mA move vortices in NbN at 8.8 K, given Fig. 5 and Fig. 2h?
- Q-7 (pp. 11, 22): do the quoted clearing range and residual numbers match Fig. 6b?
- Q-8 (pp. 20, 34): what is Sample A's driveline geometry?
- Q-9 (p. 21): how many zero counts rest on excluding pinned sites?
- Q-10 (p. 3): what supports "long considered unsolvable"?
