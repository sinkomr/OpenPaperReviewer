# Extraction

## 1. Bibliographic header
- Title: Terahertz second harmonic generation by transient thermoelectric currents in centrosymmetric Cd3As2
- Authors: Semyon Germanskiy, Chris Reinhoffer, Sergey Kovalev, Jan-Christoph Deinert, Nilesh Awari, Min Chen, Igor Ilyakov, Thales V. A. G. de Oliveira, Alexey Ponomaryov, Yunkun Yang, Faxian Xiu, Changqing Zhu, Patrick Pilch, Anneke Reinold, Evgeny A. Mashkovich, Paul H. M. van Loosdrecht
- arXiv:2612.04011v1 [cond-mat.mtrl-sci], submitted 2 December 2026; dated December 3, 2026 on the PDF; 9 pages; publicly available.
- Landing page https://arxiv.org/abs/2612.04011v1 opened: no withdrawal, correction or retraction notice; no ancillary files.

## 2. Abstract (verbatim; same as the listing)
"The symmetry of a material is unequivocally linked to its nonlinear optical properties, leading, for instance, to the absence of second-harmonic generation in fully centrosymmetric media. This symmetry can be broken by introducing a thickness gradient in centrosymmetric thin films, allowing for a nonzero second-order nonlinear response. Here, we demonstrate this experimentally in the terahertz range for a Cd3As2 thin film. The observed terahertz second-harmonic signal originates from the thermoelectric Seebeck effect induced by thickness variations. Measurements performed in an applied magnetic field further reveal that the transverse Nernst effect significantly contributes to the second harmonic response. The observations can be understood in the framework of a simple model that accounts for the film thickness variations, together with its thermoelectric and thermomagnetic properties."

## 3. Figures, tables, equations
- Fig. 1a (p.2): setup; beam size 1.6 mm (definition not stated).
- Fig. 1b (p.2): thickness map over a 3.8 mm disc; colour scale about 83.5 to 91 nm; thicker to the left (-x); two localized features.
- Fig. 2a,b (p.3): time traces and spectra, film vs mica; 2f peak 5.0 (film) vs 0.4-0.7 (mica), arb. u., read from panel.
- Fig. 2c (p.3): linear vs elliptical (ellipticity 0.77); 2f peak about 0.066 vs 0.055; 3f about 0.49 vs 0.075 (read, ±0.01).
- Fig. 2d (p.3): SHG vs intensity, 8 points including zero, intensity 0.17 to 1; fit E ∝ I^(1/k), k = 2.3 ± 0.6; caption: error bars are standard deviation, n = 3 or 5.
- Fig. 2e,f (p.3): rotation, 36 angles; SHG amplitude anisotropic, THG isotropic; SHG phase regions 195°-315° and 315°-195°, difference 234° ± 13°.
- Eqs. 1-6 (pp.4-5): absorbed energy, temperature, gradients, cos² drive.
- Eq. 7, 8a, 8b (p.5): Ohm's law with Seebeck, Nernst, Hall; added anomalous term S^a tanh(Bz/B0).
- Fig. 3a (p.6): x and y SHG vs µ0H, -10 to 10 T, n = 2, "solid lines represent the fits plotted according to Eqs. 8a and 8b". At 0 T: x ≈ 0.78, y ≈ -0.03; at -4 T x ≈ 0.02 (±0.02 reading).
- Fig. 3b,c (p.6): filtered waveforms, y at ±1 T (amplitudes about 1.2), x at -6 and -2 T (about 1.13 and 0.75).
- Text values: α ≈ 9000 cm⁻¹ (p.4); conversion efficiency 1e-11 to 1e-9 (p.4); gradient ratio this work / Ref. [32] ≈ 0.05 (p.4); n = 1.3 ± 0.6, Fermi level ∼120 meV (p.5); cooling 2-5 ps, pulse ∼10 ps (p.5); µ ≈ 2300 cm²/(V s), B0 ≈ 2.6 T (p.6).

## 4. Methods
- Sample (p.6): one MBE-grown 90 nm (112) Cd3As2 film on mica; Figs. 1-3 all from it. Mica substrate as reference (Fig. 2a,b).
- Source (pp.2, 6): TELBE, 0.7 THz, 20% bandwidth, 50 kHz, about 1.1 µJ, 100 kV/cm; two 0.7 THz bandpass filters before, two 1.4 THz filters after.
- Detection (p.6): electro-optic sampling, 2 mm ZnTe; magnet: split-coil, up to 10 T.
- Thickness: 473 nm absorption microscopy (details in Supplementary Methods).
- Not stated: sample temperature in any measurement; pump power during the field sweep and any normalization; order of field values; how Fourier amplitudes, signs and "phase unwrapping" of Fig. 3a were computed; fit parameters other than µ and B0, their uncertainties, and any constant term; polarization analyser for x and y; thickness calibration.

## 5. Supplementary material
None supplied with v1. Referred to and absent: Supplementary Methods; Notes 1 (angular dependence), 2 (temperature derivation), 3 (IR comparison), 4 (specific heat), 5 (efficiency), 6 (current derivation), 7 (anomalous Nernst). Searched: arXiv ancillary files (none); Zenodo deposit of Ref. [57] (doi:10.5281/zenodo.12582038, data and plotting code, including code for supplementary figures, but no supplementary text). No published version was looked up beyond the arXiv page, which lists none.

## 6. Data and code availability
"The measured data that support the findings of this study are available in Zenodo database [57]." The deposit (opened, CC BY 4.0) holds binned angular scans, processed pickles for the other figures and plotting scripts.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | A thickness gradient breaks the symmetry and allows SHG, shown experimentally | Abstract | 2 |
| 2 | The SHG originates from the Seebeck effect induced by thickness variations | Abstract | 2 |
| 3 | The Nernst effect significantly contributes in a magnetic field | Abstract | 2 |
| 4 | A simple model accounts for the observations | Abstract; Conclusion | 2 |
| 5 | THz SHG efficiency exceeds that of IR pumping by more than an order of magnitude | Conclusion | 3 |
| 6 | SHG is observed from the film and not from mica | p.2 | 1 |

## 8. Open questions
- Q-1 (p.4, p.6): Is the gradient ratio of 0.05 consistent with "efficiency ... exceed that of IR pumping"?
- Q-2 (p.6): Do the plotted curves in Fig. 3a contain anything beyond Eqs. 8a, 8b?
- Q-3 (p.6): Can N be determined separately from the other fit parameters?
- Q-4 (p.6): Was the pump power constant through the field sweep?
- Q-5 (p.6): Do the waveform amplitudes in Fig. 3c match the values in Fig. 3a?
- Q-6 (p.3): Are the error bars of Fig. 2d standard deviations?
- Q-7 (p.5): How does a prediction of zero SHG for circular polarization compare with Fig. 2c at ellipticity 0.77?
- Q-8 (p.4): What is the area integral of the modelled current, which sets the on-axis far field?
- Q-9 (p.5): Does Ref. [15] report 10 fs electronic thermalization?
- Q-10 (p.3): Can an interface field normal to the film give an orientation-independent in-plane SHG at normal incidence?
