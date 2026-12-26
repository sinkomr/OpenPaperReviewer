# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Diamond quantum-sensing platform with integrated boron-doped diamond microwave antenna and thermometer
- **Authors as printed:** Masahiro Ohkuma, Ryo Matsumoto, Shintaro Adachi, Shinobu Onoda, Kensei Terashima, Takao Watanabe, Yoshihiko Takano, Keigo Arai
- **Server and identifier:** arXiv:2608.27160v1 [physics.app-ph], submitted 27 August 2026 (paper dated 28 August 2026). Publicly available.
- **Notices:** abstract page https://arxiv.org/abs/2608.27160v1 read in this run: one version, no withdrawal or correction notice, no ancillary files.

## 2. Abstract

"Wide-field nitrogen-vacancy (NV) magnetic imaging at cryogenic temperatures requires microwave excitation and reliable knowledge of the temperature near the sensing region. Here, we report an integrated diamond quantum-sensing platform combining an ensemble of NV centers with a boron-doped diamond (BDD) microwave antenna and thermometer formed on the same diamond substrate. The BDD antenna provides microwave excitation for optically detected magnetic resonance measurements, and the BDD thermometer monitors the thermal environment near the NV sensing region. The BDD thermometer detected laser-induced local heating that was not clearly resolved by a stage-mounted thermometer. Using this platform, we imaged the temperature-dependent Meissner response of multiple cuprate superconductors while recording the temperature. These results demonstrate that the integrated BDD–NV platform provides a practical approach for cryogenic wide-field magnetic imaging with integrated microwave delivery and local thermometry."

The listing's abstract matches.

## 3. Figures and tables

- **Fig. 1** (p. 2). (a) Optical image; BDD antenna across the top face, BDD thermometer labelled on the slope below it; 50 µm bar. (b) Schematic: samples on the antenna side of the top face, NV layer beneath, thermometer on a side face. (c) R/R(300 K) of three representative crystals; zero resistance ends near 70 K (Pb-doped Bi-2212), 85 K (Bi-2212), 100 K (Bi-2223), each ±1 K, read from the plotted markers. (d) Four crystals on the substrate: one Pb-doped Bi-2212, one Bi-2212, two labelled Bi-2223. (e) Cryostat stage: thermometer on a brass stage, diamond on a CuBe stage below it. (f) Thermometer R(T), about 134 Ω near 13 K, minimum about 92 Ω near 220 K, about 94 Ω at 300 K.
- **Fig. 2** (p. 2). (a) Temperature against laser power, 0–300 mW: BDD 12.08, 12.95, 13.40, 14.11, 15.19, 15.78, 16.41 K (±0.05 K, read from the plot); stage 11.77 to 11.57–11.63 K. (b) Against nominal microwave power at 2.87 GHz with 300 mW laser: BDD 15.16, 15.13, 15.12, 15.19, 15.40, 16.22 K at about 3, 10, 32, 100, 316, 1000 mW; stage 9.92, 9.87, 9.85, 9.83, 9.83, 9.90 K.
- **Fig. 3** (p. 4). (a–d) B/B0 maps with four samples; (e–h) ODMR spectra at positions 1–5; (i–l) BDD and stage temperature over about 262 s. Values extracted from the vector graphics: BDD means 60.5, 66.6, 85.0, 105.1 K; stage rise 2.85–2.90 K per run; BDD minus stage 4.1–3.9, 3.6–3.5, 3.0, 2.8 K. Black triangles mark stage transients in i, j, k, about 52 s apart.
- **Fig. 4** (p. 5). (a) B/B0 map at "94.3 ± 1.1 K", two diamagnetic features visible. (b) Traces: BDD mean 94.29 K, standard deviation 1.08 K (extracted); stage about 90.0 to 92.8 K.

No tables or numbered equations.

## 4. Methods

