# Phase 0: Extraction

Paper text: `pdftotext` of the arXiv PDF (17 pages). Figures were extracted at native resolution (embedded rasters, 200 ppi) and enlarged 2x for reading; values read off plots carry the reading uncertainty stated for each figure. Page numbers are PDF pages.

## 1. Bibliographic header

- **Title:** Study on Thickness and Temperature Dependence of Thermoelectric Properties in SnS Nanofilms
- **Authors as printed:** CHEN Liqi, WANG Ziyang, LI Donghao, WANG Jingye, ZHAO Ning, ZHOU Jun, ZHU Jie, TANG Dawei
- **Venue / server:** arXiv preprint (cond-mat.mtrl-sci; cross-list cond-mat.mes-hall). Footnote on p. 1: "The paper is an English translated version of the original Chinese paper published in Acta Physica Sinica", Acta Phys. Sin. 2026, 75(7):070709, doi:10.7498/aps.75.20251794.
- **Identifier:** arXiv:2609.08734; reviewed version v1 (submitted 8 Sep 2026).
- **Publicly available:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.08734v1) shows no comment, no ancillary files and no notice. The Crossref record of the published version (doi:10.7498/aps.75.20251794) carries no update-to, updated-by or relation entries (queried 2026-12-18). No correction, expression of concern or retraction found. The published (Chinese) version was not opened.

## 2. Abstract (verbatim, p. 1–2)

> SnS as an environmentally friendly, cost-effective, and earth-abundant narrow-bandgap semiconductor material, has demonstrated significant application potential in the field of medium-temperature thermoelectric conversion. However, the thermoelectric performance of its bulk counterpart is inherently constrained by intrinsic point defects (e.g., vacancies) and the material's specific band structure. Low-dimensional engineering has emerged as a pivotal strategy for overcoming these limitations and enhancing thermoelectric performance. In this work, we systematically investigate the thermoelectric properties of SnS nanofilms with distinct thicknesses (82 nm, 199 nm, 616 nm, and 813 nm) across a temperature range of 300–600 K. Measurements were conducted using time-domain thermoreflectance (TDTR) and a dedicated thin-film thermoelectric parameter test system (ZEM-3). Our results confirm that low-dimensionalization effectively boosts the thermoelectric performance of SnS, with the thermoelectric figure of merit (ZT) displaying a pronounced dependence on both film thickness and temperature. All four SnS thin films exhibit thermoelectric performance that is markedly superior to that of bulk SnS. This enhancement is primarily attributed to the quantum confinement effect, energy filtering effect, and intensified phonon scattering, all of which are induced by the low-dimensional structural characteristics. This work provides not only experimental evidence and theoretical insights for the performance optimization of SnS nanofilms but also establishes a foundational framework for the development of high-efficiency, eco-friendly medium-temperature thermoelectric materials, thereby holding significant scientific value and practical implications.

The arXiv listing abstract is identical to the abstract in the PDF.

## 3. Figures, tables and equations

There are no tables. "Bulk" in every figure is the curve labelled "He et al.", i.e. reference [32] (He et al., Science 365, 1418 (2019)). Whether those curves were digitised from [32] or taken from its data is not stated.

**Eq. (1)** (p. 2) ZT = S²σT/κ. **Eq. (2)** (p. 2) PF = S²σ. **Eq. (3)** (p. 6) error propagation for TDTR, Er = sqrt(Σ (S_ξ σ_ξ)²); no numbers are given. **Eq. (4)** (p. 8) S = (8π² m* k_B² T / 3eh²)(π/3n)^{2/3}, the degenerate parabolic-band expression. **Eq. (5)** (p. 9) σ = neμ.

**Fig. 1 (p. 4): SEM cross-sections, four films.** Labelled thicknesses: SnS 81.96 nm (a), 199.2 nm (b), 615.9 nm (c), 812.8 nm (d). A top layer labelled Al is 100.6, 141.5, 119.1 and 82.7 nm thick in (a)–(d). Films (a), (b) look fine-grained; (c), (d) show columnar, fractured grains roughly 100–300 nm wide (scale bars 100 nm). The substrate is not named in the text or caption.

**Fig. 2 (p. 5): EDS maps of the 199 nm film,** Sn (a) and S (b), scale bar 500 nm. Dots only: no spectrum, no atomic percentages. From pixel counts of the printed image (reading uncertainty: dots are 1–2 px; ±30% on densities), the Sn density peaks in a band about 30–40 px thick (scale 95 px = 500 nm, so about 160–210 nm), and S shows the same band plus a substantial signal (roughly 35–60% of the in-band density) in the region below it.

