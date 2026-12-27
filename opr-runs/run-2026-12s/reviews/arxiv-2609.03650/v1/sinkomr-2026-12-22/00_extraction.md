# Phase 0: Extraction

## 1. Bibliographic header

- Title: Low-Frequency Charge Noise in Bilayer Graphene Quantum Dots
- Authors as printed: Jessica Richter, Max J. Ruckriegel, Jonas D. Gerber, Tijl Degroote, Christoph Adam, Markus Niese, Lara Ostertag, Clara Galante-Agero, Kenji Watanabe, Takashi Taniguchi, Petar Tomić, Artem O. Denisov, Hadrien Duprez, Klaus Ensslin, Thomas Ihn
- Preprint server: arXiv:2609.03650v1 [cond-mat.mes-hall], 3 September 2026 (paper dated 4 September 2026). Publicly available.
- Notices: the abstract page (https://arxiv.org/abs/2609.03650v1) lists only v1; no withdrawal, correction or comment notice and no ancillary files. A Crossref title query showed no published version.

## 2. Abstract (verbatim)

"Bilayer graphene (BLG) quantum dots (QDs) are a promising platform for semiconductor qubits. However, the low-frequency charge noise that may ultimately limit coherence has remained largely unexplored. Here, we systematically characterize charge noise in gate-defined BLG QDs using transport-based noise spectroscopy. We extract a median amplitude of Sµ^1/2(1 Hz) = 1.16 µeV/√Hz, placing BLG well within the range reported for established semiconductor quantum-dot platforms. Across variations in charge occupation, confinement, source-drain bias, and charge-sensor operating conditions, neither the noise amplitude nor the spectral dependence shows a reproducible trend in electrostatic tuning, indicating that we extracted the intrinsic semiconductor noise. Consistent noise levels are further observed in double QDs and confirmed using an independent superconducting resonator-based dispersive readout. Extending the study to BLG devices incorporating transition metal dichalcogenide layers reveals no measurable charge noise increase in weakly proximitized QDs. These results validate BLG as a viable platform for coherent quantum information processing."

## 3. Figures, tables and equations

Values marked "vector" were read from the marker coordinates in the PDF's vector graphics, calibrated on the axis lines (reading uncertainty about 0.02 decade).

- Fig. 1 (p. 2): device sketch, Coulomb resonance, 60 s current traces at flank, peak and background, PSD with fit (about 0.15 Hz to 1000 Hz).
- Eq. (1) (p. 2): σµ = sqrt(∫ Sµ df) from flow = 1/Tm to fhigh = fs. Values of Tm and fs for the data set are not stated.
- Fig. 2 (p. 3): histogram of single-dot Sµ^1/2(1 Hz); median 1.16 µeV/√Hz (line labelled "mean"), 10-90 band 0.41 to 2.24; DQD about 0.87, TMD star 1.9, BLG resonator diamond 1.22 µeV/√Hz (vector); literature points.
- Fig. 3 (p. 4): S1, γ, σµ against charge number (19 points), dot position (26), |VSD| (11), sensor power (29: 9 blockade, 10 flank, 10 onset). Medians (vector), S1 in µeV²/Hz, σµ in µeV: occupation 4.9, 10.2; confinement 0.52, 5.4; bias 1.9, 6.7; sensor blockade 0.43, 4.3; sensor flank 0.53, 5.6; sensor onset 1.8, 8.2. All 85: S1 1.38, γ 0.94, σµ 6.5.
- Fig. 4 (p. 6): (a, b) DQD detuning noise S1 = 0.76 µeV²/Hz, γ = 0.73, σδ = 3.53 µeV (text p. 5); (b-d) resonator S1 = 1.30 µeV²/Hz, γ = 1.15, σδ = 2.62 µeV (text p. 5); the 1 Hz diamond in Fig. 4b is at 1.48 µeV²/Hz (vector); (e, f) TMD device, S1 at 16 charge states, median 2.6 µeV²/Hz (vector), star 3.6, pristine line 1.35.
- Fig. 5 (p. 8): table-of-contents graphic.
- Qubit estimates (pp. 6-7, text): ∆/(2h) = 2 GHz; T1 = 410 ps; Tφ = 140 ps (δ ≫ ∆/2) and 720 ps (δ ≈ 0); cut-offs 1 mHz to 5 GHz; T2* = 390 ps.

## 4. Methods

- Device 1: hBN-encapsulated BLG, graphite back gate, two gold top-gate layers separated by ALD Al2O3; single QD plus charge sensor; fabrication as in Ref. [19] (p. 2). Temperature 20 mK (p. 2); electron temperature series 20 to 265 mK (p. 5).
- Device 2: second BLG-hBN heterostructure with resonator (Ref. [44]) (p. 5).
- Device 3: BLG/WSe2 heterostructure (Ref. [47]) (p. 5).
- Procedure: flank method on Coulomb resonances; fit S1/f^γ; σµ from Eq. (1) (p. 2). DQD: flank of bias-triangle baseline (p. 5). Resonator: fluctuations of dispersive response (p. 5).
- Sample lists: abstract (BLG QDs, double QDs, resonator readout, TMD devices); introduction "three different devices" (p. 2); conclusion "multiple devices and independent measurement techniques" (p. 7).
- Left unstated in the main text: number of spectra in the histogram and per resonance; Tm, fs, amplifier and filter bandwidth; fit range for S1/f^γ; noise-floor subtraction; lever arms and their uncertainty; resonator calibration; uncertainties on every fitted value; which device the DQD data come from.

## 5. Supplementary material

Not supplied and not found (no arXiv ancillary files, no published version): S1 (flank method), S2 (literature table), S3 (statistics), S4 (effective dot position), S5 (temperature dependence), S6 (qubit estimates).

## 6. Data and code availability

No statement found.

## 7. Headline claims

| Claim | Location | Tier |
|---|---|---|
| Median amplitude 1.16 µeV/√Hz | abstract, p. 2, p. 7 | 2 |
| Within the range of established platforms | abstract, p. 3 | 2 |
| No reproducible trend with electrostatic tuning | abstract, p. 5 | 2 |
| Extracted noise is intrinsic | abstract, pp. 5, 7 | 2 |
| Consistent noise in double QDs | abstract, p. 5 | 2 |
| Confirmed by resonator readout | abstract, p. 5 | 2 |
| No measurable increase with TMD | abstract, pp. 5, 7 | 2 |
| BLG validated as a viable platform | abstract, p. 7 | 2 |

## 8. Open questions

- Q-1: Do the sensor-regime data (Fig. 3n-p) show no dependence on sensor power? (p. 4)
- Q-2: Do the four parameter sweeps have the same median noise? (Fig. 3, p. 4)
- Q-3: Is T1 = 410 ps consistent with S1, ∆ and the golden-rule rate? (p. 6)
- Q-4: Is the 1/f extrapolation to 4 GHz compatible with the measurement in Ref. [52]? (pp. 6-7)
- Q-5: Do the GaAs and BLG T2* values used for comparison apply at the same detuning, and are they bounds? (p. 7)
- Q-6: Is DQD detuning noise equal to single-dot noise what uncorrelated dots would give? (p. 5)
- Q-7: Is the resonator value 1.30 µeV²/Hz consistent with Figs. 2 and 4b? (p. 5)
- Q-8: How large an increase with TMD can the data exclude? (p. 5)
- Q-9: Are measured σµ values consistent with the fitted S1 and γ? (p. 2, Fig. 3)
- Q-10: Fig. 2 labels the line "mean", the caption says median; Fig. 3a gives µPG in µeV; p. 6 lists "Si/SiGe and SiMOS" for [28, 36]. Are these labelling errors? (pp. 3, 4, 6)
- No text addressed to a reviewer or an AI system was found.
