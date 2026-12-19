# Phase 0: Extraction

Page numbers are those of the arXiv PDF (12 pages). Values read off plots were read from crops rendered at 300 to 400 dpi, with the reading uncertainty the axis allows.

## 1. Bibliographic header

- **Title:** Observation of the orbital Nernst effect
- **Authors as printed:** Yuto Masuda, Takamasa Hirai, Daegeun Jo, Naoki Yano, Peter M. Oppeneer, Hossein Sepehri-Amin, Ken-ichi Uchida, Kazuya Ando
- **Venue:** arXiv preprint, cond-mat.mes-hall
- **Identifier:** arXiv:2609.27604, version v1, submitted 23 Sep 2026
- **Version reviewed:** v1 (PDF downloaded from https://arxiv.org/pdf/2609.27604v1 in this run)
- **Publicly available:** yes (arXiv)
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.27604v1) was fetched. It shows one version (v1), no comments field, no journal reference, no ancillary files, and no correction, expression of concern or retraction.

## 2. Abstract (verbatim, from the paper, p. 1)

"The Nernst effect, which converts a temperature gradient into a transverse charge current, is fundamental to thermoelectrics. Its spin analogue, the spin Nernst effect, enables thermal generation of transverse spin currents and is central to spin caloritronics. Recently, the discovery of orbital currents—the orbital counterpart of spin currents—has extended angular-momentum transport beyond spin, leading to the prediction of the orbital Nernst effect, in which a temperature gradient drives a transverse orbital current. However, experimental evidence for this effect has been lacking. Here, we report the observation of the orbital Nernst effect in Ti. Using Ni electrodes on Ti, we detect a thermally induced voltage that depends on the magnetization direction and scales linearly with the temperature gradient. This voltage is strongly suppressed both when Ni is replaced with Ni81Fe19 and when Ti is replaced with Cr, providing strong evidence that the signal originates from the orbital Nernst effect rather than the anomalous Nernst or spin Nernst effect. These results establish thermally driven orbital transport, opening a pathway toward orbital caloritronics."

The abstract on the arXiv listing is the same text apart from typesetting (plain-text subscripts, hyphens for dashes).

## 3. Figures, tables and equations

**Fig. 1 (p. 2).** Schematic of Hall, spin Hall and orbital Hall effects (top) and Nernst, spin Nernst and orbital Nernst effects (bottom). No data.

**Fig. 2 (p. 3).** Device and thermography.
- 2a: optical image of the device: central Ti cross bar, two Ni lines left and right (running along y), contact pads; scale bar 10 µm.
- 2b: schematic: DC current I_DC along the Ti line (y) gives a lateral gradient dT/dx; orbital current along z, polarization along y; "orbital Nernst conductivity assumed to be negative"; orbital-to-spin conversion in Ni.
- 2c: infrared thermography maps T and dT/dx at I_DC = 13 mA (gradient of opposite sign at the two sides of the Ti line; colour scale dT/dx ±0.4 K/µm).
- 2d: T(x) profiles at I_DC = 0, 6, 10, 12, 13 mA with fits (Eq. 3). Peak T at 13 mA ≈ 332 ± 2 K (baseline ≈ 300 K); at 10 mA ≈ 312 ± 2 K.
- 2e: dT/dx(x), at 13 mA about ±0.5 K/µm at its extremes (read ± 0.05).
- 2f: junction-averaged ⟨dT/dx⟩ vs I_DC², opposite sign for x<0 and x>0, linear; at I_DC² = 169 mA² (13 mA) ⟨dT/dx⟩ ≈ 0.33 ± 0.02 K/µm. Text (p. 7): ⟨dT/dx⟩ = 0.19 K/µm at 10 mA.

