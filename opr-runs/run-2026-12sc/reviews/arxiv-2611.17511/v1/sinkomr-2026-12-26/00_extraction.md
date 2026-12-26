# Extraction

## 1. Bibliographic header

- **Title:** PDF: "Non-ergodic Area Scaling of Andreev Transport in Al/AlOx/Al Josephson Junctions". arXiv listing: "... Al/AlO$_x$/Al Tunnel Junctions". The two differ.
- **Authors:** David J. Perello, Marco Coraiola, Minje Park, Cliff Chen, Hanho Lee, Abhishek Banerjee, Gil Refael, Yuki Sato
- **Venue:** arXiv preprint (cond-mat.mes-hall). **Identifier:** arXiv:2611.17511v1 (12 Nov 2026). Publicly available. 35 pages with Supplementary Information.
- **Notices:** none on the arXiv abstract page (https://arxiv.org/abs/2611.17511v1), read 2026-12-26. No ancillary files listed.

## 2. Abstract (verbatim, arXiv listing)

"State-of-the-art superconducting qubits rely on Al/AlO$_x$/Al Josephson junctions (JJs) as a nonlinear element with an ideal sinusoidal current-phase dependence, with its inductance set by the junction area and oxidation conditions. This idealization holds only if the many conduction channels through the amorphous AlO$_x$ barrier transmit weakly and almost identically. Here, we measure the second-order subgap Andreev current, which sets the second Josephson harmonic, in Al/AlO$_x$/Al JJs. For junction sizes relevant to qubits, we find that this current is dominated by $\lesssim 300$ effective channels whose transparencies exceed the ideal tunneling limit ($\lesssim 10^{-6}$) by orders of magnitude. For small and high-aspect-ratio junctions, increasing the junction size does not average out the effect of these high transparency channels but instead adds additional channels of even greater transparency. The trend inverts once both the width and length of the junction exceed a critical length scale, above which the effective transparency decreases with area. This non-ergodic scaling of the Andreev current is reproduced by simulations and attributed to non-self-averaging statistics of the transparency distribution, which arise from variations in oxide thickness. The effect is largely invisible to the normal-state conductance used to target the inductance and reveals unexpected geometric and size-related trade-offs for scaling superconducting qubit systems to large numbers of junctions."

## 3. Figures, tables, equations

- **Fig. 1** (p3): schematic of ergodic vs non-ergodic area scaling. Model drawing, no data.
- **Fig. 2** (p5): a, I-V of three 120 Torr·min junctions (0.054, 0.080, 0.153 um2). b, log |I|; dashed lines mark I1 (near 400 uV) and I2 (drawn over about 290-360 uV). Read from the 600 dpi crop: I2 about 4e-11, 1.7e-10, 5.5e-10 A; the 0.054 um2 trace fluctuates by about 1e-11 to 6e-11 A in that window; the 0.153 um2 trace has a maximum near 270 uV (about 7.5e-10 A) and is flat or slightly falling from 290 to 340 uV. c, schematic.
- **Fig. 3** (p6): Gn, tau_e = I2/I1 and Ne = hGn I1/(2e2 I2) vs A. HAR A: tau_e about 1.25e-3 (0.045 um2) to 8e-3; HAR B 1.2e-3 to 9e-3, flat above about 0.4 um2; HAR C 6.8e-3 to 2.5e-2 (0.25 um2), 2.1e-2 at 0.45 um2, jump from 1.05e-2 to 2.2e-2 near 0.11 um2 (each +/-10 %, log axis). Ne: HAR A/B about 230-800, HAR C 60-170, Square A about 40-60 below 0.15 um2. Insets: Ne = 274 +/- 5 (HAR A, B), 47 +/- 4 (Square A).
- **Fig. 4** (p8): a, two-region schematic. b-e, simulations. f,g, data and fits.
- **Fig. 5** (p11): a,b, simulated channel histograms and top-n shares. c, map of tau_e/16 with fitted points.
- **Table 1** (p10): dI 1.29-1.55 nm, sigma_I 0.222-0.290 nm, sigma_I/dI 0.172-0.199, dII 0.97-1.09 nm; lth = 340 nm, Ath = 0.141 um2, sigma_II = 0.10 nm (fixed).
- **Eqs. 1-5**: CPR; tau_e; Ne; A_I, A_II; tau(d) = (C/d) exp(-2 kappa d), kappa = 5.49/nm at theta = 1.15 eV, n_ch = 1e6/um2.
- **Table S1** (p19): 134 junctions; Rn A medians 340-3474 Ohm um2.
- **Table S2** (p25): small-junction fits (d, sigma) = (1.498, 0.285), (1.302, 0.226) nm.
- **Fig. S1** (p20): circuit, four-probe, two-stage RC plus powder filters.
- **Fig. S2** (p21): Square Set B (4, 87, 480 Torr·min); inset of b gives Ne = 349 +/- 27.
- **Fig. S3** (p21): tau_e and Ne/A vs exposure.
- **Fig. S4** (p22): I2 and I2/A vs A. Read from a 400 dpi crop (+/-10 %), I2 at 0.348 then 1.712 um2: 4.3e-9, 3.7e-9 A (15 Torr·min); 2.1e-9, 1.33e-9 (30); 6.3e-10, 3.4e-10 (120); 2.1e-10, 1.2e-10 (240).
- **Figs. S5, S6** (p26-27): moment convergence, simulations.
- **Fig. S7** (p32): normal vs log-normal solution search.
- **Fig. S8** (p34): order-statistics fits and Monte Carlo; MC 10-90 % bands span more than a decade.
- **Fig. S9** (p35): cost vs sigma_II (240 Torr·min only).

## 4. Methods

- Shadow-evaporated Manhattan junctions on high-resistivity Si, static O2 oxidation, 4-480 Torr·min (p4, p18).
- A = l w + 2 l tb; l, w SEM-measured (duplicate wafer) for Square A, design values otherwise (p4, p19).
- Dilution refrigerator, 10 mK; voltage source, SR560, SR570, Keithley 7510 (p19). Delta = 180 ueV assumed (p4).
- Gn from a linear fit well above 2Delta; I1, I2 "as in Fig. 2b" (p4).
- Fit: Simmons low-bias tau(d), normal thickness distribution, deterministic order statistics, cost Eq. S31 on log tau_e, log Ne, log Gn/A; theta = 1.15 eV and sigma_II = 0.10 nm fixed (p33).

Sample lists: abstract "Al/AlOx/Al JJs"; p3 "134 JJs"; p4 HAR Sets A, B, C and Square Sets A, B; Table S1 gives ten series (Square A x4: 8, 16, 17, 16; Square B x3: 7, 10, 12; HAR A 22, B 16, C 10; total 134). Figs. 2-4 show HAR A-C and Square A; Square B is in Fig. S2 and Fig. 5c.

Left unstated: tb; the bias voltage or window used for I1 and I2; offset or background subtraction; sweep averaging; how error bars were obtained; which HAR C l, w go with which area; which points enter the Ne power-law fit; any exclusion rule beyond the two named outliers.

## 5. Supplementary material

Supplied within the PDF (S1-S5, Tables S1-S2, Figs. S1-S9). Nothing referred to is missing.

## 6. Data and code availability

"Data supporting the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

1. The second-order subgap current is dominated by <~300 effective channels for qubit-relevant sizes (abstract). Tier 2.
2. Their transparencies exceed the ideal tunneling limit by orders of magnitude (abstract). Tier 2.
3. For small and high-aspect-ratio junctions, tau_e grows with area (abstract; Fig. 3b,e). Tier 2.
4. Adding area adds channels of greater transparency (abstract). Tier 2.
5. The trend inverts once both width and length exceed a critical length (abstract; Fig. 3e). Tier 3.
6. The scaling is reproduced by simulations (abstract; Fig. 4f,g). Tier 2.
7. It is attributed to non-self-averaging statistics from oxide-thickness variation (abstract). Tier 3.
8. The effect is largely invisible to Gn (abstract). Tier 1.
9. It reveals geometric and size trade-offs for scaling (abstract). Tier 2.

## 8. Open questions

- Q-1: At what bias are I1 and I2 read, and does the ratio equal <tau2>/<tau> there? (p4, Fig. 2b)
- Q-2: Does the measured subgap I-V have the threshold and shape expected for two-particle processes? (Fig. 2b)
- Q-3: Is I2 of the smallest junctions above the noise? (Fig. 2b, S4)
- Q-4: Can the two-region model give an I2 that falls with area? (Fig. S4a)
- Q-5: How large a junction-to-junction scatter does the fitted distribution predict, against the measured scatter? (p33, Fig. S8)
- Q-6: Are the thinnest channels physical at the fitted (d, sigma)? (p25)
- Q-7: What is tb? (p4)
- Q-8: Is the square/HAR difference geometry, or batch and area range? (p5-6)
- Q-9: Does "order of magnitude" hold for HAR C? (p5)
- Q-10: Does the junction contribution reach the size needed to explain the harmonics in Ref. [21]? (p10)
- Q-11: Why is the preprint title different on the listing and in the PDF?
