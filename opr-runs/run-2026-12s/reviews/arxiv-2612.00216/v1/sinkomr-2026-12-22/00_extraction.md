# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Experimental validation of 4H-SiC as a high-power field emission material
- **Authors (as printed):** Salvador Barranco Cárceles, Anthony Ayari, Pascal Vincent, Elias Aguili, Peter Lomax, Aquila Mavalankar, Ian Underwood
- **Server:** arXiv, cond-mat.mtrl-sci (cross-list physics.app-ph). arXiv:2612.00216v1, submitted 30 November 2026. 11 pages. Publicly available.
- **Landing page** (https://arxiv.org/abs/2612.00216v1, opened this run): one version; no correction, withdrawal or retraction notice; no ancillary files listed.

## 2. Abstract (as in the PDF, p. 1)

"Applications such as stationary digital tomosynthesis require field emitters that deliver tens of microamperes per tip without failing. Silicon carbide (SiC) has long been proposed for this role on due to its high melting point, high thermal conductivity, and compatibility with silicon microfabrication. However, the case for it has rested on either single-parameter figures of merit or on measurements of SiC nanowire forests and tip arrays whose geometry have not been faithfully compared with other reference materials (e.g., silicon (Si)). Here we close both gaps: a) using a recently reported 3D thermal-field emission model for semiconductors, we simulate the same pillar-like emitter in n-type Si and n-type 4H-SiC and predict that 4H-SiC should sustain between 4 and 10 times more current before thermal failure or vacuum breakdown (VBD); b) we then test the prediction on nine Si and nine 4H-SiC emitters milled to the same geometry by Ga⁺ focused ion beam, with three of each material subsequently finished by He⁺ and three by Ne⁺ broad ion milling. Every 4H-SiC emitter outperformed its silicon counterpart, by a factor of 4 to 10 (mean ≈7), in quantitative agreement with the simulations. We also observed that the two materials failed differently: silicon emitters melted and collapsed, whereas the 4H-SiC emitters were destroyed by a violent VBD event. This suggests that silicon reached an intrinsic material limit while 4H-SiC was limited by the experimental conditions, and that further gains are available from improved vacuum and surface cleaning."

The listing abstract differs slightly: "recently developed" (PDF: "recently reported"), "close both baps" (PDF: "gaps"), "~7" (PDF: "≈7"). No difference in content.

## 3. Figures, tables, equations

- **Fig. 1** (p. 3): simulated I/V² vs 1/V, Si and SiC, same geometry. SiC above Si at every voltage. Si I/V² ≈ 1.1e-9 A/V² at highest V (≈2 kV); Si ≈ 6e-13 at 1/V = 2e-3 V⁻¹, SiC ≈ 2.5e-10 (read, ±30%).
- **Fig. 2** (p. 3): simulated maximum temperature vs current. Markers: Si ≈(5.3e-5 A, 365 K), (1.45e-4 A, 483 K), (2.9e-4 A, 646 K); SiC ≈(1.9e-4 A, 366 K), (1.43e-3 A, 855 K). At 1e-6 A both ≈ 295 K (read, ±10 K).
- **Utsumi expression** (p. 2), unnumbered: jmax = (√2·Tm·σ·κ)/h, as printed. Ratio 4H-SiC/Si given as ×2.22 (p. 2) and ×2.72 (p. 4).
- **Table I** (p. 5), mean ± s.d. of three emitters per group; apex radius (nm), height (µm), cone half-angle (°): Si Ga 70.0±3.5, 15.71±0.15, 5.14±0.31; Si Ne 75.0±4.0, 15.52±0.11, 6.20±0.03; Si He 75.0±5.0, 16.08±0.42, 4.82±0.31; SiC Ga 60.0±5.0, 15.81±0.05, 7.24±1.07; SiC Ne 62.5±7.5, 15.18±0.05, 7.00±0.34; SiC He 62.5±2.5, 15.74±0.46, 7.36±0.03. Text (p. 5): all emitters 67.5±6.1 nm, 15.7±0.3 µm, 6.3±1.0°.
- **Fig. 3** (p. 6): (a) set-up schematic; (b) SEM of emitter and W ball anode, 20 µm scale bar. The ball in (b) spans about one scale bar (≈19–20 µm diameter); text says ≈10 µm.
- **Fig. 4** (p. 7): averaged experimental FN plots, three emitters per group, "recorded immediately before failure": (a) Ga, (b) He, (c) Ne. Vector graphic; marker coordinates extracted from the PDF (script in the work folder) and converted with I = (I/V²)·V². Reading uncertainty of order 5% in I.

| Finish | Material | V range (V) | Largest current | At |
|---|---|---|---|---|
| Ga | SiC | 110–900 | 9.8 µA | 900 V |
| Ga | Si | 90–450 | 0.60 µA | 450 V |
| He | SiC | 90–595 | 0.90 µA | 585 V |
| He | Si | 75–600 | 0.30 µA (0.15 µA at 600 V) | 535 V |
| Ne | SiC | 200–550 | 3.35 µA | 550 V |
| Ne | Si | 150–400 | 1.03 µA | 395 V |

  Ratio of largest currents SiC/Si: 16 (Ga), 3.0 (He), 3.2 (Ne). Ratio of last points: 16, 5.6, 3.7. Ratio at the highest voltage both reach: 0.32 (Ga, 450 V), 4.3 (He, 595 V), 0.43 (Ne, 400 V). At ≈280–300 V: 0.79, ≈0.5 (340 V), 0.04.
- **Fig. 5** (p. 9): SEM of SiC (a, c) and Si (b, d) emitters before and after failure, 10 µm scale bar. (a) is the same image as Fig. 3b. (c) shows cratering of the whole field of view; (d) smooth collapsed pit. Ball anodes in (b), (c), (d) share the same surface features; the anode in (a) looks different.

Text values without a figure: region II "current grows by only about a factor of two over a 200 V span" (p. 8); slope change above ≈250 V (Si) and ≈325 V (SiC) for Ne (p. 8); cleaning by electron bombardment gave "a factor of ~3 difference in current at the same voltage" (p. 7); Si "at their material limit (≈1 µA in this geometry)" (p. 8); current record 1 ms resolution (p. 9).

## 4. Methods

- Simulation (p. 3): model of refs [9],[10]; GETELEC-2 boundary conditions; FEM Poisson, band structure, drift-diffusion with SRH, heat equation with Joule, Nottingham, radiation. Pillar with fabricated dimensions. SiC χ = 3.1 eV, Eg = 3.3 eV, κ = 3.95 W/cm/K; Si χ = 4.05 eV, Eg = 1.1 eV, κ = 1.5 W/cm/K; n-type, 0.01 Ω·cm.
- Fabrication (p. 5): Zeiss CrossBeam 550, 30 kV Ga⁺, currents 30 nA → 3 nA → 100 pA → 50 pA; SiC milling rate about half of Si at 30 nA. Anneal at 1000–1100 °C abandoned. He⁺ or Ne⁺ finishing in Zeiss Orion NanoFab. SRIM estimate of Ga implantation.
- Test (p. 6): Tescan Clara SEM, 5e-7 to 5e-6 Torr; sample at 45°; Attocube manipulator; W ball anode "≈10 µm" from 150 µm W(110) wire; Stanford PS350; in-house amplifier ≈10 pA; turn-on i > 10 pA; +100 V increments in 5 sub-steps of 20 V, 60 s each; three I–V curves per increment; repeat to failure.
- **Sample lists, as stated:** abstract: "nine Si and nine 4H-SiC emitters ... with three of each material subsequently finished by He⁺ and three by Ne⁺". Methods (p. 5): "Nine emitters were produced in each material: three left as Ga⁺-finished, three finished with He⁺ and three with Ne⁺". Results (p. 7): "the averaged I–V curves ... for the three emitters of each group"; "every 4H-SiC emitter delivered more current". Conclusion (p. 9): "nine matched pairs of emitters". Figures show six group averages (Fig. 4), geometry means (Table I) and one SiC and one Si emitter before and after (Fig. 5). No per-emitter current data.
- **Not stated:** emitter–anode gap and how it was set; wafer doping, orientation, resistivity of the actual substrates; He⁺/Ne⁺ energy and dose; how the three curves are averaged when emitters fail at different voltages; per-emitter maximum currents and failure voltages; definition of "final recorded current"; order of testing and whether anodes were reused; series resistance; data and procedure for the electron-bombardment cleaning; current protection/compliance.

## 5. Supplementary material

None supplied; none referred to; no ancillary files on arXiv.

## 6. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon reasonable request." No code statement.

## 7. Headline claims

| H | Claim | Location | Tier |
|---|---|---|---|
| H1 | Simulation predicts 4H-SiC sustains 4–10 times more current than Si | abstract, p. 4, p. 9 | 2 |
| H2 | Every 4H-SiC emitter outperformed its Si counterpart by 4–10 (mean ≈7) | abstract, p. 7, p. 9 | 2 |
| H3 | Measurement and simulation agree quantitatively | abstract, p. 8, p. 10 | 2 |
| H4 | Si emitters melted and collapsed; SiC emitters destroyed by violent VBD | abstract, p. 8 | 1 |
| H5 | Si reached an intrinsic material limit; SiC limited by conditions | abstract, p. 8, p. 10 | 3 |
| H6 | The work closes the two gaps (theory and comparable experiment) | abstract, p. 9 | 2 |

## 8. Open questions

- Q-1 Do the currents in Fig. 4 give ratios of 4–10 for each finish? (p. 7)
- Q-2 Does Si or SiC carry more current at a common voltage? (p. 7)
- Q-3 Where are the per-emitter data behind "every emitter"? (p. 7)
- Q-4 How can Si melt at ≈1 µA when Fig. 2 gives room temperature there? (p. 3, p. 8)
- Q-5 Why is the measured current about 20–1700 times below the simulated failure current? (p. 4, p. 7)
- Q-6 Is the anode ≈10 µm or ≈20 µm? (p. 6)
- Q-7 Is the Utsumi ratio ×2.22 or ×2.72, and is the formula printed correctly? (p. 2, p. 4)
- Q-8 Is Tmax = 901 K equal to 0.3 × 3100 K? (p. 4)
- Q-9 Were anodes reused, and what was the emitter–anode gap? (p. 6, p. 9)
- Q-10 What data support the cleaning experiment (factor ~3)? (p. 7)
- Q-11 Does the current in region II grow by about a factor of two over 200 V? (p. 8)
- Q-12 Was the Si failure current of 50 µA of ref. [11] measured on a comparable (metal-coated?) emitter? (p. 4)
- Q-13 Was tungsten in the SiC crater identified by any analysis? (p. 8)
- Q-14 Is the 1 µA DC nanowire record [7] still the highest for SiC, and is it used later? (p. 2)

No text addressed to a reviewer or an AI system was found.
