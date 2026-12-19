# Phase 0: Intake and extraction

## Intake

Mode: standard. Intake: stated_in_request (the request says "do a standard review, do not wait for answers"). No concerns were given, so the intake question was not asked.

## 1. Bibliographic header

- **Title (as printed in the PDF):** Growth Phase Map of α- and β-Tantalum as a Function of Growth Temperature and Oxygen Partial Pressure
- **Authors:** Marius O. Eji, Tyler J. Kirkpatrick, Ty J. Cawein, Joseph P. Corbett
- **Affiliation:** Miami University, Department of Physics, Oxford, Ohio 45056, USA
- **Venue:** arXiv preprint (primary category cond-mat.supr-con; also cond-mat.mtrl-sci, quant-ph)
- **Identifier:** arXiv:2610.35768
- **Version reviewed:** v1, submitted 26 Oct 2026 (arXiv dateline). 32-page manuscript-style PDF (text pp. 1–17, references pp. 17–21, figures pp. 22–31).
- **Public:** yes (arXiv).
- **Notices:** the arXiv landing page (https://arxiv.org/abs/2610.35768v1), opened 2026-12-13, shows one version and no withdrawal, correction or ancillary files. The arXiv title renders β as "\b{eta}", a metadata typesetting error only.

## 2. Abstract (verbatim)

"Tantalum thin films are used in low-loss superconducting quantum circuits, yet the growth conditions governing selection of α-Ta(110), α-Ta(111), and metastable β-Ta on c-plane sapphire remain uncertain. We deposited 100 nm Ta films by dc magnetron sputtering on Al₂O₃(0001) at 300–900 °C while varying the O₂ partial pressure from a 5.5 × 10⁻¹¹ Torr ultrahigh-vacuum baseline to 2.23 × 10⁻⁴ Torr. Absorption-corrected X-ray diffraction texture coefficients were used to construct a ternary phase-orientation growth map in terms of temperature and the oxygen-to-Ta impingement flux ratio (2ΦO₂/ΦTa ≤ 4.8 × 10⁻⁶ to 19). Without added oxygen, α-Ta(110) dominated at every temperature. At an O₂ pressure of only 2.5 × 10⁻⁹ Torr (2ΦO₂/ΦTa = 2.2 × 10⁻⁴), α-Ta(111) accounted for 98–99% of the normalized texture weight from 300 to 700 °C, decreasing to 65% at 900 °C. Substantial β-Ta formed only at the highest oxygen dose, dominating at 300 °C and disappearing at 900 °C. The apparent β(001)/α(110) selection energy of 1.07 ± 0.16 eV is comparable to the activation energy for oxygen diffusion in Ta, consistent with oxygen transport influencing phase selection. Oxygen also produced orientation-dependent changes in crystallite size and microstrain. These findings establish oxygen-controlled processing windows for phase- and orientation-selective growth of Ta films for superconducting devices."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | Summary as above. |
| I. Introduction | pp. 1–4 | Ta in qubits; α/β phases; prior results on phase selection and orientation on c-plane sapphire; role of oxygen ambiguous; summary of findings (p. 4). |
| II.A Thin Film Growth | pp. 4–5 | UHV sputter system, substrate anneal, O₂ dosing by leak valve, RGA, Ar check, deposition parameters; flux-ratio calculation; Table I. |
| II.B.1 XRD measurement | p. 6 | Bruker D8, parallel beam, θ–2θ 4–120°, Voigt fits in Fityk. |
| II.B.2 Texture coefficients | pp. 6–7 | Eq. (1); PowderCell reference for 50:50 α/β mixture; thin-film absorption factor; N = 153; ±25% uncertainty from Cα220/Cα110 = 1.03 ± 0.25. |
| II.B.3 Size and microstrain | pp. 7–8 | Single-line Voigt method, Eq. (2), K = 0.95; instrumental correction from corundum. |
| II.C AFM | p. 8 | AFM in N₂ glovebox, Gwyddion segmentation, ellipse fits. |
| III.A XRD scans | pp. 8–9 | Five reflections; phases per condition; d-spacings (Fig. 3). |
| III.B Texture coefficients | pp. 9–10 | Fig. 4 bar plots, Fig. 5 maps. |
| III.C Growth phase maps | p. 10 | Ternary weights, Fig. 6; numbers quoted for 98–99%, β weights 0.66 / 0.07. |
| III.D Size and microstrain | pp. 10–11 | Fig. 7; ±20 nm and ±0.75 × 10⁻³ uncertainties; extremes quoted. |
| III.E Temperature dependence | pp. 11–12 | Arrhenius analysis (Fig. 8); ΔE = 1.07 ± 0.16 eV from two points; trace-dose ratio. |
| III.F Surface morphology | p. 12 | AFM of a β-Ta and an α-Ta(110) film (Fig. 9); grain axes; three directions; columnar. |
| IV Discussion | pp. 12–16 | Limitations; A. trace-oxygen orientation selection (elastic, lattice-match, dose arithmetic); B. β-Ta and oxygen diffusion (diffusion lengths); C. size and microstrain; D. implications. |
| V Conclusions | pp. 16–17 | Restates findings. |
| Acknowledgments, declarations, data availability | p. 17 | NSF grant; no conflicts; data on request. |
| References [1]–[78] | pp. 17–21 | 78 entries. |
| Figures 1–9 | pp. 22–31 | Captions and images (p. 30 and p. 32 blank). |

## 4. Figures, tables and equations

- **Fig. 1** (p. 22): crystal models of α- and β-Ta. Background. Caption gives β-Ta a = 1.00211 nm (text: 1.0211 nm).
- **Fig. 2** (p. 23): θ–2θ waterfall scans, log intensity, one panel per temperature, colour = O₂ pressure. Basis for which reflections are present (III.A).
- **Fig. 3** (p. 24): d-spacing heat maps for α(110), α(222), β(002). Supports "no systematic d-spacing dependence".
- **Fig. 4** (p. 25): bar plots of the per-reflection texture coefficients Cᵢ (summing to 153) for all 24 films. The numerical basis for the ternary weights and the Arrhenius ratios.
- **Fig. 5** (p. 26): heat maps of C₁₁₀, C₂₂₂, C₀₀₂ vs temperature and log flux ratio. Top axis (O₂ partial pressure) runs from 2.23 × 10⁻⁴ (left) to 5.5 × 10⁻¹¹ Torr (right), the reverse of the bottom axis (log₁₀ ratio −5.3 left to +1.3 right).
- **Fig. 6** (p. 27): the growth phase map (ternary-coloured tiles). Headline figure. Same reversed top axis. Caption promises tile labels for components ≥ 0.10; none are visible.
- **Fig. 7** (p. 28): D and ε maps for the three components. Supports III.D and IV.C. Same reversed top axis; caption refers to "the axes of Fig. 4".
- **Fig. 8** (p. 29): Arrhenius plot of ln(Pβ001/Pα110) at ratio 19; two measured points, two bounds, fit ΔE = 1.07 ± 0.16 eV. Headline number.
- **Fig. 9** (p. 31): AFM of a β-Ta and an α-Ta(110) film, line profiles, axis-length histograms, major-axis angle histograms. Caption's panel letters (a–f) do not match the eight panels (a–h) in the image; no segmentation masks are shown.
- **Table I** (p. 5): O₂ pressure, impingement flux, flux ratio for the six oxygen conditions.
- **Eq. (1)**: texture coefficient. **Eq. (2)**: Scherrer size and strain. Unnumbered: ΦO₂ from kinetic theory; ΦTa = ρNₐr/M; G = 1 − exp(−2μt/sinθ); diffusion length √(Dt).
- In the text body every in-text figure reference in Sec. III appears as "Error! Reference source not found." (broken cross-references). Discussion cites "Fig. 5" for the growth map, "Fig. 6" for size/strain and "Fig. 8" for AFM, each one less than the figure as numbered.

## 5. Methods summary

- **Samples:** 24 films, one per condition: 4 substrate temperatures (300, 500, 700, 900 °C) × 6 oxygen conditions (no added O₂ with residual 5.5 × 10⁻¹¹ Torr; 2.5 × 10⁻⁹, 4 × 10⁻⁸, 2.2 × 10⁻⁷, 1 × 10⁻⁶, 2.23 × 10⁻⁴ Torr). Nominal 100 nm Ta on c-plane sapphire (AdValue). No replicate films are reported.
- **Substrate preparation:** 1200 °C, 24 h UHV anneal with UV lamp; chamber ≤ 3.0 × 10⁻¹⁰ Torr.
- **Temperature:** heater-stage thermocouple "in direct contact with the heater"; no substrate-surface temperature measurement or pyrometry stated.
- **Oxygen:** leak valve; RGA (Extorr 100) reading before Ar admission; Ar then admitted to 3.2 × 10⁻² Torr. Ar purity check at 1 × 10⁻⁵ Torr showed no O₂/H₂O increase. O₂ pressure during sputtering not measured. How 2.23 × 10⁻⁴ Torr was measured given the stated RGA limit (1 × 10⁻⁴ Torr for Ar) is not stated. Sapphire was exposed to O₂ ~5 min before deposition (Sec. IV.A).
- **Deposition:** 1.33 in. Ta target 99.95%, DC 100 W, 67 s; rate 1.49 nm/s from AFM step heights on lift-off specimens. Thickness of individual films not measured. Growth order, target-to-substrate distance, chamber conditioning between runs not stated.
- **Flux ratio:** ΦO₂ from kinetic theory at 300 K; ΦTa from rate; incident-flux ratio, not incorporated oxygen. Film oxygen content not measured (stated).
- **XRD:** Cu Kα, parallel beam, symmetric θ–2θ, 0.02°, 1 s/step. Voigt fits (Fityk). No rocking curves, pole figures or φ scans. d-spacing precision ±0.01 Å.
- **Texture coefficients:** PowderCell reference for 50:50 by mass α/β; absorption factor with μ/ρ ≈ 161 cm²/g; N = 153 candidate reflections; family coefficients Pα110 = mean(C110, C220), Pβ001 = mean(C002, C004), Pα111 = C222; ternary weights = normalized (Pα110, Pα111, Pβ001). Uncertainty ±25% per coefficient from Cα220/Cα110 = 1.03 ± 0.25. Detection limit not stated numerically (Fig. 8 caption: weakest detected area 1.2).
- **Size/strain:** single-line Voigt; corundum instrumental profile; K = 0.95; uncertainties assigned ±20 nm, ±0.75 × 10⁻³ (not derived per film).
- **Arrhenius:** two-point fit at ratio 19 (500 and 700 °C), error ±0.35 per point from ±25%.
- **AFM:** Pt-coated tips (75 kHz, 3 N/m), N₂ glovebox; Gwyddion segmentation, ellipse fits. Scan size (≈1 µm from scale bar), number of grains, tip radius, scan direction, and which two films were imaged (growth conditions stated only in Sec. III.F as 300 °C) are partly unstated.
- **Statistics:** no replicate films; uncertainties are assigned, not propagated from fits; no statistical tests.

## 6. Supplementary material

None supplied, and the main text refers to none. arXiv shows no ancillary files. The integrated intensities and coefficient values behind Figs. 4–8 are not tabulated anywhere.

## 7. Data and code availability

"The data that support the findings are available upon request." No code statement.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Without added oxygen, α-Ta(110) dominated at every temperature (300–900 °C) | Abstract; III.C; V | 1 |
| H2 | At 2.5 × 10⁻⁹ Torr (ratio 2.2 × 10⁻⁴) α-Ta(111) accounts for 98–99% of the texture weight from 300 to 700 °C | Abstract; III.C; V | 2 |
| H3 | … decreasing to 65% at 900 °C | Abstract; III.C; III.E | 2 |
| H4 | Substantial β-Ta formed only at the highest oxygen dose, dominating at 300 °C and disappearing at 900 °C | Abstract; III.C; V | 2 |
| H5 | Apparent β(001)/α(110) selection energy 1.07 ± 0.16 eV | Abstract; III.E; Fig. 8 | 2 |
| H6 | This energy is comparable to O diffusion in Ta, consistent with oxygen transport influencing phase selection | Abstract; IV.B; V | 2 |
| H7 | Oxygen produced orientation-dependent changes in crystallite size and microstrain | Abstract; III.D; IV.C | 2 |
| H8 | Findings establish oxygen-controlled processing windows for phase- and orientation-selective growth / identify conditions for reproducible films | Abstract; V | 2 |
| H9 | Trace oxygen is a sensitive control parameter; first variable shown to switch α-Ta (110)/(111) on c-plane sapphire (novelty) | Intro p. 3–4; IV.D; V | 2 |

## 9. Open questions

- Q-1. Fig. 4 bar lengths (read from the rendered figure) appear to differ from the weights quoted in Sec. III.C/III.E for several films: 300 °C at 0.019 (Fig. 4 shows α(222) almost alone; text/Fig. 6 say α(110) dominant), 300 °C at 2.2 × 10⁻⁴ and 3.5 × 10⁻³ (Fig. 4 shows β coefficients of ~45–55 of 153; text calls them trace), 700 °C at ratio 19 (Fig. 4 shows β(002) as the largest segment; text gives c = 0.07). Which values are correct?
- Q-2. Does the Cα220/Cα110 = 1.03 ± 0.25 consistency check hold for the coefficients in Fig. 4, where the (220) segment is often much shorter than (110)?
- Q-3. Sec. III.A says only (110)/(220) are seen without added oxygen, yet Fig. 5(b) shows weak C₂₂₂ tiles at 300 and 500 °C in that column and Sec. III.D quotes an α-Ta(111) microstrain for 500 °C without added oxygen. Which is right?
- Q-4. "c ≤ 0.9" for the trace β-Ta at 300 °C (III.C, IV.B): is a different number intended? A weight of 0.9 would be dominant, not trace.
- Q-5. ε = 93 × 10⁻³ for α-Ta(111) at 300 °C, 0.087 (III.D): a 9.3% microstrain is far above the elastic range of a metal; Fig. 7(c) colour scale tops out at 5 × 10⁻³. Typo, saturated colour scale, or fit artefact?
- Q-6. The top (O₂ pressure) axis of Figs. 5–7 runs opposite to the bottom (flux-ratio) axis. Which axis labels the columns?
- Q-7. What was the actual O₂ partial pressure during sputtering (after Ar admission, with Ta gettering)? The Ar check at 1 × 10⁻⁵ Torr is ~3000× below working pressure; an impurity level of ~0.1–1 ppm in the Ar would contribute ~3 × 10⁻⁹–3 × 10⁻⁸ Torr at working pressure, comparable to the trace dose.
- Q-8. How was 2.23 × 10⁻⁴ Torr measured, given the stated RGA operating limit?
- Q-9. How was substrate surface temperature related to the heater thermocouple reading on transparent sapphire? Any offset changes ΔE.
- Q-10. One film per condition: were any conditions repeated? The nonmonotonic reversals and the "reproducible" claim depend on it.
- Q-11. Ternary weights are pole-density (texture-coefficient) weights. Because a texture coefficient of a fibre component scales as volume fraction divided by the multiplicity of the plane family, and the multiplicities differ (α{110} 12, α{111} 8, β{001} 2), how do the weights translate into volume fractions? Does "β dominates at 500 °C" hold by volume?
- Q-12. Fig. 9: the caption's panel letters do not match the figure; panel (d) (the β-Ta film, by its height scale and axis lengths) shows a single strong peak near −20°, while the text says β-Ta shows no resolved peaks; panel (h) (α-Ta(110)) does not obviously show three peaks 60° apart. Were scan-direction artefacts checked?
- Q-13. Citation errors: Eq. (2) cites "[8,14,17–19]" and "[9,18,19]" (qubit and Ta-film papers) for Scherrer/strain relations; "[20]" (Schauer & Roschy 1972) for single-line size uncertainty; intro cites "[1]" for 1150 °C (α-Ta(110)) films while Sec. IV.A cites [12]; Sec. IV.A cites "[36]" for (110) films at 500 °C while the intro cites [5]; [34] = [68] and [5] = [78] are duplicates.
- Q-14. Fig. 1 caption β-Ta a = 1.00211 nm vs 1.0211 nm in text.
- Q-15. No text addressed to reviewers or AI systems was found.

## 10. Summary

The authors sputtered 24 Ta films (100 nm) on c-plane sapphire at four temperatures (300–900 °C) and six oxygen partial pressures, and used X-ray diffraction texture coefficients to build a map of which phase/orientation dominates. Without added oxygen, α-Ta grows (110)-oriented. A very small oxygen leak (2.5 × 10⁻⁹ Torr) switches most films to (111) orientation up to 700 °C. β-Ta appears in quantity only at the highest oxygen pressure and low temperature. From two mixed-phase films they extract an apparent energy of about 1.07 eV for the β/α competition, close to the activation energy of oxygen diffusion in Ta, and argue for an oxygen-transport mechanism. They also report orientation-dependent crystallite-size and microstrain changes and AFM grain shapes, and propose oxygen as a control knob for Ta films in qubits.
