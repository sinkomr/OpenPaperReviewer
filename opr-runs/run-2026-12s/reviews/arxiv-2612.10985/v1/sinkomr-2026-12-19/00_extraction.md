# Phase 0: Extraction

Page numbers are those of the PDF as downloaded (31 pages: main text pp. 1-8, Supplementary Material pp. 9-31, where "Suppl. p. n" is the supplement's own page number, PDF page n+8). Values read off plots were read from panels rendered at 300 dpi or more.

## 1. Bibliographic header

- **Title:** Disentangling geometric contributions to critical current oscillations in ring-shaped Josephson junction arrays
- **Authors as printed:** D.H. Wielens, S.B. Reintsema, T.S. Reintsema, G. Wiersma, M. Lankhorst, C.M.M. Rosário, C. Li, and A. Brinkman (MESA+ Institute, University of Twente, The Netherlands)
- **Venue:** arXiv preprint, cond-mat.supr-con
- **Identifier:** arXiv:2612.10985, version v1 (submitted 7 Dec 2026; the PDF is dated "December 8, 2026" on its first page). Reviewed: v1.
- **Publicly available:** yes (arXiv). The listing says "8 pages, 4 figures + 23 pages of supplementary material".
- **Notices:** the arXiv abstract page (opened in this run) shows no correction, withdrawal, retraction or expression of concern, no ancillary files and no journal reference. The DOI line reads "arXiv-issued DOI via DataCite (pending registration)".

## 2. Abstract (verbatim)

"Ring-shaped Josephson junction arrays can be used as interferometric devices to detect fractional charges which are coupled to vortices at the interface with a topological insulator due to axion electrodynamics. In our previous work [Nanotechnology, 32, 435001 (2021)] we demonstrated how vortices occupying the central hole of the array lead to an additional low-field modulation of the critical current as a function of the applied magnetic field. The device fabrication with topological flakes hampered the detection of many oscillation periods which are required to disentangle topological and trivial oscillations. In this work, we fabricate Josephson junction arrays of different sizes on deposited thin films of the topological insulator and thin films of gold as a reference material. We carefully investigate oscillations in different magnetic field regimes and attribute them to the different geometric areas of our samples. While the devices do not show signs of any topological signals, the results provide a framework for the analysis of complex-shaped Josephson junction array devices."

The arXiv listing abstract is identical to the one in the paper.

## 3. Figures, tables and equations

- **Fig. 1 (p. 2).** Device geometry: N x N Nb islands, lattice constant a, hole made by removing "the middle M x M islands"; innermost ring has M+2 islands per side, outermost N (Sec. II); 3D render N=40, M=20; SEM with island radius 75 nm, separation 50 nm. Nb 60 nm + 2 nm Pd cap on 10 nm (Bi1-xSbx)2Te3 (BST, MBE) or ~110 nm sputtered Au on Al2O3 (p. 1). Lattice constant of the shown device a = 200 nm (p. 4).
- **Fig. 2 (p. 3).** RCSJ simulations (pyJJAsim), beta_L = 0, all vortex configurations with 0 or 1 vortex per plaquette. (a) Square 2x2 to 5x5 arrays, Ic(f) normalised. (b) N=5, M=2: Ic(0) of the n_hole=0 branch read as 0.80 +- 0.02; n_hole=1 peak at f ~ 0.13 +- 0.01; legend lists n_hole = 0 to 6. (c) N=6, M=3: "only vortices in hole" curve peaks at f = 0.0, 0.07, 0.135, 0.205, 0.27 (+-0.01); Ic(0) of that curve 0.66 +- 0.02; legend lists n_hole = 0 to 10. Text (p. 3): expected drop of Ic(0) to 4/5 (b) and 2/3 (c); "8 oscillations over f in [0, 1/2] ... practically reduced to 4".
- **Fig. 3 (p. 4).** (a) dV/dI map of an Au array N=40, M=20, a = 200 nm, 500 mK, B from about -110 mT to +30 mT; dashed lines at f = 0, -1/3, -1/2, -2/3, -1, -4/3, -3/2, -5/3, -2 (B0 = 51.7 mT in the text); visible dips in dV/dI at f = -1 (about -52 +- 2 mT), -2 (about -104 +- 2 mT) and 0; fractional features not clearly distinguishable by eye in the map as printed. The colour bar is labelled dV/dI (Ohm), scale 0-0.1 (checked on the rendered page in Phase 7; an "Ic (µA)" string in the text layer belongs to the y-axis of panel b). (b) Ic(B) of the same device from a V(I,B) map, 200 to 600 uA, B from -10 to 10 G; coloured sawtooth regions are rescaled simulations; "Small" regime about -4 to +3.4 G; peak Ic about 580 +- 10 uA near -1.5 G. (c) Period DeltaB (Gauss) against M for R = 10: theoretical points (read, +-0.01 G) M=18: 0.48, 20: 0.42, 24: 0.33, 30: 0.24, 34: 0.20, 46: 0.13, 50: 0.11; measured points M=18: 0.60 and 0.30, 20: 0.44, 24: 0.30, 30: 0.22, 34: 0.19, 46: 0.12, 50: 0.12; dashed a/M^2 "guide to the eye" passing above the points at M<=20 and below them at M>=46.
- **Fig. 4 (p. 5).** dV/dI maps (numerical differentiation) for four devices, B = -15 to 15 G: (a) Au N=40, M=20, 500 mK, Ic up to ~570 uA; (b) TI, same geometry, 30 mK, Ic about 0.9 uA, colour scale 0-700 Ohm; (c) Au N=54, M=34, 500 mK; (d) TI N=54, M=34, 30 mK, Ic about 0.7 uA. Au maps show additional features outside the fully superconducting region; TI maps show a single sharp edge.
- **Eq. (1) (p. 5).** N_eff = [ (1/R) (1/N_1^2 + ... + 1/N_R^2) ]^(-1/2); A_eff = (N_eff a)^2; A_tot = A_ff + A_eff (A_ff: flux focusing). Text: for the shown device (M = 20) "the effective hole size is not 20, but rather 29.63"; computed period 0.42 G.
- **Values in the text, Sec. V (p. 4-5).** B0 = Phi0/a^2 = 51.7 mT for a = 200 nm; measured DeltaB = 0.44 G; DeltaB expected from A_hole = (M a)^2: 1.29 G; theoretical DeltaB from A_tot: 0.42 G; outlier at {M = 18, DeltaB = 0.3 G}.
- **Fig. S1 (Suppl. p. 4, PDF p. 12).** Simulated period f(0 to 1) between the n_hole = 0 and 1 peaks against M^-2 for N = M + 10, M = 6 to 37; dashed line "Fit (Delta f ~ Phi0/(aM)^2)" of slope 0.89 (pixel fit 0.892) passes close to the points for M >= 13 (the dots lie at 0.88 M^-2 at M = 12, about 0.95 M^-2 for M >= 25); measured examples: M = 10: 0.0085, M = 15: 0.0040 (+-0.0002).
- **Fig. S2, Sec. C (Suppl. p. 5-6).** Measurement schematic; RC filter cut-off ~70 kHz; voltage gain 100 to 10000.
- **Eqs. S1-S31, Fig. S3 (Suppl. p. 7-12).** Derivation of the effective hole size: SQUID, ring, and multiple rings in parallel with a common vortex number n.
- **Figs. S4, S5, Eqs. S1-S3 of Sec. E (Suppl. p. 13-15).** COMSOL flux-focusing map and the area formula A_ff = L W - W^2/2 + (1/2)(L - W)^2 tan(alpha)/(1 + tan(alpha)/tan(2 alpha)) (Eq. S3; the text layout of the PDF extraction misplaces the denominator, checked on the page image). The values of L, W and alpha are not given as numbers; Fig. S5 draws the geometry to scale (1 um bar) for an array matching the 54/34 device.
- **Fig. S6 (Suppl. p. 16).** SEM images: (a) TI N=36 M=16; (b) TI 38/18; (c) TI 40/20; (d) TI 44/24; (e) TI 50/30; (f) Au 54/34; (g) TI 70/50; (h) Au 40/20; (i) TI 54/34. Text: panels b and d "severely disordered".
- **Fig. S7 (Suppl. p. 17, PDF p. 25).** Low-field Ic(B), period printed in each panel: (a) 0.36, (b) 0.46, (c) 0.44, (d) 0.42, (e) 0.22, (f) 0.19, (g) none ("no oscillations were present"), (h) 0.44, (i) 0.19 G. Total Ic: (a) 0.8-1.8 uA; (c) 0.65-0.82 uA; (f) ~420 uA with a flat top; (h) 500-585 uA; (g) 0.3-0.6 uA.
- **Fig. S8 (Suppl. p. 18).** Intermediate-field dV/dI maps of the same nine devices (5-point smoothing along the current axis).
- **Sec. I, Fig. S9 (Suppl. p. 19).** Plaquette geometric inductance L = 2 pi r mu0 ln(r/s) with r = a/sqrt(2), s = (1/3) x island radius: stated 1.9 pH (recomputed: 1.93 pH). No beta_L value is given.
- **Fig. S10 (Suppl. p. 20).** Simulated Ic(f) for N=40, M=20 (beta_L = 0): envelope over f from -0.048 to +0.048; kink at f ~ 0.012; n_hole = 5 peak at f = 0.0098 and n_hole = 8 peak at f = 0.0144 (panel labels; these straddle the kink and give 0.0015 per vortex); the envelope ripple near f = 0, before the kink, has a spacing of 0.00198 +- 0.0001 (peaks read from f = -0.010 to +0.006, n_hole = 5 at 0.0100); Ic(f = 0) = 0.39 on the same normalisation (ideal for 20 open rows: 20/40 = 0.5).
- **Fig. S11 (Suppl. p. 22, PDF p. 30).** (a) Au N=66, M=46, 500 mK: oscillations marked from n = 0 at B = -1.67 G to n = 49 at B = -7.95 G (spacing 0.128 G); Ic 40-65 uA. (b) Simulations with beta_L = 0, 0.25, 0.5, 0.75, 1: the kink moves to higher n_hole and the envelope flattens; Ic(f = 0) = 0.222 (beta_L = 0) and 0.200 (beta_L = 1) in units of N Ic per junction if the normalisation is that of Fig. 2, which the caption does not state (ideal for 20 open rows: 20/66 = 0.303); ripple spacing 0.00042 in f at beta_L = 0 (0.21 G).

No numbered tables.

## 4. Methods

Samples (Sec. II, pp. 1-2; Fig. S6, Suppl. p. 16):
- Substrate Al2O3; 10 nm MBE (Bi1-xSbx)2Te3 film (details deferred to Ref. [19]) or ~110 nm sputtered Au; e-beam lithography and lift-off of 60 nm Nb with 2 nm Pd cap; island radius 75 nm and gap 50 nm in the pictured device (Fig. 1c); a = 200 nm for the N=40, M=20 Au device (p. 4).
- Devices (Fig. S6): nine, TI: 36/16, 38/18, 40/20, 44/24, 50/30, 54/34, 70/50; Au: 54/34, 40/20 (N/M). A tenth device, Au N=66, M=46, appears only in Suppl. Fig. S11. The main text says "many different devices" without a number.
- Sample lists: the main text names Au 40/20 (Figs. 3a, 3b, 4a), TI 40/20 (4b), Au 54/34 (4c), TI 54/34 (4d); Fig. 3c shows eight periods at M = 18 (twice), 20, 24, 30, 34, 46, 50; Fig. S7 shows nine panels at M = 16, 18, 20, 24, 30, 34, 50, 20, 34.

Measurement (Sec. IV, p. 3-4; Suppl. Sec. C):
- Oxford Triton 200 dilution refrigerator. TI devices at base temperature (typically 30 mK); Au devices at 0.5-1 K to limit Ic.
- Lock-in dV/dI versus dc bias current; or oscilloscope IV: Agilent 33220A sawtooth at 17 Hz into a QuTech IVVI current source; voltage amplified, digitised with NI PCI-5992 (the supplement says PXI 5922), up and down sweeps, repeated and averaged.
- Magnet supply Oxford IPS 120-10 with a Keithley 2400 for fine field.
- Ic extracted from V(I,B) maps (criterion not stated); differential resistance by numerical differentiation with 5-point smoothing (Suppl. Sec. H).

Simulation (Sec. III; Suppl. Sec. A, B, J, K):
- pyJJAsim RCSJ package (Ref. [20], author is a co-author); homogeneous junctions; beta_L = 0 unless noted; vortex configurations limited to 0 or 1 vortex per plaquette ([28]); all configurations enumerated by binary counting (N=6, M=3 took several days, [29]); larger arrays simulated for the hole-only configurations (Fig. 3b, S10, S11).
- Topological effects are not in the simulations ("Note that the topological effects are not taken into account for any of the simulations performed", Suppl. p. 3).

Analysis:
- Effective area by concentric rings (Suppl. Sec. D); flux focusing by a COMSOL magnetostatic model with perfect screening in the leads and transparent islands (Suppl. Sec. E); inductance estimate (Suppl. Sec. I).
- Fig. 3b: simulated x-axis "rescaled" to overlay the experiment; the factor is not given.

Left unstated:
- Number of devices measured and criteria for which are shown; uncertainty on any period, Ic or B0; how a period was extracted (number of peaks, fit or peak spacing); Ic criterion and voltage threshold; the field calibration of the magnet and the offset of the zero-field peak (peak near -0.7 to -1.7 G in Figs. S7, S11a); film characterisation of BST (carrier density, thickness uniformity) beyond Ref. [19]; contact resistances and junction transparency; the lead dimensions L, W and the angle alpha used in A_ff; the per-junction Ic and any beta_L estimate; the exact positions of the removed islands in the simulations of Fig. 2; the scale factor of Fig. 3b; the data and code used for the figures.

## 5. Supplementary material

- Supplied: the supplement, 23 pages (Secs. A-K), part of the same PDF.
- Referred to by the main text and not supplied: none found. "Sec. A" (simulation code) is described only in the text; the code itself is Ref. [20] (GitHub), and the updated fork is in Suppl. [S7]. The arXiv page lists no ancillary files.

## 6. Data and code availability

No data or code availability statement. The simulation package is cited (Ref. [20], [S7], GitHub); no measured data are said to be available.

## 7. Headline claims

| Id (provisional) | Claim | Location | Tier |
|---|---|---|---|
| H1 | "We carefully investigate oscillations in different magnetic field regimes and attribute them to the different geometric areas of our samples." | Abstract | 2 |
| H2 | "While the devices do not show signs of any topological signals" | Abstract | 2 |
| H3 | "the results provide a framework for the analysis of complex-shaped Josephson junction array devices." | Abstract | 2 |
| H4 | "We find that the oscillation period does not directly scale with the hole size, but it rather requires the concept of an effective hole size in combination with the standard flux focusing." | Sec. VII, p. 7 | 2 |
| H5 | "we find a good correspondence between the experimental and theoretical oscillation periods, where for the latter we find 0.42 Gauss." | Sec. V, p. 5 | 2 |
| H6 | "The extracted experimental oscillation period matches well with the theoretically predicted period for all devices except for the outlier" | Sec. V, p. 6, Fig. 3c | 2 |

The sentence in Sec. I, p. 1 that the work "forms a benchmark for future studies on topological effects in ring-shaped Josephson junction arrays" (tier 2) is a significance statement of the introduction, not of the abstract or title, and is not listed as headline.

## 8. Open questions

- Q-1. Fig. 1 says the hole is made by removing the middle M x M islands (innermost ring M+2 islands per side), but Sec. III text (p. 3) takes Ic(0) to fall to 4/5 for M=2 and 2/3 for M=3, which fits a hole M plaquettes wide (M-1 islands removed); Fig. 2b, c have N-M odd, so a symmetric hole is impossible if M islands are removed. Which convention do Fig. 2, Fig. S1, Fig. S10 and Eq. (1) use? (pp. 2-3, 5)
- Q-2. Fig. 2b, c legends list n_hole up to 6 (M=2) and 10 (M=3), while the text says the hole holds M^2 vortices at f = 1 (4 and 9). (p. 3)
- Q-3. The simulation overlay in Fig. 3b required rescaling the x-axis. By what factor, and what does the unrescaled simulation give? (p. 5, Fig. 3b)
- Q-4. Eq. (1) gives N_eff = 29.36 (not 29.63) for rings of 22, 24, ..., 40 islands per side; which ring sizes were used? (p. 5)
- Q-5. Fig. S1 (R = 5, N = M + 10) shows a simulated period close to 0.9 M^-2 (0.88 to 0.95), while Eq. (1) gives a period smaller than that, by a factor of about 1.7 (M = 15) falling to about 1.3 (M = 37), for the same geometries; Fig. S10 gives 0.00198 per vortex near f = 0 for N=40, M=20 against 0.00116 from Eq. (1), and Fig. S11b 0.00042 against 0.000317 for N=66, M=46. Does the effective-area expression describe the paper's own simulations? (Suppl. pp. 4, 11-12, 20)
- Q-6. The values of L, W and alpha behind A_ff are not given; what is A_ff for each device, and is it a fitted or a computed quantity? (Suppl. pp. 13-15)
- Q-7. Fig. 3c against Fig. S7: S7b (M=18) prints 0.46 G, Fig. 3c shows 0.60 and 0.30 G at M=18; S7d (M=24) prints 0.42 G, Fig. 3c 0.30 G; S7g (M=50) is said to have no oscillations, Fig. 3c has a point at M=50 (0.12 G); S7a (M=16, 0.36 G) is not in Fig. 3c; the M=46 device has no period stated in the supplement. Which values are plotted? (p. 4; Suppl. pp. 17, 22)
- Q-8. Fig. 3c has no error bars on measured or theoretical periods, and the "theoretical" period depends on A_ff. What is the uncertainty? (p. 4)
- Q-9. The conclusion says the plaquette physics "remains unchanged for our devices", but only one Au device is shown at high field (Fig. 3a). Are TI devices' high-field data available? (pp. 4, 7)
- Q-10. Fig. 3a: only f = -1 and -2 show clear features; are the fractional peaks (-1/3, -1/2, ...) resolved? (p. 4)
- Q-11. Sec. I of the supplement gives L = 1.9 pH but no beta_L; with Ic of ~0.57 mA across 40 parallel rows, beta_L = 2 pi L Ic_junction / Phi0 is about 0.1, not larger than 1 as stated in Suppl. Sec. K. Which Ic_junction and L were used? (Suppl. pp. 19, 22)
- Q-12. The TI and Au devices were measured at different temperatures (30 mK against 0.5-1 K), with Ic differing by a factor of about 600 (about 0.9 uA against about 570 uA, Fig. 4a, b). What sensitivity to a 4 Phi0 component do the TI data have, and what is the expected signature in these devices? (pp. 3-5, Suppl. p. 17)
- Q-13. Ref. [16] is printed as "arXiv:2025.06334v2 (2026)", which is not a valid identifier. (p. 7)
- Q-14. The text says SEM panel (b) of Fig. S6 corresponds to the outlier at M=18, but Fig. S7b, the matching panel, prints 0.46 G, not 0.3 G. (p. 6; Suppl. p. 17)
- Q-15. The supplement says the digitiser is a "PXI 5922"; the main text says "NI PCI-5992". (p. 3; Suppl. p. 6)
- Q-16. Is the expected 4 Phi0-period signal quantified anywhere for these devices (amplitude, field period in Gauss), so that its absence can be judged? (pp. 1, 7)
- Q-17. No statement of data or code availability. (all)

No text addressed to a reviewer or to an AI system was found.
