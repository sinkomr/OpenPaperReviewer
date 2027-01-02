# Phase 0: Extraction

## 1. Bibliographic header

- Title: Electrical Control of Ultrafast Trion Dynamics in Single-Layer Transition Metal Dichalcogenide Transistors
- Authors as printed: Irantzu Landa, Charles J. Sayers, Francesco Gucci, Armando Genco, Nikil Paithankar, Luca Anzi, Roman Sordan, James A. Kerfoot, Alisson R. Cadore, Barbara L. T. Rosa, Evgeny M. Alexeev, K. Watanabe, T. Taniguchi, S. Tongay, Andrea C. Ferrari, Christoph Gadermaier, Giulio Cerullo, Stefano Dal Conte
- Server and identifier: arXiv:2612.37862v1 [cond-mat.mes-hall], 22 December 2026; public.
- Landing page (https://arxiv.org/abs/2612.37862v1): one version; no withdrawal or correction notice; no ancillary files seen. 36 pages including supporting information (SI).

## 2. Abstract

"In two-dimensional semiconducting transition metal dichalcogenides (TMDs), strong quantum confinement and reduced dielectric screening lead to tightly bound excitons and robust many-body physics including excitonic complexes, such as trions. Understanding the temporal evolution of such complexes following optical excitation and their response to external stimuli is essential for realizing their potential in optoelectronic applications. Here, we use broadband femtosecond transient absorption microscopy to investigate the influence of electrostatic doping via the field-effect on the ultrafast dynamics of trions in single-layer WS$_2$ and WSe$_2$. Near charge neutrality, we observe the transient all-optical formation of trions which manifests as a photoinduced absorption that builds up on a femtosecond timescale. For increasing electron doping densities however, we demonstrate a continuously tunable rise time of the trion signal from the picosecond to the femtosecond regime as a result of the competition between the photoinduced trion formation and increased bleaching of the trion ground-state absorption. Our findings elucidate the processes that govern the out-of-equilibrium optical response of excitons and trions in TMDs, providing insights into the fundamental properties of these materials on ultrafast timescales."

(Listing text; the PDF abstract reads the same.)

## 3. Figures, tables, equations

- Fig. 1 (p. 6): WSe2 device schematic; absorbance vs gate voltage (b, axis labelled ΔVG) and spectra at 0, 1, 2 V (c). X0 ≈ 1.715 ± 0.003 eV, X- ≈ 1.677 ± 0.003 eV.
- Fig. 2 (p. 8): WSe2 ΔR/R maps (a-c), spectra at 150 fs (d-f), X- dynamics at 0, 1, 2 V with fits (g-i), sketches (j, k). Points and fit curves in g-i are vector graphics and were extracted numerically: at 1 V the signal is 2.71 % at 200 fs, 3.31 % at 300 fs, 3.64 % at 500 fs, maximum 3.8 % near 800 fs; 10-90 % rise about 340 fs (0 V: 160 fs; 2 V: 170 fs). Uncertainty of extracted times about ±30 fs (50 fs sampling).
- Eq. 1 and 2 (p. 10): ΔR/R = IRF * [f_PB - f_PA]; f = (1 + exp(-t/τR)) H(t) (A1 exp(-t/τ1) + A2 exp(-t/τ2)).
- Fig. 3 (p. 12): WS2 absorbance vs VG (a, b); X- dynamics at 0-30 V in 5 V steps (c); fit A1, A2 (d), τ1 (e), τ2 (f). Readings (p. 12, ± symbol size): τ1 PB 445 to 358 fs; τ1 PA about 290 fs; τ2 PB 8.2 to 11.6 ps; τ2 PA about 2.4 ps; A1 PB 0.39 to 2.15; A2 PB 0.52 to 1.04; A1 PA about -0.77; A2 PA about -0.55. No τR is plotted or stated.
- Fig. S1 (p. 30): devices and transfer curves (room temperature). Fig. S2 (p. 32): room-temperature PL (X0 1.999 eV, X- 1.956 eV) and Raman. Table S1: Raman peaks. Fig. S3 (p. 33): WS2 ΔR/R maps to 4 ps and spectra at 100 and 2000 fs.

## 4. Methods

- Samples: two devices, one 1L-WSe2 FET with few-layer-graphene local gate and one 1L-WS2 FET with Si/SiO2 global gate, both hBN-encapsulated, dry transfer (SI p. 2-3). Abstract: "single-layer WS2 and WSe2". Data shown for one device of each.
- Reflectance contrast (SI p. 3), absorbance by transfer-matrix analysis. hBN thicknesses not given.
- Transient reflectance microscopy (SI p. 3-4): Ti:sapphire, NOPA pump, white-light probe, pump/probe 5/3 µm, resolution ≤ 150 fs, cross-polarized, CCD, mechanical delay. Repetition rate of the TA measurement and pump bandwidth not stated.
- Pump: WSe2 1.88 eV, 6.5 µJ/cm2 (p. 8); WS2 2.36 eV, 10 µJ/cm2 (p. 12). T = 8 K.
- X- dynamics: average over about 8 meV around the resonance (p. 9).
- Fit: Eq. 1-2 (p. 10-11).
- Unstated: fit range; which parameters were fixed, shared or bounded; τR values; IRF shape and how measured; time-zero determination; gate hysteresis; carrier densities; number of devices, repeats or spots; absorbed photon density; how amplitude units relate to Fig. 3c.

## 5. Supplementary material

SI included in the PDF. No referenced supplementary item is missing.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. Neutral regime: all-optical trion formation as a photoinduced absorption on a femtosecond (sub-150 fs) timescale (abstract, p. 9-10). Tier 2.
2. Continuously tunable trion-signal rise time from picoseconds to femtoseconds, over one order of magnitude (abstract, p. 4, 14). Tier 2.
3. Slow effective rise at intermediate doping, about 1 ps (p. 9-10, 12, 15). Tier 2.
4. The rise time is set by competition of photoinduced absorption and bleaching at the trion energy (abstract, p. 10-11, 14-15). Tier 2.
5. The results explain the spread of trion formation times in the literature by differing intrinsic doping (p. 4, 15). Tier 2.

## 8. Open questions

- Q-1: What are the fitted τR values, and do they stay within the IRF at all voltages? (p. 10-13)
- Q-2: How is "rise time" defined for the tunability statement? (p. 4)
- Q-3: Over what delay range were Fig. 3 data fitted, given τ2 of 8-12 ps and a 1.5 ps plot? (p. 12)
- Q-4: Were PA parameters fixed or bounded in the WS2 fits? (p. 11-13)
- Q-5: Eq. 2 has 1 + exp(-t/τR); is the rise form 1 - exp(-t/τR)? (p. 10)
- Q-6: Do Eq. 1's minus sign and the negative PA amplitudes of Fig. 3d double-count the sign? (p. 10, 12)
- Q-7: What is ΔVG in Fig. 1b? (p. 6)
- Q-8: Is the spectrum trion-dominated from 15 V or from 30 V? (p. 11-12)
- Q-9: Where is the exciton rise trace for the 0 V claim? (p. 9)
- Q-10: Do references 31 and 32 report fast trion formation? (p. 13)
- Q-11: Is 1.88 eV below the WSe2 quasiparticle gap by any margin? (p. 9)
- Q-12: Several reference records look wrong (refs 18, 40, 42, 53, 59). (p. 17-25)