**Fig. 3 (p. 3).** Orbital Nernst effect in Ti(10 nm)/Ni(8 nm).
- 3a: V between the two Ni electrodes vs µ0H ∥ y at I_DC = 0, 6, 10, 12, 13 mA; steps near µ0H = 0 (1 µV scale bar), constant background subtracted; sharp spikes of up to several µV within about ±5 mT of zero field.
- 3b: ΔV vs I_DC with a quadratic fit: 6 mA: 0.25 ± 0.03 µV; 10 mA: 0.68 ± 0.03 µV (text, p. 5: "ΔV ≃ 680 nV"); 12 mA: 1.10 ± 0.05 µV; 13 mA: 1.35 ± 0.05 µV. Inset: ΔV vs I_DC² linear, reaching about 1.5 µV near 200 mA².
- 3c: V vs µ0H at 10 mA for H ∥ y (±0.35 µV plateaus, step ≈ 0.7 µV) and H ∥ x (no step; plateaus 0 ± 0.1 µV; large switching spikes near zero field).

**Fig. 4 (p. 4).** Cr(10 nm)/Ni(8 nm).
- 4a: V vs µ0H ∥ y at 10 mA, flat apart from a switching spike near zero field.
- 4b: T(x) at I_DC = 0, 10, 12, 20 mA; peak ≈ 311 K at 20 mA. Inset: ⟨dT/dx⟩ vs I_DC² for both junctions (≈ ±0.19 K/µm at 400 mA², read ± 0.02).
- 4c: ΔV vs ⟨dT/dx⟩. Ti/Ni: 0.69 ± 0.03 µV at 0.197 K/µm, linear, fit line reaches 1.45 ± 0.05 µV at 0.38 K/µm (slope 3.7 ± 0.2 µV per K/µm). Cr/Ni: three points at 0.045, 0.09 and 0.157 K/µm, the last at 0.19 ± 0.03 µV; fit line reaches 0.40 ± 0.05 µV at 0.38 K/µm (slope ≈ 1.05 ± 0.15 µV per K/µm). Cr/Ni to Ti/Ni slope ratio ≈ 0.28 ± 0.04. The text calls the Cr/Ni ΔV "negligible" (p. 4) and "strongly suppressed" (p. 4, p. 6, p. 7).

**Fig. 5 (p. 4).** Anomalous Nernst controls and detector dependence.
- 5a: image and wiring for the ANE control: H ∥ x (red arrow), I_DC through Ti, V measured along y between the two ends of one Ni wire.
- 5b: V vs µ0H ∥ x at 10 mA, Ti/Ni: flat at 0 ± 0.03 µV at |µ0H| > 10 mT (axis ±0.5 µV), large switching features within ±8 mT. No number for an upper bound is stated in the text; the text says "nearly identical" for the two field polarities (p. 4).
- 5c: Ti(10)/Ni81Fe19(8): V vs µ0H ∥ y at 10 mA; plateaus ≈ +0.12 and −0.15 µV (step ≈ 0.27 µV), large spike near zero field.
- 5d: ΔV vs I_DC for Ti/Ni and Ti/Ni81Fe19, both with quadratic fits. 10 mA: Ti/Ni 0.69, Ti/NiFe 0.26 ± 0.03 µV; 12 mA: 1.09 and 0.37 ± 0.03 µV. Ratio NiFe/Ni ≈ 0.38 (10 mA) and 0.34 (12 mA), uncertainty ± 0.05.

**Fig. 6 (p. 6).** Orbital Hall effect in Ti/Ni at I_DC = +1 mA and −1 mA, H ∥ y. Upper panels: large field-dependent signal with a peak of about 40 µV (+1 mA) or a dip of about −40 µV (−1 mA) at zero field (± 3 µV). Lower panels: magnified plateaus with step ΔV+I_DC ≃ 500 nV (text p. 7); the step reverses sign with the current. The inset in 6a shows the wiring.

**Eq. (1), p. 5.** Drift-diffusion expression for the voltage step ΔV in a nonmagnetic/ferromagnetic bilayer, from ref. 14.
**Eq. (2), p. 6.** Mott relation, α_ONE^T = −(π² k_B² T / 3e) (∂σ_OHE/∂E) at E_F.
**Eq. (3), p. 8.** T(x) = T0 + a ∫ exp(−|x−ξ|/λ) dξ over the source width w (thermography fit).

