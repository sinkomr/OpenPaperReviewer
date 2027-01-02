# Phase 0: Extraction

## 1. Bibliographic header

- Title: Rapid Characterization of Junction Defect Density in Superconducting Qubits
- Authors as printed: "Northrop Grumman Quantum Computing Team" (names listed in Appendix A)
- Venue: arXiv preprint, quant-ph; arXiv:2612.27506v1, 16 Dec 2026 (PDF dated December 18, 2026)
- Publicly available: yes. Notices: none seen on the PDF; the listing page was not separately searched for notices beyond the PDF supplied.

## 2. Abstract (verbatim)

"We develop a method to characterize an ensemble of two-level systems (TLS) across a large frequency space by performing a fast frequency sweep in flux qubits. The measurement of the ensemble is dominated by strongly coupled TLS that are in or near the Josephson junction, which contains the large fields necessary for strong coupling to the TLS. We use this platform to assess 1496 flux qubits across 16 wafers to assess fabrication recipes. Fitting distributions of loss with a numerical simulation shows strong agreement with the data for TLS with dipole moments of 2.5 Debye and a TLS density of σ = 0.5 – 1 GHz−1µm−2, with the density depending on the fabrication recipe. Switching to an electron beam lithography process and cleaning the wafer with a buffered oxide etch process prior to junction deposition shows a reduction in σ."

## 3. Figures, tables, equations

- Fig. 1 (p.2): transmon splitting-size CDF, 54 TLS over 56 GHz; dashed data ends at 1.93 GHz⁻¹µm⁻² (read ±0.02); black band ends 1.67 and 2.19 (±0.02); red fit ends 2.09 and crosses zero near 6.7 MHz (±1). Caption: band is "95% confidence interval", σ = 0.7 ± 0.2. Inset: vacuum Rabi trace.
- Eq. 1 (p.2): STM splitting density. Text: ρ = σA = 0.35 ± 0.07 GHz⁻¹, A = 0.5 µm².
- Eq. 2 (p.2): flux qubit potential. LJ ≈ 5 nH, L ≈ 10 nH.
- Fig. 2a (p.3): calculated spectrum; f0 ≈ 15.8 GHz; sensitive span ≈ 13 GHz. Fig. 2b: one τD trace, τD = 0.5 µs, P(1) from ≈0.83 to a floor ≈0.07, ramp times to 3 µs.
- Eq. 3, 4 (p.3): Landau-Zener product; 1/τD = Σ π²S²/(ΔΦ (df/dΦ)).
- Fig. 3 (p.4): four TLS; (experimental, theoretical) ΔΓD in µs⁻¹ ≈ (0.86, 1.18), (1.86, 1.89), (4.05, 3.40 ± 1.2), (5.27, 5.00), read ±0.05. Inset: τD steps from ≈157 to ≈222 ns.
- Fig. 4a (p.4): COMSOL field map, colour scale 0–200 V/m. Fig. 4b: measured and model CDF of τD (BLP), 67% band; model lies above the band near 40–60 ns (read ±0.01 in probability).
- Fig. 5 (p.5): ζ (in thousands) per split, vector graphic; 1480 point markers inside the 0–150 axis. Mean diamonds (from the vector data, ±0.3): BLP1 23.3, BLP2 28.6, BLP3 23.4, BLP4 26.9, Jc100 25.0, Jc150 26.5, Jc200 21.8, Jc250 20.3, TBE 33.7, EBL 38.5, EBL-BOE 50.1, EBL-Man 73.0. Markers per column: 85, 59, 170, 92, 139, 173, 170, 125, 167, 201, 57, 42. Medians of the drawn markers: 19.0, 18.9, 15.4, 18.7, 20.8, 20.7, 19.3, 16.8, 21.0, 25.7, 38.7, 66.0.
- Fig. 6 (p.6): σ per split, GHz⁻¹µm⁻² (±0.01): BLP 0.97, Jc100 0.93, Jc150 1.07, Jc200 0.85, Jc250 0.97, TBE 0.92, EBL 0.80, EBL-BOE 0.56, EBL-Man 1.01. Error bars: one standard deviation over 32 resamples.
- Sec. V text (p.5): 33% (TBE), 85% (EBL) improvements in ζ; Jc spans 2.5×; EBL-Man Jc 700 A/cm², area 0.01 µm² against 0.05 µm². Appendix B (p.7): Kruskal-Wallis PKW = 0.1 (BLP+Jc), < 0.001 (all); Wilcoxon results.

