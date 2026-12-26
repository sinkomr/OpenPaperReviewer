# Phase 0: Extraction

Everything below is a record of what the paper says. No judgement is made in this file. Page numbers are the printed page numbers of the 7-page arXiv PDF (v1). Quantities marked "my reading" were read from the plotted figures by the reviewer (pixel digitisation of the rendered pages) and are repeated, with their method, where they are used in later phases.

## 1. Bibliographic header

- **Title (as printed):** "Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering" (running head: "Disorder-driven transport in IBAS ZrN films").
- **Authors and affiliations (as printed):** M. DiPreta (1, 2), S. Jiang (2), S. Kruhlov (3, 1), Y. Li (2), V. Novosad (2, 1), T. Polakovic (1). 1) Physics Division, Argonne National Laboratory; 2) Materials Science Division, Argonne National Laboratory; 3) Drexel University, Physics Department. Corresponding author as printed: tpolakovic@anl.gov.
- **Preprint server and identifier:** arXiv:2609.13568 [cond-mat.supr-con; cross-list cond-mat.mtrl-sci]; DOI 10.48550/arXiv.2609.13568.
- **Version reviewed:** v1, submitted 11 Sep 2026 (10,573 KB); the PDF is dated "15 September 2026". The text file and page renders were taken from the PDF supplied in the paper folder.
- **Public availability:** public (arXiv).
- **Landing page check (opened in this run, https://arxiv.org/abs/2609.13568):** one version only (v1); no ancillary files listed; no correction, withdrawal, retraction or expression-of-concern notice; no journal reference. The "Comments" field reads "8 pages, 8 figures, 1 table"; the PDF has 7 pages and 8 figures and 1 table.

## 2. Abstract (verbatim)

We investigate the structural and electronic transport properties of zirconium nitride (ZrN) thin films grown by dc ion-beam assisted sputtering (IBAS) as a function of nitrogen partial pressure, sputtering power and deposition temperature. Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to insulating transport. Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting transition temperature, and non-metallic conduction. XRD shows no measurable change in long range crystallinity or order. In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH), with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude. Despite this strong correlation between T0 and disorder, Tc exhibits no systematic dependence on T0, indicating a decoupling between localization physics and the superconducting energy scale. Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model. The phase boundary is instead captured by a free-exponent power law, µ0Hc2(T) = µ0Hc2(0)[1 − (T/Tc)^n] with n ≈ 3.47, and extrapolates to µ0Hc2(0) ≈ 6.4 T. The films have an extracted coherence length of 7 nm. These results establish IBAS-grown ZrN as a broadly tunable platform for investigating disorder-driven transport and the crossover between metallic conduction, electronic localization, and superconductivity.

(Sentence numbering used in the coverage table of the registry: Abstract 1 "We investigate…", 2 "Variation of growth conditions…", 3 "Increasing nitrogen flow…", 4 "XRD shows…", 5 "In the insulating regime…", 6 "Despite this strong correlation…", 7 "Magnetotransport measurements…", 8 "The phase boundary is instead…", 9 "The films have an extracted coherence length…", 10 "These results establish…".)

## 3. Structure

| Section | Location | Contents |
|---|---|---|
| Abstract | p. 1 | As above. |
| I. Introduction | p. 1 | Industrial uses of group IV nitrides; ZrN as conductor and as dielectric; IBAS said to improve densification, adhesion, texture and (for NbN, TiN) Tc; description of the IBAS process; aims. |
| II. Methods | pp. 1–2 | Substrate, growth chamber, target, gas flows, pressure, power densities, thickness, geometry and settings of the end-Hall ion source; Table I; four-probe transport in a PPMS; Al contact pads; SEM of diced cross-sections. (The transport and SEM paragraph follows Table I, in the lower left of p. 2.) |
| III. Results and discussion | pp. 2–5 | Nitrogen-flow trend (Fig. 1); XRD (Fig. 2); SEM and column width (Fig. 3); structure-zone classification; Hc2 analysis with three models and extrapolation (Fig. 4, Eqs. 1–3); coherence length; normal-state regimes and 3D Mott VRH (Figs. 5, 6); T0 versus sheet resistance (Fig. 7); Tc versus T0 (Fig. 8); explanation of the decoupling. |
| IV. Conclusion | pp. 5–6 | Summary of the above and claims of controllability and significance. |
| Acknowledgments | p. 6 | Thanks for XRD measurements, dilution-refrigerator support and discussions; DOE funding. |
| References | pp. 6–7 | 36 entries; the text cites only [1]–[29]. |

## 4. Figures, tables and numbered equations