**Values stated in the text, by location**
- p. 5: ΔV ≃ 680 nV at I_DC = 10 mA; V_ANE^{z,∇Tx} ≈ 60 nV at 10 mA (derived in Supplementary Note 2, not supplied).
- p. 6: α_SNE^T = −0.0605 (ħ/e) A K⁻¹ m⁻¹ (Cr) and 0.0165 (ħ/e) A K⁻¹ m⁻¹ (Ti), from Supplementary Note 1.
- p. 6–7: ΔV+I_DC ≃ 500 nV at 1 mA; ΔV_AHE ≃ 180 nV; ΔV_OHE contribution ≃ 320 nV; ΔV_OHE = 2ΔV+I_DC; S(Ti) = 7.6 µV/K (ref. 61); ⟨dT/dx⟩ = 0.19 K/µm at 10 mA; ΔV_ONE^TE ≃ −0.4 nV; S(Cr) = 21.8 µV/K (ref. 62); α_ONE^T(Cr) = −0.0391 and α_ONE^T(Ti) = −0.730 (ħ/e) A K⁻¹ m⁻¹.
- p. 8: R_Ti/Ni^in = 19 Ω; ρ_Ni^out = 7 µΩ cm; ΔV_AHE^{+I_DC} = ρ_Ni^out ΔV_AHE^in / (R l) = 180 nV.
- p. 8: Si substrate thermal conductivity 138 ± 11 W/mK (TDTR).

## 4. Methods (as stated)

**Samples (all on thermally oxidized Si, 100 nm SiO2; sputtered at base pressure better than 1 × 10⁻⁶ Pa; p. 8):**
- Main device: Ti(10 nm) cross bar with 1 nm Pt cap, cap removed by Ar ion milling before Ni deposition; Ni(8 nm) wires; Ti(5 nm)/Cu(300 nm) contacts; Ti and Ni lines 10 µm wide; Ti/Ni junction 10 µm × 10 µm; "The separation between the Ti and Ni wires was 10 µm" (p. 8).
- Cr(10 nm)/Ni(8 nm) device and Ti(10 nm)/Ni81Fe19(8 nm) device made by the same process (p. 8).
- A Ti thickness series (heating-power-normalized ΔV "tends to increase with increasing Ti thickness") is in Supplementary Note 3 (p. 6), not supplied.
- Sample counts: the text and figures speak of "the Ti/Ni device", "the Cr/Ni device", "the Ti/Ni81Fe19 device", one of each; the number of devices of each type is not stated. Every sample list in the abstract, results, methods and figures names these three bilayer types, and the figure captions show data for all three. The AHE cross structure of 10 µm × 10 µm is a fourth structure, in Methods only (p. 8).

**Measurements:**
- Voltage V between the two Ni electrodes vs in-plane H at room temperature, under I_DC through the Ti bar along y; H along x or y; V averaged over +I_DC and −I_DC; further averaged over multiple measurements; vacuum 5 × 10⁻³ Pa (p. 8).
- ΔV = difference of mean V in −60 to −20 mT and +20 to +60 mT (p. 8). "A constant background voltage has been subtracted" (captions of Figs. 3a, 6).
- Single-junction measurement not usable: several volts of background through the Ti channel (p. 8).
- Thermography: IR camera (ELITE System), black ink coating (JSC-3), pixel 1.5 µm, calibration of intensity against T for the ink, 1D heat-diffusion fits (Eq. 3), I_DC along y (p. 8).
- Si thermal conductivity by TDTR: 138 ± 11 W/mK (p. 8).
- Structure: STEM (lamella by FIB) and XRD with Cu Kα; "the Ti layer has an fcc structure with a (111) orientation" (p. 8–9; details in Supplementary Note 4).
- AHE correction: in-plane voltage in a 10 µm × 10 µm Ti/Ni cross at 1 mA under H ∥ z, converted with ρ_Ni^out and R (p. 8).
- First-principles calculations (Jo, Oppeneer): spin and orbital Nernst conductivities of Ti and Cr at about 300 K, described only in Supplementary Note 1; method, crystal structure assumed (hcp or fcc) and numerical parameters are not given in the main text.

