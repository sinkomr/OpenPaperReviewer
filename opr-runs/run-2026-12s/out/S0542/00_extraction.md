# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Engineering Synaptic Dynamics in Ag-Modified TaOx Memristive Devices
- **Authors (as printed):** R. Leal Martir, W. Quiñonez, A.J.T. van der Ree, M. H. Aguirre, G. Palasantzas, M. J. Sánchez, D. Rubi
- **Server:** arXiv cond-mat.mtrl-sci. **Identifier:** arXiv:2609.37204, version v2 (5 Dec 2026; v1 29 Sep 2026). Publicly available.
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.37204v2, opened 2026-12-22) shows no withdrawal or correction notice and lists no ancillary files. Comments: "29 pages, 7 figures + supplementary information".
- **File reviewed:** 42 PDF pages; main text pp. 1-29, Supplementary Information (SI) S1-S13 = PDF pp. 30-42.

## 2. Abstract (verbatim)

"Engineering the temporal dynamics of synaptic weight updates, rather than only their magnitude, linearity, or dynamic range, remains comparatively unexplored in memristive hardware. Here, we demonstrate electrically reconfigurable synaptic depression in Ag-modified TaOx memristors. By varying only the programming-pulse amplitude, the same physical device can be driven among three qualitatively distinct depression regimes: a gradual response, an abrupt update concentrated within a few pulses, and a broadly distributed conductance evolution extending over more than one hundred pulses. A minimal phenomenological model coupling a vacancy-related switching variable to a slower Ag-related state captures the main features of the normalized depression trajectories within the measured pulse windows. The functional relevance of this tunability is evaluated using a memristor-based multilayer perceptron in which synthetic depression trajectories reproducing the three experimentally observed regimes are incorporated into the synaptic update rule. For MNIST classification, the abrupt, gradual and broad depression regimes yielded mean accuracies of ≈ 50%, 85%, and 88%, respectively. The broad depression regime achieved the highest mean Fashion-MNIST classification accuracy in our simulations (approximately 72 %). The abrupt response also exhibits substantially larger run-to-run variability, highlighting the functional penalty associated with coarse conductance updates. These results show that programming-pulse amplitude can select distinct depression trajectories in a single Ag-modified device, and that these trajectories lead to different learning outcomes under the simulated training protocol."

The arXiv listing abstract is the same text.

## 3. Figures, tables and equations

- **Fig. 1** (p. 8): (a) HAADF cross-section (labels 5 nm, 45 nm); (b) EDS line scan without AgNPs, (c) with. Read from enlarged panels (±5 at.%, noisy traces): reference top ≈ O 62 / Ta 35 (O/Ta ≈ 1.8), bottom ≈ O 57 / Ta 43 (≈1.3); Ag device top ≈ O 57 / Ta 40 (≈1.4), bottom ≈ O 48 / Ta 51 (≈0.95); Ag signal peaks ≈ 18 at.% at the top Pt/oxide edge, about 2-3 nm wide.
- **Fig. 2** (p. 9): reference device. R_REM loop 40-900 Ω, counter-clockwise; potentiation (-0.6 to -0.9 V) and depression (1.0-1.6 V), 9 pulses.
- **Fig. 3** (p. 10): Ag device loops: (a) symmetric table-with-legs with wings, HR ≈ 330 Ω, LR ≈ 40 Ω; (b) CCW, HR ≈ 250 Ω; (c) CW, HR ≈ 300 Ω.
- **Fig. 4** (p. 12): Ag device. (a) potentiation ±0.7, ±0.9 V from ≈10 mS. ±0.9 V reach ≈31-33 mS at pulse 1. +0.7 V reaches ≈23 mS at pulse 1; -0.7 V reads ≈15, 16, 16.5, 17 mS at pulses 1-4 and ≈24 mS from pulse 5 (±0.5 mS). (b) depression ±1.3 V (53-66 pulses), ±1.5 V (4 and 7 pulses), -1.6 V (≈123) and +1.7 V (≈130). Start ≈38-44 mS; all six end ≈9-10 mS. ±1.5 V reach ≤ 11 mS by pulse 3.
- **Fig. 5** (p. 13): (a) D(N) with model fits; (b) N50: ≈25 (1.3 V), ≈1 (1.5 V), ≈29 (-1.6), ≈34 (+1.7); (c) W10-90: ≈22-28, ≈2, ≈85, ≈105 pulses; (d) D5: ≈0-0.08, ≈0.99 (-1.5 only), ≈0.22, ≈0.29.
- **Fig. 6** (p. 15): schematic mechanism.
- **Fig. 7** (p. 19): (a) MLP 784-100-10; (b) synthetic lookup tables; (c) MNIST accuracy vs epoch; (d) table: -1.6 V 0.88/0.72, 1.3 V 0.85/0.69, -1.5 V 0.5/0.47, Ref. [7] 0.97/0.87.
- **Eqs. (1)-(4)** (pp. 14, 16): D(N), N50, W10-90, D5. **Eqs. (5)-(8)** (p. 17): model.
- **Fig. S1** (p. 30): loops of three further working devices, and 22 cycles of one device. **S2** (p. 31): Vmax 1.9-2.2 V. **S3** (p. 31): 600 s retention. **S4** (p. 32): ≈2 h retention, 18 months later. **S5** (p. 32): 500-cycle endurance.
- **Fig. S6** (p. 33): second device. (a) G(N) at ±1.10 (90-100 pulses), ±1.25 (10 pulses), ±1.60 V (100 pulses). G0 ≈ 42-43 mS; at pulse 10 the ±1.25 V traces are ≈29.5-30.0 mS and still falling. (c) W10-90 ≈ 48.5/38.5 (1.10), 4.8/6.0 (1.25), 23/28 (1.60) pulses (-/+). (d) N50 ≈ 2.4/3.3, 0.75/1.25, 0.70/2.2. (e) D5 ≈ 0.59/0.57, 0.90/0.84, 0.80/0.58.
- **Table S1** (p. 36): model parameters. **Eqs. S1-S10** (pp. 33-35).
- **Fig. S7** (p. 36): endpoint sensitivity. **Fig. S8** (p. 37): leave-one-trace-out. **Fig. S9** (p. 38): prediction at ±1.35 V, second device; text gives measured W10-90 = 28.84 and 50.01 pulses, N50 = 0.99 and 3.47.
- **Eqs. S11-S15** (pp. 38-39): lookup-table functions. **Fig. S10** (p. 39): matched-window MNIST control. **Fig. S11** (p. 40): Fashion-MNIST. **Table S2** (p. 41): benchmarking.

