# Phase 0: Extraction

## 1. Header

- Title: Sidewall spacer passivated epitaxial NbN/AlN/NbN Josephson junctions for superconducting qubit applications
- Authors (as printed): Koki Honda, Daiki Kurihara, Hiroki Kutsuma, Hirotaka Terai, Taro Yamashita
- Server: arXiv:2610.04820v1 [quant-ph], submitted 4 Oct 2026; 9 pages, 4 figures; publicly available.
- Landing page https://arxiv.org/abs/2610.04820v1: no withdrawal, correction or other notice seen; no ancillary files listed.
- Experimental paper (new I-V measurements): in scope for this batch.

## 2. Abstract (verbatim)

"Epitaxial NbN/AlN/NbN Josephson junctions are promising alternatives to conventional Al/AlOx/Al junctions for superconducting qubits due to their crystalline tunnel barriers and the high transition temperature of NbN. However, their integration into quantum circuits typically requires complex fabrication processes involving amorphous interlayer dielectrics, which can degrade qubit coherence times. To address these issues, we developed sidewall spacer passivated epitaxial NbN/AlN/NbN junctions using a fabrication process that reduces both the volume of amorphous dielectric material and fabrication complexity. The fabricated junctions exhibited a large gap voltage of approximately 5.6 mV and low subgap leakage currents. By varying the thickness of the AlN tunnel barrier, high-quality junctions were fabricated over a wide range of critical current densities Jc, from 0.3 to 104 A/cm2. In addition, the comparison of the current–voltage characteristics before and after buffered hydrofluoric acid treatment indicated that the wet etching process did not degrade the electrical characteristics of the junctions. These results establish a scalable fabrication process for epitaxial Josephson junctions and provide a promising platform for high-coherence nitride-based superconducting qubits."

("104" is 10^4 in print.) The arXiv listing abstract has the same wording.

## 3. Figures, tables, equations

- **Fig. 1** (p. 3): process schematic (NbN 80 nm base, AlN, NbN 120 nm counter on MgO(100); SiO2 250 nm; wiring NbN 200 nm) and (g) a cross-section SEM (3 kV, x120k, 400 nm scale) labelled Wiring NbN, JJ, Substrate, Sidewall spacer. The embedded SEM shows a dark wedge about 115 nm tall and 120 nm wide (±15 nm) at the arrow; the base, barrier and counter layers are not separately resolved.
- **Fig. 2** (p. 4): four I-V curves at 2.3 K. (a) 1.27 nm, 9 µm², "Jc = 1.21 kA/cm²", supercurrent ≈ ±81 µA; (b) 1.54 nm, 154 µm², 232 A/cm², ≈ ±0.27 mA; (c) 1.77 nm, 314 µm², 21.7 A/cm², ≈ ±49 ± 2 µA (read from the 600 dpi crop); (d) 2.09 nm, 100 µm², 1.13 A/cm², no supercurrent visible.
- **Table 1** (p. 5), columns Ic (µA), Jc^th (A/cm²), Vg (mV), RN (Ω), Rsg (Ω), Rsg/RN, IcRN (mV), IcRN theory (mV): a: 81.4, 1.21k, 5.56, 40.0, 673, 16.8, 3.25, 4.37. b: 273, 232, 5.58, 12.3, 460, 37.4, 3.35, 4.38. c: 64.3, 21.7, 5.57, 64.3, >5.7k, >89, 3.18, 4.37. d: –, 1.13, 5.53, 3.83k, 385k, 101, –, 4.34.
- **Fig. 3** (p. 5): Jc (log) against nominal dAlN, ten points and an exponential fit, Jc = K exp(−9.84 dAlN/nm). Points read from a 600 dpi crop (d in nm: Jc in A/cm², reading uncertainty about ±3 %): 1.13: 1.10e4; 1.27: 3.7e3; 1.41: 1.13e3; 1.54: 2.5e2; 1.68: 45; 1.77: 16; 1.82: 12; 1.95: 4.8; 2.09: 1.18; 2.22: 0.29.
- **Fig. 4** (p. 5): I-V at 2.3 K of one junction (1.77 nm, 79 µm²) before and after BHF, overlaid. Supercurrent ≈ ±9.7 µA; current step ≈ 22 µA at ≈ 5.6 mV.
- Unnumbered equations (p. 3–4): Jc^th = πVg/(4 RN A); IcRN = πVg/4; f01 = (√(8 EJ EC) − EC)/h; EJ = Φ0 Ic/2π; EC = e²/2C.