**Left unstated (as far as the main text goes):**
- number of devices of each type and whether the Ti/Ni device was fabricated and measured more than once; number of repeated sweeps averaged; noise floor and uncertainty on ΔV and on any value quoted;
- uncertainty of ⟨dT/dx⟩ (thermography calibration, fit uncertainty, the surface-to-layer gradient mapping), and of the Ni/Ti/Cr resistivities and layer thicknesses;
- the lengths of the Ni wires and the positions of the voltage contacts relative to the Ti junctions;
- the coercive fields and the relative switching of the two Ni wires (the signal is interpreted as a sum over two electrodes of the same M);
- the electric field E used in the OHE conversion (inferred here as I R / l = 1.9 kV/m for 1 mA, 19 Ω, 10 µm);
- σ_OHE(Ti), the Ti crystal structure used for the calculations, and the sign of the predicted and observed signals;
- the sign of ΔV_ONE compared with ΔV_OHE (the sign comparison the common-ξ argument implies);
- raw (unaveraged) ±I_DC traces and the odd-in-I_DC component at 10 mA.

## 5. Supplementary material

Supplied: none. The arXiv listing has no ancillary files and the PDF has no appendix. The paper has no published version yet. Items the main text refers to and that are missing:
- Supplementary Note 1: first-principles calculations of the spin and orbital Hall and Nernst conductivities of Ti and Cr; orbital-to-spin conversion in the ferromagnet (pp. 2, 6, 7).
- Supplementary Note 2: conversion of the V_ANE^{y,∇Tx} measurement into the out-of-plane voltage, the "60 nV" estimate (p. 5).
- Supplementary Note 3: Ti-thickness dependence (p. 6).
- Supplementary Note 4: TEM and XRD of the Ti layer (pp. 8–9).
- "Source data are provided with this paper" (p. 9): not present in the arXiv files.

## 6. Data and code availability

"The data that support the findings of this study are available within the paper and the Supplementary Information. Source data are provided with this paper." (p. 9). No repository or code statement; neither source data nor supplementary information was supplied.

## 7. Headline claims

| # | Claim | Location | Tier |
|---|---|---|---|
| H-1 | "Here, we report the observation of the orbital Nernst effect in Ti." | Abstract; p. 2 | 3 |
| H-2 | A thermally induced voltage between Ni electrodes on Ti, dependent on the magnetization direction, scaling linearly with the temperature gradient. | Abstract; Figs. 3, 4c | 2 |
| H-3 | The voltage is strongly suppressed with Ni81Fe19 in place of Ni and with Cr in place of Ti, "providing strong evidence that the signal originates from the orbital Nernst effect rather than the anomalous Nernst or spin Nernst effect". | Abstract; Figs. 4, 5 | 3 |
| H-4 | The signal is not dominated by thermoelectric effects (including anomalous Nernst) in the Ni detector. | pp. 4–5; Figs. 4c, 5b | 2 |
| H-5 | The spin Nernst effect is not the dominant origin. | pp. 5–6; Fig. 5d, Eq. 1 | 3 |
| H-6 | The thermal (Mott) contribution α_ONE^T, not the thermoelectric Seebeck-plus-OHE term, dominates the orbital Nernst response. | pp. 6–7; Fig. 6 | 3 |
| H-7 | "These results establish thermally driven orbital transport, opening a pathway toward orbital caloritronics." | Abstract; p. 7 | 3 |

## 8. Open questions

