# Phase 0: Extraction

## 1. Bibliographic header

- Title: Experimental Bias-tunable Thermal Rectification in an Al/Mo/n-Si Schottky Heterostructure
- Authors as printed: Ali Sarikhani, Gregory E. Hilmas, David W. Lipke, Douglas E. Wolfe, Stefano Curtarolo, Shen J. Dillon, Ahmad Mirzaei, Yew San Hor, William G. Fahrenholtz
- Server: arXiv:2612.16164v1 (submitted 10 Dec 2026). Publicly available: yes.
- Notices: none found on https://arxiv.org/abs/2612.16164v1 (no withdrawal, no ancillary files).

## 2. Abstract (verbatim)

"Controlling direction-dependent heat transport in solid-state heterostructures can be useful for thermal rectification or bias-tunable thermal management. Here, direction-dependent thermal transport was examined in an Al/Mo/n-Si Schottky junction. The structure consisted of an approximately 3 μm thick Al layer and an approximately 300 nm Mo layer deposited on a 0.5 mm thick n-type Si wafer. Room-temperature electrical measurements demonstrated rectifying behavior of the metal/semiconductor heterostructure with strong asymmetry between forward and reverse directions. Here, the forward direction corresponds to the polarity that reduces the Schottky barrier for majority-carrier transport across the Mo/n-Si junction (negative on n-Si and positive on Al), whereas the reverse direction corresponds to the opposite polarity. The average electrical resistivity was about 4 times higher in the reverse direction than in the forward direction. Without electrical bias, the heterostructure exhibited partial thermal rectification, with both the apparent thermal conductivity and the apparent thermal diffusivity being ~15% lower for the case that heat flowed from Al side to Si side than for the opposite heat flow. Moreover, the apparent thermal diffusivity for unbiased Al-to-Si heat transfer was ~20% lower than that measured for forward-biased Si-to-Al heat transfer, indicating an additional reduction in apparent thermal diffusivity relative to the forward-biased condition. The heterostructure also exhibited a negative effective Seebeck coefficient of ~-12 μV/K, consistent with a heavily doped n-type-Si-based thermoelectric response. These results show that asymmetric metal/semiconductor heterostructures can exhibit measurable direction-dependent thermal transport and that heat transfer with electrical bias provides an additional means to modulate this behavior."

The arXiv listing abstract has the same text.

## 3. Figures, tables, equations

- Fig. 1 (p. 4): schematic. Specimen between two Cu plates, thermocouples on the plates (not on the specimen).
- Eq. 1-2 (pp. 8-9): sigmoid fit of rear temperature; D ratio = inverse τ ratio. Eq. 3-4 (p. 9): exponential fit of ΔT; κ ratio = inverse ΔT∞ ratio (assumes equal heat flow).
- Fig. 2 (p. 12): XRD. (a) Al and Mo reflections, amorphous hump; arrow at 2θ≈28° points to a barely resolved feature. (b) Si(111) only.
- Fig. 3 (p. 14): cross-section SEM and EDS. Bright metal band about 3-4 µm (3 µm bar); the "Mo" arrow points to a dark band about 1 µm wide between metal and Si; Mo map shows a thin line on a diffuse background.
- Table 1 (p. 16): R_f 2.0±0.9 kΩ, R_r 7.9±2.3 kΩ, thickness 0.46±0.02 mm, area 22.8±1.4 mm², ρ 95±40 and 390±120 Ω m; four specimens, standard error.
- Fig. 4 (p. 17): rear temperature vs t. Start 24 ± 1 °C. Heated from Si: 45.0 (90 s), 62.6 (180 s), 65.6 (210 s, last point). Heated from Al: 35.7 (90 s), 50.7 (210 s), 58.4 (355 s). Fits 12.3+58.0/(1+e^{-0.02(t-77.0)}) and 11.1+49.2/(1+e^{-0.01(t-90.1)}). Reading uncertainty ±0.5 K.
- Fig. 5 (p. 20): ΔT vs t. Al-heated 38.7 (210 s), 41.9 (360 s), fit ΔT∞ 42.6, t0 87.1 s. Si-heated 35.3 (210 s, last point), fit ΔT∞ 36.3, t0 62.4 s.
- Fig. 6 (p. 22): forward-biased, Si-heated. Rear T 24.4 (0), 39.5 (90), 51.8 (180), 54.6 (210), 57.9 (270 s); fit 12.8+46.5/(1+e^{-0.02(t-71.7)}). Bias voltage 277 mV to 152 mV (±3 mV). Current not stated.
- Fig. 7 (p. 24): ΔV vs ΔT points (0, 590), (14, 320), (25, 170), (32, 120), (36, 100), (40, 100) in (°C, µV), ±10 µV, ±0.5 K. Fit ΔV=-12.4ΔT+538, R²=0.936. No error bars.
- Fig. S1 (p. 31): surface EDS of metal (Al only) and Si sides.
- Fig. S2 (p. 32): ΔT vs t, "hot side to approximately 150 °C", 1 Hz. Plateaus: Al→Si 19.5±0.5 °C, Si→Al 15.5±0.5 °C.

