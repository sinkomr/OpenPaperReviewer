# Phase 0: Extraction

## 1. Bibliographic header

- Title: Combined surface-potential mapping and photocurrent microscopy with finite-element simulations reveal key electronic properties of CdS nanowires
- Authors (as printed): Carlo Höhmann, Moritz Wehrmeister, Daniel Lengle, Christian Strelow, Alf Mews, Tobias Kipp
- Server: arXiv:2612.05423v1 [cond-mat.mes-hall], submitted 3 Dec 2026; publicly available. Version reviewed: v1.
- Landing page https://arxiv.org/abs/2612.05423v1: no withdrawal, correction or retraction notice, no journal reference, no ancillary files.

## 2. Abstract (verbatim)

"We present a combined experimental and simulation-based approach to extract intrinsic charge-transport parameters of individual CdS nanowire devices. A Kelvin-probe force microscope interfaced with a laser-scanning microscope enables surface-potential mapping of the optoelectronic device under local laser illumination. By combining these measurements with photocurrent microscopy and finite-element modeling, we obtain a unique and self-consistent set of device parameters. Our analysis of the nanowire device shows that only a small fraction of donor electrons remains mobile in the nanowire, while hole transport is negligible and recombination is weak. The model reproduces measurements at different illumination positions and source-drain voltages and provides a detailed picture of the local band structure and carrier redistribution. More generally, this methodology offers a quantitative framework for studying charge transport and recombination in nanoscale semiconductor devices."

The arXiv listing abstract agrees.

## 3. Figures and tables

- Fig. 1 (p. 5): (a) setup sketch (tip above, laser from below, grounded ITO layer under SiO2 drawn); (b) AFM, height scale 0-83 nm, 500 nm bar; (c-e) KPFM maps: dark 0 V, centre illumination 0 V, dark +2 V.
- Fig. 2a (p. 6): surface potential along the NW, 0 V, centre illumination. Read from the 300 dpi crop (±0.03 V, ±0.05 µm): measured baseline 0.2-0.25 V, plateau 0.92 ± 0.03 V; simulated peak 1.07 V. Width at the 0.57 V level: measured 2.2 to 3.9 µm (1.7 µm), simulated 2.45 to 3.5 µm (1.1 µm). Edge bumps 0.38 V (x ≈ 0.15 µm) and 0.46 V (x ≈ 5.85 µm); on the contacts (x < 0, x > 6) about 0.2 V.
- Fig. 2b (p. 6): +2 V, dark (black) and near-drain illumination (red). Dark at x = 4 µm: measured 0.82 V, simulated 0.55 V. Red at x = 2 µm: measured 0.81 V, simulated 0.60 V. Red peak 1.1 V at 5.6 µm in both. Source-side level: dark 2.33 V; red 2.1 V at x = -0.35 µm and still rising; drain-side red 0.42-0.5 V.
- Fig. 3 (p. 7): I-V, near-drain illumination. Measured about -2.5 pA at -2 V and 10 ± 1 pA at +2 V; simulated -2.6 and 11.6 pA. At +0.5 V measured about 2.7 pA, simulated about 1.6 pA.
- Fig. 4a (p. 12): simulated EC, EV, quasi-Fermi levels at ±2 V, near-drain illumination; EC minimum -0.6 eV at 5.5 µm.
- Fig. 4b (p. 12): electron concentration: peak 2×10^20 cm^-3 at 5.5 µm; about 3×10^19 at x = 6 µm; in the source-side half 5-6×10^13 (+2 V), 1×10^13 (-2 V). Inset at x = 0: 1.4×10^13 (+2 V), 0.9×10^13 (-2 V).
- No numbered tables or equations in the main text. TOC graphic p. 21.

Text values: diameter about 34 nm, gap about 6 µm (p. 4); peak rise about 0.8 V, edge rise 0.2-0.3 V (p. 5); dark current below 0.2 pA between -2 and +2 V (p. 6); Vbi = 0.25 V assumed (p. 8); µh = 7.69×10^-11 cm^2/Vs, C = 1.45×10^-17 cm^3/s (p. 8); µe = 22.8 cm^2/Vs, Nd,eff = 9.66×10^12 cm^-3 (p. 9).