## 4. Methods (as stated)

- **Film:** 50 nm TaOx by PLD on Si/Pt, room temperature, 0.1 mbar O2 (p. 4).
- **Nanoparticles:** Ag, plasma sputtering (Mantis Nanogen 50), (9 ± 2) nm, 6 % coverage, nearest-neighbour distance (20 ± 7) nm, measured on a TEM grid; part of the film masked as reference (pp. 4-5).
- **Electrodes:** Pt, sputtering and optical lithography; radii 45-500 µm for Ag devices (pp. 4, 6).
- **STEM/EDS:** Titan 300 kV; quantification error "approximately 2%" (p. 5).
- **Electrical:** Keithley 2636B, room temperature, pulsed I-V, read at 100 mV, write pulses 100 ms, G = 1/R_REM (pp. 5-6). No current compliance value, series-resistance treatment, or pulse interval for the trains is stated (SI gives ≈150 ms between read pulses in retention).
- **Sample lists:** Methods: reference yield 75 % (12 of 16); Ag devices 8 of 19 with radius ≤ 95 µm show "the desired switching behavior" (42 %). Abstract: "the same physical device". Introduction: "winged switching topology is reproduced across multiple working devices, while the detailed amplitude-dependent depression crossover is mapped on two representative devices". Conclusion: "observed in all operational Ag-modified devices"; "crossover was observed independently in two devices". Data shown: main-text device (Figs. 3-5), devices 1-3 of Fig. S1, device of Fig. S6 (also S4, S5).
- **Simulation:** 784-100-10 MLP, ReLU/softmax, cross-entropy, batch 32, 5-fold cross-validation, 100 realizations of 100 epochs; Manhattan-type framework of Ref. [7] (p. 19, p. 21).
- **Model fitting:** differential evolution then least squares; extra residuals on N50, W10-90, D5 with weights 1, 0.5, 1 (p. 35).

**Needed but not stated:** radius of the two depression devices; order in which the depression trains were run and whether any was repeated; interval between write pulses; learning rate or update rule of the network (beyond Ref. [7]); parameter bounds of the model fit.

## 5. Supplementary material

Supplied within the PDF (S1-S13); it includes every supplementary item the main text refers to (Figs. S1-S11, Tables S1-S2, Section III).

## 6. Data and code availability

No data or code availability statement was found. The acknowledgments say ChatGPT was used for language editing "together with code generation" (p. 25).

## 7. Headline claims

1. Electrically reconfigurable synaptic depression is demonstrated in Ag-modified TaOx memristors (Abstract; §IV). Tier 2.
2. By amplitude alone the same device gives gradual, abrupt and broad (>100 pulses) depression (Abstract; §III). Tier 2.
3. The dependence is re-entrant/non-monotonic, under both polarities (§III). Tier 2.
4. The crossover was observed in two devices (§IV). Tier 2.
5. The coupled-state model captures the main features of the normalized trajectories (Abstract; §IV). Tier 2.
6. Simulated MNIST accuracies ≈ 50, 85, 88 % (Abstract). Tier 1.
7. Broad regime highest Fashion-MNIST accuracy, ≈ 72 % (Abstract). Tier 1.
8. Abrupt regime has larger run-to-run variability, from coarse updates (Abstract). Tier 1.

## 8. Open questions

- Q-1: Does the "abrupt" classification of the second device survive normalization over a common pulse window, given that ±1.25 V was measured for only 10 pulses (p. 33)?
- Q-2: Where do the second device's ±1.35 V traces (p. 38) fall in the gradual-abrupt-broad sequence, and why are they not in Fig. S6?
- Q-3: How much does the model conductance actually change at |V| = 1.5 V with the Table S1 parameters (pp. 35-36)?
- Q-4: Were any depression trains repeated on the same device, and in what order were they run (p. 11)?
- Q-5: Do the -0.7 V and +0.7 V potentiation curves support "nearly identical" (pp. 11-12)?
- Q-6: Is Ref. [9] consistent with the statement that update dynamics are essentially fixed (p. 3 vs Table S2)?
- Q-7: Do the Eq. S11 constants reproduce a measured potentiation curve (p. 38)?
- Q-8: Do the EDS profiles give TaO1.2 for the Ag device's top layer (pp. 6-7)?
- Q-9: Where are the data and code?
- Q-10: How many of the 100 lookup-table states are distinct for the abrupt table (p. 19)?

No text addressed to a reviewer or an AI system was found.