## 4. Methods

- Specimens: commercial "VS-409CNQ. PbF Series; Vishay" (p. 5). Sample counts: XRF "3-5 heterostructure specimens" (p. 5) and "Five specimens" (p. 14); electrical "3-5 heterostructure specimens" (p. 6) and "four specimens" (Table 1); thermal "at least three valid trials performed for each heat-flow direction" (p. 7), number of specimens not stated. Abstract and conclusions name one structure, no count.
- XRD, SEM/EDS, XRF (Ar atmosphere). Electrical: two-probe multimeter resistance.
- Thermal: resistive heater, K thermocouples on Cu plates, quartz wool and alumina powder, air; clamped with "ceramic-tipped cross-locking tweezers"; no grease; specimen flipped and remounted between directions; unstable trials excluded and repeated; 30 s sampling.
- Bias: constant forward current from a DC supply. Seebeck: voltmeter on the Cu plates.
- Not stated: heater voltage, power or heat flux; bias current; Cu plate mass and size; clamping force; die size and how the die was removed from the package; doping; meter range or test current; number of specimens in thermal tests; number of excluded trials; which specimen gave Figs. 4-7; lead materials (the Seebeck terminal polarity follows from pp. 4 and 8: hot plate negative, cold plate positive).

## 5. Supplementary material

Appended to the PDF (pp. 30-32): S1 surface EDS, S2 higher-temperature ΔT. The main text calls the cross-section EDS maps Figure S1a/S1b, which are surface maps. Nothing referred to is missing.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon request." No code statement.

## 7. Headline claims

1. Electrical rectification with strong polarity asymmetry (abstract; tier 1).
2. Reverse resistivity about 4 times forward (abstract, conclusions; tier 1).
3. Unbiased apparent diffusivity about 15% lower Al→Si (abstract, conclusions; tier 2).
4. Unbiased apparent conductivity about 15% lower Al→Si (abstract, conclusions; tier 2).
5. Partial or "clear" thermal rectification of the heterostructure (abstract, conclusions; tier 2).
6. Al→Si unbiased diffusivity about 20% below forward-biased Si→Al (abstract, conclusions; tier 2).
7. Bias modulates thermal transport / bias-tunable rectification (title, abstract; tier 3).
8. Negative effective Seebeck coefficient about -12 µV/K (abstract, conclusions; tier 1).
9. Attribution of the Seebeck response to heavily doped n-Si (abstract, conclusions; tier 1).
10. Coupling and platform potential (conclusions; tier 2).

## 8. Open questions

- Q-1 (p. 17): does a fitted τ of about 80 s measure diffusion in a 0.46 mm die?
- Q-2 (p. 18): is the heat flow the same in both mountings?
- Q-3 (p. 32): why is ΔT at "150 °C" less than half that of Fig. 5 at "100 °C"?
- Q-4 (p. 16): text gives an initial rear temperature of 12.3 °C; does Fig. 4 agree?
- Q-5 (p. 21): is the biased specimen really responding faster?
- Q-6 (p. 21): what bias current and heating power were used?
- Q-7 (p. 23): what is the 538 µV offset, and is -12 µV/K plausible for Si?
- Q-8 (p. 14): does Fig. 3 show a 300 nm Mo layer?
- Q-9 (p. 15): is 0.44 wt% Mo consistent with a 300 nm layer under 3 µm Al?
- Q-10 (pp. 27-29): do the reference records match?