## 4. Methods

- Samples: solvothermal CdS NWs, "typical diameters of 40 nm and lengths of several micrometers" (p. 3). Abstract: "individual CdS nanowire devices"; results and conclusion: one NW device ("one and the same contacted NW", p. 4). All figures show that one device (an uncontacted NW is said to be in the SI).
- Fabrication: optical lithography, In contacts with Au on top, ITO-glass with 300 nm SiO2 (p. 3).
- Measurements: heterodyne KPFM with lock-in, AFM, laser from below through the substrate, I-V under local, global or no illumination (p. 4).
- Simulation: COMSOL; NW as semiconductor cylinder with lateral surface surrounded by metal contacts at both ends; fixed inputs diameter, length, band gap, electron affinity, permittivity, densities of states, built-in potential, laser spot diameter, absorbed photon flux (pp. 7).
- Fit: two parameters (µh, C) to the Fig. 2a profile, two (µe, Nd,eff) to the Fig. 3 I-V, then repeat of the first step (pp. 8-9). I-V fit uses flat-band ohmic contacts; the profile fit uses Vbi.
- Not stated in the main text: laser wavelength, power, spot size, absorbed photon flux; whether the ITO gate, SiO2 and tip are in the model; carrier statistics; which recombination channels besides direct recombination; objective function; parameter uncertainties; KPFM mode details, tip, lift height; number of devices measured; the reduced bias used for the red curve of Fig. 2b.

## 5. Supplementary material

The paper lists SI (synthesis, fabrication, instrumentation, uncontacted NW, simulation parameters, 3D contact model). Referred to: Figures S2-S7, Tables S1-S3. None supplied; none in the arXiv listing (no ancillary files) and no published version is named. Claims that rest only on the SI are Cannot Evaluate.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A combined KPFM, laser-scanning and FEM approach maps surface potential under local illumination (Abstract; tier 1).
2. It yields a unique and self-consistent parameter set (Abstract, p. 14; tier 2).
3. Only a small fraction of donor electrons remains mobile (Abstract, p. 14; tier 2).
4. Hole transport is negligible (Abstract, p. 14; tier 1).
5. Recombination is weak (Abstract, p. 14; tier 2).
6. The model reproduces other illumination positions and voltages (Abstract, p. 14; tier 2).
7. It gives the local band structure and carrier redistribution (Abstract, p. 14; tier 2).
8. The method is a general quantitative framework (Abstract; tier 2).
9. Title: it reveals key electronic properties of CdS nanowires (tier 2).

## 8. Open questions

- Q-1: Is one device behind all results, and were others measured? (p. 4)
- Q-2: Does the model contain the grounded ITO layer and SiO2 shown in Fig. 1a? (p. 7)
- Q-3: Does the fitted set reproduce the measured dark current below 0.2 pA? (pp. 6, 9)
- Q-4: What uncertainties and parameter correlations do the four values carry? (pp. 8-9)
- Q-5: Why is the simulated peak of Fig. 2a narrower and taller than the data? (p. 6)
- Q-6: What reduced bias was used for the red curve of Fig. 2b, and also for Fig. 3? (p. 10)
- Q-7: Are 2×10^20 cm^-3 carriers consistent without Auger or trap recombination? (p. 12)
- Q-8: Is ref. 31 (an InGaAs/InP study) the source of a GaAs coefficient? (p. 11)
- Q-9: Where are the photocurrent maps the title's "photocurrent microscopy" implies? (p. 3)
- Q-10: Is the edge bump in Fig. 2a a built-in potential or a topographic-step effect? (p. 5)
- Q-11: The model uses Vbi in one fit and flat bands in the other: which contact model is the final one? (pp. 8-9)

No text addressed to reviewers or AI systems was found.