- **Fig. 1 (p. 2).** Normalised resistance R_T/R_90K against temperature for 200 nm films at nitrogen flows 1.1 to 6.0 sccm; Tc suppressed and transition broadened with flow; the 3.0 sccm curve was not measured below the cryostat base of 1.68 K. Carries the nitrogen-flow trend (abstract sentence 3). Growth power and substrate temperature of this series are not stated.
- **Fig. 2 (p. 2).** XRD of four films (52.8, 266, 788, 1300 Ω/□), dashed lines at 33.8°, 39.2°, 56.6° (cubic ZrN (111), (200), (220)); the 788 Ω/□ sample is stated to be superconducting at 3.2 K. Carries the "no measurable change in long range crystallinity or order" claim and the (111) shift.
- **Fig. 3 (p. 3).** (a–c) Cross-section SEM of three room-temperature films (747, 215, 52.8 Ω/□); (d) SEM columnar width against sheet resistance, nine points, linear trend line. Carries the column-width relation, the structure-zone assignment and the "≈25 nm" column width used in the coherence-length argument.
- **Fig. 4 (p. 3).** (a) R_T/R_4.5K against T at fields 0.25 to 5 T. (b) Hc2(T) "extracted from the midpoint of the resistive transition at each field" with three fitted curves (free exponent n = 3.47; WHH dirty limit; BCS/Gorter–Casimir), R² = 0.999 for the free exponent, extrapolations 6.4, 10.9, 13.0 T. Carries all magnetotransport claims.
- **Eq. (1) (p. 3):** H(T) = H(0)[1 − (T/Tc)²], called the parabolic, type-I and BCS/Gorter–Casimir form. **Eq. (2) (p. 4):** WHH orbital dirty-limit implicit equation with h = 4Hc2/(π² Tc |dHc2/dT|_Tc). **Eq. (3) (p. 4):** Hc2(T) = Hc2(0)[1 − (T/Tc)^n]. **Unnumbered (p. 4):** ξ(0) = [Φ0/(2π µ0 Hc2(0))]^(1/2).
- **Fig. 5 (p. 4).** Linearised low-temperature data (15–50 K caption; axes 5–50 K) of one 200 nm film as ln R against T^-1/4, T^-1/2 and 1/T. Carries the choice of 3D Mott VRH.
- **Fig. 6 (p. 4).** Three stacked panels of ln R against T^-1/4 (unlabelled as to sample, deposition temperature and sheet resistance) with "Measured", "Smoothed" and "3D Mott VRH fit" curves; "ZrN15 data was smoothed to improve fitting accuracy". Carries the deposition-temperature statements.
- **Fig. 7 (p. 5).** T0 against R□ (log–log) for room-temperature films; symbols = power density (three), colour = nitrogen partial pressure p(N2) (units not given); dashed quadratic guide. Caption says fits over 5–50 K; the text says 15–50 K. Carries "T0 increases monotonically with increasing R□" and "four orders of magnitude".
- **Fig. 8 (p. 5).** Tc against T0 for ZrN films, symbols = power density (legend values differ from Fig. 7). Carries the "no systematic dependence on T0" claim.
- **Table I (p. 2).** Deposition parameters: substrate, base pressure 1×10⁻⁷ Torr, target, Ar 30 sccm, N2 variable, 3 mTorr, "Deposition temperature 300 C to 500 C", "Power density 2.41 W cm⁻² to 4.82 W cm⁻²", thickness 200 nm, substrate–target distance 5 in, ion energy 100 eV, ion current 0.5 A.

## 5. Methods summary (what is stated, and what is not)