**Fig. 3 (p. 7): Seebeck coefficient S vs T**, 300–600 K in steps of 50 K, four films and "He et al." No error bars. Read values (reading uncertainty ±3 μV/K):

| T (K) | 82 nm | 199 nm | 616 nm | 813 nm | He et al. |
|---|---|---|---|---|---|
| 300 | 266 | 309 | 318 | 314 | 211 |
| 400 | 275 | 332 | 341 | 346 | ≈243 (interpolated) |
| 500 | 284 | 361 | 383 | 377 | ≈279 (interpolated) |
| 550 | 290 | 355 | 392 | 382 | ≈296 (interpolated) |
| 600 | 303 | 373 | 406 | 402 | 320 |

Text values on p. 8: 616 nm film S = 406 μV/K at 600 K (agrees). The 199 nm curve peaks at 500 K (361), falls at 550 K (355) and rises again at 600 K (373).

**Fig. 4 (p. 9): electrical conductivity σ vs T**, no error bars. Read values (±1×10³ S/m), in 10³ S/m:

| T (K) | 82 nm | 199 nm | 616 nm | 813 nm | He et al. |
|---|---|---|---|---|---|
| 300 | 33 | 31 | 33.5 | 35 | 69 |
| 400 | 26 | 25 | 24 | 25 | ≈44 (interpolated) |
| 500 | 20 | 18 | 20 | 21 | ≈27 (interpolated) |
| 600 | 15 | 11 | 12 | 13 | 17 |

Text (p. 9): 616 nm film "34.2×10³ S/m to 11.8×10³ S/m"; 199 nm minimum "10.9×10³ S/m at 600 K". Both agree with the plot within reading uncertainty.

**Fig. 5 (p. 10): power factor PF vs T**, unit μW·cm⁻¹·K⁻², no error bars. Read values (±0.5):

| T (K) | 82 nm | 199 nm | 616 nm | 813 nm | He et al. |
|---|---|---|---|---|---|
| 300 | 23.3 | 29.6 | 34.5 | 34.5 | 30.9 |
| 400 | 19.7 | 27.6 | 27.7 | 29.9 | ≈25 |
| 500 | 16.1 | 23.5 | 29.4 | 29.8 | ≈21.5 |
| 550 | 14.3 | 16.4 | 27.8 | 25.5 | ≈19 |
| 600 | 13.8 | 15.3 | 19.8 | 21.0 | 16 |

Text values (p. 9–10): 82 nm and 199 nm minima 13.8 and 15.2 at 600 K; "800 nm" film "29.8 μW·cm⁻¹·K⁻² near 500 K". All agree. PF recomputed from Figs. 3 and 4 (S²σ), e.g. 616 nm at 300 K: (318e-6)² × 34.2e3 = 3.46e-3 W m⁻¹ K⁻² = 34.6 μW cm⁻¹ K⁻² (plot: 34.5); 82 nm at 300 K: (266e-6)² × 33e3 = 2.33e-3 = 23.3 (plot: 23.3). Figs. 3, 4 and 5 are mutually consistent.

**Fig. 6 (p. 11): TDTR data and fits,** −V_in/V_out against delay time, 100–4000 ps, four temperatures per film (300, 400, 500, 600 K), hollow circles are data and red lines are fits. In panels (a) and (b) (82 and 199 nm), scatter at short delay is large, about ±0.02–0.04 in ratio units, and the fit lines for some temperatures overlap. Fit parameters (film heat capacity, interface conductances, transducer properties) are not tabulated.

**Fig. 7 (p. 12): thermal conductivity κ vs T,** with error bars on the film data (none on He et al.). Read values (±0.05 W m⁻¹ K⁻¹), error bars in parentheses as half-length (±0.03):

| T (K) | 82 nm | 199 nm | 616 nm | 813 nm | He et al. |
|---|---|---|---|---|---|
| 300 | 2.1 (0.2) | 2.5 (0.2–0.3) | 2.8 (0.3) | 2.9 (0.3) | 3.3 |
| 400 | 1.5 (0.15) | 1.8 (0.15) | 2.2 (0.2) | 2.1 (0.2–0.3) | 2.3 |
| 500 | 1.3 (0.1) | 1.5 (0.15) | 1.6 (0.15) | 1.6 (0.15) | 1.7 |
| 600 | 1.0 (0.08) | 1.2 (0.1) | 1.3 (0.1) | 1.4 (0.13) | 1.3 |

Relative error bars are about 6–11%. The error bars of the 616 nm, 813 nm and He et al. values overlap at every temperature from 500 K up.