## 4. Methods

- Transmons: 54 qubits, 0.5 µm² total junction area, T1 against frequency, vacuum Rabi oscillations (p.2). Fabrication process of these transmons: not stated.
- Flux qubits: compound α junction and two series junctions in the Δ loop; prepared in |1⟩ by rapid adiabatic passage (App. C); survival against ramp time of Φα from 0 to Φ0; exponential fit gives τD.
- Validation: τD against static α bias for individual TLS (Fig. 3).
- Model: FEM fields (5 nm metal-air dielectric, 1.5 nm junction dielectric), Monte Carlo placement, equal dipole moments, STM barrier heights, d = 2.5 D chosen from fit, σ the free parameter; inputs rescaled by wafer median f0.
- Metric: ζ = 2π τD f0 C/C0, C0 = 50 fF.
- Splits: BLP (Dolan, DUV; 4 wafers), Jc 100/150/200/250, TBE (100 nm against 60 nm), EBL, EBL-BOE, EBL-Man. Sample lists: abstract "1496 flux qubits across 16 wafers"; Sec. V "1496 flux qubits, fabricated on chips with 60 qubits each, distributed across 16 wafers"; conclusion gives no number. Figs. 5 and 6 show the 12 and 9 groups above.
- Statistics: Kruskal-Wallis and pairwise Wilcoxon on ζ, by wafer (JMP Pro 17).

Left unstated: wafers, chips and qubits per split (except BLP wafer count); C of each design; Jc of BLP, TBE, EBL; ramp linearity; fit model and offset for τD; qubit selection or exclusion rules; how the four TLS of Fig. 3 and the trace of Fig. 2b were chosen; flux-qubit T1; FEM excitation voltage and interfaces other than metal-air and junction; transmon fabrication recipe.

## 5. Supplementary material

None supplied and none referred to; appendices A–C are in the PDF.

## 6. Data and code availability

No statement.

## 7. Headline claims

1. A flux-sweep method characterizes a TLS ensemble over a large frequency range (abstract, conclusion). Tier 2.
2. The measurement is dominated by strongly coupled TLS in or near the junction (abstract, conclusion). Tier 2.
3. 1496 flux qubits on 16 wafers assessed (abstract). Tier 1.
4. Simulation agrees strongly with the data for d = 2.5 D (abstract). Tier 2.
5. σ = 0.5–1 GHz⁻¹µm⁻², depending on recipe (abstract). Tier 2.
6. Agreement across multiple orders of magnitude (conclusion). Tier 2.
7. τD scales into ζ for comparison across devices with varying Jc and shunt capacitance (conclusion). Tier 2.
8. EBL and a BOE pre-clean reduce σ (abstract, conclusion). Tier 2.

## 8. Open questions

- Q-1 (p.2): Is the band in Fig. 1 a 95% interval?
- Q-2 (p.5): Does S scale as √(f0 C) or √(f0/C)?
- Q-3 (p.5): Do the 33% and 85% figures follow from Fig. 5?
- Q-4 (p.7): Does the ranked order follow from the pairwise tests?
- Q-5 (p.6): How does σ = 0.5–1 relate to σ = 0.22 ± 0.02 in Ref. [10]?
- Q-6 (p.3): How much of ΓD is flux-qubit relaxation not due to strongly coupled TLS?
- Q-7 (p.5): How many wafers and chips are behind EBL-BOE, EBL and EBL-Man?
- Q-8 (p.5): Why are 1480 markers drawn for 1496 qubits?
- Q-9 (p.4): Are substrate interfaces in the model?
- Q-10 (p.7): Are the definitions of PKW and PW correct?
- Q-11 (p.3): Is ΔΦ the interaction window or the ramp range?

No text addressed to a reviewer or an AI system was found.