- **Substrate and chamber.** High-resistivity (> 10 kΩ, unit as printed) (100) Si wafers; "commercial ultra-high vacuum sputtering system (Angstrom Engineering)"; load-lock; base pressure 1 × 10⁻⁷ Torr. Pre-deposition: low-energy Ar ion-beam etch of the substrate; Zr target pre-sputtered 10 min in Ar, then 10 min with nitrogen to nitride the target.
- **Growth.** 3 in Zr target (99.95 %); Ar 30 sccm (99.9999 %); N2 (99.9997 %) flow varied, supplied only through the ion source; deposition pressure 3 mTorr; "substrate temperature for some samples was varied" (text mentions room temperature, 250 °C and 500 °C in Sec. III; Table I says 300 C to 500 C). Power density "from 3.18 W cm⁻² to 4.82 W cm⁻²" (text) and "2.41 W cm⁻² to 4.82 W cm⁻²" (Table I); figures show 2.41, 3.29, 4.39 and 4.82 W cm⁻². Thickness 200 nm for all films, "verified ex-situ with a profilometer". Substrate–target 5 in, target at 33° to the substrate normal; end-Hall ion source with hollow cathode at 40° to the substrate, offset azimuthally by 20°; ion energy limited to 100 eV; ion current 0.5 A, "approximately 70 mW cm⁻²".
- **Not stated:** nitrogen partial pressure (only flow, and an unlabelled p(N2) colour scale in Fig. 7); how many films were grown and measured; film composition (N/Zr, oxygen); substrate temperature measurement; run-to-run reproducibility; which films appear in which figure.
- **Transport.** Four-probe technique in a Quantum Design PPMS; Al contact pads deposited on the ZrN; "Most films were measured from 300 K to 3 K, with some being measured down to 100 mK"; cryostat base 1.68 K (Fig. 1 caption), "1.8 K" (Sec. III, data constraining the fits), "1.9 K" (Sec. III, 500 °C films). Not stated: sample geometry and how R□ was derived, current, field orientation, temperature sweep rate, the criterion used to define Tc, uncertainties on any quantity.
- **XRD.** Instrument, radiation, scan geometry, step, zero-offset correction and peak-fitting method not stated (the acknowledgments thank a colleague for XRD measurements and analysis). Four films shown.
- **SEM.** Diced along the (100) plane, cross-section view (images are tilted views); column width from SEM (number of columns, method, uncertainty not stated); nine films in Fig. 3d.
- **Hc2 analysis.** Hc2(T) from the midpoint of the resistive transition at each field (0.25–5 T); fits to Eqs. (1)–(3); R² quoted (0.968, 0.983, 0.999); "all three fits are constrained only by data above 1.8 K"; "Measurements repeated in fields up to 9.8 T gave similar results" (not shown); ξ(0) from the unnumbered formula. No fit uncertainties, no fit weights, no statement of which film.
- **VRH analysis.** ln R against T^-1/4, T^-1/2, 1/T over 15–50 K (Fig. 5); T0 from "3D variable-range hopping fits" over 5–50 K (Fig. 7 caption) or 15–50 K (text, Fig. 8); "ZrN15 data was smoothed" (Fig. 6) with no method. No fit uncertainties.
- **Statistics.** None beyond R² for the Hc2 fits. No replicate films, no error bars on any plotted quantity.

## 6. Supplementary material

- Supplied: none. The arXiv listing shows no ancillary files and the paper does not refer to a supplement.
- Referred to in the main text but not shown: (i) "Measurements repeated in fields up to 9.8 T gave similar results and were again best described by the free-exponent form" (Sec. III, p. 4). No data, figure or fit for this statement is given. A headline claim (extrapolation to µ0Hc2(0) ≈ 6.4 T) is related to it but is argued from Fig. 4b alone, so the item is recorded as missing evidence for claim D-10 only.

## 7. Data and code availability (as stated)

The paper contains no data-availability or code-availability statement (the Acknowledgments section is the only back matter; DOE contract number given). No repository or request route is named.

## 8. Headline claims

The fourteen claims that the title, abstract and conclusions depend on. Full text and tiers are in the registry (`02_claims_registry.md`). Tier reasons: tier 1 routine; tier 2 a new result inside an established framework.

| Id | Claim (short) | Location | Tier |
|---|---|---|---|
| B-01 | Increasing nitrogen flow raises sheet resistance, suppresses Tc and gives non-metallic conduction | Abstract; Fig. 1 | 1 |
| B-04 | Growth conditions give controlled tuning from metallic/superconducting to insulating transport | Abstract; Conclusion | 2 |
| C-01 | XRD shows no measurable change in long-range crystallinity or order | Abstract; Fig. 2 | 2 |
| E-03 | Low-temperature transport is well described by 3D Mott VRH | Abstract; Sec. III, Figs. 5–6 | 2 |
| E-07 | T0 increases monotonically with R□ over four orders of magnitude | Abstract; Fig. 7 | 2 |
| F-01 | Tc shows no systematic dependence on T0 | Abstract; Fig. 8 | 2 |
| F-02 | This indicates a decoupling of localization physics from the superconducting energy scale | Abstract | 2 |
| D-03 | A free-exponent power law with n ≈ 3.47 captures the Hc2 phase boundary | Abstract; Fig. 4b | 2 |
| D-05 | Magnetotransport is not well described by the standard BCS model | Abstract; Eq. 1, Fig. 4b | 2 |
| D-11 | Magnetotransport is not well described by the dirty-limit WHH model | Abstract; Eq. 2, Fig. 4b; Conclusion | 2 |
| D-06 | Hc2 extrapolates to µ0Hc2(0) ≈ 6.4 T | Abstract; Fig. 4b | 2 |
| D-07 | The films have an extracted coherence length of 7 nm | Abstract; Sec. III | 2 |
| G-01 | IBAS-grown ZrN is established as a broadly tunable platform | Abstract | 2 |
| G-02 | The monotonic T0 scaling confirms disorder-driven localization as the governing mechanism | Conclusion | 2 |

No claim in the paper is exceptional enough for tier 3: the results are new data inside established frameworks (hopping transport, granular and disordered superconductors, upper critical fields).

## 9. Open questions

