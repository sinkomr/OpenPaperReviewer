# Phase 0: Extraction

## 1. Bibliographic header
- Title: A topological field-effect memristor
- Authors (as printed): Manuel Meyer, Selena Barragan, Sergey Krishtopenko, Adriana Wolf, Monika Emmerling, Sebastian Schmid, Jean-Baptiste Rodriguez, Eric Tournie, Benoit Jouault, Gerald Bastard, Frederic Teppe, Victor Lopez-Richard, Ovidiu Lipan, Lukas Worschech, Sven Höfling, Fabian Hartmann
- Venue: arXiv preprint; arXiv:2511.17090v1 (submitted 21 November 2025), 18 pages. Publicly available.
- Landing page (https://arxiv.org/abs/2511.17090), opened in this run: only v1; no withdrawal, correction or other notice; no ancillary files.

## 2. Abstract (verbatim)
"Overcoming the limitations of the von Neumann architecture requires new computational paradigms capable of solving complex problems efficiently. Quantum and neuromorphic computing rely on unconventional materials and device functionalities, yet achieving resilience to imperfections and reliable operation remains a major challenge. This has motivated growing interest in topological materials that provide robust and low-power operation while preserving coherence. However, integrating coherent topological transport with non-volatile memory functionality in a single reconfigurable device has remained challenging. In this work, we demonstrate a topological field-effect memristor based on inverted InAs/GaInSb/InAs trilayer quantum wells operating in the quantum spin Hall regime. The intrinsic floating-gate behavior allows one to reconfigure the transistor functionality into memristive functionality with broad electric-field tunability. Unlike other memristor implementations, one resistance state is governed entirely by dissipationless, coherent transport through helical edge channels, while the other arises from incoherent bulk conduction. By combining electrically tunable coherent and incoherent transport with memory functionality, our device realizes a prototypical topological electronic element that integrates coherent transport and adaptive memristive behavior, paving the way for hybrid quantum-neuromorphic architectures."

The listing abstract is the same.

## 3. Figures, tables, equations
No tables; no numbered equations (ΔV = ΔQ/Ceff appears inline, p. 6).
- Fig. 1 (p. 5): (a) calculated bands; gap 27 meV (E1 top ≈ -72 meV, E2 bottom ≈ -44.5 meV); H1 at k = 0 ≈ -18 meV, minimum ≈ -20 meV (reading ±1.5 meV). (b)-(e) circuits and optical images; (c) has a 20 µm scale bar; on it W arrow ≈ 24 µm, L arrow ≈ 75 µm (±5 µm, 400 dpi crop).
- Fig. 2 (p. 7): transistor mode. (a) VBG = -6 V, peaks ≈ 77 kΩ (down, VTG ≈ -0.5 V) and ≈ 86 kΩ (up, -5.6 V). (b) VBG = -9 V, ≈ 213 kΩ (down, +0.6 V), ≈ 92 kΩ (up, -4.5 V). (c) Rmax vs VBG: down 228 → 34 kΩ from VBG = -10 to -1 V; up 83, 91, 97, 100 kΩ at -10, -9, -8, -7 V then 86 → 51 kΩ (±4 kΩ). (d) peak position; down crosses 0 at ≈ -7 V.
- Fig. 3 (p. 10): (a) V45 vs I, ±10 µA, VBG = -10 V; region labels p/p, p/gap, p/n, gap/n, n/n (black = down, red = up); inset slopes ≈ 160 kΩ (down) and ≈ 8 kΩ (up). (b),(c) cartoons.
- Fig. 4 (p. 12): (a) V vs I, axis ±0.2 µA, VBG = -2 and -8 V; slopes as plotted ≈ 1.6 MΩ (-8 V, down), ≈ 90 kΩ (-8 V, up), ≈ 120 kΩ (-2 V, down), ≈ 10-15 kΩ (-2 V, up) (±15%). (b) bias-voltage position of the resistance peak; zero near VBG = -8 V. (c) zero-bias dV/dI: ±10 V: High ≈ 149 kΩ at -10 V, ≈ 170 kΩ at -8.5 to -8 V, ≈ 13 kΩ at -2 V; Low ≈ 8.5, 7.5, 2.5 kΩ; ±7 V: High 117, Low 42 kΩ at -10 V. (d) High/Low ratio; ±10 V: ≈ 18 (-10 V), ≈ 22.5 (-8 V), ≈ 6 (-4 to 0 V).
- Fig. 5 (p. 14): device with W = 1 µm, L = 3 µm; VBG = 0 (text, p. 13). (a) V vs I, ±10 µA; up-sweep minimum ≈ -56 mV near -9 µA. (b) dV/dI in h/2e2: down peak ≈ 1.0 at I ≈ -0.2 µA, ≈ 0.8 at I = 0 (±0.05); up ≈ 0.05-0.1 at I = 0; up maximum ≥ 1.3 near -7 µA, at the top edge of the axis.

## 4. Methods
Stated: InAs/Ga0.68In0.32Sb/InAs TQW on (001) AlSb buffer (p. 4); gate dielectric SiO2/SiN superlattice (5 × 10/10 nm plus 10 nm SiO2) (p. 4); six-terminal Hall bar, W = 20 µm, L = 10 µm (p. 4); second device with contact separation 3 µm, width 1 µm from its inset (pp. 13-14); T = 4.2 K, dark (p. 4); memristor mode: drain and top gate shorted; current swept ±10 µA (pp. 8, 13); bias-voltage amplitudes ±3 to ±10 V (p. 11); voltage measured between leads 5 and 4 (p. 8).

Samples: abstract and conclusion name the material only; methods and results show a large Hall bar (Figs. 2-4) and one microscopic Hall bar (Fig. 5).

Not stated: layer thicknesses and growth details; fabrication; how the current is sourced (series resistance) and how bias voltage relates to current; sweep rate; dwell times; number of sweeps or cycles; number of devices and cool-downs; how differential resistance was obtained; instrumentation; method of the band calculation; any retention or endurance measurement; uncertainties.

## 5. Supplementary material
None supplied and none referred to.

## 6. Data and code availability
No statement.

## 7. Headline claims
| # | Claim | Location | Tier |
|---|---|---|---|
| 1 | A topological field-effect memristor in QSH-regime TQWs is demonstrated | abstract, p. 1 | 2 |
| 2 | Intrinsic floating gate reconfigures transistor into memristor with broad tunability | abstract | 1 |
| 3 | Pinched hysteresis loop | p. 8 | 1 |
| 4 | One state governed entirely by dissipationless coherent helical edge transport | abstract | 2 |
| 5 | Quantized h/2e2 at around zero current | p. 13 | 2 |
| 6 | This is direct evidence of dissipationless quantized helical transport | p. 13 | 2 |
| 7 | The other state is incoherent bulk conduction | abstract, p. 13 | 1 |
| 8 | Switching between incoherent bulk and coherent edge states realized in one device | p. 13 | 2 |
| 9 | Non-volatile memory functionality | abstract; conclusion p. 15 | 2 |

## 8. Open questions
- Q-1 (p. 13): Does a single maximum of dV/dI that touches h/2e2 establish quantization, without plateau, length dependence or nonlocal data?
- Q-2 (pp. 1, 15): Where is the measurement of retention behind "non-volatile"?
- Q-3 (p. 12): Why are the slopes in Fig. 4a about ten times the values in Fig. 4c and the Fig. 3a inset?
- Q-4 (p. 11): Is a ratio of about 6 at VBG = -2 V compatible with "similar for both sweep directions"?
- Q-5 (pp. 4, 5): Is L = 10 µm compatible with the scale bar of Fig. 1c?
- Q-6 (p. 8): Do the carrier types given in the text for the p/n region match Fig. 3a?
- Q-7 (p. 6): Does peak resistance rise systematically for both sweep directions?
- Q-8 (pp. 8, 11, 13): How are ±10 µA and ±10 V related?
- Q-9 (p. 14): Is the up-sweep maximum of Fig. 5b cut off by the axis?
- Q-10 (p. 11): The text gives black and blue for the Fig. 4a traces; legend and caption give red and black (caption) — which?
