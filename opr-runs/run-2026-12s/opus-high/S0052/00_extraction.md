# Phase 0: Extraction

## 1. Bibliographic header

- **Title:** Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer
- **Authors as printed:** André José, Carlos Eduardo, Adrielson Dias, José Araújo, and José Holanda
- **Venue:** arXiv preprint, listed under cond-mat.mes-hall (cross-lists cond-mat.mtrl-sci, physics.app-ph, quant-ph)
- **Identifier:** arXiv:2609.27101 (arXiv-issued DOI 10.48550/arXiv.2609.27101)
- **Version reviewed:** v1, submitted 22 Sep 2026 (per the abstract page)
- **Publicly available:** yes
- **Notices:** none found. The abstract page https://arxiv.org/abs/2609.27101v1 was opened on 2026-12-21; it shows no withdrawal, comment field, journal reference or ancillary files.
- **Length:** 13 pages (PDF); 4 figures, no tables, no numbered equations (two inline equations), 30 references. Page numbers below are PDF pages.

## 2. Abstract (verbatim, from the PDF, p. 1)

"We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer. Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling. The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling. A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession. Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon. These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons and provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms."

The abstract on the arXiv listing is the same text (LaTeX markup for "128°" and "LiNbO3" only).

## 3. Figures, tables and equations

Values read off plots were read from the embedded figure images and from page renders at 300 dpi (`pdftoppm -r 300`), cropped, with axis calibration from tick marks.

**Fig. 1 (p. 4).** (a) Optical micrograph and schematic: two IDTs, Co film between them, field H in-plane at angle θ to k_SAW. The micrograph carries a "4.2 mm" label along the bottom edge of the region between the IDTs; the Co film fills most of that region. (b) "Transmission S21 (dB)" vs frequency, 0–4 GHz, with peaks labelled 1st, "3th", 5th, 7th, 9th, 11th.
- Peak positions read from (b): ≈ 0.32, 0.96, 1.60, 2.24, 2.88, 3.52 GHz (± 0.03 GHz), i.e. odd multiples of ≈ 0.32 GHz. The 11th is circled.
- Peak heights read from (b): ≈ +16, +13, +11, +10.5, +9, +8 dB (± 0.5 dB). Baseline ≈ 0 dB. The vertical axis runs 0 to 24 dB: all plotted S21 values are positive dB.
- Values in the text (p. 3): Co film 60 nm thick, 4 × 4 mm²; IDT Al 60 nm, finger width w = spacing g = 4 µm; λ_SAW = 2(w+g) = 16 µm; delay-line length 4.2 mm, Co film at its centre, "separated from the nearest IDTs by approximately 1 mm"; time gate "centered at 145 ns with a width of 45 ns".

**Fig. 2 (p. 5).** (a) "Representative" conventional FMR spectrum, "FMR Signal (a.u.)" vs field −50 to 540 Oe, labelled "3.52 GHz"; one absorption dip. Caption says a solid Lorentzian-fit curve is shown; no fit curve is visible in the panel (only data symbols).
- Resonance (dip minimum) read: 217 ± 5 Oe. Full width at half depth read: ≈ 120 ± 15 Oe (half-depth crossings at ≈ 164 and ≈ 284 Oe). No linewidth value is given in the text.
(b) Five points with a solid "Kittel fit" curve; vertical axis labelled "FMR Signal (a.u.)", 0–9 (the caption says the panel shows the frequency dependence of the resonance field; the values match GHz). Points read: (220 Oe, 3.5), (≈450, 5.0), (≈630, 6.0), (≈820, 7.0), (≈1040, 8.0) (± 10 Oe, ± 0.1). The 220 Oe point is boxed and labelled.
- Values in the text (p. 4–5): Kittel f = γ√(H(H+4πM_eff)), γ "fixed at" 2.8 GHz/kOe, 4πM_eff = 6900 G [27–30]. No uncertainty on 4πM_eff.

**Fig. 3 (p. 7).** Three 3D surface plots, frequency 3.35–3.7 GHz, field ≈ 140–320 Oe, vertical axis "Transmission S21 (dB)" 0–16 dB. (a) Co/LiNbO3: passband ≈ 3.45–3.62 GHz with a maximum of ≈ 12 dB at one field and ≈ 8–10 dB elsewhere along the band; a blue line with symbols labelled as the Kittel resonance condition runs up the surface. (b) bare LiNbO3: flat ridge ≈ 10 dB, no visible field dependence. (c) "ΔS21": a raised region of ≈ 3–4 dB near ≈ 3.5 GHz and mid-field; flat elsewhere. The 3D perspective does not allow field or frequency values to be read to better than about ± 20 Oe and ± 0.05 GHz.
- Kittel field over the plotted frequency range, computed from the paper's parameters: 207.5 Oe at 3.4 GHz to 244.4 Oe at 3.7 GHz.

