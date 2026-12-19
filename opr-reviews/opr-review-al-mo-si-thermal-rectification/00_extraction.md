# Phase 0: Intake and extraction

## Intake

Mode: standard. Intake: stated_in_request (the request says "do a standard review, do not wait for answers"). No concerns were given, so no question was asked.

## 1. Bibliographic header

- **Title:** Experimental Bias-tunable Thermal Rectification in an Al/Mo/n-Si Schottky Heterostructure
- **Authors (as printed):** Ali Sarikhani (1,*), Gregory E. Hilmas (2), David W. Lipke (2), Douglas E. Wolfe (3), Stefano Curtarolo (4), Shen J. Dillon (5), Ahmad Mirzaei (5), Yew San Hor (6), William G. Fahrenholtz (2,*)
- **Affiliations (as printed):** (1) Missouri University of Science and Technology, Materials Research Center; (2) Missouri University of Science and Technology, Materials Science and Engineering; (3) Pennsylvania State University, Materials Science and Engineering; (4) Duke University, Mechanical Engineering and Materials Science, Center for Extreme Materials; (5) University of California, Irvine, Materials Science and Engineering; (6) Missouri University of Science and Technology, Physics Department.
- **Venue:** arXiv preprint (cond-mat.mtrl-sci). The arXiv landing page lists a journal DOI, 10.1007/s00339-026-10611-4 (an Applied Physics A prefix); on 2026-12-12 that DOI did not resolve at doi.org (HTTP 404) and had no Crossref record, so the published version could not be seen.
- **Identifier:** arXiv:2612.16164
- **Version reviewed:** v1 (submitted 10 Dec 2026), 32-page PDF including a 3-page Supplementary Material section (Figs. S1, S2).
- **Public:** yes.
- **Notices:** none found on the arXiv landing page (https://arxiv.org/abs/2612.16164v1); no Crossref record exists for the journal DOI, so no update notice could be checked there. No ancillary files are listed.

## 2. Abstract (verbatim)

"Controlling direction-dependent heat transport in solid-state heterostructures can be useful for thermal rectification or bias-tunable thermal management. Here, direction-dependent thermal transport was examined in an Al/Mo/n-Si Schottky junction. The structure consisted of an approximately 3 μm thick Al layer and an approximately 300 nm Mo layer deposited on a 0.5 mm thick n-type Si wafer. Room-temperature electrical measurements demonstrated rectifying behavior of the metal/semiconductor heterostructure with strong asymmetry between forward and reverse directions. Here, the forward direction corresponds to the polarity that reduces the Schottky barrier for majority-carrier transport across the Mo/n-Si junction (negative on n-Si and positive on Al), whereas the reverse direction corresponds to the opposite polarity. The average electrical resistivity was about 4 times higher in the reverse direction than in the forward direction. Without electrical bias, the heterostructure exhibited partial thermal rectification, with both the apparent thermal conductivity and the apparent thermal diffusivity being ~15% lower for the case that heat flowed from Al side to Si side than for the opposite heat flow. Moreover, the apparent thermal diffusivity for unbiased Al-to-Si heat transfer was ~20% lower than that measured for forward-biased Si-to-Al heat transfer, indicating an additional reduction in apparent thermal diffusivity relative to the forward-biased condition. The heterostructure also exhibited a negative effective Seebeck coefficient of ~-12 μV/K, consistent with a heavily doped n-type-Si-based thermoelectric response. These results show that asymmetric metal/semiconductor heterostructures can exhibit measurable direction-dependent thermal transport and that heat transfer with electrical bias provides an additional means to modulate this behavior."

Abstract sentences are numbered 1-11 in the order above for the coverage table in Phase 2.

## 3. Structure

| Section | Location | Content |
|---|---|---|
| Abstract | p. 2 | as above |
| Introduction | pp. 2-5 | thermal rectification background [1-10]; metal/semiconductor junctions; Mo-Si Schottky barriers; direction naming (Si-to-Al = heated from Si); Fig. 1 |
| Experimental methods: structural and compositional | pp. 5-6 | commercial device (Vishay VS-409CNQ..PbF series); XRD, BSE-SEM, EDS, XRF |
| Electrical characterization | p. 6 | multimeter resistance, forward/reverse probe polarity, ρ = RA/L |
| Thermal and thermoelectric apparatus | pp. 6-9 | Cu-plate sandwich, resistive heater, K-type thermocouples on plates, air with quartz wool/alumina powder, no grease, remounting; Eqs. (1)-(4) |
| Bias-dependent and thermoelectric measurements (methods) | pp. 9-10 | constant forward current during Si-to-Al heating; open-circuit voltage vs ΔT, Seebeck from slope [17] |
| Results: structural and compositional | pp. 10-15 | Fig. 2 (XRD), Fig. 3 (cross-section SEM/EDS), XRF composition |
| Results: electrical transport | pp. 15-16 | Table 1 |
| Results: transient thermal | pp. 16-18 | Fig. 4, τ = 77.0 s vs 90.1 s, ratio 0.85 |
| Results: steady-state thermal | pp. 18-20 | Fig. 5, ΔT∞ = 42.6 vs 36.3 °C, ratio 0.85; Fig. S2 mention; contact-resistance caveat |
| Results: bias-dependent and thermoelectric | pp. 20-24 | Fig. 6 (biased, τ = 71.7 s, voltage 280→150 mV), Fig. 7 (ΔV vs ΔT, -12.4 μV/K) |
| Conclusions | pp. 24-25 | restates results; "bias-tunable ... practical platforms" |
| Supplementary Material | pp. 30-32 | S1 surface EDS maps/spectra; S2 higher-temperature steady-state ΔT (ratio ≈ 0.8) |
| Data availability | p. 27 | on request |
| References | pp. 27-29 | 26 entries, none with DOIs |

## 4. Figures, tables and equations

- **Fig. 1** (p. 4): schematic of the stack between hot and cold Cu plates, thermocouples on plates, forward-bias polarity. Defines geometry for all thermal claims.
- **Fig. 2** (p. 12): XRD from metal side (Al fcc, Mo bcc peaks; glass-slide amorphous hump; arrow at 2θ ≈ 28°) and Si side (single Si(111) peak). Supports layer identity and asymmetry.
- **Fig. 3** (p. 14): cross-section BSE-SEM (labels Al-Mo-Si, 3 μm scale bar) and EDS maps Si, Mo, C, Al. Supports layer sequence and thicknesses.
- **Table 1** (p. 16): R_forward 2.0 ± 0.9 kΩ, R_reverse 7.9 ± 2.3 kΩ, thickness 0.46 ± 0.02 mm, area 22.8 ± 1.4 mm², ρ_forward 95 ± 40 Ω m, ρ_reverse 390 ± 120 Ω m; "mean ± standard error obtained from four specimens". Supports electrical rectification claim.
- **Fig. 4** (p. 17): rear-side T(t) for both heating directions with sigmoidal fits; τ ≈ 77.0 s (Si-to-Al), 90.1 s (Al-to-Si). Basis of diffusivity ratio 0.85.
- **Fig. 5** (p. 20): ΔT(t) both directions with exponential fits; ΔT∞ ≈ 42.6 °C (Al-to-Si), 36.3 °C (Si-to-Al). Basis of conductivity ratio 0.85.
- **Fig. 6** (p. 22): rear-side T(t) under constant forward current, Si-to-Al, τ ≈ 71.7 s; bias voltage 280 → ~150 mV. Basis of the bias claim.
- **Fig. 7** (p. 24): ΔV vs ΔT, six points, linear fit ΔV = -12.4 ΔT + 538 (μV), R² = 0.936. Basis of Seebeck claim.
- **Fig. S1** (pp. 30-31): surface EDS of metal side (Al only) and Si side (Si only).
- **Fig. S2** (p. 32): ΔT(t) both directions to ~150 °C hot side, 1 Hz; plateaus ≈ 19.5 °C (Al-to-Si) and ≈ 15.5 °C (Si-to-Al) read from the plot; ratio ≈ 0.8; error bars stated as standard errors.
- **Eq. (1)**: logistic sigmoid for rear-side T(t). **Eq. (2)**: D_Al-to-Si / D_Si-to-Al = τ_Si-to-Al / τ_Al-to-Si, based on D ∝ L²/τ "assuming comparable effective boundary conditions". **Eq. (3)**: exponential saturation for ΔT(t). **Eq. (4)**: κ ratio = inverse ratio of ΔT∞, from Fourier's law with same Q, A, L.

## 5. Methods summary

- **Specimens:** chips from a commercial Schottky device (Vishay VS-409CNQ..PbF series). How the chips were removed from the package, and whether any backside metallization or package solder was removed, is not stated. Doping level and type of the Si (other than "n-type"; the abstract says "heavily doped") is not stated or measured. Number of specimens: "3-5" for electrical and XRF; Table 1 says four; XRF text says five. Number of specimens used for thermal measurements is not stated (the text speaks of "the specimen").
- **Structure:** XRD (Philips X'Pert MPD, Cu Kα), chips stacked between glass slides; BSE-SEM and EDS (Raith Pioneer, 15 kV per image labels) on surfaces and a scribed-and-snapped cross section; XRF (Oxford X-Supreme 8000) under Ar on the metal side.
- **Electrical:** room-temperature two-terminal resistance with a multimeter, probes on the two faces; multimeter model, range, test current and voltage not stated; contact method of probes not stated. Resistivity ρ = RA/L.
- **Thermal:** two Cu plates sandwich the specimen; resistive heater driven by DC voltage at "constant electrical power" (value not stated); K-type thermocouples "at the hot and cold copper plates adjacent to the specimen" (attachment and calibration not stated); in air under quartz wool and alumina powder; no thermal grease (grease amount was found to change the response); clamping with "ceramic-tipped cross-locking tweezers" (force not stated); Cu plates sanded between tests; specimen removed and remounted between trials; at least three valid trials per direction; some runs excluded for "identifiable experimental instabilities" (number excluded not stated); sampling every 30 s (1 s for Fig. S2). Heat flow Q, heater power, plate sizes and masses, and the cold-side boundary condition (heat sink or floating plate) are not stated. No absolute thermal conductivity or diffusivity is reported; only ratios.
- **Analysis:** logistic fit to rear-side T(t) gives τ; D ratio = inverse τ ratio (Eq. 2). Exponential fit to ΔT(t) gives ΔT∞; κ ratio = inverse ΔT∞ ratio (Eq. 4). Fits shown for averaged curves; fit-parameter uncertainties and uncertainties of the ratios are not given.
- **Bias:** constant forward current from a DC supply during Si-to-Al heating; current value not stated; one current, one direction; no reverse bias, no biased Al-to-Si run.
- **Thermoelectric:** open-circuit voltage between the Cu plates versus ΔT; slope of linear fit = Seebeck coefficient [17]. Sign convention of ΔV not stated; whether points are from transient or steady states not stated.
- **Statistics:** standard errors over specimens (electrical, XRF); standard deviations over trials (Figs. 4-6); standard errors (Fig. S2).

## 6. Supplementary material

Supplied within the PDF: S1 (surface EDS) and S2 (higher-temperature steady-state ΔT). The main text (p. 13) cites Fig. S1a/S1b for the cross-sectional layer sequence, but Fig. S1 shows surface maps; the cross-section maps are in Fig. 3. No supplementary item referred to in the text is missing. arXiv lists no ancillary files.

## 7. Data and code availability

"The data that support the findings of this study are available from the corresponding author upon request." (p. 27). No code is mentioned.

## 8. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H-1 | Al/Mo/n-Si stack with ~3 μm Al and ~300 nm Mo on n-Si (sample description; registered in Phase 2 as non-headline A-02) | Abstract; Figs. 2-3 | 1 |
| H-2 | Electrical rectification; reverse resistivity ~4× forward | Abstract; Table 1 | 1 |
| H-3 | Unbiased apparent κ and D ~15% lower for Al-to-Si heat flow | Abstract; Figs. 4-5 | 2 |
| H-4 | The heterostructure exhibits (partial) thermal rectification | Abstract; title; Conclusions | 2 |
| H-5 | Unbiased Al-to-Si D ~20% lower than forward-biased Si-to-Al D | Abstract; Fig. 6 | 2 |
| H-6 | Electrical bias tunes/modulates the thermal transport ("bias-tunable") | Title; Abstract last sentence; Conclusions | 2 |
| H-7 | Effective Seebeck coefficient ~-12 μV/K, consistent with heavily doped n-Si | Abstract; Fig. 7 | 2 |
| H-8 | Coupling between electrical rectification, thermoelectric response and directional heat transport | Conclusions | 2 |

## 9. Open questions

- Q-1. What heat flow passed through the specimen, and what absolute κ and D do the data give? Do they agree with the known values for Si, which makes up >99% of the thickness?
- Q-2. The 0.46 mm Si layer has a heat-diffusion time of the order of milliseconds; the fitted τ values are 70-90 s. Do τ values measure the specimen at all, or the heater/plate/contact system?
- Q-3. The thermocouples are on the Cu plates, so ΔT includes both specimen/plate contacts, without grease. What fraction of ΔT is across the specimen itself?
- Q-4. Was a symmetric control specimen (e.g., a bare Si piece of the same size) flipped in the same apparatus to measure the apparatus's own direction asymmetry?
- Q-5. Were the heating conditions in fact identical between directions? The fits imply different hot-side temperature histories in the two directions.
- Q-6. What was the forward current, the Joule power, and was the biased comparison made against the same direction unbiased (77.0 s) rather than the opposite direction (90.1 s)?
- Q-7. Why does the biased run (Fig. 6) reach a lower plateau (~59 °C asymptote) than the unbiased Si-to-Al run (~70 °C)?
- Q-8. How was "resistance" of a diode measured with a multimeter (test current/voltage)? A 4× ratio is a weak rectification ratio for a Schottky diode, and ρ ≈ 95 Ω m is not a material resistivity of heavily doped Si.
- Q-9. The forward and reverse resistance means differ by about 2.4 combined standard errors with four specimens; were the measurements paired by specimen?
- Q-10. Number of specimens: "3-5" (methods), "four" (Table 1), "Five" (XRF). Which specimens were used for the thermal and thermoelectric measurements?
- Q-11. Is ~-12 μV/K consistent with heavily doped n-Si, whose room-temperature Seebeck coefficients are usually quoted at hundreds of μV/K? What is the doping?
- Q-12. The ΔV-ΔT intercept (538 μV) is larger than the whole change across the data (~490 μV). What is the sign convention for ΔV, and were the points steady-state?
- Q-13. The SEM cross-section shows a dark band about 1 μm wide labelled as Mo; in a BSE image Mo (Z = 42) would be expected brighter than Al. How was the ~300 nm Mo thickness measured?
- Q-14. Fig. 2a: the "weak Si (111) peak near 28°" is not distinguishable from the glass background at the plotted scale.
- Q-15. Fig. S2 ΔT plateaus (~19.5 and ~15.5 °C) at a hotter hot side are less than half those of Fig. 5 (~42.6 and 36.3 °C). What differed between the two data sets?
- Q-16. Uncertainties of τ and ΔT∞ and of the 0.85 ratios are not given; are the differences larger than run-to-run scatter after remounting?
- Q-17. The commercial device's construction (epitaxial layer, n+ substrate, barrier metal, backside metallization) is not described; was the stack identified by the vendor or only by the authors' characterization?

No text addressed to a reviewer or an AI system was found.

## 10. Summary

The paper takes chips from a commercial Schottky rectifier, identifies them as about 3 μm Al and 300 nm Mo on a 0.46-0.5 mm n-type Si wafer (XRD, SEM/EDS, XRF), and measures their electrical resistance with a multimeter in both polarities (reverse ~4× forward). It sandwiches the chip between two Cu plates, heats one plate, and records the plate temperatures. Heating from the Al side gives a ~15% longer sigmoidal rise time and a ~15% larger steady temperature difference than heating from the Si side; the paper interprets these as ~15% lower apparent diffusivity and conductivity, i.e., partial thermal rectification, while noting that contact resistances may contribute. With a forward current applied during Si-side heating, the rise time shortens further (71.7 s), and the paper reports a ~20% diffusivity difference relative to unbiased Al-side heating. An open-circuit voltage gives a Seebeck coefficient of ~-12 μV/K.