- Substrate: type Ib (100) diamond (SYNTEK); 12C+ implantation 30 keV, 5×10^12 cm^-2; vacuum anneal 1000 °C, 2 h (p. 1).
- BDD antenna and thermometer grown by microwave plasma CVD, refs [25, 26] (p. 1).
- Crystals by travelling-solvent floating zone [27–30]; oxygen annealing for doping (pp. 1–2).
- Samples, each time listed: abstract "multiple cuprate superconductors"; methods "Bi2Sr2CaCu2O8+δ (Bi-2212), Pb-doped Bi-2212, and Bi2Sr2Ca2Cu3O10+δ (Bi-2223)", "three samples with distinctly different" Tc (~68, ~84, ~98 K); results "four superconducting samples" (p. 3); conclusion "multiple superconducting samples". Figures 1d and 3 show four crystals of three materials.
- Tc: zero resistance in four-terminal DC measurement (PPMS) on representative crystals (p. 2).
- Cryostat: lab-built optics, custom GM refrigerator; cold head off during wide-field ODMR (p. 2).
- Thermometer: four-terminal, current source ADCMT 6146, voltmeter Agilent 34401A; fourth-order polynomial fit over 10–120 K (p. 2).
- Optics: 532 nm laser, 7.5× objective, long-pass filter, EMCCD (p. 2).
- Microwaves: SynthHD, amplifier ZHL-16W-43-S+, switch, NI 6363 trigger; microwave-off and -on images acquired sequentially (p. 2).
- Field about 2.0 mT along ⟨100⟩ (p. 2). Imaging at 300 mW laser and 100 mW nominal microwave power (p. 3).

Left unstated: thermometer excitation current and whether it was reversed; reference thermometer and conditions used for calibration and the fit residuals; BDD boron concentration, dimensions and distance to the NV field of view; microwave sweep range, step, dwell, order and number of sweeps; ODMR fitting and the definition of B0; cooling history (zero-field or field cooled) and when the field was applied; which map feature is which crystal; the number of repeats of each thermometry sweep; the type of stage thermometer in the methods (the conclusion calls it "Cernox").

## 5. Supplementary material

None supplied and none referred to.

## 6. Data and code availability

Data "available from the corresponding author upon reasonable request"; code not mentioned.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Platform with NV ensemble, BDD antenna and BDD thermometer on one substrate | abstract, conclusion | 2 |
| H2 | BDD antenna provides microwave excitation for ODMR | abstract | 1 |
| H3 | BDD thermometer monitors the thermal environment near the NV region | abstract | 2 |
| H4 | BDD thermometer detected laser heating the stage thermometer did not resolve | abstract, p. 2 | 2 |
| H5 | Temperature-dependent Meissner response of several cuprates imaged while recording temperature | abstract, p. 3 | 2 |
| H6 | The platform is a practical approach for cryogenic wide-field imaging | abstract | 2 |

## 8. Open questions

- Q-1: Are the single-sample excursions of the BDD trace in Figs. 3i–l and 4b temperature changes? Several point downward (pp. 4–5).
- Q-2: Do the excursions recur with the acquisition cycle? (pp. 4–5)
- Q-3: Is Bi-2223 with Tc ~98 K "nearly optimally doped" according to ref. [30]? (p. 2)
- Q-4: Does ref. [31] report a result at 94 K that Fig. 4 can be compared with, on a comparable crystal? (p. 3)
- Q-5: What bounds does the paper put on the sample temperature, as distinct from the thermometer's? (pp. 3–4)
- Q-6: What uncertainty does the absolute BDD temperature carry, given the 3–5 K offsets from the stage? (pp. 2–4)
- Q-7: Which map feature is which crystal? (p. 4)
- Q-8: Did refs. [17, 18] verify operation under cryogenic conditions? (p. 1)
- Q-9: Is the steady microwave heating at high power separable from electrical pickup? (p. 3)

No text addressed to a reviewer or an AI system was found.