## 4. Methods

- Trilayer: reactive DC magnetron sputtering on single-crystal MgO(100); solvent clean and ion-beam etch; ambient-temperature growth without breaking vacuum; AlN sputtered in pure N2 at ≈0.3 W/cm²; rates ≈1.1 nm/s (NbN), 0.05 nm/s (AlN) (p. 2).
- Patterning: maskless aligner; Ar/Cl2/BCl3 ICP-RIE; PECVD SiO2 at 280 °C; Ar/CF4/CHF3 anisotropic etch to spacers; ion-beam clean; sputtered NbN wiring; CF4 RIE that also removes the counter electrode outside the junction (p. 2–3).
- BHF: "For selected samples, current-voltage characteristics were measured before and after buffered hydrofluoric acid (BHF) treatment" (p. 3).
- Measurement: GM cryocooler at 2.3 K. Vg at maximum dI/dV; RN at 10 mV; Rsg at 3 mV; A nominal (p. 3).
- Sample lists: Abstract: none itemised, Jc "from 0.3 to 10^4 A/cm2". Results: four junctions a–d (Fig. 2, Table 1) with Jc 1.21k, 232, 21.7, 1.13 A/cm²; ten points in Fig. 3; one junction in Fig. 4. Conclusion: "Jc values of 1.13 and 21.7 A/cm2 ... 232 and 1.21k A/cm2", range "0.3 to 104 A/cm2".
- Unstated: number of junctions and chips measured; what each Fig. 3 point is; yield and spread; wiring geometry and actual junction dimensions; I-V wiring, filtering and bias method; BHF concentration and time; any structural characterisation of the trilayer (XRD, TEM); Tc; effective mass used in the Simmons estimate; uncertainties on any quantity.

## 5. Supplementary material

None supplied; none referred to.

## 6. Data and code availability

No statement.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H1 | Sidewall-spacer-passivated epitaxial NbN/AlN/NbN junctions were developed | Title, Abstract, Sec. 4 | 2 |
| H2 | The process reduces amorphous dielectric volume and fabrication complexity | Abstract | 2 |
| H3 | Gap voltage ≈5.6 mV and low subgap leakage | Abstract, Sec. 4 | 1 |
| H4 | High-quality junctions over Jc 0.3 to 10^4 A/cm² | Abstract, Sec. 4 | 2 |
| H5 | BHF etching does not degrade the junctions | Abstract, Sec. 4 | 2 |
| H6 | A scalable fabrication process is established | Abstract, Intro, Sec. 4 | 2 |
| H7 | A promising/versatile platform for high-coherence qubits | Abstract, Sec. 4 | 2 |

## 8. Open questions

- Q-1: Does Table 1 junction c have Ic = 64.3 µA when Fig. 2c shows about 49 µA and IcRN = 3.18 mV implies 49.5 µA? (p. 4–5)
- Q-2: Why is the Fig. 3 point at 1.27 nm about three times the Jc of junction a at 1.27 nm? (p. 4–5)
- Q-3: What structural data show that these trilayers are epitaxial? (throughout)
- Q-4: What supports "high-quality" at 0.3 and 10^4 A/cm², where no I-V curve or Rsg/RN is shown? (p. 1, 5)
- Q-5: How long and in what solution was the BHF treatment, and was the SiO2 actually removed? (p. 3, 5)
- Q-6: Would a 79 µm² junction reveal edge attack that matters for sub-µm² qubit junctions? (p. 5)
- Q-7: How many junctions were measured, and with what spread? (p. 3–5)
- Q-8: Do refs 29 and 30 already report that BHF leaves these junctions intact? (p. 5)
- Q-9: Do refs 1, 30/35 and 22 state what they are cited for? (p. 4–5)
- Q-10: Does MgO, which the introduction names as coherence-limiting, allow the "high-coherence" outlook? (p. 2, 6)
- No text addressed to a reviewer or an AI system was found.