- Q-1 (p. 7, 8): The paper assumes the same conversion factor ξ for the orbital Hall and orbital Nernst signals. With the OHE step at 1 mA (ΔV_OHE ≈ 2 × 320 nV, p. 7), the stated α_ONE^T(Ti) = −0.730 (ħ/e) A K⁻¹ m⁻¹ (p. 7), ⟨dT/dx⟩ = 0.19 K/µm and an orbital Hall conductivity of Ti of order 10³ (ħ/e) (Ω cm)⁻¹, what ONE signal does the paper's own calibration predict at 10 mA, and how does it compare with the observed 680 nV?
- Q-2 (p. 6–7): The text says the thermal term α_ONE^T "dominates" because the thermoelectric term is only ≈ −0.4 nV against 680 nV. Is the calculated α_ONE^T large enough, relative to S σ_OHE, to account for the remainder?
- Q-3 (Fig. 4c; p. 4, p. 7): Fig. 4c gives a Cr/Ni to Ti/Ni slope ratio of about 0.28, and the text calls the Cr/Ni signal "negligible". The calculated ratio of α_ONE^T (Cr to Ti) is 0.0391/0.730 ≈ 0.054. Which is the right description, and does the ratio agree?
- Q-4 (p. 2, 8–9): The calculations of the first-principles theory cited (ref. 30) were done for hcp Ti; the film is stated to be fcc (111). Which structure did the Supplementary Note 1 calculations use?
- Q-5 (pp. 3–4, 8): The two Ni electrodes carry opposite orbital polarizations only if their M is parallel. Was the signal checked as a function of the relative orientation of M in the two Ni wires, or of heating one junction only?
- Q-6 (pp. 3–5): A signal ∝ I_DC² is expected for any effect of Joule heating, whatever its gradient direction. Is there a measurement that isolates the in-plane gradient from the out-of-plane gradient or from the total temperature rise?
- Q-7 (p. 4, Fig. 5b): What upper bound does Fig. 5b put on the anomalous-Nernst voltage, as a number, and with what noise level?
- Q-8 (p. 5): The conversion that gives V_ANE^{z,∇Tx} ≈ 60 nV is in Supplementary Note 2, which was not supplied. How large is the uncertainty on it?
- Q-9 (p. 6–7): The thermal signals of ΔV are said to be even in I_DC. At 10 mA the odd-in-I_DC part (the OHE-type signal) would be of order 5 µV if linear in I_DC. What was its size in the raw data, and was the average over ±I_DC exact?
- Q-10 (p. 7): The sign of ΔV_ONE and of ΔV_OHE are not compared with the prediction (α_ONE^T negative, "assumed negative", Fig. 2 caption). Do the signs agree?
- Q-11 (p. 7, 8): ΔV_OHE = 2ΔV+I_DC assumes the OHE signal comes from one electrode and the ONE signal from two. Is the factor 2 consistent with the definition of ΔV as a difference of two plateaus in both cases?
- Q-12 (p. 8): ρ_Ni^out = 7 µΩ cm for an 8 nm sputtered Ni film is close to the bulk value of Ni (about 7 µΩ cm). Which thickness series gave it, and with what uncertainty?
- Q-13 (p. 5, Eq. 1): The Eq. (1) argument uses literature values of P, λ and σ for Ni and Ni81Fe19, and it has no interface term. Were σ, and ideally P, measured on the sputtered films used?
- Q-14 (pp. 6–7): Cr is antiferromagnetic (spin-density wave) near room temperature in the bulk. Does that, or a different Cr/Ni interface, change the orbital-to-spin conversion between the Cr/Ni and Ti/Ni devices independently of the Nernst conductivity?
- Q-15 (p. 8, Fig. 2c–f, Fig. 4b): The gradient entering the analysis is that of the Ti or Cr layer, inferred from the IR image of the ink-coated surface. What is its uncertainty, and is the fit of Eq. (3) good in the wings (Fig. 4b shows visible misfit at 20 mA)?
- Q-16: No text in the paper addresses a reviewer or an AI system.