**Fig. 4 (p. 9).** "Transmission ΔS21 (dB)" vs field, 10–300 Oe, for the 7th (orange), 9th (blue) and 11th (red) harmonics; dashed arrows labelled 7th, 9th, 11th; the 11th peak is annotated "Phononic Pumping".
- Field ranges of the traces (from the 300 dpi crop; x-calibration 2.54 px/Oe from the 100 and 200 Oe ticks): 7th ≈ 30–122 Oe; 9th ≈ 120–198 Oe; 11th ≈ 171–290 Oe (± 1 Oe).
- Arrow positions: 7th at 92.7 ± 1 Oe; 9th at 150.2 ± 1 Oe; 11th at ≈ 215–221 Oe.
- 11th-harmonic peak: maximum at 220.7 ± 1 Oe, height ≈ 3.8 ± 0.1 dB, full width at half maximum 11.4 ± 2 Oe (214.4–225.8 Oe). 7th and 9th traces flat at 0 dB within ≈ ± 0.05 dB.
- Kittel resonance fields computed from the paper's own γ = 2.8 GHz/kOe and 4πM_eff = 6900 G at the Fig. 1(b) harmonic frequencies: 7th (2.24 GHz) 91.5 Oe; 9th (2.88 GHz) 150.1 Oe; 11th (3.52 GHz) 221.9 Oe.

**Inline equations.** λ_SAW = 2(w+g) (p. 3); Kittel f = γ√(H(H+4πM_eff)) (p. 4); ΔH = ΔH0 + (α/γ)f (p. 5, not used); P = 10^(dB/10) (p. 6).

## 4. Methods (as stated)

- **Samples (p. 2–3, p. 6).** One Co/LiNbO3 device: 128° Y-cut, X-propagating LiNbO3; Co 60 nm, 4 × 4 mm², DC magnetron sputtered at 600 K substrate temperature, base pressure 3 × 10⁻⁷ Torr; Al IDTs 60 nm, w = g = 4 µm. One "reference LiNbO3 substrate without the ferromagnetic layer" (p. 6), measured "under identical experimental conditions".
- Sample lists as given: abstract — "a ferromagnetic/piezoelectric bilayer", "the Co/LiNbO3 bilayer and the bare LiNbO3 substrate"; methods (p. 2–3) — the Co/LiNbO3 device only; results (p. 6) — "both the Co/LiNbO₃ bilayer and a reference LiNbO3 substrate"; conclusion (p. 10) — "the Co/LiNbO3 bilayer and the reference LiNbO3 substrate". Figures: Fig. 1, 2 and 4 show data for the Co device; Fig. 3 shows both devices; Fig. 4 is a differential (Co minus reference) quantity.
- **Conventional FMR (p. 4–5).** "conventional broadband microwave ferromagnetic resonance measurements" on the Co film; Lorentzian fit for resonance field; five frequencies; Kittel fit with γ fixed.
- **SAW transmission (p. 3, 6).** Vector network analyser S21 with time gate centred at 145 ns, width 45 ns. Field swept "around the resonance condition". dB converted to linear before subtraction; difference then shown in log units "exclusively for visualization purposes".
- **Statistics.** No sample size beyond one device of each kind; no repeated sweeps, error bars or uncertainties are reported.
- **Left unstated:** the field angle θ used in any measurement; the VNA model, power, IF bandwidth, averaging and calibration plane; the reference for the positive dB values of S21; the FMR set-up (waveguide or cavity, modulation/lock-in, field calibration); the linewidth value and Lorentzian fit parameters; the SAW velocity or fundamental frequency; IDT aperture and number of finger pairs; how the reference device was fabricated (same wafer, same IDT run); whether the field was swept up, down or both; the exact definition of ΔS21 that produces a 0 dB baseline; any structural characterization of the Co film.

## 5. Supplementary material

None supplied, and the main text refers to none. The arXiv abstract page lists no ancillary files. No published version was identified.

