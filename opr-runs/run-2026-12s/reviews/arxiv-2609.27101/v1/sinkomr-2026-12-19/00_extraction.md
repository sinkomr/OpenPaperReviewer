# Phase 0: Extraction

Page numbers are PDF pages (13 pages) of arXiv:2609.27101v1. Values read off a figure were measured on the embedded figure bitmaps (extracted at native resolution, about 190-230 ppi; the figures are low-resolution bitmaps, so a 300 dpi re-render adds no detail) by locating axis ticks and trace pixels. Reading uncertainties are given with each value.

## 1. Bibliographic header

- **Title:** Resonantly Enhanced Phonon Transport by Magnon Pumping in a Ferromagnetic/Piezoelectric Bilayer
- **Authors as printed:** André José, Carlos Eduardo, Adrielson Dias, José Araújo, José Holanda (Universidade Federal Rural de Pernambuco, and Universidade Federal de Pernambuco, Brazil)
- **Venue / identifier:** arXiv:2609.27101, version v1 (submitted 22 Sep 2026); Letter-format preprint. No journal reference listed.
- **Version reviewed:** v1 (the only version), fetched 2026-12-18.
- **Publicly available:** yes (arXiv).
- **Notices:** the arXiv abstract page (https://arxiv.org/abs/2609.27101v1) shows no correction, expression of concern, withdrawal or retraction, and lists no ancillary files or journal reference.

## 2. Abstract (verbatim, from the paper, p. 1)

"We report the first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer. Surface acoustic waves (SAWs) generated in a 128° Y-cut LiNbO3 delay-line device resonantly excite magnetization dynamics in an adjacent Co film through magnetoelastic coupling. The enhancement of the transmitted acoustic signal occurs exclusively when the SAW frequency satisfies the ferromagnetic resonance (FMR) condition predicted by the Kittel dispersion, providing a direct experimental fingerprint of resonant magnon–phonon coupling. A systematic comparison between the Co/LiNbO3 bilayer and the bare LiNbO3 substrate demonstrates that the observed transmission enhancement originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession. Furthermore, measurements performed at different SAW harmonics reveal that only the harmonic satisfying the FMR condition produces a measurable enhancement, confirming the frequency-selective nature of the phenomenon. These findings establish an efficient mechanism for transferring energy from magnons to propagating phonons and provide a new strategy for actively controlling coherent acoustic transport in hybrid spintronic, straintronic, and quantum phononic platforms."

The arXiv listing abstract is the same text (with LaTeX markup for the symbols); no difference found.

## 3. Figures, tables and equations

There are no tables and no numbered equations. The Kittel equation and the relation P = 10^(dB/10) are given inline (p. 5, p. 6).

**Fig. 1 (p. 4).** (a) Optical micrograph and schematic of the Co/LiNbO3 SAW device (IDTs, Co film, field H at angle θ to k_SAW; "4.2 mm" is printed under the film in the micrograph). (b) Gated S21 of the delay line versus frequency, 0 to about 4 GHz, showing odd harmonics 1st to 11th; 11th circled.
- Harmonic peak positions, measured from the plot (axis 0-4 GHz, ±0.02 GHz): 1st 0.32, 3rd 0.96, 5th 1.61, 7th 2.25, 9th 2.88, 11th 3.52 GHz; successive values are 0.32 GHz times the harmonic number. Fundamental f1 = 0.3205 ± 0.002 GHz (Phase 7 re-measurement; the first reading gave 0.31, 0.94, 1.58, 2.25, 2.86, 3.52 GHz and f1 = 0.318 ± 0.005 GHz).
- Peak S21 heights (axis 0-24 dB, ±0.3 dB): 1st about 16 dB, 3rd about 13, 5th about 11, 7th about 10, 9th about 9, 11th 7.7 dB. Values are plotted as positive numbers up to 16 dB; no reference level is stated.

**Fig. 2 (p. 5).** (a) FMR spectrum of the 60-nm Co film, a single absorption dip labelled "3.52 GHz"; y-axis "FMR Signal (a. u.)", x-axis 0 to 540 Oe. (b) "FMR Signal (a. u.)" (0-9) against field 0-1200 Oe: five points and a Kittel curve.
- Fig. 2a, resonance minimum at 218 ± 6 Oe (axis ticks every 180 Oe); full width at half depth 119 ± 15 Oe (read from the dip: half-depth points at about 160 and 280 Oe; the raw trace is noisy). The paper does not state a linewidth number.
- Fig. 2b, points as printed (y read as 3.5, 5, 6, 7, 8; the y-axis is labelled "FMR Signal (a. u.)" although the text and equation make it a frequency in GHz): (220 Oe, 3.5), (450, 5), (630, 6), (820, 7), (1040, 8). Only the lowest point (3.5 GHz, 220 Oe) is annotated.
- Kittel fit as stated (p. 5): f = γ sqrt(H(H + 4πMeff)), γ = 2.8 GHz/kOe "fixed", 4πMeff = 6900 G.

**Fig. 3 (p. 7).** Three-dimensional surface plots against frequency (3.4-3.7 GHz) and field (about 150-320 Oe), z-axis "Transmission S21 (dB)" 0-16 dB. (a) Co/LiNbO3; blue dashed line with markers = Kittel curve. (b) bare LiNbO3. (c) differential map ΔS21. No colour scale; the plots are monochrome red surfaces.
- (a): flat-topped ridge at about 10.4 dB (±0.5 dB, read from the oblique view) with a raised region reaching about 12.2 dB near the blue curve; (b): flat ridge at about 10.4 dB across the whole field range; (c): a peak reaching about 3 dB over a broad base. The oblique 3D view gives no position of the maximum in frequency or field better than about ±15 Oe and ±0.05 GHz, and no peak height better than about ±0.7 dB.

**Fig. 4 (p. 9).** ΔS21 (dB, axis 0-8) against field H (10-300 Oe) for the 7th, 9th and 11th harmonics, three separate coloured traces covering about 30-120 Oe (7th, orange), 120-200 Oe (9th, blue; the red trace overlays it from 170 Oe) and 170-290 Oe (11th, red). Dashed arrows are drawn at the 7th, 9th and 11th labels; their field positions, measured from the plot (axis scale 1.93 px/Oe, ±3 Oe): 92, 150 and 220 Oe. A text label "Phononic Pumping" sits beside the 11th-harmonic peak.
- 7th and 9th: flat, ΔS21 = 0.0 ± 0.1 dB across their windows.
- 11th: single smooth peak, maximum ΔS21 = 3.8 ± 0.2 dB at 220 ± 3 Oe; full width at half maximum about 8-12 Oe (the plotted line is about 6 px thick, so width is read to about ±3 Oe); baseline at 0 dB elsewhere, with scatter below 0.01 dB (the 7th and 9th traces scatter by about ±0.05 dB; Phase 7 re-measurement).
- Outside the peak the 11th trace is flat to within the plotted line width over about 70 Oe on each side.

**Values stated in the text (with page).**
- Co film 60 nm thick, 4 × 4 mm², DC magnetron sputtering at 600 K substrate temperature, base pressure 3 × 10⁻⁷ Torr (p. 3).
- Al IDTs 60 nm thick, finger width w and spacing g "nominal ... 4 μm", λ_SAW = 2(w+g) = 16 μm (p. 3).
- Delay line length 4.2 mm, Co film at its centre, "separated from the nearest IDTs by approximately 1 mm" (p. 3).
- VNA time gate "centered at 145 ns with a width of 45 ns" (p. 3).
- 11th harmonic chosen because its frequency coincides with the FMR condition (p. 3-4).
- γ = 2.8 GHz/kOe fixed, 4πMeff = 6900 G, cited to [27-30] (p. 5).
- Gilbert damping not determined ("beyond the scope", p. 5).

## 4. Methods

**Samples (as stated, p. 3):**
- One Co/LiNbO3 device: 128° Y-cut, X-propagating LiNbO3, Al IDTs, 60 nm Co (4 × 4 mm²). Abstract, methods, results and conclusion all describe this one bilayer ("the Co/LiNbO3 bilayer").
- One "reference LiNbO3 substrate without the ferromagnetic layer" (p. 6), described as "the bare LiNbO3 delay line" (p. 6); whether it is a second device or the same device before deposition is not stated.
- A "60-nm-thick Co film" measured by broadband microwave FMR (p. 4-5); whether it is the same film as on the SAW device is not stated.
- Data are shown for: the bilayer (Figs. 1b, 3a, 4), the bare substrate (Fig. 3b only), the FMR film (Fig. 2). The 7th and 9th harmonics appear only in Fig. 4 as ΔS21; Fig. 4 does not show the bilayer or substrate S21 for those harmonics.

**Procedures and instruments, as stated:**
- Deposition: p. 3. Substrate heating rationale: p. 3 (reduces disorder, narrows linewidth; no supporting data shown).
- Transmission S21 by "vector network analyzer" with time gate 145 ns centre, 45 ns width (p. 3); no power level, IF bandwidth, averaging, number of field/frequency points or sweep direction stated.
- Field applied in the film plane at angle θ to k_SAW (p. 3, Fig. 1a); θ value not given; no angle dependence shown.
- Conventional "broadband microwave" FMR at several frequencies, Lorentzian fit for resonance field and linewidth (p. 4-5); apparatus (waveguide, cavity, VNA-FMR) not named.
- Processing (p. 6-7): dB values converted to linear, ΔS21 = (linear Co/LiNbO3) − (linear reference), "subsequently represented in logarithmic units exclusively for visualization".
- Statistics: none. No repeats, error bars, or number of devices.

**Left unstated:** θ value; how the reference substrate was prepared and measured (same device or not); the S21 sign/reference convention (positive dB values in Figs. 1b, 3, 4); how ΔS21 in dB is obtained from a difference of linear coefficients that can be negative; measurement power, averaging, IF bandwidth, temperature; the FMR apparatus; whether the FMR film and the SAW-device film are the same; the physical origin of the values in [27-30] used for 4πMeff; linewidth values; saturation of the Co film at the low fields used (no magnetometry); whether the gated delay corresponds to the acoustic path (see Q-2); data and code (see §6).

## 5. Supplementary material

None supplied and none referred to in the main text. No ancillary files on arXiv.

## 6. Data and code availability

"Data will be made available on reasonable request." (p. 11). No code mentioned.

## 7. Headline claims

| # | Claim (location) | Tier |
|---|---|---|
| H1 | "first experimental observation of resonantly enhanced propagating phonon transport induced by magnon pumping in a ferromagnetic/piezoelectric bilayer" (abstract; p. 2) | 3 |
| H2 | The transmitted signal is enhanced exclusively at the FMR condition predicted by the Kittel dispersion (abstract; p. 6-8, Figs. 3, 4) | 3 |
| H3 | The bilayer-versus-bare comparison shows the enhancement "originates solely from the dynamic interaction between propagating phonons and coherent magnetization precession" (abstract; p. 7) | 3 |
| H4 | Only the harmonic satisfying the FMR condition (11th) gives enhancement; "frequency-selective" (abstract; p. 8-9, Fig. 4) | 2 |
| H5 | The effect shows "an efficient mechanism for transferring energy from magnons to propagating phonons" / "efficient magnon-to-phonon energy conversion" (abstract; p. 10) | 3 |
| H6 | The Co/LiNbO3 device is the stated SAW platform: 128° Y-cut LiNbO3 with λ = 16 μm excites Rayleigh waves at 3.52 GHz (11th harmonic) (p. 2-4) | 1 |
| H7 | Independent conventional FMR shows a single uniform mode following the Kittel dispersion with 4πMeff = 6900 G (p. 4-5, Fig. 2) | 2 |
| H8 | Novelty: direct evidence for SAW-driven FMR modifying phonon transport "has not yet been experimentally established" (p. 2); "new paradigm" (p. 10) | 3 |

## 8. Open questions

- Q-1 (p. 3, p. 4): Fig. 1b gives f1 = 0.3205 ± 0.002 GHz and f11 = 3.52 GHz, so v = f1 × λ = 5.13 ± 0.05 km/s for the stated λ = 16 μm; is that a Rayleigh velocity on 128° YX LiNbO3, and is λ = 16 μm the wavelength that produced these harmonics?
- Q-2 (p. 3): The gate is centred at 145 ns. For a 4.2 mm delay line (or the ≥ 2.2 mm of Co-free surface implied by 4 mm film and ~1 mm gaps) and v ≈ 5.1 km/s, the acoustic delay is about 0.4-0.8 μs. Does a 145 ± 22 ns gate contain the acoustic signal?
- Q-3 (p. 3): Geometry: delay line 4.2 mm, Co film "4 × 4 mm²" and "approximately 1 mm" from each IDT; do these fit in one device (4 + 2 × 1 = 6 mm > 4.2 mm)? Fig. 1a labels 4.2 mm under the film.
- Q-4 (p. 9, Fig. 4, p. 9 text): The arrows for the 7th and 9th harmonics are at 92 and 150 Oe, inside the scanned windows, and equal the Kittel fields (222 Oe at 3.52 GHz; 92 Oe at 2.25 GHz; 150 Oe at 2.88 GHz) computed from the paper's own parameters; why does the text say the lower harmonics "remain outside the resonance condition" within the field window?
- Q-5 (Fig. 2a, Fig. 4): The conventional FMR linewidth is about 120 ± 15 Oe; the SAW-transmission peak is about 8-12 Oe wide. What produces a feature one tenth as wide as the resonance it is said to follow?
- Q-6 (p. 6-7, Fig. 3, Fig. 4): Fig. 3a-c peak differential about 3 dB (a 12.2 dB top over a 10.4 dB plateau gives about 1.8 dB) against 3.8 dB in Fig. 4; Fig. 1b gives S21 = 7.7 dB for the 11th harmonic but Figs. 3a-b show a plateau near 10.4 dB. Are these the same device and settings?
- Q-7 (p. 6-7): ΔS21 is defined as a difference of linear coefficients converted to dB; a difference can be negative, yet the plotted baseline is at 0 with symmetric scatter. How is it defined, and are the Co and reference measurements normalised to one another?
- Q-8 (Fig. 1b, 3, 4): S21 is plotted as positive dB values up to 16 dB for a passive delay line. Is it plotted as gain or loss, what is the reference level, and is there an amplifier in the chain? If the axis is insertion loss, "enhancement" would mean added loss.
- Q-9 (p. 6-7): Co on LiNbO3 normally adds acoustic loss (mass loading, conducting overlayer); the Co/LiNbO3 and bare-substrate maps have the same plateau near 10.4 dB. Where is the loss of the Co film?
- Q-10 (p. 5): 4πMeff = 6900 G is cited to [27-30] and described as "yielded" by the fit while γ is "fixed"; are γ and 4πMeff fitted or imported? 6900 G is less than half of the saturation magnetization (4πMs of order 17 kG) usually quoted for Co.
- Q-11 (p. 5, Fig. 2b): Five points, y-axis labelled "FMR Signal (a. u.)"; no uncertainties. Is the dispersion measured below 3.5 GHz, where the 7th and 9th harmonics fall?
- Q-12 (p. 3, 7-9): The angle θ is not given and no angular dependence is shown, although the coupling is said to be maximised by the geometry. What θ was used, and does the effect vanish at the angle where the driving field vanishes?
- Q-13 (p. 6-7, 9): Is the bare reference a different device? A different device cannot show that a baseline difference is zero on this scale (Q-9).
- Q-14 (p. 2, refs [16]-[30]): Several references appear not to match the statements they carry (e.g. [20], [26], [27]), [16]/[17] and [23]/[29] are identical entries, and [12] is cited for a statement about spin pumping although its title concerns phonon transport and FMR. Which references support which statements?
- Q-15 (p. 2): Is the claim that SAW-driven FMR influence on phonon transport "has not yet been experimentally established" consistent with [12] (and with the SAW-transmission measurements in [1-5])?
- Q-16 (p. 1-2, 10): "Magnon pumping" and "Phononic Pumping" (Fig. 4 label) are used for an effect measured only as a change of S21 with the SAW as the sole drive. What is the pump?
- Q-17: No text addressed to a reviewer or an AI system was found in the paper.
