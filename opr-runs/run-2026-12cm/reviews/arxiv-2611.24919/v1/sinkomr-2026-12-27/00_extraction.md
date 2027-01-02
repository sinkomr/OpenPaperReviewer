# Phase 0: Extraction

## 1. Bibliographic header

- Title: Zero-Temperature Energetics of a First-Order Surface Phase Transition from Diffraction
- Authors (as printed): Mohammad Tajik, Christian Brand, Stefan Wippermann, Wolf Gero Schmidt, Michael Horn-von Hoegen
- Server: arXiv, cond-mat.mes-hall. Identifier: arXiv:2611.24919v1, submitted 18 Nov 2026. Publicly available: yes.
- Notices: none on the abstract page (https://arxiv.org/abs/2611.24919v1) at the date of this run. No journal reference. No ancillary files listed.
- Text addressed to a reviewer or AI system: none found.

## 2. Abstract (verbatim; the listing abstract has the same wording)

"First-order phase transitions are governed by the balance between zero-temperature energy, thermal vibrational energy, and entropy, yet these contributions are rarely accessible experimentally. Here, we establish a diffraction-based route to determine them for the prototypical Si(111)–In atomic-wire system. From the temperature-dependent Debye–Waller attenuation of reflection high-energy electron diffraction (RHEED) intensities we extract distinct Debye temperatures for the low-temperature (8×2) ground state and the high-temperature (4×1) phase. The softer vibrational spectrum of the high-temperature phase yields the entropy gain that stabilizes this phase above the critical temperature Tc. Evaluating the thermodynamic balance between internal energy and entropy at Tc = 125 K yields a zero-temperature energy difference of ∆E0 = 138 meV/(8×2), including the difference in vibrational zero-point energies of the two phases, thus providing direct access to hidden thermodynamic parameters of a first-order surface phase transition."

## 3. Figures, tables, equations

No tables.

- Fig. 1 (p.2): sketch of the Landau potential, taken from DFT [14].
- Fig. 2a (p.3): RHEED pattern, 30 keV, incidence 1.57°, T = 44 K.
- Fig. 2b (p.3): (1/8 -3) spot, Δk = 8.44 Å⁻¹, heating then cooling. Fit labels: ΘD = 174±2 K (heating), 147±2 K (cooling). Fitted line, read from the enlarged panel (±0.1 arb. u.): heating 4.35 at 40 K and 3.6 at 115 K; cooling 4.05 at 40 K and 3.1 at 115 K. Steps at about 129 K (heating) and 118 K (cooling), ±2 K.
- Fig. 2c (p.3): (0 1/2) spot, Δk = 5.78 Å⁻¹. Fit labels: 78±1 K (heating), 93±1 K (cooling). Intensity is non-zero below Tc (about 11–13.5). Above Tc, read (±0.5): heating 34.3 at 135 K, about 19.5 at 212 K; cooling about 30.5 at 122 K, about 28 at 135 K, about 19.5 at 212 K.
- Fig. 2 caption: "Solid lines in (b,c) represent fits for the Debye temperatures …, while the shaded areas are the 5σ uncertainties of the fits. The raw data are binned to reduce the noise in the graph."
- Fig. 3a (p.4): Uth(T) for both phases; ΔUth(125 K) = 51 meV/(8×2) (text).
- Fig. 3b: Svib(T); ΔSvib(125 K) = 1.63 meV/K/(8×2) (text).
- Fig. 3c: T·Svib.
- Fig. 3d: F(T); label "ΔE0 = 138 meV/(8×2)"; label "Tc ΔSconf = 14.8 meV/(8×2)"; inset "w/o Sconf, Tc = 116 K", "with Sconf, Tc = 125 K".
- Fig. 3 caption: ΘD(8×2) = 159±13 K, ΘD(4×1) = 86±11 K.
- Eq. (1) (p.1): φ(x) = κ2x² − κ4x⁴ + κ6x⁶. Eq. (2): F = E0 + Uth − TS. Eq. (3) (p.3): I/I0 = exp(−⟨u²⟩Δk²/3). Eq. (4): ⟨u²⟩ = 9ħ²/(M kB ΘD) [1/4 + (T/ΘD) φ(ΘD/T)], M = 114.8 u. Eq. (5) (p.4): CV = 4NkB (T/ΘD)² ∫ x³eˣ/(eˣ−1)² dx (N is not defined).
- Text values: Tc+ = 130 K, Tc− = 120 K, ΔT ≃ 10 K (p.2); ramp 0.07 K/s, 30–210 K, 80 min; base pressure 2×10⁻¹⁰ mbar; DFT ΔE_PES = 96 meV/(8×2), Eb = 40 meV/(8×2) [14]; Tc·Sconf max "4.8 meV/(8×2)" (p.4); ΔE0 range "86 to 193 meV/(8×2)" (p.5).

## 4. Methods as stated

- Sample: one preparation is described: 1 ML In on Si(111) at 700–750 K (p.2). The number of samples and thermal cycles is not stated. Figs. 2b and 2c are "measured during the same thermal cycle".
- Instrument: RHEED with pulsed electron gun [35], 30 keV, 1.57°; liquid-He cryostat (p.2).
- Analysis: Debye–Waller fit with Eqs. (3)–(4); several spots, Debye temperatures weighted by spot intensity (p.3); step modelled "by a sinusoidal function with its inflection point at Tc+ and Tc−"; binning for display.
- Thermodynamics: two-dimensional Debye model, Cp ≃ CV, Sconf = kB ln 4 (upper bound) for the LT phase, Tc = (Tc+ + Tc−)/2 = 125 K (p.4).

Left unstated: number of spots, their indices and individual Debye temperatures; how 159±13 and 86±11 K were obtained from them; fit temperature windows; background subtraction and intensity integration; N in Eq. (5) and the number of vibrational modes counted; how the temperature was measured and calibrated; whether the electron beam heats or perturbs the sample; number of cycles.

## 5. Supplementary material

None supplied and none referred to in the text.

## 6. Data and code availability

No statement.

## 7. Headline claims

| H | Claim (short) | Where | Tier |
|---|---|---|---|
| H1 | A diffraction-based route determines zero-temperature energy, thermal vibrational energy and entropy | abstract, p.5 | 2 |
| H2 | Distinct Debye temperatures 159±13 K (8×2) and 86±11 K (4×1) | abstract, p.3 | 2 |
| H3 | The softer HT spectrum gives the entropy gain that stabilizes the (4×1) phase above Tc | abstract, p.5 | 1 |
| H4 | ΔE0 = 138 meV/(8×2), including the zero-point difference | abstract, p.4–5 | 2 |
| H5 | Debye-temperature uncertainties give a range 86–193 meV/(8×2) | p.5 | 2 |

## 8. Open questions

- Q-1 (p.4, Fig. 3d): the text gives Tc·Sconf max = 4.8 meV and the figure 14.8 meV; which is used?
- Q-2 (p.3): heating and cooling fits differ by 27 K (8×2) and 15 K (4×1), far above the ±1–2 K fit errors; what does this do to the quoted values?
- Q-3 (p.3): can residual-gas adsorption explain the sign and temperature dependence of the heating/cooling difference in both panels?
- Q-4 (p.4): what is ΔUZP in the paper's own model, and what does it imply for the comparison with DFT?
- Q-5 (p.3–4): is it consistent to extract ΘD with a three-dimensional Debye formula and use it in a two-dimensional Debye model?
- Q-6 (p.4): what is N, and why are two modes per In atom and no substrate modes counted?
- Q-7 (p.3): do the values agree with ref. [39]?
- Q-8 (p.3): is the (0 1/2) spot, which is finite below Tc, a clean probe of the (4×1) phase?
- Q-9 (p.3, p.4): how sensitive is ΔE0 to Tc within the 120–130 K hysteresis?
- Q-10 (p.2): the paragraph "However, neither approach determines …" appears to repeat itself.
