# Phase 0: Extraction

## 1. Bibliographic header

- Title: Density-dependent photocarrier recombination in γ-InSe
- Authors as printed: Vivek Jain, Salman Ahsanullah, Neema Rafizadeh, Gbenga S. Agunbiade, Hui Zhao
- Venue: arXiv preprint (cond-mat.mtrl-sci), arXiv:2611.31537v1, 23 Nov 2026; publicly available; 14 pages, 6 figures
- Landing page (https://arxiv.org/abs/2611.31537v1, opened this run): no correction, withdrawal or journal reference shown.
- Experimental paper with new measurements (AFM, PL, pump-probe reflectance): in scope.

## 2. Abstract (verbatim, from the paper; the listing's text is the same apart from markup)

"We studied the photocarrier dynamics in γ-InSe using femtosecond transient reflectance spectroscopy. By measuring the dependence of the differential reflectance on the injected carrier density, we established an empirical relation between the optical response and carrier density, allowing quantitative analysis of the recombination dynamics. The carrier decay exhibits a strong density dependence, indicating a substantial contribution from nonlinear recombination. At high carrier densities, the dynamics are dominated by a second-order recombination process, with a rate constant of 3.8 × 10−6 cm3 s−1. At low densities, the decay becomes approximately exponential, with a carrier lifetime of about 7 ps. We also resolved an initial rise of the band-edge response with a time constant of less than 1 ps, which is attributed to hot-carrier cooling. These results reveal the competition between first-order and second-order recombination in γ-InSe and provide quantitative insights into its ultrafast photocarrier dynamics."

## 3. Figures, tables, equations

Figures 2–6 are vector drawings. Values marked "vector" were read from the drawn curve coordinates in the PDF (converted with pdftocairo), calibrated on the axis ticks; reading uncertainty about ±0.01 in N (10^17 cm^-3), ±0.02 in ΔR/R0 (10^-3).

- Fig. 1 (p.4): schematic, micrograph, AFM with height profile; steps labelled 33 nm (hBN) and 87 nm (InSe). The profile has no height axis of its own.
- Fig. 2 (p.5): PL spectrum, 632.8 nm, 55 µW. Stated peak 1.265 eV; smoothed maximum of the drawn curve 1.256–1.258 eV (vector).
- Fig. 3 (p.6): (a) −ΔR/R0 vs delay at six probe energies, 1.5 µJ/cm^2; (b) peak vs probe energy, maximum 2.54×10^-3 at 1.228 eV.
- Fig. 4 (p.7): (a) −ΔR/R0 to 75 ps at twelve fluences 0.23–7.38 µJ/cm^2; (b) peak vs injected density with fit ΔR/R0 = −Ssat N/(N+Nsat), Nsat = 1.88×10^17 cm^-3, Ssat = 6.89×10^-3; (c) converted N(t) to 10 ps. Vector values at 9.7 ps (N0 → N, 10^17): 0.15→0.097, 0.30→0.179, 0.51→0.292, 1.02→0.47, 2.03→0.494, 2.54→0.464, 3.56→0.372, 4.87→0.314. −ΔR/R0 at 20 ps (10^-3): 1.02→0.80, 2.03→0.71, 4.87→0.38.
- Eq. (1) (p.8): dN/dt = −N/τ − γN^2. Eq. (2): N0/N(t) − 1 = γN0 t.
- Fig. 5 (p.9): (a) N0/N(t) − 1, 1.5–5 ps, linear fits drawn from about 2 to 4 ps; (b) slopes vs N0 with line fitted to N0 = 2.03–4.87×10^17; γ = 3.8×10^-6 cm^3/s. The drawn line runs from about (2.03, 0.27 ps^-1) to (4.87, 1.35 ps^-1), so it extrapolates to about −0.5 ps^-1 at N0 = 0.
- Fig. 6 (p.10): N(t) at N0 = 0.15, 0.30, 0.51 (10^17), with fitted rise and decay curves. Labels: rise 0.6±0.3, 0.5±0.2, 1.0±0.2 ps; decay 6.9±2.6, 8.6±1.6, 6.5±0.4 ps. Drawn decay curves run from (2.1 ps, 0.141) to (10.8 ps, 0.082); (2.1, 0.272) to (10.8, 0.153); (2.1, 0.517) to (11.0, 0.261).

## 4. Methods

- Sample (pp.3–4): one exfoliated γ-InSe flake (2D Semiconductors crystal), 87 nm, on 0.5 mm quartz, capped with 33 nm hBN, assembled in Ar, annealed. Abstract: "γ-InSe"; Sec. I: "an hBN-protected, 87-nm-thick γ-InSe flake"; conclusion: "bulk-like γ-InSe". All figures are from this one flake.
- PL (p.4): He–Ne, 55 µW, room temperature, quartz background subtracted.
- Pump-probe (p.5–6): 80 MHz Ti:sapphire + OPO; pump 410 nm (3.024 eV); idler probe; normal incidence, spots about 6 µm; chopper about 3 kHz; lock-in; air, room temperature.
- Density (p.7): T0 = 0.32, R0 = 0.40, A0 = 0.28; exponential depth profile; 8.9 (front), 4.8 (back), 6.6 (average) ×10^16 cm^-3 per µJ/cm^2.
- Analysis: saturation calibration of peak signal; inversion at all delays; linear fits of N0/N−1; exponential fits.
- Left unstated: pulse duration and time resolution; definition of fluence and spot size (peak or average, FWHM or other); absorption coefficient used and its source; fit windows; form of the fit functions (any constant offset); fit weights and uncertainty method; number of repeats; time zero; probe fluence.

## 5. Supplementary material

None referred to and none supplied; the arXiv listing shows no ancillary files.

## 6. Data and code availability

No statement in the paper.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| The signal–density relation allows quantitative analysis | Abstract; p.8 | 2 |
| Decay depends strongly on density | Abstract; Fig. 4 | 1 |
| Nonlinear recombination contributes substantially | Abstract | 2 |
| High-density dynamics dominated by second-order recombination | Abstract; Fig. 5 | 2 |
| γ = 3.8×10^-6 cm^3/s | Abstract; Fig. 5b | 2 |
| Low-density decay approximately exponential, lifetime about 7 ps | Abstract; Fig. 6 | 2 |
| Rise under 1 ps | Abstract; Fig. 6 | 1 |
| The results reveal the competition between first- and second-order recombination | Abstract | 2 |

## 8. Open questions

- Q-1 (p.10): Are the decay curves in Fig. 6 pure exponentials, or do they include a constant? 
- Q-2 (p.7): Why do the higher-fluence traces fall below lower-fluence traces after a few ps?
- Q-3 (p.9): Why does the high-density line in Fig. 5b extrapolate to a negative slope at N0 = 0?
- Q-4 (p.8): How many carriers are lost before the signal peak that calibrates the density?
- Q-5 (p.7): Is the quoted fluence a peak or a spatial average, and how does the probe weight the profile?
- Q-6 (p.5): Is the PL peak 1.265 eV, when the plotted maximum is near 1.257 eV?
- Q-7 (p.7): What accounts for the signal that persists to 40–70 ps?
- Q-8 (p.4): What data show the stability and degradation statements?
- Q-9 (p.6): What is the pump-probe time resolution?

No text addressed to a reviewer or AI system was found.