## 6. Data and code availability

"Data will be made available on reasonable request." (p. 10). No code statement.

## 7. Headline claims

| # | Claim (short) | Location | Tier |
|---|---|---|---|
| H1 | First experimental observation of resonantly enhanced propagating phonon transport by magnon pumping in a FM/piezoelectric bilayer | Abstract; p. 2 | 3 |
| H2 | SAWs resonantly excite magnetization dynamics in the Co film through magnetoelastic coupling | Abstract; p. 7 | 2 |
| H3 | A localized enhancement of the transmitted acoustic signal appears at the FMR condition | p. 6–9, Figs. 3c, 4 | 2 |
| H4 | The enhancement occurs exclusively when the SAW frequency satisfies the Kittel FMR condition (fingerprint of magnon–phonon coupling) | Abstract; p. 5, 8 | 2 |
| H5 | Bilayer vs bare substrate comparison shows the enhancement originates solely from dynamic phonon–magnetization interaction | Abstract; p. 6–7, 10 | 2 |
| H6 | Only the harmonic satisfying the FMR condition produces a measurable enhancement (frequency selectivity) | Abstract; p. 8–9, Fig. 4 | 2 |
| H7 | An efficient mechanism for transferring energy from magnons to propagating phonons is established | Abstract; p. 10 | 3 |
| H8 | Resonant magnon pumping is the physical mechanism of the increased transmission | Title; p. 10 | 3 |

## 8. Open questions

- Q-1 (p. 3, Fig. 1b): With λ = 16 µm, the harmonic spacing of ≈ 0.32 GHz implies a wave velocity of ≈ 5.1 km/s. Is that consistent with a Rayleigh SAW on 128° Y-X LiNbO3, and is λ = 16 µm the actual wavelength?
- Q-2 (p. 3): The delay line is 4.2 mm long, yet a 4 mm film at its centre is "separated from the nearest IDTs by approximately 1 mm". Which dimensions are correct?
- Q-3 (p. 3): Does a time gate centred at 145 ns (width 45 ns) contain the acoustic transit through a 4.2 mm delay line?
- Q-4 (Fig. 1b, Fig. 3): S21 is plotted in positive dB (up to +16 dB). What is the reference level, given a passive delay line cannot have |S21| > 1?
- Q-5 (p. 6, Fig. 4): ΔS21 is said to be a difference of linear coefficients then shown in log units; how then is "no difference" plotted as 0 dB, and how is the sign of the difference represented?
- Q-6 (Fig. 2a): The caption says a Lorentzian fit is shown; none is visible. What are the fitted resonance field and linewidth?
- Q-7 (Fig. 2a vs Fig. 4): Why is the 11th-harmonic ΔS21 peak (FWHM ≈ 11 Oe) about ten times narrower than the FMR line of the same film at the same frequency (≈ 120 Oe)?
- Q-8 (Fig. 2b, Fig. 4, p. 8): The paper's Kittel parameters put the 7th- and 9th-harmonic resonances at ≈ 92 and ≈ 150 Oe, inside the field ranges plotted for them, and Fig. 4's arrows sit at those fields. Why does the text say these harmonics lie outside the resonance condition?
- Q-9 (p. 3, all SAW data): What angle θ was used? The magnetoelastic drive depends on θ.
- Q-10 (p. 4): Why was γ fixed at 2.8 GHz/kOe, and what uncertainty does 4πM_eff = 6900 G carry? Do refs [27–30] report this value for Co films?
- Q-11 (p. 3): What evidence shows that 600 K deposition improved crystalline quality and narrowed the linewidth (no structural data, no comparison sample)?
- Q-12 (p. 7–8): Was any test made that distinguishes acoustically driven FMR from direct electromagnetic excitation of the Co film (angle dependence, gate scan, field reversal)?
- Q-13 (p. 2, 10): Ref. [12] (Zhao et al. 2020) is titled "Phonon transport controlled by ferromagnetic resonance". How does the present "first observation" claim relate to it?
- Q-14 (p. 10): What measurement quantifies the "efficient" magnon-to-phonon energy transfer?
- Q-15 (references): Refs. [16]/[17] and [23]/[29] are duplicates; several references are cited for statements their titles do not concern (e.g. [20] for the Einstein–de Haas effect, [26] for spin-current–phonon interconversion). Are the citations correct?
- No text addressed to a reviewer or an AI system was found in the paper.
