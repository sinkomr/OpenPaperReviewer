# Phase 5: Methods deep-dive

## Topic 1: Oxygen dosing and the definition of the oxygen supply

**What the paper does.** O₂ is admitted through a leak valve and read by RGA before Ar is admitted (II.A). Ar is then raised to 3.2 × 10⁻² Torr. The O₂ supply is expressed as an incident flux ratio from kinetic theory (Table I). The Ar purity check was made at 1 × 10⁻⁵ Torr. The paper states that film oxygen was not measured and that H₂O was not isolated (IV, IV.D).

**What standard practice requires.** Partial pressures of reactive species under deposition conditions (plasma on, heater on, Ar flowing), with the gauge, its calibration, and gas-specific corrections stated. For controlled dosing, the purity of the admitted gas, and results shown against exposure (T-VACUUM-SURFACES 1, 2, 8).

**Assessment.** Gap, and partly sound. Sound: the series is monotonically ordered, it spans 6.6 decades, and the kinetic arithmetic is correct (A-04, G-03). The paper is careful to call the ratio an incident supply, not a composition. Gap: no O₂ reading during sputtering. The Ar check is 3200× below working pressure, so it cannot exclude an Ar-borne supply comparable to the trace dose (A-03). The highest dose lies above the stated RGA limit (A-02). The "≤ 4.8 × 10⁻⁶" baseline is not a bound during growth (A-05). These affect the numbers attached to each condition, and therefore transfer to other systems (H-03). They do not affect the observation that opening the leak valve switches orientation (H-04).

**Claims affected.** A-02, A-03, A-05, G-04, H-03.

**What would close it.** RGA spectra (m/z 18, 28, 32, 44) recorded with Ar flowing and the heater at temperature, plasma off and on, for each leak setting. An Ar impurity check at working pressure through a differentially pumped sampling port.

## Topic 2: Substrate temperature

**What the paper does.** A thermocouple on the heater stage; sapphire is in direct contact (II.A).

**What standard practice requires.** The temperature of the growth surface, by pyrometry with a known emissivity or by a calibration (for example melting-point standards or a thermocouple bonded to a test substrate). This matters especially for transparent substrates (T-THIN-FILM-GROWTH 1).

**Assessment.** Gap. Sapphire transmits much of the heater's thermal radiation, so the surface temperature can sit tens of degrees or more below a heater reading, by an amount that grows with temperature. The map's temperature axis and homologous temperatures are nominal. The Arrhenius slope (E-01) is directly sensitive to any temperature-dependent offset, and its quoted uncertainty does not include it.

**Claims affected.** E-01, G-05, G-08, A-07.

**What would close it.** A one-off calibration of surface versus heater temperature on a sapphire substrate, with the resulting uncertainty propagated into ΔE.

## Topic 3: Texture coefficients, ternary weights and their consistency

**What the paper does.** Harris-type coefficients with a calculated 50:50 α/β reference and an absorption correction (II.B.2), family averages, and ternary weights (III.C). Uncertainty ±25% from the Cα220/Cα110 check.

**What standard practice requires.** Quantities that rest on relative intensities need preferred orientation, mosaic spread and multiplicity handled (T-XRD 3, 7, 8). An internal consistency check reported film by film. The underlying intensities tabulated or deposited.

**Assessment.** Gap. Sound: the formalism is described clearly. The paper states that weights are pole-density contributions, not volume fractions, and that mosaic differences need rocking curves (C-01, C-04). Gaps: (i) The coefficients plotted in Fig. 4 do not reproduce several numbers in the text. These are the 300 °C trace-dose α(111) weight (D-02), the 700 °C β weight that enters ΔE (D-06), the 900 °C weights (D-03, D-09), and the Cα220/Cα110 check (C-02). For α(111)/α(110) at 500–900 °C, the text's ratios are consistently about twice the values from Fig. 4 under the stated definitions, which suggests an unstated convention. The β/α(110) discrepancy at 700 °C (×20) is not explained by any constant factor. (ii) Weights are not corrected for multiplicity (12, 8, 2), so "dominates" for β at 500 °C overstates its volume share by up to about 6× relative to α(110) (D-07). (iii) No rocking curves, φ scans or pole figures, so out-of-plane weights carry an unknown mosaic bias. In-plane claims rest only on AFM (F-09).

**Claims affected.** C-02, D-02, D-03, D-04, D-06, D-07, D-08, D-09, E-01, E-03, H-03.

