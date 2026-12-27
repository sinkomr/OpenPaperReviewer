# Phase 0: Extraction

Review mode: standard (stated in the request; intake question not asked). Date: 2026-12-15.

## 1. Bibliographic header

- **Title:** Disorder-driven transport in ZrN thin films grown by ion-beam-assisted sputtering
- **Authors (as printed):** M. DiPreta, S. Jiang, S. Kruhlov, Y. Li, V. Novosad, T. Polakovic
- **Affiliations (as printed):** Physics Division, Argonne National Laboratory; Materials Science Division, Argonne National Laboratory; Drexel University, Physics Department
- **Venue:** arXiv preprint, cond-mat.supr-con (cross-list cond-mat.mtrl-sci)
- **Identifier:** arXiv:2609.13568, version v1 (submitted 11 Sep 2026; the PDF says "Dated: 15 September 2026")
- **Version reviewed:** v1, the only version listed on the arXiv landing page and in the arXiv API on 2026-12-15
- **Publicly available:** yes
- **Notices:** I opened the landing page (https://arxiv.org/abs/2609.13568v1) and found no correction, expression of concern, withdrawal or retraction notice. It lists no journal reference or ancillary files. Comments field: "8 pages, 8 figures, 1 table" (the PDF supplied has 7 pages, 8 figures, 1 table).

## 2. Abstract (verbatim, from the PDF)

"We investigate the structural and electronic transport properties of zirconium nitride (ZrN) thin films grown by dc ion-beam assisted sputtering (IBAS) as a function of nitrogen partial pressure, sputtering power and deposition temperature. Variation of growth conditions enables controlled tuning from disordered metallic and superconducting behavior to insulating transport. Increasing nitrogen flow drives an increase in sheet resistance, suppression of superconducting transition temperature, and non-metallic conduction. XRD shows no measurable change in long range crystallinity or order. In the insulating regime, low-temperature transport is well described by 3D Mott variable-range hopping (VRH), with the characteristic temperature T0 increasing monotonically with sheet resistance over four orders of magnitude. Despite this strong correlation between T0 and disorder, Tc exhibits no systematic dependence on T0, indicating a decoupling between localization physics and the superconducting energy scale. Magnetotransport measurements are not well described by the standard BCS model nor the dirty type-II Werthamer–Helfand–Hohenberg model. The phase boundary is instead captured by a free-exponent power law, µ0Hc2(T) = µ0Hc2(0)[1 − (T/Tc)^n] with n ≈ 3.47, and extrapolates to µ0Hc2(0) ≈ 6.4 T. The films have an extracted coherence length of 7 nm. These results establish IBAS-grown ZrN as a broadly tunable platform for investigating disorder-driven transport and the crossover between metallic conduction, electronic localization, and superconductivity."

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 1 | Summary of growth, XRD, VRH, Tc–T0, Hc2 results |
| I. Introduction | p. 1 | Transition-metal nitrides, ZrN uses, IBAS principle, aims |
| II. Methods | pp. 1–2, Table I | Growth by IBAS (target, gases, pressures, power density, ion source), 200 nm thickness, four-probe PPMS transport, SEM cross sections |
| III. Results & Discussion | pp. 2–5, Figs. 1–8 | N2 flow trend (Fig. 1); XRD (Fig. 2); SEM and column width (Fig. 3); Hc2(T) and three models (Fig. 4, Eqs. 1–3); coherence length; temperature regimes of transport; VRH linearizations (Figs. 5–6); T0 vs R□ (Fig. 7); Tc vs T0 (Fig. 8); column/coherence-length explanation |
| IV. Conclusion | pp. 5–6 | Summary claims and significance |
| Acknowledgments, references 1–36 | pp. 6–7 | Refs 30–36 are listed but never cited in the text |

## 4. Figures, tables and equations

- **Table I** (p. 2): deposition parameters. The argument relies on it for growth conditions. It lists deposition temperature "300 C to 500 C" and power density "2.41 W cm−2 to 4.82 W cm−2".
- **Fig. 1** (p. 2): R(T)/R(90 K) from 0 to 5 K for N2 flows of 1.1, 1.5, 2, 3, 4 and 6 sccm. The N2 → Tc suppression and non-metallic claims rest on it. Read from the figure: the 1.1–2 sccm films reach zero resistance between about 2.3 and 3 K; the 3 sccm film is nearly flat (R/R90K ≈ 1.4) down to 1.68 K; the 4 sccm film peaks near 1.2 K and reaches zero near 0.1 K; the 6 sccm film rises to about 6 and flattens below about 0.1 K. Above about 1.5 K the 4 and 6 sccm curves lie within about 0.05 of each other. Sheet resistances and sputtering power for these films are not given.
- **Fig. 2** (p. 2): XRD θ–2θ (log intensity, offset) for films of 52.8, 266, 788 and 1300 Ω/□, with dashed lines at 33.8°, 39.2° and 56.6°. The XRD claims rest on it. There are no peak positions, widths or lattice parameters in numbers.
- **Fig. 3** (p. 3): (a–c) cross-section SEM of films at 747, 215 and 52.8 Ω/□; (d) column width (≈21–34 nm) against R□ for 9 films, with a linear trend line. The microstructure, grain-boundary and column-width arguments rest on it. There are no uncertainties and the measurement procedure is not described.
- **Fig. 4** (p. 3): (a) R/R4.5K against T at fields from 0.25 to 5 T, down to 1.8 K; (b) Hc2(T) points (about 2.0–3.07 K) with free-exponent, WHH and "BCS" curves extrapolated to T = 0. The Hc2(0), model-comparison and coherence-length claims rest on it. Which sample this is (R□, N2 flow) is not stated.
- **Eq. 1** (p. 3): parabolic H(T) = H(0)[1 − (T/Tc)²], described as the type-I thermodynamic critical field and the "BCS/Gorter–Casimir interpolation".
- **Eq. 2** (p. 4): WHH dirty-limit orbital equation ln(1/t) = ψ(1/2 + h/2t) − ψ(1/2), with h = 4Hc2/(π²Tc|dHc2/dT|Tc).
- **Eq. 3** (p. 4): free-exponent power law Hc2(T) = Hc2(0)[1 − (T/Tc)^n].
- **Unnumbered equation** (p. 4): ξ(0) = [Φ0/(2πµ0Hc2(0))]^(1/2).
- **Fig. 5** (p. 4): ln R against T^−1/4, T^−1/2 and 1/T for one 200 nm film. The caption says 15–50 K. The x-axes run from T^−1/4 ≈ 0.375 to 0.67, 1/T ≈ 0.02 to 0.2 K−1 (i.e. about 50 K down to 5 K), and ln R runs from 6.345 to 6.485. The identification of Mott VRH rests on it.
- **Fig. 6** (p. 4): ln R against T^−1/4 for three films "deposited at different substrate temperatures", in three panels, with fits. The panels carry no deposition-temperature labels. The x-axis runs from 0.24 to 0.85 K^−1/4 (about 300 K to 1.9 K). The caption says "ZrN15 data was smoothed". The deposition-temperature claims rest on it.
- **Fig. 7** (p. 5): T0 against R□ (log–log) for 25 room-temperature-sputtered films. Symbols give power density (2.41 W/cm² n=5, 3.29 W/cm² n=5, 4.82 W/cm² n=15) and colour gives p(N2) on a scale of 0.02–0.10, with no unit. The caption gives the fit range as 5–50 K. Read from the figure: R□ ≈ 15–750 Ω/□, T0 ≈ 6×10⁻⁵ to 0.7 K. The T0–disorder claims rest on it.
- **Fig. 8** (p. 5): Tc against T0 for superconducting films. Legend: 2.41, 3.29 and 4.39 W/cm². Read from the figure: 3 circles, 11 squares and 2–3 triangles; Tc ≈ 2.1–3.8 K; T0 ≈ 1.7×10⁻³ to 0.125 K. The decoupling claim rests on it. The Tc criterion is not stated.

## 5. Methods summary

**Stated.**
- Substrates: high-resistivity (>10 kΩ) Si(100). The system is a commercial UHV sputtering system (Angstrom Engineering) with a load-lock and a base pressure of 1×10⁻⁷ Torr.
- Target: 3 in Zr, 99.95 %. Ar fixed at 30 sccm (99.9999 %); N2 (99.9997 %) varied and supplied only through the ion source. Deposition pressure 3 mTorr. "the substrate temperature for some samples was varied".
- Before growth: a low-energy Ar ion-beam clean of the substrate, Zr pre-sputter in Ar for 10 min, then 10 min with N2 introduced to nitride the target.
- Power density: text "3.18 W cm−2 to 4.82 W cm−2"; Table I "2.41 W cm−2 to 4.82 W cm−2"; figure legends 2.41, 3.29, 4.82 (Fig. 7) and 4.39 (Fig. 8).
- Geometry: substrate–target distance 5 in, target at 33° to the substrate normal; end-Hall ion source with hollow cathode at 40° to the substrate, offset azimuthally by 20°. Ion energy 100 eV, ion current 0.5 A (≈70 mW cm⁻²).
- Thickness: 200 nm for all films, by ex-situ profilometer.
- Transport: four-probe measurement in a Quantum Design PPMS, with Al contact pads deposited before measurement. "Most films were measured from 300 K to 3 K, with some being measured down to 100 mK". A dilution refrigerator is acknowledged. The cryostat base temperature is 1.68 K (Fig. 1 caption).
- SEM: cross sections of samples diced along Si(100).
- XRD: θ–2θ (Fig. 2); acknowledged assistance; instrument and settings not given.
- Hc2: "extracted from the midpoint of the resistive transition at each field"; fields 0.25–5 T, repeated "in fields up to 9.8 T"; fits use data above 1.8 K. The fit metric is R².
- VRH: linear fits of ln R against T^−1/4 (and T^−1/2, 1/T) over "15–50 K" (text and Fig. 5 caption) or "5–50 K" (Fig. 7 caption). "ZrN15 data was smoothed to improve fitting accuracy" (Fig. 6).

**Unstated.**
- The number of films grown, and which growth conditions (N2 flow, power, temperature) belong to each figure's films. Fig. 1 gives flows only. Figs. 2–4 give R□ only, or nothing.
- The temperature at which R□ is quoted, and the geometry of the contacts.
- Excitation current and voltage, and how thermometry and self-heating were handled.
- Film composition: no measurement of N/Zr ratio or O content (no XPS, RBS or EDS) is reported.
- The XRD instrument, wavelength, step size and alignment, and any peak fitting.
- The SEM column-width procedure: how many columns, where measured, and the uncertainty.
- The Tc criterion in Figs. 1 and 8; the identity of the Fig. 4 sample; field orientation (presumably perpendicular, not stated).
- Fit weighting, uncertainties on T0, n, Hc2(0) and ξ, and the smoothing method and parameters.
- How the VRH fit window was chosen for each film.

## 6. Supplementary material

None is supplied and none is referred to in the text. The arXiv page lists no ancillary files. Nothing is missing on that account.

## 7. Data and code availability

The paper makes no statement about data or code availability.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | Growth conditions tune ZrN from disordered metallic/superconducting to insulating transport | Abstract; Conclusion | 2 |
| H2 | Increasing N2 flow raises R□, suppresses Tc and gives non-metallic conduction | Abstract; Fig. 1; Sec. III | 1 |
| H3 | XRD shows no measurable change in long-range crystallinity or order | Abstract; Sec. III | 1 |
| H4 | Low-temperature transport in the insulating regime is 3D Mott VRH | Abstract; Sec. III; Figs. 5–7 | 2 |
| H5 | T0 increases monotonically with R□ over four orders of magnitude | Abstract; Fig. 7 | 2 |
| H6 | Tc shows no systematic dependence on T0, so localization and superconducting energy scales are decoupled | Abstract; Fig. 8; Conclusion | 2 |
| H7 | Hc2(T) is not described by BCS or dirty-limit WHH; an empirical exponent n ≈ 3.47 fits | Abstract; Fig. 4 | 2 |
| H8 | µ0Hc2(0) ≈ 6.4 T and ξ(0) ≈ 7 nm | Abstract; Fig. 4; Conclusion | 2 |
| H9 | Disorder-driven localization is the governing mechanism in the normal state; the decoupling is explained by ξ smaller than the column width | Title; Conclusion | 2 |
| H10 | IBAS ZrN is a broadly tunable platform for disorder-driven transport and the metal–localization–superconductor crossover | Abstract; Conclusion | 2 |

## 9. Open questions

- Q-1. The power-density range is given as 3.18–4.82 W cm⁻² in the text, 2.41–4.82 W cm⁻² in Table I, and the Fig. 8 legend has 4.39 W/cm² where Fig. 7 has 4.82 W/cm². Which values are correct?
- Q-2. Table I gives the deposition temperature as 300–500 °C, but the text and Figs. 3, 6 and 7 refer to room-temperature and 250 °C films. What range was used?
- Q-3. At what temperature is R□ quoted? And do the Fig. 1 films (labelled by N2 flow) correspond to any of the R□ values used elsewhere?
- Q-4. The text says the films span "almost three orders of magnitude in sheet resistance", but the figures show about 15–1300 Ω/□ (≈2 decades). Are there films not shown?
- Q-5. The abstract says XRD shows "no measurable change", but the text describes a (111) shift and (200) intensity changes. No peak positions or widths are given in numbers. Which is meant?
- Q-6. Is the sharp feature near 56.2–56.4° seen in all four XRD traces the ZrN (220) reflection or a substrate reflection? It is narrower than the film peaks and sits below the dashed 56.6° line.
- Q-7. The Fig. 5 caption says 15–50 K, but its axes span about 5–50 K. Fig. 7 says 5–50 K, while the text and Fig. 8 say 15–50 K. Which window was used for each film?
- Q-8. The fitted T0 values (≈10⁻⁴–0.7 K) are far below the measurement temperatures (5–50 K). Is the Mott condition (hopping length larger than the localization length) satisfied?
- Q-9. The Fig. 6 panels carry no deposition-temperature labels. In each panel the straight line holds at the low-temperature end, and the departures are at high temperature. Which panel is which film, and where does each departure occur?
- Q-10. Fig. 8 has 11 superconducting films at 3.29 W/cm², but Fig. 7 has only 5 films at 3.29 W/cm². The Fig. 8 triangles have T0 ≈ 0.1 K, but no Fig. 7 triangle exceeds ≈0.012 K. Are Figs. 7 and 8 the same set of films?
- Q-11. Fig. 8 includes only films with Tc > 2 K, while Fig. 1 shows Tc suppressed to ≈0.1–0.3 K and to zero. Would the films with low or no Tc change the Tc–T0 conclusion?
- Q-12. The Hc2(T) points in Fig. 4b lie 0.15–0.35 K above the 50 % points of the curves in Fig. 4a (for example, at 0.25 T the midpoint in panel (a) is near 2.7 K, while panel (b) shows about 3.0 K). Are the two panels the same sample and the same criterion?
- Q-13. The curve labelled "BCS" in Fig. 4b does not have the shape of Eq. 1. What functional form was fitted?
- Q-14. Was the Pauli paramagnetic limit (≈1.84 T/K × Tc ≈ 5.6 T for Tc ≈ 3.07 K) considered, given that the measured Hc2 already reaches 5 T at 2 K?
- Q-15. The text says "Measurements repeated in fields up to 9.8 T gave similar results", but these are not shown. What did the 6–9.8 T curves show above 1.8 K?
- Q-16. There are no uncertainties on n, Hc2(0), ξ, T0, the column widths or the R² values. How large are they?
- Q-17. Which sample is in Fig. 4, and what are its R□ and column width? The ξ < column-width argument compares a ξ from one sample with column widths from others.
- Q-18. Film composition (N/Zr, O) is not measured. How is disorder separated from changes in stoichiometry or phase?
- Q-19. Refs 19 and 20 are the same paper, refs 1 and 22 are the same paper, and refs 30–36 are never cited in the text. Were citations lost?
- Q-20. The in-text citation is "Anders, 2009", but ref. 23 is dated 2010. The record of ref. 23 also carries a 2024 corrigendum.
- Q-21. The paper contains no text addressed to reviewers or to AI systems. (Checked: none found.)

## 10. Summary

The authors grow 200 nm ZrN films on silicon by ion-beam-assisted sputtering while varying nitrogen flow, sputtering power and substrate temperature. More nitrogen raises the resistance, lowers or removes superconductivity, and makes resistance rise on cooling. X-ray diffraction shows the same cubic ZrN in all films, while electron microscopy shows narrower columns in more resistive films. The authors fit the weak low-temperature resistance rise to Mott variable-range hopping. They find that the hopping parameter T0 rises with sheet resistance while Tc does not track it, and conclude that localization and superconductivity are decoupled. They explain this by a 7 nm coherence length, obtained from an empirical extrapolation of the upper critical field to 6.4 T, which is smaller than the ≈25 nm columns. They present IBAS ZrN as a tunable platform for disorder-driven transport.