**Fig. 8 (p. 14): ZT vs T.** Read values (±0.015):

| T (K) | 82 nm | 199 nm | 616 nm | 813 nm | He et al. |
|---|---|---|---|---|---|
| 300 | 0.335 | 0.36 | 0.37 | 0.355 | 0.31 |
| 400 | 0.525 | 0.61 | 0.51 | 0.57 | ≈0.46 |
| 450 | 0.555 | 0.69 | 0.665 | 0.665 | ≈0.53 |
| 500 | 0.62 | 0.78 | 0.92 | 0.93 | ≈0.61 |
| 550 | 0.715 | 0.695 | 1.015 | 0.905 | ≈0.67 |
| 600 | 0.825 | 0.765 | 0.915 | 0.90 | 0.71 |

Text (p. 13): "616 nm thin film sample achieved a ZT value of 1.01 at 550 K, representing an approximately 1.5-fold improvement over bulk materials"; "ZT values of the 616 nm and 813 nm SnS thin films remain at a high level of approximately 0.9" at high temperature. Both agree with the plot. ZT recomputed as PF·T/κ from Figs. 5 and 7: 616 nm at 550 K, 2.78e-3 × 550 / 1.5 = 1.02; 82 nm at 600 K, 1.38e-3 × 600 / 1.0 = 0.83; 813 nm at 500 K, 2.98e-3 × 500 / 1.6 = 0.93; 199 nm at 550 K, 1.64e-3 × 550 / 1.3 = 0.69. Figs. 5, 7 and 8 are mutually consistent. No uncertainty is shown on ZT.

## 4. Methods (as stated)

- **Samples (p. 2, 4):** four SnS thin films, nominal 82, 199, 616, 813 nm, "prepared using magnetron sputtering" (p. 4, one clause). Not stated: target, power, pressure, gas, substrate, substrate temperature, deposition time, post-deposition anneal, number of films per thickness, film area, whether the TDTR Al layer and the ZEM-3 measurement were done on the same piece. Thickness by SEM cross-section (Fig. 1), no uncertainty. The text calls the 813 nm film "800 nm" on p. 8–9.
- **Composition (p. 4–5):** EDS maps of the 199 nm film only (Fig. 2); "the sample consists of Sn and S elements". No quantification and no phase/structure measurement (no XRD, Raman or TEM) and no Hall measurement are reported.
- **ZEM-3 (p. 5):** static DC Seebeck and DC four-probe resistivity, helium atmosphere, ΔT from a micro-heater. The text describes the instrument in general terms ("the system ensures high precision and reliability"); nothing is stated for these films: probe geometry, measurement direction (in-plane assumed for a film), substrate, ΔT, film width and length used for σ, number of runs, heating/cooling sequence, uncertainty.
- **TDTR (p. 5–6):** pump–probe description, fit "to a thermal diffusion model"; uncertainty from Eq. (3) with sensitivity-weighted inputs, "maximum uncertainty in the parameter settings for each sample layer, errors in spot size and temperature, and fitting errors caused by signal fluctuations". Not stated: pump/probe wavelength, modulation frequency, spot sizes, Al thickness used in the fit (Fig. 1 gives 82.7–141.5 nm), film heat capacity (value or source), substrate, interface conductances (fixed or fitted), which parameters were fitted, whether the result is cross-plane (standard TDTR) or in-plane, how the Al transducer behaved at 600 K. Sensitivity values are not given.
- **Calculation (p. 13):** ZT from S, σ and κ of the films "based on the measured experimental data for electrical and thermal transport". No uncertainty propagation to ZT.
- **Bulk comparator (p. 6 and all figures):** "undoped bulk SnS materials[32]"; the same curves are called "bulk" or "traditional bulk materials" elsewhere. Sample type, doping, axis and measurement conditions of the comparator are not stated in this paper.
- **Statistics:** none. One data point per film per temperature, no replicate films, no repeated runs.

**Left unstated that a reader would need:** deposition parameters and substrate; crystal structure/phase and texture; grain size by thickness; carrier concentration and mobility (Hall); stoichiometry; measurement direction for each property; uncertainties on S, σ and ZT; the raw TDTR fit parameters; whether thermal cycling changed the films; whether a given film was measured on the same sample for all three properties.

**Sample list, each time given:** abstract and intro: four thicknesses 82, 199, 616, 813 nm; Sec. 2 (p. 4): same, "respectively"; Figs. 1, 3–8: the four; Fig. 2: the 199 nm film only; text p. 8–9 "800 nm" and "813 nm" both occur for the same film; conclusion: four thicknesses. All data figures show all four films. Compositions: not stated except "Sn and S" for the 199 nm film.