**What would close it.** A table of integrated areas, I₀, G and Cᵢ for all 24 films. Rocking curves of α(110), α(222) and β(002) for the mixed films. A statement of the exact formula used for the quoted ratios.

## Topic 4: Line-profile analysis

**What the paper does.** Single-line Voigt separation (Lorentzian → size, Gaussian → strain), corundum instrumental profile, and assigned uncertainties (II.B.3, III.D).

**What standard practice requires.** The single-line method is model-dependent [61], [65]. Where two orders exist, as with α(110)/(220) and β(002)/(004), a two-line or Williamson–Hall separation is preferred. Fitted breadths and their uncertainties should be reported, and results checked against physical limits (T-XRD 5, T-MODEL-FITTING 2, 7, 8).

**Assessment.** Gap. Sound: instrumental broadening was measured and removed, the uncertainty is stated as ±20 nm, and over-interpretation is limited ("relative trends"). Gaps: the two available orders were not combined. Some D values exceed the film thickness, meaning breadths are near resolution. The headline microstrain value (93 × 10⁻³) cannot be produced by the visible (222) peak (F-02). The orientation-dependent result rests on one film (F-05).

**Claims affected.** F-02, F-03, F-05, F-06.

**What would close it.** Two-order analysis for α(110)/(220) and β(002)/(004), and a table of fitted breadths with fit uncertainties.

## Topic 5: Replication and sample statistics

**What the paper does.** 24 films, one per condition. No repeats are reported, and growth order is not stated.

**What standard practice requires.** Independent replicate growths at least at key conditions (window edges, anomalous points). Growth order reported or randomized, to separate chamber history from the dosing variable (T-REPRODUCIBILITY 1, 2; C-STATISTICS 1; C-CONTROLS 2). Alegria et al. report strong chamber-history effects in sputtered Ta on sapphire [C-003].

**Assessment.** Gap, partly mitigated. The main switch (no O₂ → trace O₂) is seen at three temperatures (300–700 °C), which serves as internal replication of the qualitative effect. The nonmonotonic reversals (D-08), the 900 °C behaviour (D-03), the β-rich points that set ΔE (E-01) and the "reproducible" claim (H-03) each rest on a single film.

**Claims affected.** D-08, E-01, F-05, H-03.

**What would close it.** Repeats of the trace-dose and no-added-O₂ films at one temperature, and of the 500 and 700 °C highest-dose films, grown in a randomized order.

## Topic 6: AFM grain analysis

**What the paper does.** Gwyddion segmentation, ellipse fits, histograms of axis lengths and angles for one β-Ta and one α(110) film (II.C, III.F).

**What standard practice requires.** Tip radius and tip correction (T-SCANNING-PROBE 1). Drift and scan-direction checks for angle distributions (T-IMAGE-ANALYSIS 4). The segmentation rule (T-IMAGE-ANALYSIS 6). The number of fields per film (T-IMAGE-ANALYSIS 7).

**Assessment.** Gap. Sound: the paper flags the lateral sizes as tip-broadened apparent values. Gaps: no tip radius; one field per film; segmentation parameters not given. The figure panels do not match the caption, and the angle distributions do not show what the text describes (F-09, F-10). Both distributions peak near the same angle, which is what a common scan artefact would give. The AFM in-plane conclusion is carried into the Conclusions ("three preferred in-plane directions").

**Claims affected.** F-08, F-09, F-10, F-12.

**What would close it.** Images taken at two scan angles 90° apart; an XRD φ scan for in-plane variants.

## Topic 7: Presentation and internal consistency

**What the paper does.** Nine figures with heat maps on dual axes; text cross-references.

**What standard practice requires.** Figures whose axes and labels allow the reader to check the text (C-CONSISTENCY 3).

**Assessment.** Gap. Every figure cross-reference in Sec. III reads "Error! Reference source not found.". The Discussion's figure numbers are off by one. The top (O₂ pressure) axis of Figs. 5–7 runs opposite to the bottom (flux-ratio) axis. Fig. 6's promised tile labels are absent. The Fig. 9 caption letters do not match the panels. Fig. 7's caption refers to "the axes of Fig. 4". Fig. 1 gives β-Ta a = 1.00211 nm against 1.0211 nm in the text. "c ≤ 0.9" and "ε = 93 × 10⁻³" are not tenable as printed. Reference numbering errors appear in II.B.3 and the Introduction (Phase 1). Together these make the map hard to read correctly, and Fig. 4 conflicts with the text (Topic 3).