- Q-1. Which film (sample name, R□, nitrogen flow, power, substrate temperature) is shown in Figs. 4, 5 and 6, and are Figs. 4–6 the same film?
- Q-2. How many films were grown and measured in total, and which appear in Fig. 2 (4 films), Fig. 3d (9), Fig. 7 (25 markers) and Fig. 8 (17 markers)? Fig. 7 labels power densities 2.41, 3.29 and 4.82 W cm⁻²; Fig. 8 labels 2.41, 3.29 and 4.39 W cm⁻².
- Q-3. What were the power densities (text 3.18–4.82; Table I 2.41–4.82; figures 2.41–4.82) and substrate temperatures (Table I 300–500 °C; text room temperature, 250 °C, 500 °C)?
- Q-4. Over what range were T0 values fitted (caption of Fig. 7: 5–50 K; text and Fig. 8: 15–50 K; Fig. 5 caption 15–50 K with axes 5–50 K)? How much does T0 change with the window?
- Q-5. T0 is quoted as 10⁻⁵ to 10⁻¹ K while the fitting window is 5–50 K, so T0/T ≪ 1. What evidence shows the hopping regime, and what localization lengths and densities of states are implied?
- Q-6. How was the (T^-1/4) exponent chosen over others (for example a free exponent, a logarithmic or power-law form, or a local-slope analysis), given that ln R changes by only about 0.14 between 50 K and 5 K in Fig. 5?
- Q-7. How were R□ and its uncertainty obtained (sample geometry, current), and is the thickness of all films 200 nm (the SEM scale bars in Fig. 3a–c imply different apparent film heights)?
- Q-8. How was Tc defined in Figs. 1 and 8 (onset, midpoint, zero resistance), and how was Tc determined for films with transitions below the cryostat base of 1.68 K?
- Q-9. Why does the plotted Hc2(T) in Fig. 4b sit at lower resistance fractions of the normal state than the stated midpoint of the curves in Fig. 4a, and what are the uncertainties on n, Hc2(0) and ξ(0) with Tc free and fixed?
- Q-10. Why does the plotted "BCS" curve in Fig. 4b not follow Eq. (1), and why is the quoted R² of the parabolic form (0.968) lower than that of WHH?
- Q-11. Was the full WHH form with spin-paramagnetic and spin-orbit terms (ref. [26]) fitted, and is the extrapolated Hc2(0) compatible with the Pauli paramagnetic limit for Tc ≈ 3 K?
- Q-12. What do the repeated measurements "in fields up to 9.8 T" show?
- Q-13. What are the nitrogen-to-zirconium ratio and oxygen content of the films, and how do they vary with nitrogen flow, power and substrate temperature?
- Q-14. How were the XRD scans taken and corrected, and how large are the (111) peak shift and (200) intensity change compared with their uncertainties and with a standard?
- Q-15. Which panel of Fig. 6 shows which deposition temperature, how was "ZrN15" smoothed, and why does the 3D Mott fit coincide with the data at low temperature (T^-1/4 ≳ 0.5) and depart at high temperature, when the text says agreement "down to ∼ 15 K" and deviation "below ∼ 8 K"?
- Q-16. Does the T0–Tc plot include the films with the largest T0 and R□ (those without a transition above the base temperature)? Fig. 7's most resistive films (T0 ≈ 0.39 and 0.68 K) do not appear in Fig. 8.
- Q-17. The text says the films span "almost three orders of magnitude in sheet resistance"; Figs. 2, 3d and 7 show about 14–1300 Ω/□ (about two orders). Where are the films at higher sheet resistance?
- Q-18. Why is the ion-beam texture statement attributed to refs. [4] and [18], when [4] reports no noticeable lattice-structure change from IBAS?
- Q-19. Reference list: [19] and [20] are the same paper, [1] and [22] are the same paper, and [30]–[36] are never cited in the text; the Anders reference [23] is cited as "2009" in the text and 2010 in the list.
- Q-20. Where can the data be obtained (no availability statement)?

## 10. Summary (at most 150 words)

The authors grow 200 nm ZrN films on silicon by ion-beam-assisted dc sputtering, varying nitrogen flow, sputtering power and, for a few films, substrate temperature. More nitrogen raises sheet resistance (roughly 14 to 760 Ω/□ in the main plot), lowers the superconducting Tc and produces rising resistance on cooling. X-ray diffraction shows (111)-oriented cubic ZrN with little change; the column width in SEM falls as sheet resistance rises. Resistance between 15 and 50 K is fitted with 3D Mott variable-range hopping; the fitted T0 rises with sheet resistance but is unrelated to Tc, which the authors attribute to a 7 nm coherence length being smaller than 25 nm columns. Upper-critical-field data between about 2 and 3 K, up to 5 T, are fitted by a power law with exponent 3.47, extrapolating to 6.4 T.