## 5. Supplementary material

None supplied and none referred to in the main text. arXiv lists no ancillary files. The published (Chinese) Acta Phys. Sin. version was not opened.

## 6. Data and code availability

No data or code availability statement; the plotted values are in figures only.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H-1 | "Our results confirm that low-dimensionalization effectively boosts the thermoelectric performance of SnS" (abstract, p. 1; p. 13; Conclusion p. 14) | 2 |
| H-2 | "All four SnS thin films exhibit thermoelectric performance that is markedly superior to that of bulk SnS." (abstract, p. 1; p. 13; Conclusion p. 14) | 2 |
| H-3 | "the 616 nm thin film sample achieved a ZT value of 1.01 at 550 K, representing an approximately 1.5-fold improvement over bulk materials" (p. 13, Fig. 8) | 2 |
| H-4 | "with the thermoelectric figure of merit (ZT) displaying a pronounced dependence on both film thickness and temperature" (abstract, p. 1; Conclusion p. 14) | 2 |
| H-5 | "This enhancement is primarily attributed to the quantum confinement effect, energy filtering effect, and intensified phonon scattering" (abstract, p. 1; Conclusion p. 14) | 3 |
| H-6 | "the thermal conductivity of the films is significantly lower than the bulk value and decreases markedly with reduced film thickness" (p. 11, Fig. 7) | 2 |
| H-7 | "the significant increase in the Seebeck coefficient achieved through low-dimensionalization successfully compensates for, or even exceeds, the loss in electrical conductivity" (p. 10, Fig. 5) | 2 |
| H-8 | "electrical and thermal transport can be partially decoupled at the nanoscale" (p. 11) | 2 |
| H-9 | "establishes a foundational framework for the development of high-efficiency, eco-friendly medium-temperature thermoelectric materials" (abstract, p. 2) | 2 |

## 8. Open questions

- Q-1 (p. 4): What are the deposition conditions, substrate and post-treatment of the films, and was each thickness a separate deposition? The microstructure in Fig. 1 differs between the thin (a, b) and thick (c, d) films.
- Q-2 (p. 4–5): Is the phase SnS (orthorhombic Pnma) in all four films? No XRD, Raman or TEM is shown; EDS (199 nm film only) is qualitative.
- Q-3 (p. 5–6, 8): In which direction were S, σ (ZEM-3) and κ (TDTR) measured? ZT = S²σT/κ needs all three along the same direction.
- Q-4 (p. 5): What substrate carries the film, and how was its contribution to the ZEM-3 resistance and Seebeck voltage excluded?
- Q-5 (p. 6, 12): The sample for the "He et al." curves in Figs. 3–8: is it the undoped bulk the text names? The abstract of [32] describes hole-doped SnS crystals and gives ~30 μW cm⁻¹ K⁻² at 300 K before Se alloying (read again in Phase 7).
- Q-6 (p. 6–8): Are S and σ uncertainties known? Only κ has error bars; ZT has none.
- Q-7 (p. 8): "the 199 nm sample even shows a decline after 550 K": Fig. 3 shows its maximum at 500 K, a dip at 550 K and a rise to 373 μV/K at 600 K.
- Q-8 (p. 8): "The 800 nm thick SnS film sample" is the 813 nm film?
- Q-9 (p. 5–6, 11–12): How were the Al/SnS and SnS/substrate interface conductances treated in the TDTR fit, and how large is the 82 nm film's sensitivity to κ relative to them?
- Q-10 (p. 11): "the electronic contribution to total thermal conductivity is minimal": what is it by Wiedemann–Franz with the measured σ?
- Q-11 (p. 8): Carrier concentration is invoked ("thinner films contain more lattice defects… higher carrier concentrations") but no Hall data or composition is given.
- Q-12 (p. 6): Reference [32] is called "undoped bulk SnS", and the plotted PF matches the ~30 of the unalloyed crystals in its abstract: what is the carrier concentration, form and direction of that sample?
- Q-13 (p. 12, 17): Reference [56] (bilayer SnS, theory) is the source of the mean-free-path distribution applied to 82–813 nm polycrystalline films; [59] (Ψ-graphene nanotubes) is cited for phonon scattering in the 616 and 813 nm films. Do the sources apply?
- Q-14 (p. 13): The explanation that ZT rises with T because "thermal properties exhibit stronger temperature sensitivity than electrical properties" leaves out the explicit factor T in ZT = PF·T/κ.
- Q-15: Were the films stable on heating to 600 K, and were runs repeated or were heating and cooling traces compared?