**Claims affected.** B-02, D-02, D-04, F-02, F-10.

**What would close it.** Corrected figures and cross-references, and one axis per heat map, or two that agree.

## Topic 8: Data availability

**What the paper does.** "The data that support the findings are available upon request."

**What standard practice requires.** Data behind the main results in a repository with an identifier (C-AVAILABILITY 1, 2).

**Assessment.** Gap. Given the conflicts between Fig. 4 and the text, the absence of tabulated intensities and coefficients means the headline numbers cannot be checked by a reader.

**Claims affected.** D-02, D-03, D-06, E-01.

**What would close it.** Deposit the 24 θ–2θ scans, the fit results and the coefficient tables.

## Checklist close-out

| Item | What it checks | Answer | Where addressed |
|---|---|---|---|
| P-1 | Data for Figs. 4–8 available | departs | Topic 8 |
| P-2 | Analysis reproducible from description | not enough detail to tell | Topic 3; C-01 |
| P-3 | Same value everywhere | departs | Topic 3, 7; D-02, D-06, B-02 |
| P-4 | Derived numbers recompute | complies | A-04, E-01, G-01, G-03, G-06 |
| P-5 | Figures show what text says | departs | Topic 7; F-10 |
| P-6 | Control without added O₂ | complies | B-07, D-01 |
| P-7 | Growth order randomized/reported | not enough detail to tell | Topic 5 |
| P-8 | Alternatives to diffusion mechanism tested | departs | E-01, G-05, G-08, G-09 |
| P-9 | Independent lines of evidence | departs | Topic 3 (XRD θ–2θ only for headlines) |
| P-10 | Conclusions no stronger than results | departs | G-08, H-03 |
| P-11 | Values within physical limits | departs | F-02 |
| P-12 | Processing steps described | not enough detail to tell | Topic 3 (background, thresholds) |
| P-13 | Unprocessed data shown | complies | Fig. 2 |
| P-14 | Robust to processing choices | not enough detail to tell | C-03; Topic 3 |
| P-15 | Number of independent films | departs | Topic 5 |
| P-16 | Effect sizes with uncertainties | complies | D-02, E-01 (uncertainty incomplete) |
| P-17 | Representative-image choice disclosed | not enough detail to tell | Topic 6 |
| P-18 | Scatter matches stated uncertainty | departs | C-02 |
| P-19 | Uncertainties stated and derived | departs | F-01, C-02 (assigned, not derived) |
| P-20 | Uncertainty propagated into ΔE | departs | E-01; Topic 2 |
| P-21 | Calibration described | departs | Topic 1, 2 |
| P-22 | Peaks assigned; absence quantified | departs | B-01 (complies), B-02, B-04 (no detection limit) |
| P-23 | Preferred orientation/mosaic controlled | departs | Topic 3 |
| P-24 | Size/strain separation defensible | departs | Topic 4 |
| P-25 | Phase-fraction accuracy assessed | departs | D-07; Topic 3 |
| P-26 | Texture beyond symmetric scan | departs | F-09; Topic 3 |
| P-27 | Growth conditions complete | departs | Topic 2; A-06 (target distance, cooling not given) |
| P-28 | Thickness measured on films | departs | A-01 |
| P-29 | Film oxygen content measured | departs | Topic 1; F-06 |
| P-30 | Substrate contribution separated | complies | Fig. 2 bare-substrate trace |
| P-31 | Tip radius and correction | departs | Topic 6; F-08 |
| P-32 | Fit model, constraints, correlations | not enough detail to tell | F-04; Topic 4 |
| P-33 | Arrhenius fit adequacy | departs | E-01 |
| P-34 | Widths above resolution | departs | F-01, F-03 |
| P-35 | Scan artefacts in angle histograms | departs | F-09, F-10 |
| P-36 | Segmentation rule described | not enough detail to tell | Topic 6 |
| P-37 | Fields of view chosen/counted | departs | Topic 6 |
| P-38 | Pressure during deposition | departs | Topic 1 |
| P-39 | RGA calibration | departs | A-02 |
| P-40 | Ar purity at working pressure | departs | A-03 |
| P-41 | Air/glovebox exposure | not enough detail to tell | AFM in N₂ glovebox; XRD exposure not stated |
| P-42 | Independent replicate growths | departs | Topic 5 |
| P-43 | Comparison with other laboratories | departs | H-01, H-02 |

## Effect on verdicts

No verdict changed.
